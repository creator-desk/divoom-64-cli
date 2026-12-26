"""mahjong, "Mahjong": two walls of tiles stand built while the last tiles are washed on a jade table in a lamplit living room, for Games IV: Game Night (2027-09-07, 18:00).

The picture. We sit at a square mahjong table in a warm, lived-in living room of today and look across a jade felt to the player opposite: a girl
of about nine in a striped jumper, kneeling up on her chair. The tiles are face down. Two walls are already built, each one straight row of 18
stacks two high: ours along the near edge, and the girl's along the far edge, her two hands resting on it to keep it square. In the middle the
last of the tiles are still being washed: a grandmother's left hand from the left (a lilac cardigan sleeve) and a father's right hand from the
right (a denim sleeve) push them round in circles. Their own walls, at the left and right edges, are not built yet. We are the fourth player,
our hands off the panel. Tea steams in a small celadon cup on the table's far right corner. Behind the girl is a red-brown wall lit by a floor
lamp at the right, and a ceiling fan with three cane blades turns slowly at the top left.

The game, as played. A set has 144 tiles. At the start of every hand they are all turned face down and washed by the players, pushed round in
circles over the middle of the table, and then each player builds a wall of 18 stacks, two high, in front of them; the four walls are pushed
together into a square. Sources: the Wikipedia articles "Mahjong" and "Mahjong tiles", and the Mahjong Pros guide to tile sizes, which give a
common Chinese tile as about 26 x 35 x 20 mm, two layers thick, the face layer pale and the back layer coloured. Here the face layer is ivory and
the back honey: a tile lying face down shows its honey back on top and, on its side, a honey band over an ivory one. No face is ever shown, so
no tile carries a sign of any kind. The two walls hold 72 tiles; the middle shows 28 of the other 72 (fewer on the face), as clear single
blocks rather than a heap.

Scale, one pinhole camera in metres. Art: the eye 42 cm above the felt and 80 cm behind the table's middle, looking 18 degrees down; about
1.0 px a centimetre at the middle of the table, so a tile lying along the view is a block 3 px wide and 4 px tall there (back, back, honey
side, ivory side), across the view 4 by 3. A wall's stack is 3 px wide on the near wall and 2 px on the far one, so the walls are 54 and 36 px
long (47 cm at 1.15 and 0.75 px a centimetre). Face: the eye 28 cm above the felt and 85 cm back, looking level, so that the girl's head
stands below row 25 and the whole table fits in the 17 rows under her; tiles there are 2 by 3. Her face, about 1.6 m away, is 7 px wide; her
hands 4 px. The grown-ups' hands, seen from above at the middle of the table, are 12 px long with the wrist and 9 px wide with the thumb, drawn more
from above than the camera sees them, fingers spread and tiles between them, so that each reads as a flat hand. The fan hangs about four metres away over the room behind her;
its place on the panel is set by hand for each version, the one cheat in the picture.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat, 32 poses). Under each grown-up's palm a patch of tiles turns a
whole circle a loop, the grandmother's one way and the father's the other, the hand going round with them; the tiles stay the same blocks and
only swap between lying along and across as they turn. The rest of the loose tiles and both walls stand still. Steam rises from the cup in two
unlike wisps; the fan turns a third of a turn, its three blades alike. A whole turn brings every tile back to its place and the fan's blades
onto each other, so the loop closes on itself. Everything changes on the beat's first two frames and holds on the third.

The face: the clock and date on the plain red-brown wall; the fan at the left edge and the lamp at the right edge, in the side columns;
nothing at x 10-54 above row 28 changes; the girl's head stands still.

Helpers: Tones (a painting kept as ramp and step per pixel), Fine (a canvas six times finer, each pixel whole to the material covering most of it),
Camera (a pinhole in metres), tiles (the washing: rest places, the two turning patches), loose_tile and wall (tiles as blocks of pixels at
their places through the camera), hand, girl, fan, cup, steam, room."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'mahjong'
FRAMES, SPEED = 48, 200
META = {"title": "Mahjong", "category": "creative",
        "description": "Game night in a lamplit living room: two walls of mahjong tiles stand built while the last tiles are washed round in circles on a jade table, "
                       "the tea steams and the ceiling fan turns. #gamenight #mahjong #pixelart"}
TEXT = ('#FFF0DA', '#F4C886')          # clock in warm cream, date in pale gold, on the dark red-brown wall

pk.register_ramps({
    # the wall, lamplit red-brown, and the dark ceiling over it
    'gn_mahjong_wall': pk.make_ramp(['#140A12', '#2A1218', '#431C1E', '#622C26', '#8C4632', '#C27448']),
    # the felt, jade
    'gn_mahjong_felt': pk.make_ramp(['#061C1E', '#0C3230', '#145040', '#22704E', '#4A9466', '#92C690']),
    # the table's rim and the chairs, dark rosewood
    'gn_mahjong_wood': pk.make_ramp(['#12080E', '#2A1216', '#46201E', '#6A3428', '#985436', '#CC8A52']),
    # the tiles: the coloured back, and the ivory face layer
    'gn_mahjong_back': pk.make_ramp(['#2E1A12', '#5A3416', '#8C561C', '#BA7E26', '#DCA640', '#F6D078']),
    'gn_mahjong_ivory': pk.make_ramp(['#3A3236', '#6C6058', '#A0927E', '#CABCA0', '#E8DCBE', '#FFF8E4']),
    # skin: the girl, the grandmother, the father
    'gn_mahjong_skin_girl': pk.make_ramp(['#2A1418', '#4E2A24', '#7A4630', '#A86A42', '#CC925E', '#EEC092']),
    'gn_mahjong_skin_gran': pk.make_ramp(['#2E1812', '#5C3424', '#8E5A3E', '#BC8660', '#DEB088', '#F6D6B2']),
    'gn_mahjong_skin_dad': pk.make_ramp(['#22100C', '#442218', '#6E3C24', '#985A34', '#BE7E4C', '#E0A874']),
    # clothes: the girl's striped jumper (coral and cream), the grandmother's lilac cardigan, the father's denim
    'gn_mahjong_coral': pk.make_ramp(['#3A1020', '#701E2A', '#A83234', '#D85444', '#F28A66', '#FFC4A0']),
    'gn_mahjong_lilac': pk.make_ramp(['#1E1634', '#38285A', '#584482', '#7C66A6', '#A890C8', '#D8C6EC']),
    'gn_mahjong_denim': pk.make_ramp(['#0C1428', '#16264A', '#24406C', '#3A5E8E', '#6486B0', '#A4BCD6']),
    'gn_mahjong_hair': pk.make_ramp(['#08060C', '#16101A', '#261A24', '#3C2A30', '#5A4040', '#806058']),
    # the fan's cane blades and brass, the lamp's glow, the celadon cup, the tea and its steam
    'gn_mahjong_cane': pk.make_ramp(['#24120E', '#4A2A1A', '#7A4C2A', '#A8763E', '#D2A660', '#F4D898']),
    'gn_mahjong_glow': pk.make_ramp(['#4A2418', '#8A4A22', '#C47A2C', '#EAAA44', '#FCD884', '#FFF6D6']),
    'gn_mahjong_celadon': pk.make_ramp(['#142A2C', '#264A48', '#46706A', '#6E9A8C', '#A2C4B0', '#DCEEDC']),
    'gn_mahjong_steam': pk.make_ramp(['#2A1418', '#4A2C2C', '#705048', '#9A7C70', '#C8AEA0', '#F2E2D6']),
})
WALL, FELT, WOOD, BACK, IVORY, SKIN_G, SKIN_N, SKIN_D, CORAL, LILAC, DENIM, HAIR, CANE, GLOW, CELADON, STEAM = (
    'gn_mahjong_' + w for w in 'wall felt wood back ivory skin_girl skin_gran skin_dad coral lilac denim hair cane glow celadon steam'.split())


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

    def lift(self, on, by, only=None):
        on = on & (self.step >= 0)
        if only is not None:
            on &= np.isin(self.name, [self.index(n) for n in only])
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
        """Paint the samples `on` (a mask over box: x0, y0, x1, y1 in samples) with a ramp at a step."""
        x0, y0, x1, y1 = box
        sub_m, sub_s = self.mat[y0:y1, x0:x1], self.step[y0:y1, x0:x1]
        sub_m[on] = self.index(name)
        sub_s[on] = step

    def poly(self, pts, name, step):
        """A polygon of (column, row) corners in panel pixels."""
        pts = [(x * S, y * S) for x, y in pts]
        xs, ys = [p[0] for p in pts], [p[1] for p in pts]
        x0, y0 = max(0, int(min(xs))), max(0, int(min(ys)))
        x1, y1 = min(FN, int(max(xs)) + 2), min(FN, int(max(ys)) + 2)
        if x1 <= x0 or y1 <= y0:
            return
        fy, fx = np.mgrid[y0:y1, x0:x1] + 0.5
        on = np.zeros(fx.shape, bool)
        j = len(pts) - 1
        for i, (xi, yi) in enumerate(pts):
            xj, yj = pts[j]
            if yi != yj:
                on ^= ((yi > fy) != (yj > fy)) & (fx < (xj - xi) * (fy - yi) / (yj - yi) + xi)
            j = i
        self.fill(on, (x0, y0, x1, y1), name, step)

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

    def ellipse(self, cx, cy, rx, ry, name, step):
        x0, y0 = max(0, int((cx - rx) * S)), max(0, int((cy - ry) * S))
        x1, y1 = min(FN, int((cx + rx) * S) + 2), min(FN, int((cy + ry) * S) + 2)
        if x1 <= x0 or y1 <= y0:
            return
        fy, fx = (np.mgrid[y0:y1, x0:x1] + 0.5) / S
        self.fill(((fx - cx) / rx) ** 2 + ((fy - cy) / ry) ** 2 < 1, (x0, y0, x1, y1), name, step)

    def lay(self, T, full=0.5):
        """Print onto T: each pixel whole to the material covering most of it, at that material's mean step, if together they cover at least `full`."""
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


