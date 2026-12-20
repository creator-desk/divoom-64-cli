"""go-board, "Go": black and white stones on a wooden board in a tatami room; a stone is placed, rain falls in the garden. For Games IV:
Game Night (2027-09-14, 18:00).

The picture. A rainy afternoon in a tatami room of today, its sliding doors open on a small wet garden. We kneel at the side of a small
9 x 9 go board that sits on the tatami between two friends playing a quick game: Black on the left, White on the right, both off the
panel but for their forearms and hands. Beyond the board are the dark border of the mat, the threshold, the veranda (engawa) of grey
weathered boards wet at its outer edge, and the garden: dark wet foliage, clipped shrubs, moss, stepping stones shining with rain,
and the rain itself falling slowly in front of it all. On the art the two paper sliding doors (shoji) stand pushed open to the panel's
edges, alike, their paper crossed only by level bars. Each player's stone bowl stands at their right hand: Black's at the
near left corner, White's at the far right corner, as players set them. A plain glazed teacup without a handle stands on the mat (near
right on the face, far left on the art).

The game, as played. Go is played on the crossings of the lines, never in the squares; Black plays first and the two sides take
turns, one stone a move; a stone once played does not move, and a chain with no liberty left is taken off (Wikipedia, "Rules of Go").
The board here is the 9 x 9 board, the size for quick games and learners (Wikipedia, "Go (game)"), with nine lines each way and five
star points, the four 3-3 points and the centre, marked as small dots as on common 9 x 9 boards. Japanese boards space the lines 22 mm
across and 23.7 mm from player to player, and the stones are about 22 mm across, so they nearly touch side by side (Wikipedia, "Go
equipment"). A stone is picked up chopstick-style, held between the nail of the index finger and the tip of the middle finger, and the
middle finger aims it down onto the board while the index slips aside (the same article). From above the middle finger covers the
index, so the hand shows one extended pair of fingers with the stone at its tip, the ring and little fingers curled under the palm and
the thumb along the side. Each player keeps the bowl at their right hand.

The position. Columns A to J (no I) from left to right as we see it, rows 1 to 9 from our side up the panel. The game went 1 B E5,
2 W G5, 3 B G6, 4 W H6, 5 B F7, 6 W C4, 7 B C3, 8 W D3 (each move legal, nothing captured; legal() checks it). No two stones of one
colour stand level and mirrored, so the stones make no face. Black now cuts at D4 between White's C4 and D3, and White answers at D5,
putting the cutting stone in atari (its one liberty left is E4). Star points C7, G7 and G3 stay bare, each a 2 x 1 dot on its
crossing; C3 and E5 lie under stones.

Scale. The board is drawn level and without perspective, as hand-set pixel blocks: on the face lines 5 px apart across and 4 down, on
the art 6 and 4, a stone 5 x 3 px with a shaded lower rim. At that scale a hand would be 40 px long; the hands here are drawn at
about a third of that (12 px on the art, 10 on the face), the one cheat, so that the board stays in view. The bowls (12 cm) and the
cup are cut by the panel's edges at the board's scale.

The story, once a loop (48 frames at 200 ms on the shared three-frame beat, 32 poses). Frame 0: Black's hand holds a black stone
above D4, its shadow already on the crossing. It comes down and sets the stone, slides off it and goes back to rest at its bowl.
White's hand comes out of its bowl with a white stone, sets it at D5 and goes back. The two friends then take the exchange back,
as players do over a casual game to try the line again: White lifts its stone and returns it to the bowl, and Black's hand comes
back to D4 and lifts its stone, which is where the loop began. Rain falls slowly all the while, on the beat, each drop on its own
column and phase.

The face: clock and date over the dark wet garden and the veranda, still; the rain falls only in the side columns; the board and the
hands sit below row 26, the bowls and the cup in the side columns, and nothing at x 10-54 above row 28 changes. Light text pair on dark ground.

Helpers: Tones (a painting kept as ramp and step per pixel), Fine (a six-times finer canvas for the arms, bowls and cup), PLAN (each
version's layout), legal (the position's check), room (garden, veranda, mat), shoji, board, stone, hand, arm, bowl, cup, rain, KEYS (the hands' timetable).
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'go-board'
FRAMES, SPEED = 48, 200
META = {"title": "Go", "category": "creative",
        "description": "A rainy afternoon in a tatami room: two friends play go on a small wooden board, a black stone is set down "
                       "between two fingers, White answers, and rain falls in the garden. #go #gamenight #pixelart"}
TEXT = ('#F6F2E4', '#DCE8B8')          # clock in warm white, date in pale celadon, on the dark wet garden

pk.register_ramps({
    # the board: pale kaya wood, straw gold
    'gn_go_board': pk.make_ramp(['#3A2A16', '#7A5C32', '#B89458', '#D8B878', '#EAD29A', '#F8EAC4']),
    # the mat: pale straw with a green cast, the rush weave
    'gn_go_straw': pk.make_ramp(['#2C2A18', '#5E5A34', '#8E8A56', '#B8B27A', '#D2CC98', '#ECE6BE']),
    # the mat's cloth border, a dark indigo-green
    'gn_go_heri': pk.make_ramp(['#0A1012', '#141E20', '#1E2E2C', '#2E4440', '#4A6058', '#6E8478']),
    # the veranda and threshold: weathered grey-brown wood, darker where wet
    'gn_go_veranda': pk.make_ramp(['#0E0E0E', '#1C1A18', '#2C2824', '#423A32', '#5E5244', '#86766A']),
    # the garden's greens, deep and wet to lit moss
    'gn_go_leaf': pk.make_ramp(['#060E0A', '#0C1A12', '#14281A', '#1E3A22', '#2C522C', '#46703A', '#6A8E48', '#94AE62']),
    # stepping stones and the rain: wet grey with a silver shine
    'gn_go_wet': pk.make_ramp(['#101616', '#1E2828', '#34403E', '#52605C', '#7A8884', '#AAB8B2', '#D6E2DC']),
    # the stones
    'gn_go_black': pk.make_ramp(['#08080C', '#121318', '#1C1E26', '#2A2E38', '#40465A', '#646C82']),
    'gn_go_white': pk.make_ramp(['#5C6066', '#8A8E90', '#B4B6B2', '#D6D6CE', '#ECEAE0', '#FCFAF2']),
    # the doors' paper, grey-cream in the rainy light
    'gn_go_paper': pk.make_ramp(['#3E3C36', '#6E6A60', '#9A968A', '#BEB8A8', '#D8D2C2', '#EEEADC']),
    # the bowls: dark polished mulberry
    'gn_go_bowl': pk.make_ramp(['#140A06', '#2E1A0E', '#4E2E16', '#744624', '#9C663A', '#C89260']),
    # the cup: an oatmeal glaze over a brown foot, and the tea
    'gn_go_cup': pk.make_ramp(['#3A3226', '#6A5E4A', '#9C907A', '#C4BAA2', '#DED6C0', '#F4EEDC']),
    'gn_go_tea': pk.make_ramp(['#1E1408', '#3C2A0E', '#5E4618', '#806428', '#A2843C', '#C4A65A']),
    # skin: Black's hand, White's hand
    'gn_go_skin_b': pk.make_ramp(['#24120C', '#43231A', '#653826', '#8A5236', '#AE7048', '#CC9264']),
    'gn_go_skin_w': pk.make_ramp(['#3A2018', '#6A4030', '#9C6A50', '#C89272', '#E4B494', '#F6D4B8']),
    # sleeves: Black's slate-blue knit, White's rust cardigan
    'gn_go_slate': pk.make_ramp(['#0E1420', '#1A2436', '#2A3A52', '#3E5272', '#5C7294', '#8A9EB8']),
    'gn_go_rust': pk.make_ramp(['#24100A', '#481E10', '#703018', '#984624', '#BC6434', '#DA8A52']),
})
BOARD, STRAW, HERI, VERANDA, LEAF, WET, BLACK, WHITE, BOWL, CUP, TEA, SKIN_B, SKIN_W, SLATE, RUST, PAPER = (
    'gn_go_' + w for w in 'board straw heri veranda leaf wet black white bowl cup tea skin_b skin_w slate rust paper'.split())


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


def colours(name, step):
    """The colour of a ramp at an array of steps."""
    t = np.array([rgb(c) for c in pk.paint_kit.RAMPS[name]], float)
    s = np.clip(step, 0, len(t) - 1.0001)
    i = np.floor(s).astype(int)
    f = (s - i)[..., None]
    return t[i] * (1 - f) + t[i + 1] * f


YY, XX = np.mgrid[0:N, 0:N].astype(float)


def vn(x, y, scale, seed):
    """Smooth value noise in 0..1 over arrays, features about `scale` px across."""
    rs = np.random.RandomState(seed)
    g = rs.rand(N // 2 + 4, N // 2 + 4)
    fx, fy = x / scale, y / scale
    x0, y0 = np.floor(fx).astype(int), np.floor(fy).astype(int)
    tx, ty = fx - x0, fy - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    m = g.shape[0]
    a, b = g[y0 % m, x0 % m], g[y0 % m, (x0 + 1) % m]
    c, d = g[(y0 + 1) % m, x0 % m], g[(y0 + 1) % m, (x0 + 1) % m]
    return (a * (1 - tx) + b * tx) * (1 - ty) + (c * (1 - tx) + d * tx) * ty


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

    def on(self, *names):
        return np.isin(self.name, [self.index(n) for n in names])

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
            n = len(pk.paint_kit.RAMPS[name]) - 1
            im[on] = colours(name, np.round(np.clip(self.step, 0, n) * 2) / 2)[on]


def mask(rows, x0, y0):
    """The pixels a sprite covers."""
    on = np.zeros((N, N), bool)
    for j, r in enumerate(rows):
        for i, ch in enumerate(r):
            if ch != '.' and 0 <= x0 + i < N and 0 <= y0 + j < N:
                on[y0 + j, x0 + i] = True
    return on


def shifted(on, dx, dy):
    out = np.zeros_like(on)
    ys, xs = np.nonzero(on)
    ys, xs = ys + dy, xs + dx
    ok = (ys >= 0) & (ys < N) & (xs >= 0) & (xs < N)
    out[ys[ok], xs[ok]] = True
    return out


# ---- a canvas six times finer: each pixel goes whole to the material that covers most of it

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

    def fill(self, on, box, name, step):
        x0, y0, x1, y1 = box
        sub_m, sub_s = self.mat[y0:y1, x0:x1], self.step[y0:y1, x0:x1]
        sub_m[on] = self.index(name)
        sub_s[on] = np.broadcast_to(step, on.shape)[on] if np.ndim(step) else step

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
        self.fill(np.hypot(fx - ax - t * dx, fy - ay - t * dy) < ra + (rb - ra) * t, (x0, y0, x1, y1), name, step)

    def ellipse(self, cx, cy, rx, ry, name, step, lit=0.0):
        """A filled ellipse; `lit` adds steps toward its top (light from the garden)."""
        x0, y0 = max(0, int((cx - rx) * S)), max(0, int((cy - ry) * S))
        x1, y1 = min(FN, int((cx + rx) * S) + 2), min(FN, int((cy + ry) * S) + 2)
        if x1 <= x0 or y1 <= y0:
            return
        fy, fx = (np.mgrid[y0:y1, x0:x1] + 0.5) / S
        on = ((fx - cx) / rx) ** 2 + ((fy - cy) / ry) ** 2 < 1
        self.fill(on, (x0, y0, x1, y1), name, step + lit * np.clip(-(fy - cy) / ry, -1, 1))

    def lay(self, T, full=0.5):
        """Print onto T: each pixel whole to the material covering most of it, at that material's mean step."""
        k = len(self.names)
        if k == 0:
            return
        cells = self.mat.reshape(N, S, N, S).transpose(0, 2, 1, 3).reshape(N, N, S * S)
        steps = self.step.reshape(N, S, N, S).transpose(0, 2, 1, 3).reshape(N, N, S * S)
        share = np.stack([(cells == i).sum(-1) for i in range(k)])
        best = share.argmax(0)
        cover = share.sum(0)
        for i, name in enumerate(self.names):
            on = (best == i) & (cover >= full * S * S)
            if on.any():
                mine = cells == i
                mean = (steps * mine).sum(-1) / np.maximum(mine.sum(-1), 1)
                T.put(on, name, mean)


