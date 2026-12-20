"""jigsaw-puzzle, "Jigsaw": a half-finished jigsaw of a mountain lake on a cabin table on a rainy evening; the last piece of the mountain clicks
into its gap while rain runs down the window, for Games IV: Game Night (2027-09-10, 18:00).

The picture. A pine table stands under the window of a log cabin, lit by a small table lamp at the left. On it lies a jigsaw puzzle being
built from its top right corner: the straight top and right edges are done, and so are the sky, the mountains and most of the lake; its
lower left part is still open table, with loose pieces lying about, some face up (lake and meadow) and some face down (grey card). Inside
the built part there is one gap, the piece with the big mountain's snowy summit, and two people are at the table: one, in a cranberry
jumper, reaches in from our side with that piece pinched between thumb and fingers; the other, in a mustard jumper, sits at the left with a
hand resting flat beside the loose pieces. A mug of tea steams at the right. Through the single pane, grey-blue dusk, a misty ridge and the
tops of dark pines; drops gather and run down the glass.

The puzzle's own picture is an original one: a blue sky, two unlike snowy peaks (the larger right of the middle), a dark band of pines along
the shore, a still blue lake with a broken reflection, and a green near shore with two rocks. It is no real place and no painting.

The game, as played. A jigsaw is a picture cut into interlocking pieces, each piece having knobs (tabs) and holes (blanks) on its inner
sides and a straight side on the edge of the picture; the usual way is to build the straight border first, then fill in by colour. Every
knob of one piece fits the hole of its neighbour, so the gap left by a missing piece has the missing piece's outline exactly, holes where it
has knobs. Here the grid is 6 x 5 pieces, every inner edge carries one knob, and the gap and the loose pieces are cut from the same plan of
edges as the built part, so their knobs fit its holes. Sources: the Wikipedia article "Jigsaw puzzle" (tabs and blanks, edge pieces built
first, the classic grid cut).

Scale. Both versions are drawn level, without perspective, as if from about 50 degrees above the table: the table's edges and the window
stay on whole rows. The pieces are drawn large (8 px across, about 4.5 cm), as the large-piece puzzles of a holiday cabin; the hands are
drawn at about 1.3 px to the centimetre beside them, so a piece is about two thirds of a hand's width. That is the one cheat: at one scale
for both, either the knobs vanish or the hands fill the panel. Art: the puzzle 48 x 40 px, the window 38 x 15 px of glass above it. Face:
the window spans the top 28 rows behind the clock and date, the puzzle 48 x 30 px below.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat, 32 poses). Frame 0: the summit piece hangs over its gap,
lifted 4 px and held up to the right, so the whole gap shows. It is lowered a pixel a pose and clicks in (pose 7); the hand rests on it two
poses, then draws back along the arm 2 px a pose and lies still while the finished mountain is admired; then it comes back, pinches the piece and lifts it out again,
a pixel a pose, to hover over the gap as at the start. Nothing teleports: the loop closes on the same hovering piece. Meanwhile drops let
go and run down the glass (each run a function of the frames since it began, as in dorm_room.py), and the tea steams.

The face: the clock and date sit on the dark grey-blue glass, which is still between x 10 and 54 above row 28; rain runs only at the
window's left and right edges, the mug steams at the lower right.

Helpers: Tones and Fine (as in mahjong.py), picture (the puzzle's mountain lake), cut (the plan of pieces: a label for each pixel, knobs
and holes hand-set as pixel blocks), puzzle, loose, hands (HAND_UP, HAND_SIDE and their face sizes), drop and run (rain on glass),
window, room, mug and steam."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'jigsaw-puzzle'
FRAMES, SPEED = 48, 200
META = {"title": "Jigsaw", "category": "creative",
        "description": "A rainy evening in a log cabin: on the pine table a half-finished jigsaw of a mountain lake, and the last piece of the "
                       "mountain clicks into its gap while drops run down the window and the tea steams. #gamenight #jigsaw #pixelart"}
TEXT = ('#FFF4E2', '#F2D49C')          # clock in warm cream, date in pale gold, on the dark grey-blue glass

pk.register_ramps({
    # the cabin: honey log wall and window frame, the paler pine table
    'gn_jigsaw_wall': pk.make_ramp(['#1C0E08', '#3C2010', '#663818', '#925624', '#BE7C34', '#E8AC58']),
    'gn_jigsaw_table': pk.make_ramp(['#241206', '#4A280E', '#7A4818', '#A86C28', '#D2963E', '#F4C66E']),
    # the window: grey-blue rainy dusk outside (0-5), the light in a drop (7-10)
    'gn_jigsaw_glass': pk.make_ramp(['#0E141E', '#1A2433', '#2A384C', '#40546C', '#6A8098', '#C4D4E2']),
    # the puzzle's picture: sky, rock, snow, pines, lake, meadow
    'gn_jigsaw_sky': pk.make_ramp(['#203A5C', '#335A84', '#4C7CA8', '#74A0C6', '#A4C4DC', '#DCEAF0']),
    'gn_jigsaw_rock': pk.make_ramp(['#1E1A2C', '#352E46', '#524862', '#76687E', '#9C8E9E', '#C8BCC4']),
    'gn_jigsaw_snow': pk.make_ramp(['#46506A', '#6A7690', '#94A0B6', '#BCC6D6', '#DDE4EC', '#FAFCFE']),
    'gn_jigsaw_pine': pk.make_ramp(['#061210', '#0C2018', '#163422', '#24502E', '#3C703E', '#689A5A']),
    'gn_jigsaw_lake': pk.make_ramp(['#0A1C2C', '#123048', '#1C4C68', '#2C6C88', '#4C92AA', '#8CC0D0']),
    'gn_jigsaw_meadow': pk.make_ramp(['#141E0A', '#263812', '#3E5818', '#5E7C22', '#86A236', '#BCCC66']),
    # the grey card of a piece's back
    'gn_jigsaw_card': pk.make_ramp(['#2A2420', '#4A423A', '#6E6458', '#968A7A', '#BEB2A0', '#E4DCCC']),
    # the two people: skin and knitted sleeves
    'gn_jigsaw_skin_deep': pk.make_ramp(['#2A140C', '#4C2616', '#743E24', '#9C5C36', '#C2804E', '#E6AA78']),
    'gn_jigsaw_skin_fair': pk.make_ramp(['#3A2418', '#70482E', '#A27450', '#C89C72', '#E4C098', '#FAE0C0']),
    'gn_jigsaw_cranberry': pk.make_ramp(['#1E0610', '#3E0C1C', '#64162A', '#8E2638', '#B6424A', '#DE7A70']),
    'gn_jigsaw_mustard': pk.make_ramp(['#241A06', '#4A360C', '#76561A', '#A27C2C', '#CAA448', '#EED088']),
    # the mug, the lamp's glow, the steam
    'gn_jigsaw_mug': pk.make_ramp(['#2E2622', '#5A4C44', '#8A7A6C', '#B6A894', '#DCD0BA', '#FAF4E4']),
    'gn_jigsaw_glow': pk.make_ramp(['#4A2418', '#8A4A22', '#C47A2C', '#EAAA44', '#FCD884', '#FFF6D6']),
    'gn_jigsaw_steam': pk.make_ramp(['#3A2A20', '#5C483A', '#857060', '#AE9A88', '#D4C4B4', '#F4EAE0']),
})
(WALL, TABLE, GLASS, SKY, ROCK, SNOW, PINE, LAKE, MEADOW, CARD, SKIN_D, SKIN_F, CRAN, MUST, MUG, GLOW, STEAM) = (
    'gn_jigsaw_' + w for w in 'wall table glass sky rock snow pine lake meadow card skin_deep skin_fair cranberry mustard mug glow steam'.split())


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


YY, XX = np.mgrid[0:N, 0:N].astype(float)


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour, so that light is laid on along each material's own ramp and never greys."""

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

    def on(self, *names):
        return np.isin(self.name, [self.index(n) for n in names])

    def lift(self, on, by, only=None):
        on = on & (self.step >= 0)
        if only is not None:
            on &= self.on(*only)
        self.step[on] = np.clip(self.step + by, 0, 10)[on]

    def sprite(self, rows, x0, y0, legend):
        """A hand-drawn sprite of letters, its top left at (x0, y0); legend: {letter: (ramp, step)}."""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch in legend:
                    self.dot(x0 + i, y0 + j, *legend[ch])

    def lay(self, im):
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, np.round(self.step * 2) / 2)[on]