# ---- the camera, in metres: x right, y up from the felt, z away from us; the table's middle at the origin

class Camera:
    def __init__(self, x, h, z, pitch, fov):
        p = math.radians(pitch)
        self.c = np.array([x, h, z], float)
        self.f = np.array([0, math.sin(p), math.cos(p)])
        self.u = np.array([0, math.cos(p), -math.sin(p)])
        self.F = 32 / math.tan(math.radians(fov / 2))

    def __call__(self, P):
        """Panel column and row of points (..., 3), and their depth."""
        d = np.asarray(P, float) - self.c
        z = d @ self.f
        return 32 + self.F * d[..., 0] / z, 32 - self.F * (d @ self.u) / z, z

    def pt(self, P):
        x, y, _ = self(P)
        return float(x), float(y)

    def scale(self, P):
        """Pixels a metre at a point."""
        return self.F / float(self(P)[2])


TABLE = 0.43                          # half the table's side
RIM = 0.035                           # the wooden rim's width
TILE = (0.026, 0.035, 0.020)          # a tile: across, along, thick
WALL_Z = 0.25                         # the walls' middles: 25 cm in front of their builders' table edges' middle
STACKS = 18                           # a wall is 18 stacks of two

# ---- the tiles, drawn by hand as blocks of pixels at their places through the camera; face down, a honey back over an ivory face layer
# P the back's lit far edge, H the back, h the side's honey upper layer, I the side's ivory face layer; p, d, i the same in a stack's shaded seam
LOOSE = {
    'mid': ({0: ['PPP', 'HHH', 'hhh', 'III'], 1: ['PPPP', 'hhhh', 'IIII']}),
    'small': ({0: ['PP', 'hh', 'II'], 1: ['PPP', 'hhh', 'III']}),
}
STACK = {
    'near': ['PPp', 'hhd', 'III', 'hhd', 'III'],
    'far': ['Pp', 'II', 'hd', 'II'],
}
TILE_INK = dict(P=(BACK, 7.6), H=(BACK, 6.2), h=(BACK, 4.8), I=(IVORY, 7.0), p=(BACK, 5.8), d=(BACK, 3.4), i=(IVORY, 5.0))