# ---- each version's layout, in panel pixels

PLAN = {
    False: dict(px=5, py=4, gx=12, gy=29, top=27, near=63, front=None,      # the face: lines 5 px apart across, 4 down
                garden=17, veranda=(18, 22), sill=23, heri=(24, 25),
                bowl_b=(-1.0, 60.5, 9.5, 6.0), bowl_w=(63.0, 29.5, 8.0, 5.0), cup=(59.0, 55.0),
                shoulder_b=(-10.0, 74.0), shoulder_w=(78.0, 30.0),
                rest_b=(9.0, 56.0), rest_w=(59.0, 31.0), seam=58),
    True: dict(px=6, py=4, gx=9, gy=28, top=26, near=61, front=(62, 63),   # the art: 6 across and 4 down
               garden=13, veranda=(14, 18), sill=19, heri=(20, 22),
               bowl_b=(-2.5, 58.0, 8.5, 6.0), bowl_w=(66.0, 25.0, 8.5, 5.5), cup=(2.5, 24.5),
               shoulder_b=(-10.0, 72.0), shoulder_w=(78.0, 20.0),
               rest_b=(8.0, 55.0), rest_w=(61.0, 25.0), seam=40),
}

# ---- the game: (column, row) on the panel, columns 0-8 left to right, rows 0-8 far to near (row 8 is the 1st line, on our side)
# B E5, W G5, B G6, W H6, B F7, W C4, B C3, W D3; then B D4 (the cut) and W D5 (atari)
POSITION = [((4, 4), 'b'), ((6, 4), 'w'), ((6, 3), 'b'), ((7, 3), 'w'), ((5, 2), 'b'), ((2, 5), 'w'), ((2, 6), 'b'), ((3, 6), 'w')]
MOVE_B = (3, 5)        # D4
MOVE_W = (3, 4)        # D5
HOSHI = [(2, 2), (6, 2), (2, 6), (6, 6), (4, 4)]