# ---- a canvas six times finer, for the sleeves: each pixel goes whole to the material covering most of it

S = 6
FN = N * S


class Fine:
    def __init__(self):
        self.mat = np.full((FN, FN), -1, np.int16)
        self.step = np.zeros((FN, FN), np.float32)
        self.names = []

    def index(self, name):
        if name not in self.names:
            self.names.append(name)
        return self.names.index(name)

    def rod(self, a, b, ra, rb, name, step):
        """A tapering round-ended rod from a to b (panel pixels), radii ra and rb."""
        (ax, ay), (bx, by) = a, b
        r = max(ra, rb)
        x0, y0 = max(0, int((min(ax, bx) - r) * S)), max(0, int((min(ay, by) - r) * S))
        x1, y1 = min(FN, int((max(ax, bx) + r) * S) + 2), min(FN, int((max(ay, by) + r) * S) + 2)
        if x1 <= x0 or y1 <= y0:
            return
        fy, fx = (np.mgrid[y0:y1, x0:x1] + 0.5) / S
        dx, dy = bx - ax, by - ay
        t = np.clip(((fx - ax) * dx + (fy - ay) * dy) / (dx * dx + dy * dy + 1e-9), 0, 1)
        on = np.hypot(fx - ax - t * dx, fy - ay - t * dy) < ra + (rb - ra) * t
        sub_m, sub_s = self.mat[y0:y1, x0:x1], self.step[y0:y1, x0:x1]
        sub_m[on] = self.index(name)
        sub_s[on] = step

    def lay(self, T, full=0.5):
        cells = self.mat.reshape(N, S, N, S).transpose(0, 2, 1, 3).reshape(N, N, S * S)
        steps = self.step.reshape(N, S, N, S).transpose(0, 2, 1, 3).reshape(N, N, S * S)
        k = len(self.names)
        if k == 0:
            return
        share = np.stack([(cells == i).sum(-1) for i in range(k)])
        best = share.argmax(0)
        cover = share.sum(0)
        for i, name in enumerate(self.names):
            on = (best == i) & (cover >= full * S * S)
            if on.any():
                mine = cells == i
                mean = (steps * mine).sum(-1) / np.maximum(mine.sum(-1), 1)
                T.put(on, name, mean)