# ---- the washing: the grandmother and the father each turn a patch of tiles round under one palm, a whole turn a loop, the tiles going with it

DISCS = {
    'gran': dict(c=(-0.120, -0.055), r=0.080, turn=1, ph=math.pi * 0.95),
    'dad': dict(c=(0.125, -0.080), r=0.080, turn=-1, ph=0.05),
}
HANDS = {
    'gran': dict(disc='gran', at=0.040, skin=SKIN_N, sleeve=LILAC, side=-1),
    'dad': dict(disc='dad', at=0.040, skin=SKIN_D, sleeve=DENIM, side=1),
    'girl_l': dict(stack=2, skin=SKIN_G, sleeve=CORAL),
    'girl_r': dict(stack=STACKS - 3, skin=SKIN_G, sleeve=CORAL),
}


def spin(d, p):
    D = DISCS[d]
    return 2 * math.pi * p / BEATS * D['turn']


def rest_tiles():
    """The loose tiles at the start: one layer between the two walls, 7.5 cm apart at least, each lying along or across;
    none just outside a turning patch, so the patch's tiles never run into one standing still."""
    rnd = np.random.RandomState(5)
    pts = []
    for _ in range(20000):
        x, z = rnd.uniform(-0.24, 0.24), rnd.uniform(-0.185, 0.115)
        ok = True
        for D in DISCS.values():
            r = math.hypot(x - D['c'][0], z - D['c'][1])
            if D['r'] - 0.012 < r < D['r'] + 0.05:
                ok = False
        if ok and all((x - a) ** 2 + ((z - b) * 1.25) ** 2 > 0.068 ** 2 for a, b, _ in pts):
            pts.append((x, z, int(rnd.uniform() < 0.4)))
    return pts