def legal():
    """Check the position: every chain has a liberty after every move, nothing is captured, nobody plays on a stone."""
    board = {}
    for (q, c) in POSITION + [(MOVE_B, 'b'), (MOVE_W, 'w')]:
        assert q not in board, q
        board[q] = c
        for start in board:
            seen, todo, libs = {start}, [start], 0
            while todo:
                x, y = todo.pop()
                for n in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                    if not (0 <= n[0] < 9 and 0 <= n[1] < 9):
                        continue
                    if n not in board:
                        libs += 1
                    elif board[n] == board[start] and n not in seen:
                        seen.add(n)
                        todo.append(n)
            assert libs > 0, ('no liberty', start)
    return True


legal()


def cross(art, q):
    P = PLAN[art]
    return P['gx'] + P['px'] * q[0], P['gy'] + P['py'] * q[1]


# ---- the room, back to front

def room(T, art):
    P = PLAN[art]
    g = P['garden']
    # the garden: dark wet foliage behind, clipped mounds, moss and stepping stones near the veranda
    n1 = vn(XX, YY, 5.0, 3)
    n2 = vn(XX * 1.3, YY, 2.5, 8)
    T.put(YY <= g, LEAF, 1.6 + 1.2 * n1 + 0.5 * n2 + 0.6 * (YY / max(g, 1)))
    if art:
        mounds = [(8, 9, 9, 5), (27, 10, 11, 5), (50, 8, 10, 6), (62, 11, 7, 4)]
        moss_top = 11
    else:
        mounds = [(3, 14, 8, 5), (20, 13, 9, 4), (42, 12, 10, 5), (61, 13, 8, 5)]
        moss_top = 15
    for cx, cy, rx, ry in mounds:                                    # clipped azalea mounds, lit along the top
        d = ((XX - cx) / rx) ** 2 + ((YY - cy) / ry) ** 2
        on = (d < 1) & (YY <= g)
        T.put(on, LEAF, 3.0 + 2.2 * np.clip((cy - YY) / ry + 0.3, 0, 1) * (1 - d * 0.5) + 0.6 * n2 - 0.3)
    moss = (YY >= moss_top) & (YY <= g)
    T.put(moss, LEAF, 3.6 + 1.0 * vn(XX, YY * 2, 3.0, 5) + 0.3 * (YY - moss_top))
    stones = [(14, g - 1.0, 4.2, 1.5), (31, g - 0.4, 3.6, 1.3), (47, g - 1.2, 4.0, 1.5)] if art else \
        [(5, g - 0.6, 3.2, 1.2), (58, g - 0.8, 3.2, 1.2)]
    for cx, cy, rx, ry in stones:                                    # stepping stones, wet, shining on top
        d = ((XX - cx) / rx) ** 2 + ((YY - cy) / ry) ** 2
        T.put((d < 1) & (YY <= g), WET, 3.0 + 1.6 * np.clip((cy - YY) / ry + 0.2, 0, 1))
    # the veranda: boards running level, seams every second row, the outer one wet and dark
    v0, v1 = P['veranda']
    rows = YY - v0
    T.put((YY >= v0) & (YY <= v1), VERANDA, 2.4 + 0.25 * rows + 0.4 * vn(XX * 0.3, YY, 4, 11))
    T.put(YY == v0, VERANDA, 1.6)
    for y in range(v0 + 2, v1 + 1, 2):
        T.put((YY == y) & ((XX + 3 * y) % 23 != 0), VERANDA, 2.0 + 0.2 * (y - v0))
    T.put(YY == P['sill'], VERANDA, 1.2)                              # the threshold's groove
    if art:
        shoji(T, P)
    # the mat's border, then the mat: rush weave in level rows, lit toward the garden
    h0, h1 = P['heri']
    T.put((YY >= h0) & (YY <= h1), HERI, 2.4 + 0.4 * (YY - h0))
    T.put(YY == h0, HERI, 3.4)
    mat = YY > h1
    weave = 0.35 * ((YY.astype(int) % 2) == 0)
    T.put(mat, STRAW, 6.0 - 0.025 * (YY - h1) + weave + 0.3 * vn(XX * 0.4, YY, 3, 21) - 0.3)
    seam = P['seam']
    T.put(mat & (XX == seam), STRAW, 4.2)                             # the two mats' short ends meet here (a T against the border)
    T.put(mat & (XX == seam + 1), STRAW, 6.4)