# ---- the two versions' plans, in panel pixels

COLS, ROWS = 6, 5
HERO = (1, 4)                          # the summit piece: row, column
PLACED = {(0, c) for c in range(1, 6)} | {(1, c) for c in range(6)} | {(2, c) for c in range(1, 6)} | {(3, 2), (3, 4), (3, 5), (4, 5)}
PLACED.discard(HERO)

VIEW = {
    True: dict(gx=2, gy=20, cw=8, ch=8, glass=(13, 1, 50, 15), sill=16, table=19, lamp=True,
               mug=(55, 52), hand=(78, 22), rest=(0.6, 0.8),
               loose=[((3, 0), 4, 46, 1, True), ((4, 2), 20, 55, 0, True), ((3, 1), 2, 33, 1, False),
                      ((4, 1), 13, 58, 3, False), ((0, 0), 51, 38, 2, False), ((4, 4), 37, 54, 1, True)],
               waiting=(8, 48)),
    False: dict(gx=6, gy=32, cw=8, ch=6, glass=(3, 0, 60, 27), sill=28, table=30, lamp=False,
                mug=(56, 50), hand=(76, 16), rest=(0.6, 0.8),
                loose=[((3, 0), 14, 51, 1, True), ((4, 1), 1, 56, 0, False), ((4, 2), 21, 57, 0, True)],
                waiting=(2, 44)),
}


# ---- the puzzle's picture: an original mountain lake, painted in the grid's own pixels (u, v from 0 to 1)

def picture(W, H):
    """Ramp names and steps for each pixel of the whole picture, H x W."""
    v, u = (np.mgrid[0:H, 0:W] + 0.5) / np.array([H, W])[:, None, None]
    name = np.empty((H, W), object)
    step = np.zeros((H, W))
    # the sky: deeper blue at the top, pale near the mountains
    name[:], step[:] = SKY, 4.4 + 3.4 * v / 0.45
    # the skyline: the big peak toward the right, a smaller one at the left, a long shoulder falling to the right
    pts = [(0.0, 0.44), (0.10, 0.36), (0.22, 0.28), (0.31, 0.37), (0.40, 0.34), (0.52, 0.30), (0.64, 0.27),
           (0.78, 0.19), (0.87, 0.28), (0.94, 0.33), (1.0, 0.40)]
    sky_line = np.interp(u, [p[0] for p in pts], [p[1] for p in pts])
    shore = 0.53 + 0.015 * np.sin(u * 9.0)
    mount = (v >= sky_line) & (v < shore)
    # rock lit from the left: each summit's left flank lit, right flank in shade
    peaks = [(0.22, 0.28), (0.52, 0.30), (0.78, 0.19)]
    nearest = np.argmin([np.abs(u - p[0]) for p in peaks], axis=0)
    px = np.array([p[0] for p in peaks])[nearest]
    lit = u < px
    name[mount] = ROCK
    step[mount] = np.where(lit, 6.2, 3.4)[mount] - 2.2 * ((v - sky_line) / 0.3)[mount]
    # snow on the upper parts, reaching further down the lit flanks, its lower edge ragged
    depth = v - sky_line
    rag = 0.025 * np.sin(u * 47.0) + 0.02 * np.sin(u * 23.0 + 1.0)
    snow = mount & (depth < np.where(lit, 0.10, 0.07) + rag) & (sky_line < 0.33)
    name[snow] = SNOW
    step[snow] = np.where(lit, 9.2, 6.0)[snow]
    # the pines along the shore: a dark band with pointed tops
    band_top = shore - 0.07 - 0.035 * ((np.floor(u * W) % 3) == 1)
    pines = (v >= band_top) & (v < shore + 0.02)
    name[pines] = PINE
    step[pines] = 2.6 - 1.2 * ((v - band_top) / 0.09)[pines]
    # the lake: the sky and mountains turned over, darker and bluer, slipped on alternate rows
    lake = (v >= shore + 0.02) & (v < 0.86)
    my = (2 * (shore + 0.02) - v)
    slip = 0.012 * ((np.floor(v * H) % 2) * 2 - 1)
    mirror_line = np.interp(u + slip, [p[0] for p in pts], [p[1] for p in pts])
    in_mount = my >= mirror_line
    name[lake] = LAKE
    step[lake] = np.where(in_mount, 3.6, 6.4)[lake] - 1.8 * ((v - shore) / 0.33)[lake]
    # two level glints on the water
    for gx0, gx1, gv in ((0.10, 0.24, 0.70), (0.62, 0.80, 0.77)):
        g = lake & (u > gx0) & (u < gx1) & (np.abs(v - gv) < 0.5 / H)
        step[g] = 8.0
    # the near shore: meadow, with two grey rocks
    near = v >= 0.86
    name[near] = MEADOW
    step[near] = 6.2 - 2.4 * ((v - 0.86) / 0.14)[near]
    for cu, cv, r in ((0.30, 0.93, 0.05), (0.74, 0.95, 0.035)):
        rk = near & (((u - cu) / r) ** 2 + ((v - cv) / (r * 1.6)) ** 2 < 1)
        name[rk] = ROCK
        step[rk] = np.where(u < cu, 6.4, 4.0)[rk]
    return name, step