REST = rest_tiles()


def tiles_at(p):
    """Every loose tile's place and whether it lies across, at pose p."""
    out = []
    for x, z, q in REST:
        for d, D in DISCS.items():
            cx, cz = D['c']
            if math.hypot(x - cx, z - cz) < D['r']:
                a = spin(d, p)
                c, s = math.cos(a), math.sin(a)
                x, z = cx + c * (x - cx) - s * (z - cz), cz + s * (x - cx) + c * (z - cz)
                q = (q + int(round(a / (math.pi / 2)))) % 2
                break
        out.append((x, z, q))
    return out


def size_of(cam):
    return 'mid' if cam.scale((0, 0, 0)) / 100 > 0.75 else 'small'


def loose_tile(T, cam, x, z, q):
    rows = LOOSE[size_of(cam)][q]
    cx, cy = cam.pt((x, 0.01, z))
    x0, y0 = int(math.floor(cx - len(rows[0]) / 2 + 0.5)), int(math.floor(cy - len(rows) / 2 + 0.5))
    under = (YY == y0 + len(rows)) & (XX >= x0 - 1) & (XX < x0 + len(rows[0]) - 1)
    T.lift(under & (T.name == T.index(FELT)), -1.4)
    T.sprite(rows, x0, y0, TILE_INK)


_SHOWN = {}


def shown(art, cam):
    """Which loose tiles this version draws: all on the art; on the face, whose table is only 17 rows deep, those that do not lie
    over another at the start, so that the middle stays a few clear blocks instead of a heap."""
    if art not in _SHOWN:
        if art:
            _SHOWN[art] = set(range(len(REST)))
        else:
            used, keep = np.zeros((N, N), bool), set()
            for k, (x, z, q) in sorted(enumerate(REST), key=lambda t: t[1][1]):     # near ones first
                rows = LOOSE[size_of(cam)][q]
                cx, cy = cam.pt((x, 0.01, z))
                x0, y0 = int(math.floor(cx - len(rows[0]) / 2 + 0.5)), int(math.floor(cy - len(rows) / 2 + 0.5))
                box = (YY >= y0 - 1) & (YY <= y0 + len(rows)) & (XX >= x0 - 1) & (XX <= x0 + len(rows[0]))
                if not (box & used).any():
                    keep.add(k)
                    used |= box
            _SHOWN[art] = keep
    return _SHOWN[art]