def shoji(T, P):
    """The two sliding paper doors pushed open to the panel's edges, alike and mirrored: a wooden frame, paper crossed only by
    level bars (so the lattice makes no crossing), a wooden kick panel at the foot, standing in the threshold's track."""
    foot = P['sill']
    for x0, x1, inner in ((0, 5, 5), (58, 63, 58)):
        on = (XX >= x0) & (XX <= x1) & (YY < foot)
        T.put(on, PAPER, 7.0 - 0.08 * YY + 0.3 * (XX == (x1 if inner == x1 else x0)))
        for y in range(2, foot - 5, 3):
            T.put(on & (YY == y), PAPER, 5.0 - 0.08 * y)
        T.put(on & (YY >= foot - 4), VERANDA, 3.6)
        T.put(on & (YY == foot - 4), VERANDA, 5.0)
        T.put(on & (XX == inner), VERANDA, 3.0)
        T.put(on & (YY == 0), VERANDA, 3.0)


def board(T, art):
    """The board's top: pale wood with soft grain, lines a tone darker (the across lines a little lighter than the
    lines running away from us, and the crossings lighter still, so no crossing stands out as a plus), star points."""
    P = PLAN[art]
    x0 = P['gx'] - 3 if art else P['gx'] - 3
    x1 = P['gx'] + 8 * P['px'] + 3
    y0, y1 = P['top'], P['near']
    top = (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)
    grain = 0.36 * vn(XX * 2.5, YY * 0.35, 3, 31) - 0.18
    T.put(top, BOARD, 6.6 + grain - 0.015 * (YY - y0))
    T.put(top & (YY == y0), BOARD, 7.6)                               # far edge, catching the window light
    T.put(top & (XX == x0), BOARD, 7.2)
    T.put(top & (XX == x1), BOARD, 5.4)
    if P['front']:
        f0, f1 = P['front']
        T.put((XX >= x0) & (XX <= x1) & (YY >= f0) & (YY <= f1), BOARD, 3.6)
        T.put((XX >= x0) & (XX <= x1) & (YY == f1), BOARD, 2.8)
    # shadow of the board on the mat to the right
    T.lift((XX == x1 + 1) & (YY > y0) & (YY <= (P['front'] or (0, y1))[1]), -1.6, only=[STRAW])
    gx, gy, px, py = P['gx'], P['gy'], P['px'], P['py']
    lines_v = (XX >= gx) & (XX <= gx + 8 * px) & ((XX - gx) % px == 0) & (YY >= gy) & (YY <= gy + 8 * py)
    lines_h = (YY >= gy) & (YY <= gy + 8 * py) & ((YY - gy) % py == 0) & (XX >= gx) & (XX <= gx + 8 * px)
    T.lift(lines_v & ~lines_h, -1.5)
    T.lift(lines_h & ~lines_v, -1.0)
    for cy in range(gy, gy + 8 * py + 1, py):                         # every crossing only half a step under the board round it
        for cx in range(gx, gx + 8 * px + 1, px):
            T.step[cy, cx] = max(T.step[cy + a, cx + b] for a in (-1, 1) for b in (-1, 1)) - 0.5
    for q in HOSHI:                                                   # a 2 x 1 dot on the crossing, half a step under the line's tone
        cx, cy = cross(art, q)
        base = max(T.step[cy + a, cx + b] for a in (-1, 1) for b in (-1, 1))
        T.step[cy, cx] = T.step[cy, cx - 1] = base - 2.0
        T.step[cy, cx + 1] = base - 0.5
    return x0, x1