# ---- the cut: every pixel of the grid labelled with its piece, knobs and holes as hand-set blocks

KNOB = ((-1, 0), (-2, -1, 0, 1), (-1, 0))     # a knob's rows from the edge out: a 2 px neck, a 4 px head, a 2 px rounded top
# which way each inner edge's knob points: +1 into the next piece (right or down), -1 back; hand-set so no piece has all four alike
V_EDGES = [[1, -1, 1, 1, -1], [-1, 1, -1, 1, 1], [1, 1, -1, -1, 1], [-1, 1, 1, -1, -1], [1, -1, 1, 1, -1]]     # [row][edge after column]
H_EDGES = [[1, -1, 1, -1, -1, 1], [-1, 1, 1, -1, 1, -1], [1, -1, -1, 1, -1, 1], [-1, 1, 1, -1, 1, -1]]      # [edge after row][column]

_CUT = {}


def cut(art):
    """The label (row * COLS + column) of each grid pixel. Edges between pieces wander by a pixel at every corner, so four pieces never
    meet in a plus."""
    if art in _CUT:
        return _CUT[art]
    P = VIEW[art]
    cw, ch = P['cw'], P['ch']
    W, H = COLS * cw, ROWS * ch
    lab = np.zeros((H, W), int)
    for y in range(H):
        for x in range(W):
            c0 = x // cw
            r = sum(1 for e in range(ROWS - 1) if y >= (e + 1) * ch - (c0 % 2))
            c = sum(1 for e in range(COLS - 1) if x >= (e + 1) * cw - (r % 2))
            lab[y, x] = r * COLS + c
    for r in range(ROWS):                                  # knobs across the upright edges
        for e in range(COLS - 1):
            ex = (e + 1) * cw - (r % 2)
            m = r * ch + ch // 2
            d = V_EDGES[r][e]
            own = r * COLS + (e if d > 0 else e + 1)
            for depth, span in enumerate(KNOB):
                x = ex + depth if d > 0 else ex - 1 - depth
                for s in span:
                    lab[m + s, x] = own
    for e in range(ROWS - 1):                              # knobs across the level edges
        for c in range(COLS):
            ey = (e + 1) * ch - (c % 2)
            m = c * cw + cw // 2
            d = H_EDGES[e][c]
            own = (e if d > 0 else e + 1) * COLS + c
            for depth, span in enumerate(KNOB):
                y = ey + depth if d > 0 else ey - 1 - depth
                for s in span:
                    lab[y, m + s] = own
    _CUT[art] = lab
    return lab


def outline(mask):
    """The pixels of a mask that touch something outside it (four neighbours)."""
    m = np.pad(mask, 1)
    inner = m[1:-1, 1:-1] & m[:-2, 1:-1] & m[2:, 1:-1] & m[1:-1, :-2] & m[1:-1, 2:]
    return mask & ~inner


# ---- the room

def room(art, placed):
    """Everything that never moves: the log wall and lamp, the window's frame and still rain, the table, the built puzzle, the loose
    pieces, the waiting hand, the mug."""
    P = VIEW[art]
    T = Tones()
    # the log wall: courses of four rows, a lit top, a shaded underside and a dark seam
    course = YY % 4
    T.put(YY < P['table'], WALL, np.choose(course.astype(int), [5.2, 4.4, 3.4, 1.6]))
    # the table: pine boards running across, a seam every nine rows, faint level grain
    rows = YY - P['table']
    grain = 0.35 * np.sin(XX * 0.21 + rows * 1.7) * np.sin(rows * 2.3 + 0.4)
    T.put(YY >= P['table'], TABLE, 4.4 + grain - 1.6 * ((rows % 9) == 8))
    T.put(YY == P['table'], TABLE, 2.2)                                      # the table's far edge against the wall
    # lamplight: strongest at the upper left, falling off across the table and the wall
    lx, ly = (4, 10) if art else (-6, 26)
    d = np.hypot((XX - lx) / 60, (YY - ly) / 46)
    T.lift(np.ones((N, N), bool), np.clip(1.3 - 2.2 * d, -1.4, 1.3), only=(WALL, TABLE))
    window(T, P, art)
    if P['lamp']:
        lamp(T)
    puzzle(T, P, art, placed)
    for spec in P['loose']:
        loose(T, P, art, *spec)
    waiting_hand(T, P, art)
    mug(T, P, art)
    return T