def wall(T, cam, near, built=STACKS):
    """One straight wall of stacks two high on one row, each stack the same."""
    rows = STACK['near' if near else 'far']
    w = len(rows[0])
    z = -WALL_Z if near else WALL_Z
    bottom = int(math.floor(cam.pt((0, 0, z - TILE[1] / 2))[1] + 0.5))
    x0 = 32 - STACKS * w // 2
    top = bottom - len(rows) + 1
    T.lift((YY == bottom + 1) & (XX >= x0 - 1) & (XX < x0 + built * w - 1) & (T.name == T.index(FELT)), -1.6)
    for k in range(built):
        T.sprite(rows, x0 + k * w, top, TILE_INK)
    return x0, top, w


# ---- hands: palm down, drawn by hand; l skin, L its lit fingers and knuckles, m its shade, t the thumb, w the darker wrist

SIDE_HAND = [                          # the grandmother's left hand reaching to the right, four fingers spread, the thumb on the near side
    '.......lLLL..',
    '...lllll.....',
    'wwllllllLLLL.',
    'wwllllll.....',
    'wwllllllLLLL.',
    '..mlllll.....',
    '...mlllmlLL..',
    '....tt.......',
    '.....ttt.....']
SIDE_WRIST = (0, 3)
GIRL_HAND = [                          # the girl's hand resting on her wall's end, fingers toward us
    '.ww.',
    'mllm',
    'llLl',
    'lLll',
    '.ll.']
GIRL_WRIST = (1, 0)


def flip(rows):
    return [r[::-1] for r in rows]


def hand_sprite(h):
    if h == 'gran':
        return SIDE_HAND, SIDE_WRIST
    if h == 'dad':
        return flip(SIDE_HAND), (len(SIDE_HAND[0]) - 1, SIDE_WRIST[1])
    return GIRL_HAND, GIRL_WRIST