# ---- stones: 5 x 3 px, seen at the board's angle; k the body, K its sheen, d the lower rim

STONE = {'b': ['.kKk.', 'kkkkk', '.ddd.'],
         'w': ['.KKK.', 'kKKKk', '.ddd.']}
STONE_INK = {'b': dict(k=(BLACK, 1.6), K=(BLACK, 4.2), d=(BLACK, 0.6)),
             'w': dict(k=(WHITE, 6.0), K=(WHITE, 8.6), d=(WHITE, 3.4))}


def stone(T, x, y, c, shadow=True):
    """A stone centred at (x, y) on the panel, with a soft shadow on the board below it."""
    rows = STONE[c]
    if shadow:
        T.lift(mask(['.sss.'], x - 2, y + 2), -1.4, only=[BOARD])
    T.sprite(rows, x - 2, y - 1, STONE_INK[c])


def hover_shadow(T, x, y):
    """A held stone's shadow on the crossing under it."""
    T.lift(mask(['.sss.', 'sssss', '.sss.'], x - 2, y - 1), -1.0, only=[BOARD])


# ---- hands, palm down, drawn by hand: l skin, L its lit edge, m its shade, t the thumb, w the darker wrist, k the curled fingers
# Black's right hand reaching to the right, thumb on the far (upper) side, index and middle fingers out together with the stone at
# their tips, ring and little fingers curled under the palm. White's is the same hand turned half round, reaching to the left.