def window(T, P, art):
    """A single pane with a honey frame and a sill; outside, grey-blue dusk, a misty ridge and the tops of pines."""
    x0, y0, x1, y1 = P['glass']
    on = (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)
    hgt = y1 - y0 + 1
    t = (YY - y0) / hgt
    T.put(on, GLASS, 4.4 - 1.2 * t)
    ridge = y0 + hgt * (0.55 + 0.10 * np.sin(XX * 0.11 + 0.8) + 0.05 * np.sin(XX * 0.37))
    T.put(on & (YY >= ridge), GLASS, 3.1)
    # pines: hand-set tops along the foot of the pane, unlike heights
    tops = [(0, 4), (3, 6), (7, 3), (10, 5), (13, 7), (18, 4), (22, 5), (26, 3), (30, 6), (34, 4), (39, 5), (43, 3), (47, 6), (51, 4), (55, 5)]
    for i, (px, ht) in enumerate(tops):
        cx = x0 + px * (x1 - x0) / 56
        h = ht * (1.0 if art else 1.4)
        for y in range(y1 - int(h) - 1, y1 + 1):
            half = max(0.0, (y - (y1 - h)) * 0.45)
            T.put(on & (YY == y) & (np.abs(XX - cx) <= half), GLASS, 1.2 + 0.4 * (i % 2))
    T.put(on & (YY >= y1 - 1), GLASS, 1.2)
    # the frame: two pixels of honey wood round the glass, lit along its top and left
    fr = (XX >= x0 - 2) & (XX <= x1 + 2) & (YY >= y0 - 2) & (YY <= y1 + 2) & ~on
    T.put(fr, WALL, 6.4)
    T.put(fr & ((XX == x0 - 1) | (XX == x1 + 1) | (YY == y0 - 1)), WALL, 4.4)
    T.put(fr & (XX == x1 + 2), WALL, 4.8)
    # the sill: a lit top row and a shaded front, running a little past the frame
    s = P['sill']
    T.put((YY == s) & (XX >= x0 - 4) & (XX <= x1 + 4), WALL, 7.6)
    T.put((YY == s + 1) & (XX >= x0 - 4) & (XX <= x1 + 4), WALL, 3.6)
    # wet tracks and still drops
    for x, a, b in TRACKS[art]:
        for y in range(a, b + 1):
            T.step[y, x] = min(9, T.step[y, x] + (1.4 if (y - a) % 5 == 4 else 1.0))
    for x, y, size in STILL[art]:
        drop(T, P['glass'], x, y, size)


def lamp(T):
    """A small table lamp at the left: a cream drum shade glowing, a brass stem and foot on the table's far edge, a warm halo on the logs."""
    glow = np.hypot((XX - 5) / 11, (YY - 6) / 10)
    T.lift((glow < 1) & T.on(WALL), 1.6 * (1 - glow))
    for j in range(8):
        a, b = 1 - j * 0.3, 9 + j * 0.3
        for i in range(int(math.floor(a + 0.5)), int(math.floor(b + 0.5)) + 1):
            T.dot(i, 2 + j, GLOW, 8.6 - 0.25 * abs(i - 5) - (1.2 if j == 7 else 0))
    T.put((YY == 2) & (XX >= 2) & (XX <= 8), GLOW, 9.4)
    T.put((XX >= 4) & (XX <= 5) & (YY >= 10) & (YY <= 16), GLOW, 3.6)
    T.put((XX == 4) & (YY >= 10) & (YY <= 16), GLOW, 5.2)
    T.put((XX >= 2) & (XX <= 7) & (YY >= 17) & (YY <= 18), GLOW, 4.4)
    T.put((XX >= 2) & (XX <= 7) & (YY == 18), GLOW, 2.6)


def puzzle(T, P, art, with_hero):
    """The built part of the puzzle: picture with seams one step and a half darker; a thin shadow on the table below and right of it."""
    lab = cut(art)
    H, W = lab.shape
    name, step = picture(W, H)
    gx, gy = P['gx'], P['gy']
    keep = {r * COLS + c for r, c in PLACED} | ({HERO[0] * COLS + HERO[1]} if with_hero else set())
    placed = np.isin(lab, list(keep))
    seam = np.zeros_like(placed)
    seam[:, :-1] |= placed[:, :-1] & placed[:, 1:] & (lab[:, :-1] != lab[:, 1:])
    seam[:-1, :] |= placed[:-1, :] & placed[1:, :] & (lab[:-1, :] != lab[1:, :])
    rim = outline(placed)
    full = np.zeros((N, N), bool)
    for y in range(H):
        for x in range(W):
            if placed[y, x]:
                s = step[y, x] - ((1.1 if name[y, x] == SKY else 1.6) if seam[y, x] else 0) - (0.8 if rim[y, x] else 0)
                T.dot(gx + x, gy + y, name[y, x], s)
                full[gy + y, gx + x] = True
    shade = (np.roll(full, 1, 1) | np.roll(full, 1, 0)) & ~full & T.on(TABLE)
    T.lift(shade, -1.8)
    return full


def piece_tiles(art, r, c):
    """One piece cut out of the plan: its mask and its picture, cropped to its box."""
    lab = cut(art)
    H, W = lab.shape
    name, step = picture(W, H)
    m = lab == r * COLS + c
    ys, xs = np.nonzero(m)
    y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    return m[y0:y1, x0:x1], name[y0:y1, x0:x1], step[y0:y1, x0:x1], (x0, y0)