def hand_place(cam, h, p, walls):
    """The panel pixel of a hand's wrist end at pose p."""
    H = HANDS[h]
    if 'disc' in H:
        D = DISCS[H['disc']]
        a = spin(H['disc'], p) + D['ph']
        mx, mz = D['c'][0] + H['at'] * math.cos(a), D['c'][1] + H['at'] * math.sin(a)
        rows, _ = hand_sprite(h)
        x, y = cam.pt((mx, 0.03, mz))
        return int(math.floor(x + H['side'] * (len(rows[0]) // 2) + 0.5)), int(math.floor(y + 0.5))
    x0, top, w = walls
    return x0 + H['stack'] * w + (w - 1) // 2, top - 2


def arm(F, cam, h, p, shoulder, walls):
    """The sleeve from the wrist back to the person: to the panel's edge for the grown-ups, to the shoulder for the girl."""
    H = HANDS[h]
    x, y = hand_place(cam, h, p, walls)
    if h in ('gran', 'dad'):
        s = H['side']
        w, e = (x + 0.5 * s, y + 0.5), (32 + 36 * s, y + 3.0)
        d = np.subtract(e, w)
        c = np.add(w, d / np.hypot(*d) * 1.5)
        F.rod(w, tuple(c), 2.2, 2.4, H['skin'], 3.4)
        F.rod(tuple(c), e, 2.9, 3.4, H['sleeve'], 4.2)
        F.rod(tuple(c), tuple(np.add(c, d / np.hypot(*d) * 0.9)), 3.0, 3.0, H['sleeve'], 5.8)
    else:
        w, e = (x + 0.5, y + 0.5), shoulder
        d = np.subtract(e, w)
        c = np.add(w, d / np.hypot(*d) * 3.0)
        F.rod(w, tuple(c), 1.1, 1.25, H['skin'], 4.4)
        F.rod(tuple(c), e, 1.55, 1.9, H['sleeve'], 3.6)


def hand(T, cam, h, p, walls):
    H = HANDS[h]
    rows, (ax, ay) = hand_sprite(h)
    x, y = hand_place(cam, h, p, walls)
    on = np.zeros((N, N), bool)
    for j, r in enumerate(rows):
        for i, ch in enumerate(r):
            X, Y = x - ax + i, y - ay + j
            if ch != '.' and 0 <= X < N and 0 <= Y < N:
                on[Y, X] = True
    ring = np.zeros_like(on)
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        ring |= np.roll(np.roll(on, dy, 0), dx, 1)
    ring &= ~on & np.isin(T.name, [T.index(BACK), T.index(IVORY)])
    T.put(ring, H['skin'], 2.2)                                                # a dark edge where the hand lies over tiles
    T.sprite(rows, x - ax, y - ay, dict(L=(H['skin'], 6.4), l=(H['skin'], 5.4), m=(H['skin'], 3.9), t=(H['skin'], 4.6), w=(H['skin'], 3.6)))
    for i, ch in enumerate(rows[-1]):
        X, Y = x - ax + i - 1, y - ay + len(rows)
        if ch != '.' and 0 <= X < N and 0 <= Y < N and T.name[Y, X] == T.index(FELT):
            T.lift((XX == X) & (YY == Y), -1.4)


# ---- the girl across the table, kneeling up on her chair; her head is drawn by hand

GIRL_HEAD = [                         # h hair, H its light, s skin, S its light, e eye, m mouth, n neck shade
    '..hhhhh..',
    '.hhHHhhh.',
    'hhHhhhhhh',
    'hhsSSSshh',
    'hsSSSSSsh',
    'hseSSSesh',
    'hsSSSSSsh',
    '.hsSSSsh.',
    '...nnn...',
]


def girl(T, F, cam, art):
    """Her chair's back, her shoulders in a coral and cream striped jumper, her head."""
    cx, cy = cam.pt((0.0, 0.37, 0.74))
    px = cam.scale((0.0, 0.37, 0.74))
    # chair back behind her, dark rosewood
    a, b = cam.pt((-0.19, 0.24, 0.86)), cam.pt((0.19, -0.02, 0.86))
    F.poly([a, (b[0], a[1]), b, (a[0], b[1])], WOOD, 2.2)
    F.poly([(a[0] + 1, a[1]), (b[0] - 1, a[1]), (b[0] - 1, a[1] + 1.2), (a[0] + 1, a[1] + 1.2)], WOOD, 4.0)
    # torso: shoulders to the table's rim
    sh = cam.pt((0.0, 0.245, 0.74))
    w = 0.145 * px
    F.poly([(sh[0] - w, sh[1] + 1.5), (sh[0] - w * 0.7, sh[1] - 0.8), (sh[0] + w * 0.7, sh[1] - 0.8), (sh[0] + w, sh[1] + 1.5),
            (sh[0] + w * 1.02, sh[1] + 30), (sh[0] - w * 1.02, sh[1] + 30)], CORAL, 4.8)
    s0 = (sh[0] - w * 0.78, sh[1] + 0.8)
    s1 = (sh[0] + w * 0.78, sh[1] + 0.8)
    SHOULDERS[art] = dict(girl_l=s0, girl_r=s1, gran=None, dad=None)
    return cx, sh[1] - 0.8 - len(GIRL_HEAD) + 2, px


def girl_stripes(T, top, left, right, bottom):
    """Cream stripes across the jumper, every third row."""
    for y in range(int(top) + 2, int(bottom) + 1, 3):
        on = (YY == y) & (XX >= left) & (XX <= right) & (T.name == T.index(CORAL))
        T.put(on, IVORY, 6.4)


# ---- the fan: three cane blades round a brass hub, a frosted light bowl under it, a rod to the ceiling

def fan(T, art, p):
    """Seen from below and a little to the side: a short rod from the ceiling, a brass hub, a light bowl under it, three straight cane blades
    the same length and width, a third of a turn apart, turned a third of a turn a loop (so the loop closes: the blades are alike)."""
    cx, cy, R, tilt = (12.0, 6.0, 10.0, 0.30) if art else (4.5, 10.0, 4.9, 0.36)
    F = Fine()
    a0 = 2 * math.pi * (p / BEATS) / 3 + 0.35
    blades = sorted((math.sin(a0 + 2 * math.pi * k / 3), a0 + 2 * math.pi * k / 3) for k in range(3))
    for _, a in blades:                                                        # far blades first
        c, s = math.cos(a), math.sin(a)
        tip = (cx + c * R, cy + s * R * tilt)
        root = (cx + c * 0.25 * R, cy + s * 0.25 * R * tilt)
        F.rod(root, tip, 0.75, 0.95, CANE, 4.6 + 1.4 * (0.5 + 0.5 * s))
    F.rod((cx, cy - 1.0), (cx, -2.0), 0.6, 0.6, CANE, 3.2)                    # the rod
    F.ellipse(cx, cy, 2.2, 1.3, CANE, 7.2)                                     # brass hub
    F.ellipse(cx, cy + 1.7, 1.5, 1.0, GLOW, 8.6)                              # the light bowl
    F.lay(T)


# ---- tea

def cup(F, cam):
    """A small celadon cup without a handle on the table's right-hand corner, and the tea in it."""
    x, z = 0.405, 0.385
    top = cam.pt((x, 0.055, z))
    foot = cam.pt((x, 0.0, z))
    px = cam.scale((x, 0.03, z))
    r = 0.032 * px
    F.poly([(foot[0] - r * 0.6, foot[1]), (top[0] - r, top[1]), (top[0] + r, top[1]), (foot[0] + r * 0.6, foot[1])], CELADON, 4.8)
    F.ellipse(top[0], top[1], r, r * 0.35, CELADON, 7.0)
    F.ellipse(top[0], top[1] + 0.1, r * 0.8, r * 0.26, BACK, 3.0)             # the tea
    return top, px


def steam(T, top, px, p, art):
    """Two wisps of unlike height curling up from the cup, each bend climbing two lengths a loop."""
    x0, y0 = top
    for j, (height, amp, phase, strength) in enumerate(((13.0 if art else 11.0, 1.4, 0.0, 1.0), (8.0 if art else 7.0, 1.1, 0.45, 0.8))):
        for i in range(int(height)):
            u = i / height
            wob = amp * math.sin(2 * math.pi * (u * 1.6 - 2 * p / BEATS + phase)) * (0.4 + u)
            x = x0 + (j - 0.5) * 1.6 + wob + 0.6 * u
            y = y0 - 1 - i
            a = strength * math.sin(math.pi * min(1.0, (u + 0.08) * 1.15)) * (1 - u) ** 0.5
            if a > 0.18:
                xi, yi = int(math.floor(x + 0.5)), int(math.floor(y + 0.5))
                if 0 <= xi < N and 0 <= yi < N:
                    T.dot(xi, yi, STEAM, 2.6 + 3.4 * a)


# ---- the room

def lampshade(T, art):
    """A floor lamp's drum shade at the right, glowing, with a warm pool of light on the wall round it and its pole going down behind the father."""
    x0, y0, w, h = (55, 9, 8, 7) if art else (57, 14, 7, 6)
    glow = np.hypot((XX - x0 - w / 2) / 13, (YY - y0 - h / 2) / 15)
    T.lift(glow < 1, 1.4 * (1 - glow))
    for j in range(h):
        a = x0 + (h - 1 - j) * 0.25
        for i in range(int(round(a)), int(round(x0 + w - (h - 1 - j) * 0.25))):
            T.dot(i, y0 + j, GLOW, 7.6 - 2.2 * abs(j - h * 0.55) / h - 0.25 * (i - x0))
    T.put((YY == y0) & (XX >= x0 + 2) & (XX < x0 + w - 2), GLOW, 9.0)
    T.put((YY == y0 + h - 1) & (XX >= x0) & (XX < x0 + w), GLOW, 5.6)
    T.put((XX == x0 + w // 2) & (YY >= y0 + h) & (YY < N), WOOD, 2.6)


PLAN = {
    True: dict(cam=(0.0, 0.42, -0.80, -18.0, 44.0)),
    False: dict(cam=(0.0, 0.28, -0.85, 0.0, 52.0)),
}

_ROOM = {}
SHOULDERS = {}


def room(art):
    """Everything that never moves: wall, lamp glow, table, girl's body and head."""
    P = PLAN[art]
    cam = Camera(*P['cam'])
    T = Tones()
    # the wall, darker toward the left and the top, warmer near the lamp at the right
    lamp = np.hypot((XX - 67) / 26, (YY - 16) / 30)
    T.put(np.ones((N, N), bool), WALL, np.clip(3.4 - 1.6 * lamp, 1.5, 3.3) - 0.2 * (YY < 8))
    lampshade(T, art)
    F = Fine()
    gx, gy, gpx = girl(T, F, cam, art)
    # the table: wooden apron and rim, then the felt
    fe = cam.pt((-TABLE - RIM, 0.0, TABLE + RIM))
    fe2 = cam.pt((TABLE + RIM, 0.0, TABLE + RIM))
    ne = cam.pt((-TABLE - RIM, 0.0, -TABLE - RIM))
    ne2 = cam.pt((TABLE + RIM, 0.0, -TABLE - RIM))
    F.poly([fe, fe2, ne2, ne], WOOD, 4.6)
    f1, f2 = cam.pt((-TABLE, 0.0, TABLE)), cam.pt((TABLE, 0.0, TABLE))
    n1, n2 = cam.pt((-TABLE, 0.0, -TABLE)), cam.pt((TABLE, 0.0, -TABLE))
    F.poly([f1, f2, n2, n1], FELT, 4.0)
    F.lay(T)
    # the far rim stays on whole rows: its top lit row and the felt's far edge
    ry = int(math.floor(fe[1] + 0.5))
    T.put((YY == ry) & (XX >= fe[0]) & (XX <= fe2[0]), WOOD, 6.2)
    T.put((YY == ry + 1) & (XX >= fe[0]) & (XX <= fe2[0]), WOOD, 3.2)
    # light on the felt from the lamp: brighter toward the left and near the middle
    pool = np.hypot((XX - 42) / 40, (YY - 50) / 22)
    T.lift(T.name == T.index(FELT), np.clip(0.9 - 0.9 * pool, -0.6, 0.9))
    # the girl's head
    hx = int(round(gx)) - 4
    hy = int(math.ceil(gy))
    T.sprite(GIRL_HEAD, hx, hy, dict(h=(HAIR, 2.4), H=(HAIR, 4.4), s=(SKIN_G, 5.2), S=(SKIN_G, 6.2), e=(HAIR, 1.2), m=(SKIN_G, 4.4), n=(SKIN_G, 4.0)))
    girl_stripes(T, gy + len(GIRL_HEAD) + 1, 0, 63, ry - 1)
    return T, cam


def scene(art, p=0):
    if art not in _ROOM:
        _ROOM[art] = room(art)
    T0, cam = _ROOM[art]
    T = T0.copy()
    fan(T, art, p)
    far = wall(T, cam, False)
    for k, q in sorted(enumerate(tiles_at(p)), key=lambda t: -t[1][1]):     # far ones first
        if k in shown(art, cam):
            loose_tile(T, cam, *q)
    F = Fine()
    for h in ('girl_l', 'girl_r'):
        arm(F, cam, h, p, SHOULDERS[art][h], far)
    F.lay(T)
    for h in ('girl_l', 'girl_r'):
        hand(T, cam, h, p, far)
    F = Fine()
    top, px = cup(F, cam)
    for h in ('gran', 'dad'):
        arm(F, cam, h, p, None, far)
    F.lay(T)
    for h in ('gran', 'dad'):
        hand(T, cam, h, p, far)
    wall(T, cam, True)
    steam(T, top, px, p, art)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'washing')


if __name__ == '__main__':
    if '--look' in sys.argv:
        from PIL import Image
        out = os.path.expanduser('~/.cache/pixoo-designs/mahjong/')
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
        print('luma f0', [round(float((r.astype(float) @ [0.299, 0.587, 0.114]).mean()), 1) for r in row])
        sys.exit(0)
    walls = {'wall': [(0, pk.shade(WALL, 1.8)), (63, pk.shade(WALL, 3.3))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=walls)
    pk.finish(problems, code)