HAND = {
    True: ['...LLt......',
           'wllLltt.....',
           'wlllllLLLLL.',
           'wlllllllllm.',
           'wllllmkk....',
           'wmlllmkk....',
           '.mmmm.......'],
    False: ['..LLt.....',
            'wllLtt....',
            'wllllLLLL.',
            'wlllllllm.',
            'wlllmkk...',
            '.mmmm.....'],
}
TIP = {True: (11, 3), False: (9, 3)}       # where the stone sits, from the sprite's top left


def turned(rows):
    """The hand turned half round, light kept on its upper side."""
    sw = {'L': 'm', 'm': 'L'}
    return [''.join(sw.get(ch, ch) for ch in r[::-1]) for r in rows[::-1]]


def hand_ink(skin):
    return dict(L=(skin, 7.4), l=(skin, 6.0), m=(skin, 4.2), t=(skin, 5.2), w=(skin, 4.6), k=(skin, 3.6))


def hand_box(art, who, tip, lift):
    """Top left of the hand's sprite with its stone tip at `tip` (panel pixels) raised by `lift`."""
    rows = HAND[art] if who == 'b' else turned(HAND[art])
    tx, ty = TIP[art]
    if who == 'w':
        tx, ty = len(rows[0]) - 1 - tx, len(rows) - 1 - ty
    return rows, int(math.floor(tip[0] - tx + 0.5)), int(math.floor(tip[1] - ty - lift + 0.5))


def arm(F, art, who, x0, y0, rows):
    """The forearm and sleeve from the wrist to the shoulder off the panel."""
    P = PLAN[art]
    h = len(rows)
    if who == 'b':
        wrist = (x0 + 0.5, y0 + h / 2.0)
        sh, skin, sleeve = P['shoulder_b'], SKIN_B, SLATE
    else:
        wrist = (x0 + len(rows[0]) - 1.5, y0 + h / 2.0 - 0.5)
        sh, skin, sleeve = P['shoulder_w'], SKIN_W, RUST
    d = np.subtract(sh, wrist)
    u = d / np.hypot(*d)
    r = 1.9 if art else 1.6
    c = np.add(wrist, u * 2.2)
    F.rod(wrist, tuple(c), r, r + 0.2, skin, 4.6)
    F.rod(tuple(c), sh, r + 0.5, r + 1.4, sleeve, 4.4)
    F.rod(tuple(c), tuple(np.add(c, u * 1.3)), r + 0.6, r + 0.6, sleeve, 6.0)      # the cuff, lit


def hand(T, art, who, tip, lift, holding):
    """A hand with its stone tip at `tip`, raised `lift` px; `holding` draws the stone between its fingers."""
    rows, x0, y0 = hand_box(art, who, tip, lift)
    F = Fine()
    arm(F, art, who, x0, y0, rows)
    F.lay(T)
    on = mask(rows, x0, y0)
    # a soft shadow on what lies beneath, falling toward us
    drop = 1 + int(round(lift))
    low = shifted(on, 0, drop) | shifted(on, 1, drop)
    T.lift(low & ~on, -1.3, only=[BOARD, STRAW, WHITE, BLACK, BOWL])
    skin = SKIN_B if who == 'b' else SKIN_W
    if holding:
        sx, sy = int(math.floor(tip[0] + 0.5)), int(math.floor(tip[1] - lift + 0.5))
        stone(T, sx, sy, who, shadow=False)
    T.sprite(rows, x0, y0, hand_ink(skin))