def lay_piece(T, mask, name, step, x0, y0, up=True, lift=0.0):
    """A loose piece on the table at (x0, y0): face up with its picture, or face down in grey card; a dark rim and a shadow below right."""
    rim = outline(mask)
    h, w = mask.shape
    sh = np.zeros((N, N), bool)
    for y in range(h):
        for x in range(w):
            if mask[y, x]:
                for dx, dy in ((1, 0), (0, 1), (1, 1)):
                    X, Y = x0 + x + dx, y0 + y + dy
                    if 0 <= X < N and 0 <= Y < N:
                        sh[Y, X] = True
    for y in range(h):
        for x in range(w):
            if mask[y, x] and 0 <= x0 + x < N and 0 <= y0 + y < N:
                sh[y0 + y, x0 + x] = False
    T.lift(sh & T.on(TABLE, SKY, ROCK, SNOW, PINE, LAKE, MEADOW), -1.8)
    for y in range(h):
        for x in range(w):
            if mask[y, x]:
                if up:
                    T.dot(x0 + x, y0 + y, name[y, x], step[y, x] + lift - (1.2 if rim[y, x] else 0))
                else:
                    T.dot(x0 + x, y0 + y, CARD, 5.4 + 0.4 * ((x + 2 * y) % 3 == 0) - (1.6 if rim[y, x] else 0))


def loose(T, P, art, rc, x0, y0, turns, up):
    mask, name, step, _ = piece_tiles(art, *rc)
    mask, name, step = (np.rot90(a, turns) for a in (mask, name, step))
    lay_piece(T, mask, name, step, x0, y0, up)


# ---- hands, palm down, drawn by hand: l skin, L its lit knuckles, m its shade, t the thumb, w the darker wrist

HAND_SIDE = {                          # the waiting hand from the left: a left hand resting palm down, four fingers spread a little with the table
    True: ['......Llll....',               # showing between them, the thumb angled off the inner (lower) side
           '.mmmmL........',
           'wllllLLllll...',
           'wlllll........',
           'wllllLLlllll..',
           'wlllll........',
           'wllllLLllll...',
           '.mlllltt......',
           '.......tt.....'],
    False: ['.....Lll..',
            'wmmmL.....',
            'wlllLLlll.',
            'wllll.....',
            'wlllLLllll',
            'wllll.....',
            'wlllLLll..',
            '.mllltt...',
            '......t...'],
}
HAND_REACH = {                         # the right hand reaching in from the right: two fingers pinching, knuckles leading, the thumb below
    True: ['...mmmmww',
           'LLllllwww',
           'lLllllwww',
           '.mmmmlwww',
           '.Llllllww',
           '.lllllwww',
           'tt.mmmww.'],
    False: ['.mmmmw',
            'Lllllw',
            'Lllllw',
            '.tlllw',
            'tt....'],
}


def hand_ink(skin):
    return dict(L=(skin, 6.4), l=(skin, 5.4), m=(skin, 3.9), t=(skin, 4.6), w=(skin, 3.6))


def waiting_hand(T, P, art):
    x0, y0 = P['waiting']
    rows = HAND_SIDE[art]
    F = Fine()
    wy = y0 + len(rows) / 2 - 0.5
    F.rod((x0 + 1.0, wy), (-6.0, wy + 2.0), 2.6 if art else 2.0, 3.0 if art else 2.3, MUST, 4.6)
    F.rod((x0 + 1.0, wy), (x0 - 0.5, wy + 0.3), 2.7 if art else 2.1, 2.7 if art else 2.1, MUST, 6.2)
    F.lay(T)
    T.sprite(rows, x0 + 1, y0, hand_ink(SKIN_F))
    shadow_under(T, rows, x0 + 1, y0)


def shadow_under(T, rows, x0, y0):
    """A soft dark rim round a hand, deeper below and right, so that skin stands off the honey table."""
    on = np.zeros((N, N), bool)
    for j, r in enumerate(rows):
        for i, ch in enumerate(r):
            if ch != '.' and 0 <= x0 + i < N and 0 <= y0 + j < N:
                on[y0 + j, x0 + i] = True
    free = ~T.on(SKIN_F, SKIN_D, CRAN, MUST)
    side = np.zeros_like(on)
    for dx, dy in ((-1, 0), (0, -1)):
        side |= np.roll(np.roll(on, dy, 0), dx, 1)
    low = np.roll(np.roll(on, 1, 0), 1, 1) | np.roll(on, 1, 0) | np.roll(on, 1, 1)
    T.lift(low & ~on & free, -1.8)
    T.lift(side & ~on & ~low & free, -1.0)


def hero_state(p):
    """The summit piece's lift in pixels and the hand's distance drawn back from it, at pose p."""
    if p < 4:
        return 4, 0
    if p < 8:
        return 7 - p, 0
    if p < 10:
        return 0, 0
    if p < 14:
        return 0, 2 * (p - 9)
    if p < 24:
        return 0, 8
    if p < 28:
        return 0, 8 - 2 * (p - 23)
    return p - 27, 0


def hero(T, P, art, p):
    """The summit piece and the hand holding it: lifted over its gap, or in place; the hand pinching it, or drawn back toward us."""
    h, g = hero_state(p)
    mask, name, step, (px, py) = piece_tiles(art, *HERO)
    x0, y0 = P['gx'] + px, P['gy'] + py
    ox = (7 * h + 2) // 4                  # lifted, it is held up and to the right, so the gap shows
    if h > 0:
        gap = np.zeros((N, N), bool)
        for y in range(mask.shape[0]):
            for x in range(mask.shape[1]):
                if mask[y, x]:
                    gap[y0 + y, x0 + x] = True
        # the gap shows the table, shaded under its upper and left walls
        T.put(gap, TABLE, 5.0)
        T.lift(gap & (np.roll(~gap, 1, 0) | np.roll(~gap, 1, 1)), -2.0)
        # the lifted piece's shadow, falling down and right of it
        sh = np.zeros((N, N), bool)
        for y in range(mask.shape[0]):
            for x in range(mask.shape[1]):
                if mask[y, x]:
                    X, Y = x0 + ox + x + (h + 1) // 2, y0 + y
                    if 0 <= X < N and 0 <= Y < N:
                        sh[Y, X] = True
        T.lift(sh, -1.2)
        # a dark ring of shadow round it, so it stands off the picture under it
        lifted = np.zeros((N, N), bool)
        for y in range(mask.shape[0]):
            for x in range(mask.shape[1]):
                if mask[y, x] and 0 <= y0 - h + y < N and 0 <= x0 + ox + x < N:
                    lifted[y0 - h + y, x0 + ox + x] = True
        ring = np.zeros_like(lifted)
        for ddx, ddy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            ring |= np.roll(np.roll(lifted, ddy, 0), ddx, 1)
        T.lift(ring & ~lifted, -2.2)
        lay_piece(T, mask, name, step, x0 + ox, y0 - h, True, lift=0.6)
    # the hand: its fingertips against the middle of the piece's right side, lifted with it, or drawn back along the arm
    rows = HAND_REACH[art]
    gy_ = 2
    mid = mask.shape[0] // 2
    right = x0 + ox + int(np.nonzero(mask[mid])[0].max()) + 1
    ex, ey = P['hand']
    dx, dy = P['rest']
    hx = int(math.floor(right + dx * g + 0.5))
    hy = int(math.floor(y0 + mid - h - gy_ + dy * g + 0.5))
    wx, wy = len(rows[0]) - 1, len(rows) // 2
    F = Fine()
    w = (hx + wx + 0.5, hy + wy + 0.5)
    F.rod(w, (ex, w[1] + ey), 2.6 if art else 2.0, 3.4 if art else 2.4, CRAN, 4.6)
    F.rod(w, (w[0] + 1.5 * dx, w[1] + 1.5 * dy), 2.8 if art else 2.1, 2.8 if art else 2.1, CRAN, 6.0)
    F.lay(T)
    T.sprite(rows, hx, hy, hand_ink(SKIN_D))
    shadow_under(T, rows, hx, hy)


# ---- the mug and its steam

def mug(T, P, art):
    """A cream enamel mug of tea, its handle to the right, seen from above at the table's angle."""
    x, y = P['mug']
    w = 6 if art else 5
    for j in range(w + 1):
        T.put((YY == y + 2 + j) & (XX >= x) & (XX < x + w), MUG, 6.4 - 0.5 * (XX - x))
    T.put((YY == y) & (XX >= x + 1) & (XX < x + w - 1), MUG, 8.4)
    T.put((YY == y + 1) & (XX >= x) & (XX < x + w), MUG, 7.6)
    T.put((YY == y + 1) & (XX >= x + 1) & (XX < x + w - 1), TABLE, 2.0)            # the tea
    T.put((YY == y + 2) & (XX >= x + 1) & (XX < x + w - 1), MUG, 7.2)
    T.put((YY >= y + 3) & (YY <= y + 4) & (XX == x + w), MUG, 5.0)                 # the handle
    T.put((YY == y + 3) & (XX == x + w + 1), MUG, 4.0)
    T.put((YY == y + 4) & (XX == x + w + 1), MUG, 4.0)
    T.put((YY == y + 3 + w) & (XX >= x) & (XX < x + w + 1), TABLE, 2.6)            # its shadow
    T.put((YY >= y + 3) & (YY <= y + 2 + w) & (XX == x + w + 1) & T.on(TABLE), TABLE, 3.0)


def steam(T, P, art, p):
    """Two wisps of unlike height curling up from the mug, each bend climbing two lengths a loop (as in mahjong.py)."""
    x, y = P['mug']
    w = 6 if art else 5
    x0, y0 = x + w / 2 - 0.5, y
    for j, (height, amp, phase, strength) in enumerate(((11.0 if art else 9.0, 1.2, 0.0, 1.0), (7.0 if art else 6.0, 1.0, 0.45, 0.8))):
        for i in range(int(height)):
            u = i / height
            wob = amp * math.sin(2 * math.pi * (u * 1.6 - 2 * p / BEATS + phase)) * (0.4 + u)
            xx = x0 + (j - 0.5) * 1.6 + wob - 0.5 * u
            yy = y0 - 1 - i
            a = strength * math.sin(math.pi * min(1.0, (u + 0.08) * 1.15)) * (1 - u) ** 0.5
            if a > 0.18:
                xi, yi = int(math.floor(xx + 0.5)), int(math.floor(yy + 0.5))
                if 0 <= xi < N and 0 <= yi < N:
                    T.dot(xi, yi, STEAM, 3.0 + 3.4 * a)


# ---- rain on the glass (drop and run as in dorm_room.py)