# ---- bowls and cup

def bowl(T, art, who):
    P = PLAN[art]
    cx, cy, rx, ry = P['bowl_' + who]
    F = Fine()
    F.ellipse(cx, cy + 1.2, rx, ry, BOWL, 2.2, lit=1.6)               # the body below the rim
    F.ellipse(cx, cy, rx, ry, BOWL, 5.2, lit=1.4)                      # the rim
    F.ellipse(cx, cy + 0.3, rx - 1.4, ry - 1.1, BOWL, 1.6)             # the inside
    F.lay(T)
    # the heap of stones inside: hand-set, one sheen pixel on some
    inside = ((XX - cx) / (rx - 1.6)) ** 2 + ((YY - cy - 0.4) / (ry - 1.3)) ** 2 < 1
    if who == 'b':
        T.put(inside, BLACK, 1.4 + 1.2 * vn(XX * 2, YY * 2, 1.6, 41))
        pts = [(1, 0), (4, 1), (-2, 2), (2, -1), (6, 0)]
        for dx, dy in pts:
            if inside[int(min(N - 1, max(0, cy + dy))), int(min(N - 1, max(0, cx + dx)))]:
                T.dot(cx + dx, cy + dy, BLACK, 4.0)
    else:
        T.put(inside, WHITE, 2.6)                                      # grey gaps, then the heap as separate small stones
        for j, y in enumerate(range(int(cy - ry), int(cy + ry) + 1, 2)):
            for x in range(int(cx - rx) - 4 + 2 * (j % 2), int(cx + rx) + 1, 4):
                for i, (dx, dy, st) in enumerate(((0, 0, 7.4), (1, 0, 8.2), (2, 0, 7.4), (0, 1, 5.6), (1, 1, 5.8), (2, 1, 5.6))):
                    X, Y = x + dx, y + dy
                    if 0 <= X < N and 0 <= Y < N and inside[Y, X]:
                        T.dot(X, Y, WHITE, st)


def cup(T, art):
    """A plain glazed teacup without a handle, seen from above at the board's angle, tea inside."""
    cx, cy = PLAN[art]['cup']
    F = Fine()
    F.ellipse(cx, cy + 3.0, 2.6, 1.4, CUP, 1.4)                        # the foot's shadow side
    F.rod((cx, cy + 0.5), (cx, cy + 3.0), 3.0, 2.6, CUP, 4.6)
    F.ellipse(cx, cy, 3.2, 2.0, CUP, 7.6)                              # the rim
    F.ellipse(cx, cy + 0.2, 2.3, 1.4, TEA, 2.6)                        # the tea
    F.lay(T)
    T.lift((XX >= cx + 2) & (XX <= cx + 4) & (YY >= cy + 2) & (YY <= cy + 4) & ~T.on(CUP, TEA), -1.4, only=[STRAW])


# ---- rain: slow 1 px streaks falling on the beat, each on its own column and phase

def rain(T, art, p):
    P = PLAN[art]
    g = P['garden']
    rs = np.random.RandomState(17)
    cols = [x for x in range(N) if (x * 7) % 3 != 1]
    for x in cols:
        if not art and 10 <= x <= 54:
            continue
        if art and (x <= 5 or x >= 58):
            continue
        ph = rs.randint(0, 32)
        for k in range(2):
            y = (2 * p + ph + 16 * k) % 32 - 3            # falls 2 px a pose; a 32 px lap, so it closes after 32 poses
            for j in range(3):
                yy = y - j
                if 0 <= yy <= g - 1:
                    T.dot(x, yy, WET, [3.6, 2.9, 2.3][j])


# ---- the hands' timetable: (pose, where, lift, holding); 'stone' is over the crossing, 'rest' at the bowl

KEYS = {
    'b': [(0, 'stone', 2, 1), (1, 'stone', 2, 1), (2, 'stone', 1, 1), (3, 'stone', 0, 1), (4, 'back', 0, 0), (8, 'rest', 0, 0),
          (25, 'rest', 0, 0), (29, 'stone', 0, 0), (30, 'stone', 1, 1), (31, 'stone', 2, 1), (32, 'stone', 2, 1)],
    'w': [(0, 'rest', 0, 0), (5, 'rest', 0, 1), (9, 'stone', 2, 1), (10, 'stone', 1, 1), (11, 'stone', 0, 1), (12, 'back', 0, 0),
          (16, 'rest', 0, 0), (17, 'rest', 0, 0), (21, 'stone', 0, 0), (22, 'stone', 1, 1), (24, 'low', 1, 1), (26, 'rest', 0, 1), (27, 'rest', 0, 0),
          (32, 'rest', 0, 0)],
}