DROP = {
    1: ['a', 'b'],
    2: ['a', 'b', 'd'],
    3: ['ka', 'ac', 'cd'],
    4: ['ka.', 'aab', 'acd', '.cd'],
}
SHADES = dict(k=1.6, a=4.8, b=5.8, c=7.0, d=8.8)

# still drops (column, row, size); wet tracks (column, first row, last row); runs (column, upper row, lower row, first frame, last row)
STILL = {
    True: ((16, 3, 2), (24, 9, 1), (31, 4, 2), (37, 11, 1), (45, 6, 2), (48, 12, 1), (20, 12, 1), (41, 2, 1)),
    False: ((5, 3, 2), (8, 17, 1), (57, 4, 1), (59, 15, 2), (4, 24, 1), (12, 26, 1), (55, 25, 1)),
}
TRACKS = {
    True: ((22, 1, 8), (34, 6, 14), (47, 1, 5), (18, 8, 13)),
    False: ((6, 9, 16), (58, 0, 3), (60, 18, 24)),
}
RUNS = {
    True: ((27, 1, 6, 42, 15), (42, 3, 8, 6, 15), (14, 2, 7, 24, 15), (49, 4, 9, 15, 15)),
    False: ((7, 1, 6, 42, 27), (56, 6, 11, 6, 27), (4, 10, 15, 24, 27), (59, 0, 5, 15, 27)),
}


def drop(T, pane, x, y, size):
    rows = DROP[size]
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            px, py = x + i, y + j
            if ch in SHADES and pane[0] <= px <= pane[2] and max(0, pane[1]) <= py <= pane[3]:
                T.dot(px, py, GLASS, SHADES[ch])


def run(T, pane, k, x, upper, lower, start, last):
    """One run of water, as a function of the frames since it began, so that it closes the loop by itself: the upper drop lets go, slides
    to the lower one, the two wait as one fat drop, then run down the pane in steps of 3 px. The wet track dries in two steps; both places
    then fill again, a size at a time, and are full before the next start."""
    s = beat((k - start) % FRAMES)
    meet = lower - upper - 2
    steps = [min(meet, 2 * i) for i in range(1, 9) if 2 * (i - 1) < meet]
    path = [upper + d for d in steps] + [lower - 1] * 2
    y = lower + 2
    while y <= last + 3:
        path.append(y)
        y += 3
    gone = len(path)
    if s < gone:
        if s < len(steps) - 1:
            drop(T, pane, x, lower, 2)
        drop(T, pane, x, path[s], 3 if s < len(steps) - 1 else 4)
    for r in range(upper + 2, min(last, pane[3]) + 1):
        born = next((q for q, yy in enumerate(path) if yy > r), gone)
        if born <= s < born + 12 and 0 <= r < N:
            bead = r % 5 == 3
            T.step[r, x] = min(9, T.step[r, x] + (3.0 if bead else 1.6) * (1 if s < born + 6 else 0.5))
    if s >= 18:
        drop(T, pane, x, upper + (s < 26), 1 if s < 22 else 2 if s < 26 else 3)
    if s >= 20:
        drop(T, pane, x, lower, 1 if s < 25 else 2)


# ---- a pose

_ROOM = {}


def scene(art, k):
    """The picture at frame k."""
    p = beat(k)
    placed = hero_state(p)[0] == 0
    if (art, placed) not in _ROOM:
        _ROOM[(art, placed)] = room(art, placed)
    P = VIEW[art]
    T = _ROOM[(art, placed)].copy()
    for r in RUNS[art]:
        run(T, P['glass'], k, *r)
    hero(T, P, art, p)
    steam(T, P, art, p)
    return T


def picture_at(art, k):
    im = np.zeros((N, N, 3))
    scene(art, k).lay(im)
    return np.clip(im, 0, 255).round()


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {}
        for k in range(FRAMES):
            poses[k] = picture_at(art, k)
        _CACHE[art] = np.stack([poses[k] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'jigsaw')


if __name__ == '__main__':
    if '--look' in sys.argv:
        from PIL import Image
        out = os.path.expanduser('~/.cache/pixoo-designs/jigsaw-puzzle/')
        os.makedirs(out, exist_ok=True)
        ks = [int(a) for a in sys.argv[sys.argv.index('--look') + 1:]] or [0]
        row = []
        for art in (False, True):
            for k in ks:
                row.append(picture_at(art, k).astype('uint8'))
        big = np.concatenate([np.pad(np.kron(r, np.ones((8, 8, 1), 'uint8')), ((0, 0), (0, 8), (0, 0))) for r in row], 1)
        Image.fromarray(big).save(out + 'look.png')
        one = np.concatenate([np.pad(r, ((0, 0), (0, 4), (0, 0))) for r in row], 1)
        Image.fromarray(np.kron(one, np.ones((2, 2, 1), 'uint8'))).save(out + 'look2.png')
        Image.fromarray(one).save(out + 'look1.png')
        print('luma f0', [round(float((r.astype(float) @ [0.299, 0.587, 0.114]).mean()), 1) for r in row])
        sys.exit(0)
    glass = {'glass': [(0, pk.shade(GLASS, 4.4)), (27, pk.shade(GLASS, 3.2))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=glass)
    pk.finish(problems, code)