def ease(t):
    return t * t * (3 - 2 * t)


def where(art, who, name):
    P = PLAN[art]
    q = MOVE_B if who == 'b' else MOVE_W
    x, y = cross(art, q)
    if name == 'stone':
        return (x, y)
    if name == 'low':                                                 # half way home, kept low so the carried stone passes under F7
        r = P['rest_' + who]
        return ((x + r[0]) / 2, (y + r[1]) / 2 + 4)
    if name == 'back':
        return (x - (3 if who == 'b' else -3), y + (1 if who == 'b' else -1))
    return P['rest_' + who]


def hand_at(art, who, p):
    """(tip, lift, holding, stone on the board) at pose p."""
    keys = KEYS[who]
    for (p0, w0, l0, h0), (p1, w1, l1, h1) in zip(keys, keys[1:]):
        if p0 <= p < p1 or (p == p0):
            t = 0 if p1 == p0 else ease((p - p0) / (p1 - p0))
            a, b = np.array(where(art, who, w0)), np.array(where(art, who, w1))
            tip = tuple(a + (b - a) * t)
            lift = l0 + (l1 - l0) * t
            break
    else:
        tip, lift, h0 = where(art, who, keys[-1][1]), keys[-1][2], keys[-1][3]
    on_board = placed(who, p)
    return tip, lift, h0, on_board


def placed(who, p):
    if who == 'b':
        return 3 <= p <= 29
    return 11 <= p <= 21


_ROOM = {}


def still(art):
    if art not in _ROOM:
        T = Tones()
        room(T, art)
        board(T, art)
        if art:
            cup(T, art)
        else:
            cup(T, art)
        bowl(T, art, 'b')
        bowl(T, art, 'w')
        for q, c in POSITION:
            stone(T, *cross(art, q), c)
        _ROOM[art] = T
    return _ROOM[art]


def scene(art, p=0):
    T = still(art).copy()
    rain(T, art, p)
    states = {w: hand_at(art, w, p) for w in ('b', 'w')}
    for who in ('b', 'w'):
        tip, lift, holding, on_board = states[who]
        q = MOVE_B if who == 'b' else MOVE_W
        if on_board:
            stone(T, *cross(art, q), who)
        elif holding and lift > 0 and math.dist(tip, where(art, who, 'stone')) < 1:
            hover_shadow(T, *cross(art, q))
    for who in ('w', 'b'):
        tip, lift, holding, _ = states[who]
        hand(T, art, who, tip, lift, holding)
    return T


def picture(art, p):
    im = np.zeros((N, N, 3))
    scene(art, p).lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(picture(art, p), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'move')


def ground():
    """The ground behind the clock and date: the face's darkest and lightest rows there, top to bottom."""
    T = Tones()
    room(T, False)
    im = np.zeros((N, N, 3))
    T.lay(im)
    stops = []
    for y in range(0, 26):
        row = im[y, 12:53]
        lum = row @ [0.2126, 0.7152, 0.0722]
        stops.append((y, hexc(row[int(np.argmax(lum))])))
    return stops


if __name__ == '__main__':
    if '--look' in sys.argv:
        from PIL import Image
        out = os.path.expanduser('~/.cache/pixoo-designs/go-board/')
        os.makedirs(out, exist_ok=True)
        poses = [int(a) for a in sys.argv[sys.argv.index('--look') + 1:]] or [0]
        row = []
        for art in (False, True):
            for p in poses:
                row.append(np.clip(picture(art, p), 0, 255).astype('uint8'))
        big = np.concatenate([np.pad(np.kron(r, np.ones((8, 8, 1), 'uint8')), ((0, 0), (0, 8), (0, 0))) for r in row], 1)
        Image.fromarray(big).save(out + 'look.png')
        one = np.concatenate([np.pad(r, ((0, 0), (0, 4), (0, 0))) for r in row], 1)
        Image.fromarray(np.kron(one, np.ones((2, 2, 1), 'uint8'))).save(out + 'look2.png')
        Image.fromarray(one).save(out + 'look1.png')
        print('luma f0', [round(float((r.astype(float) @ [0.299, 0.587, 0.114]).mean()), 1) for r in row])
        sys.exit(0)
    _, problems, code = pk.build(SLUG, paint_version, META, FRAMES, SPEED, text=TEXT, skies={'garden': ground()})
    pk.finish(problems, code)
