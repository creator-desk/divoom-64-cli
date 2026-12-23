"""brocken-steam: a small steam train climbing through snow-laden spruces high on the Brocken in the Harz, and a red fox stopped at the edge of the trees to watch it; Germany, on a 64x64 LED panel.

The picture. Late on a clear winter day in a cutting near the top of the mountain. The sun is low on the right: snow is cream and rose where it reaches, blue in the shade and deep blue down among the trunks. A dark
wood stands behind; in front of it rank on rank of spruces, their boughs pressed down by snow, dark green in the gaps. The track climbs to the left on a shelf cut across the slope. On it goes a stout little tank
engine, invented here (bottle green, a plum frame and cab roof, a brass dome and brass line), with three short coaches in cream and blue, lamps lit, somebody at most windows and one person in a red coat out on the
open platform behind the engine. The steam lies back over the roofs, gold along its back and blue below. The fox stands near us, one paw up and ears forward, its breath showing.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat: 32 poses). The train climbs past and is gone among the trees at the left; its steam thins between the tips. A big bough at the right lets go
its load, which comes down behind the fox and over its back. The fox ducks, shakes itself, looks back over its shoulder, and gold steam shows above the wood; then the next engine comes out of the trees and the
fox turns to it again.

How the loop closes. The train that comes in near the end is not the one that left but the next one up, drawn the same, 192 columns behind (160 on the face). Real trains are far further apart than ten seconds.
The wheels turn a whole number of times in a loop. The bare bough turns white again pixel by pixel while the next train passes, as if the steam froze on it: rime does form so, but in hours, not in seconds.

The wheels. The crank pin goes three eighths of a turn a pose while the train moves six columns (five on the face); a wheel five pixels across rolls about sixteen in a turn, so on the art version the rods keep step with the ground; on the face, with the same wheels, they turn a fifth too fast.

The face. Plain sky holds the clock and nothing changes at columns 10 to 54 above row 28; the wood dips to a saddle under it, the shelf is lower and flatter, and engine and coaches are drawn again, smaller.

Scale. The engine is 26 pixels long and 15 high to its chimney at some 3.5 to 4 pixels a metre: a small tank engine of about 7.7 m and 3.65 m, the size of the smallest that ran in these mountains, not of the big ones on the
Brocken trains today, which are about 12 m. The coaches, 22 pixels (17 on the face), are drawn at less than half the length of real ones of about 13 m, so that three of them pass in the time there is. The fox is 22 by 16 pixels,
some 20 pixels a metre, true at about five times nearer than the train. Rails are two pixel rows, far too thick, and the sleepers are left under the snow. The Brocken is 1141 m high and its station lies at 1125 m; the track is of metre
gauge. View, light, engine and coaches are invented; no line's colours, number or badge is shown.

New here: the ramps `de_bottle`, `de_cream`, `de_plume`; `spruce`, `bough`, `needles`, `train`, `wheel`, `steam`, `FOX`, `powder`, `far_plume`."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'brocken-steam'
FRAMES, SPEED = 48, 200
META = {"title": "Up the Brocken", "category": "nature",
        "description": "Low winter sun high in the Harz: a small green steam engine pulls its coaches up through spruces buried in snow, and a fox stops at the edge of the trees to watch it go. "
                       "#germany #steamtrain #pixelart"}
TEXT = ('#081640', '#4C0C2A')                                       # the series' dark text pair, for pale skies

pk.register_ramps({
    'de_day': pk.make_ramp(['#3A6090', '#6594BE', '#92B9D3', '#BBD2DA', '#E4DFCB', '#FFF2DA']),
    'de_snow': pk.make_ramp(['#33487A', '#5E7CAE', '#92AACE', '#C2CCDE', '#EEDFD8', '#FFF4E6']),
    'de_slate': pk.make_ramp(['#141A2E', '#2A3248', '#485268', '#727E90', '#A6AEB2', '#DEDCCC']),
    'de_spruce': pk.make_ramp(['#0A1A2A', '#142E3E', '#24484C', '#426654', '#789068', '#C0C498']),
    'de_iron': pk.make_ramp(['#0C1020', '#1E2434', '#363E4E', '#5A626C', '#8E9090', '#D0C8B4']),
    'de_steel': pk.make_ramp(['#182234', '#364458', '#5E6E80', '#8E9CA6', '#C0C6C4', '#F0ECDC']),
    'de_lamp': pk.make_ramp(['#3A2234', '#7E4434', '#C87C34', '#F8B44A', '#FFDC8C', '#FFF7DC']),
    'de_paint_yellow': pk.make_ramp(['#4E3038', '#966430', '#DA9C2C', '#FCCB46', '#FFE78C', '#FFF9D4']),
    'de_paint_blue': pk.make_ramp(['#121C46', '#1E3A78', '#3464AC', '#6494CC', '#A6C6E0', '#E8F0F0']),
    'de_fox': pk.make_ramp(['#26141E', '#602A26', '#A44C2A', '#D67C3E', '#F4B67A', '#FFEEDA']),
    'de_skin': pk.make_ramp(['#30162A', '#66342E', '#A05C3C', '#D69262', '#F6C29A', '#FFE8D2']),
    'de_hair': pk.make_ramp(['#120E16', '#2C1E22', '#563628', '#885A38', '#C0905C', '#ECD8B0']),
    'de_denim': pk.make_ramp(['#141C34', '#263654', '#42587C', '#6C84A0', '#A2B4C0', '#DEE4DE']),
    'de_cloth_red': pk.make_ramp(['#34122E', '#701A32', '#AC2A32', '#DA4E3E', '#F6906E', '#FFD8BE']),
    'de_cloth_yellow': pk.make_ramp(['#4C303A', '#926232', '#D49A30', '#F8C84C', '#FFE692', '#FFF8D6']),
    'de_cloth_green': pk.make_ramp(['#10262A', '#1C4A3A', '#306E44', '#5C9A54', '#A0C680', '#E4F0C8']),
    'de_cloth_teal': pk.make_ramp(['#0E2A48', '#125870', '#1C8C92', '#4EC0B4', '#A2E2CE', '#EAF8EA']),
    'de_cloth_navy': pk.make_ramp(['#0E1430', '#1C284E', '#344672', '#6076A0', '#9EB2CA', '#E4EAEC']),
    'de_cloth_plum': pk.make_ramp(['#22143E', '#482A66', '#76468C', '#A67CB6', '#D6B6D8', '#F6ECF0']),
    # added here: bottle green for an invented engine, and the coaches' cream
    'de_bottle': pk.make_ramp(['#07201F', '#0C3A33', '#15584A', '#2E8064', '#7CB48C', '#DCEAC4']),
    'de_cream': pk.make_ramp(['#4A4466', '#857A8C', '#BCA898', '#E4CDA2', '#FAEAC2', '#FFF8E4']),
    # steam in low sun: blue beneath (0-4), rose grey (5), gold on top (7-9)
    'de_plume': pk.make_ramp(['#3E5282', '#6880AA', '#9CA8C6', '#DCC4B8', '#FADDA4', '#FFF3D2']),
})
FINE = ('de_day', 'de_snow', 'de_plume')   # quarter steps


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


def _hash(ix, iy, seed):
    v = np.sin(np.asarray(ix, float) * 127.1 + np.asarray(iy, float) * 311.7 + seed * 74.7) * 43758.5453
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


def ease(t):
    t = np.clip(t, 0, 1)
    return t * t * (3 - 2 * t)


def colours(name, step):
    """The colour of a ramp at an array of steps."""
    t = np.array([rgb(c) for c in pk.paint_kit.RAMPS[name]], float)
    s = np.clip(step, 0, 9.9999)
    i = np.floor(s).astype(int)
    f = (s - i)[..., None]
    return t[i] * (1 - f) + t[i + 1] * f


def whole(step, per=1.0):
    """Round tones to whole steps (per: 2 for half steps, 4 for quarters), so that shapes stay crisp."""
    return np.round(step * per) / per


YY, XX = np.mgrid[0:N, 0:N].astype(float)


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour, so that light and shade follow each material's own ramp. A step of -1: nothing."""

    def __init__(self):
        self.step = np.full((N, N), -1.0)
        self.name = np.full((N, N), -1)
        self.names = []

    def index(self, name):
        if name not in self.names:
            self.names.append(name)
        return self.names.index(name)

    def put(self, on, name, step):
        """Paint the mask `on` with a ramp at a step (a number or an array)."""
        self.step[on] = np.broadcast_to(np.clip(step, 0, 10), (N, N))[on]
        self.name[on] = self.index(name)

    def dot(self, x, y, name, step):
        x, y = int(round(x)), int(round(y))
        if 0 <= x < N and 0 <= y < N:
            self.step[y, x], self.name[y, x] = min(10, max(0, step)), self.index(name)

    def sprite(self, rows, x0, foot, legend, flip=False):
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}. Returns its mask."""
        on = np.zeros((N, N), bool)
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in legend:
                    x, y = int(round(x0 + i)), int(round(foot - len(rows) + 1 + j))
                    self.dot(x, y, legend[ch][0], legend[ch][1])
                    if 0 <= x < N and 0 <= y < N:
                        on[y, x] = True
        return on

    def lift(self, on, by):
        """Raise what is painted under the mask `on` by `by` steps of its own ramp (a light falling on it, or a shadow when negative)."""
        m = on & (self.step >= 0)
        self.step[m] = np.clip(self.step + np.broadcast_to(by, (N, N)), 0, 10)[m]

    def lay(self, im):
        """Colour it over im."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]

    def copy(self):
        out = Tones()
        out.step, out.name, out.names = self.step.copy(), self.name.copy(), list(self.names)
        return out

    def isa(self, *names):
        return np.isin(self.name, [self.index(n) for n in names])


def poly(pts):
    """The pixels whose middles lie inside a polygon of (x, row) corners."""
    on = np.zeros((N, N), bool)
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi + 0.0 > YY + 0.5) != (yj + 0.0 > YY + 0.5)) & (XX + 0.5 < (xj - xi) * (YY + 0.5 - yi) / (yj - yi) + xi)
        j = i
    return on


def box(x0, y0, x1, y1):
    """The pixels from column x0 to x1 and row y0 to y1, all four included."""
    return (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)


def shifted(mask, dx, dy):
    """A mask moved by whole pixels (dx right, dy down), nothing wrapping round."""
    out = np.zeros_like(mask)
    h, w = mask.shape
    ys, xs = slice(max(0, dy), min(h, h + dy)), slice(max(0, dx), min(w, w + dx))
    yo, xo = slice(max(0, -dy), min(h, h - dy)), slice(max(0, -dx), min(w, w - dx))
    out[ys, xs] = mask[yo, xo]
    return out


def curve(pts, x):
    """A line through (x, row) points, straight between them (in any order of x)."""
    pts = sorted(pts)
    return np.interp(x, [p[0] for p in pts], [p[1] for p in pts])


def tidy(mask):
    """A shadow's mask without lone pixels and pinholes: a pixel with fewer than two of its four neighbours set goes, one with three or four set comes in."""
    m = mask.copy()
    for _ in range(2):
        n = shifted(m, 1, 0).astype(int) + shifted(m, -1, 0) + shifted(m, 0, 1) + shifted(m, 0, -1)
        m = (m & (n >= 2)) | (~m & (n >= 3))
    return m


# ---- the plan of each version

# line: the rail's row at (column, row) points; step: columns the train runs a pose; start: the column of the engine's buffers at pose 0
PLAN = {
    True: dict(line=[(-60, 8.0), (0, 29.6), (7, 32.0), (16, 34.2), (32, 37.0), (64, 41.4), (240, 60.0)], step=6, start=11, fox=(32, 62), fits=3.0,
               sky=[(0, 2.2), (8, 2.8), (16, 3.8), (26, 5.6)],
               crest=[(-2, 2), (8, 5), (16, 9), (26, 14), (36, 15), (46, 13), (56, 10), (66, 6)]),
    False: dict(line=[(-60, 26.0), (0, 41.0), (7, 42.4), (16, 43.6), (32, 45.3), (64, 48.0), (240, 62.0)], step=5, start=11, fox=(32, 62), fits=29.0,
                sky=[(0, 2.1), (4, 2.1), (14, 2.2), (26, 2.7), (31, 3.6)],
                crest=[(-2, 7), (3, 12), (7, 20), (11, 27), (20, 30), (32, 31), (44, 30), (52, 28), (55, 23.5), (58, 20.5), (62, 18.5), (66, 15)]),
}


def rail(art, x):
    """The rail's row at a column."""
    return curve(PLAN[art]['line'], x)


# ---- snow-laden spruces

def bough(T, x, y, w, side, droop, thick, sun=1.0):
    """One bough from the trunk at (x, y): `w` columns out to `side`, bent down by `droop` rows at its end under a cushion of snow `thick` rows deep, dark needles hanging out below. sun: 1 lit, 0 in shade."""
    face = side > 0
    for d in range(w + 1):
        u = d / max(w, 1)
        top = y + droop * u ** 1.6 + (0.9 if u > 0.86 else 0)
        t = max(1.0, thick * (1.0 - 0.62 * u ** 2.2))
        c = int(round(x + side * d))
        a = int(round(top))
        n = max(1, int(round(t)))
        ragged = 1 + int(_hash(c, a, 17) > 0.45) - int(u > 0.9)
        for j in range(ragged):
            T.dot(c, a + n + j, 'de_spruce', 2.8 if j == 0 and face else 1.6)
        for j in range(n):
            v = j / max(n - 1, 1)
            lit = (8.8 - 3.2 * v if face else 6.2 - 3.4 * v) if j or not face else 9.2
            dark = (3.6 if face else 2.9) - 1.5 * v
            T.dot(c, a + j, 'de_snow', dark + (lit - dark) * sun)


def spruce(T, x, foot, tiers, sun=1.0, lean=0.0, bow=0.0, bare=2, bald=(), full=False):
    """A spruce under snow. tiers, from the top: (rows down from the tip, columns left, droop left, columns right, droop right, thickness), all set by hand; lean: columns its top stands out of true;
    bow: how far the weight has bent the top over and down; bald: (tier, side) of boughs that have let go of their snow; full: no daylight through it."""
    H = tiers[-1][0] + bare
    def at(dy):
        t = 1 - dy / H
        return x + lean * t ** 2, foot - H + dy + bow * t ** 3
    for r in range(int(at(0)[1]) + 1, int(foot) + 1):
        c = at(max(0, r - (foot - H)))[0]
        T.dot(c, r, 'de_spruce', 1.2)
        T.dot(c + 1, r, 'de_spruce', 2.0)
    for r in range(2, tiers[-1][0] if full else 0):
        cx, cy = at(r)
        a, b = (np.interp(r, [t[0] for t in tiers], [t[q] for t in tiers]) for q in (1, 3))
        for c in range(int(cx - 0.8 * a), int(cx + 0.8 * b) + 1):
            T.dot(c, cy + 1, 'de_spruce', 1.4 + 1.0 * float(_hash(c, r, 19) > 0.7))
    for k in range(len(tiers) - 1, -1, -1):
        dy, wl, dl, wr, dr, th = tiers[k]
        cx, cy = at(dy)
        for d in range(-max(1, wl // 2), max(1, wr // 2) + 1):                         # the dark heart behind the cushions
            for j in range(3):
                T.dot(cx + d, cy + 1 + j, 'de_spruce', 1.4)
        for side, w, dr_, lower in ((-1, wl, dl, 1), (1, wr, dr, 0)):
            if (k, side) in bald:
                needles(T, cx, cy + lower, w, side, dr_ - 1)
            else:
                bough(T, cx, cy + lower, w, side, dr_, th, sun)


def needles(T, x, y, w, side, droop):
    """A bough that has let its snow go: dark green, sprung up a row."""
    for d in range(w + 1):
        u = d / max(w, 1)
        a = int(round(y + droop * u ** 1.6))
        for j in range(3 if u < 0.7 else 2):
            T.dot(x + side * d, a + j, 'de_spruce', (5.0, 3.0, 1.6)[j] if side > 0 else (3.8, 2.4, 1.4)[j])


MID = [(0, 1, 1, 1, 1, 2), (3, 2, 1, 3, 2, 3), (7, 4, 3, 3, 1, 3), (11, 4, 2, 5, 3, 4), (15, 6, 4, 5, 2, 3)]
LOW = [(0, 1, 0, 2, 2, 3), (4, 3, 2, 3, 1, 3), (7, 3, 1, 4, 3, 3), (11, 5, 3, 4, 2, 3)]
FAT = [(0, 2, 2, 2, 2, 3), (3, 3, 2, 4, 3, 4), (7, 5, 4, 4, 2, 4), (12, 5, 2, 7, 4, 4)]
WEE = [(0, 1, 1, 2, 2, 2), (2, 3, 2, 3, 2, 3), (6, 4, 2, 5, 3, 3)]


# ---- the train

# facing left, the last row is the plum running plate; under it come the wheels
ENGINE = {
    True: ['...cccc...................',
           '....kK....................',
           '....kK.........rrrrrrrrr..',
           '....kK...bB...RRRRRRRRRRR.',
           '..kkkKKHHbBYHHhGWNNGWWWG..',
           '..kKKKKhhbBYhhhGWmMGWWWGoo',
           '..kKKKKGGGGGGGGGOOOGWWWGoo',
           '.LkKKKKGhhhhhhhGGGGGGGGGGG',
           '.lkKKKKGGGGGGGgGGGGGGGGGGg',
           '..kKKKKbbbbbbbbbbbbbbbbbbg',
           'pPPPPPPPPPPPPPPPPPPPPPPPPP'],
    False: ['...cc...............',
            '....K.......rrrrrrr.',
            '....K..bB..RRRRRRRR.',
            '.kkkKKHbBYhGNNGWWG..',
            '.kKKKKhbBYhGmMGWWGoo',
            'LkKKKKGhhhhGOOGWWGoo',
            '.kKKKKGGGGGGGGGGGGGg',
            '.kKKKKbbbbbbbbbbbbbg',
            'pPPPPPPPPPPPPPPPPPPP'],
}
assert all(len(r) == len(q[0]) for q in ENGINE.values() for r in q)
AXLES = {True: (9, 15, 21), False: (6, 11, 16)}        # the wheels' middles, two rows under the plate
CHIMNEY = {True: 5.0, False: 4.0}
ENGINE_BREAKS = {True: {0: (), 1: (15,), 2: (7, 15), 3: (7, 15, 23), 4: (3, 7, 15, 23), 5: (3, 7, 11, 15, 23)}, False: {0: (), 1: (11,), 2: (6, 11), 3: (6, 11, 17), 4: (2, 6, 11, 17)}}
COACH = {
    True: ['..aaaaaaaaaaaaaaaaaa..',
           'AAAAAAAAAAAAAAAAAAAAAA',
           'teeD1111D2222D3333Deet',
           'teeC1111C2222C3333Ceet',
           'teeC1111C2222C3333Ceet',
           'teeC1111C2222C3333Ceet',
           'teeEEEEEEEEEEEEEEEEeet',
           'qqqUUUUUUUUUUUUUUUUqqq',
           'qffuuuuuuuuuuuuuuuuffq',
           'qffvvvvvvvvvvvvvvvvffq',
           'PPPPPPPPPPPPPPPPPPPPPP'],
    False: ['.aaaaaaaaaaaaaaa.',
            'AAAAAAAAAAAAAAAAA',
            'teD111D222D333Det',
            'teC111C222C333Cet',
            'teC111C222C333Cet',
            'teEEEEEEEEEEEEEet',
            'qqUUUUUUUUUUUUUqq',
            'qfuuuuuuuuuuuuufq',
            'PPPPPPPPPPPPPPPPP'],
}
BOGIES = {True: (5, 16), False: (4, 12)}
COACH_BREAKS = {True: {0: (), 1: (11,), 2: (8, 14), 3: (3, 11, 19), 4: (3, 8, 13, 19)}, False: {0: (), 1: (8,), 2: (6, 11), 3: (2, 8, 15), 4: (2, 6, 11, 15)}}
# who sits behind each window, coach by coach: (hair, skin, coat), or None for an empty seat
RIDERS = [[(2.2, 3.0, 'de_cloth_red'), None, (6.6, 7.8, 'de_cloth_green')],
          [(8.6, 6.8, 'de_cloth_teal'), None, (2.6, 4.8, 'de_cloth_yellow')],
          [None, (5.0, 7.6, 'de_cloth_plum'), None]]
# neighbouring tones of the train stay within about 20 L* of each other wherever they can, so that a whole train stepping six columns is no flash: windows and pillars differ in colour, not in lightness
INK = dict(k=('de_iron', 5.2), K=('de_iron', 4.2), c=('de_paint_yellow', 4.6), B=('de_paint_yellow', 5.0), b=('de_paint_yellow', 2.2), Y=('de_paint_yellow', 6.6), L=('de_lamp', 8.0), l=('de_paint_yellow', 3.6),
           H=('de_bottle', 6.4), h=('de_bottle', 5.4), G=('de_bottle', 4.4), g=('de_bottle', 3.0), W=('de_lamp', 5.0), o=('de_iron', 2.8), N=('de_cloth_navy', 3.4), m=('de_skin', 5.0), M=('de_skin', 3.8), O=('de_denim', 3.6),
           r=('de_cloth_plum', 5.0), R=('de_cloth_plum', 4.2), P=('de_cloth_plum', 3.4), p=('de_cloth_plum', 5.0),
           D=('de_cream', 3.8), C=('de_cream', 5.8), E=('de_cream', 4.2), e=('de_cream', 3.4), a=('de_slate', 5.6), A=('de_slate', 5.0), t=('de_slate', 5.0), q=('de_paint_blue', 4.6), f=('de_paint_blue', 2.8),
           U=('de_paint_blue', 5.4), u=('de_paint_blue', 4.0), v=('de_paint_blue', 3.2))
DARK = dict(K=('de_iron', 2.8), k=('de_iron', 4.4), b=('de_paint_yellow', 3.0), B=('de_paint_yellow', 5.4), Y=('de_paint_yellow', 7.0))      # the face's engine is smaller and may keep more contrast
CRANK = [(-1, 0), (1, 1), (0, -1), (-1, 1), (1, 0), (-1, -1), (0, 1), (1, -1)]          # the crank pin pose by pose: three eighths of a turn, the wheel rolling to the left


def offsets(art, x0, n, breaks):
    """The row of the rail under each of the n columns of a stiff carriage at column x0: it is tilted in one-row steps at places of its own, so that it keeps its shape as it runs."""
    a, b = float(rail(art, x0)), float(rail(art, x0 + n - 1))
    k = min(max(breaks), int(round(b - a)))
    base = int(round((a + b) / 2 - k / 2))
    return [base + sum(j >= q for q in breaks[k]) for j in range(n)]


def wheel(T, x, y):
    """A wheel five pixels across with its middle at (x, y): a worn steel tyre, its plum spokes in shade."""
    for dy in range(-2, 3):
        for dx in range(-2, 3):
            if abs(dx) == 2 and abs(dy) == 2:
                continue
            edge = max(abs(dx), abs(dy)) == 2
            T.dot(x + dx, y + dy, 'de_steel' if edge else 'de_cloth_plum', 4.0 if edge else 2.8)


def train(T, art, p, x0):
    """The engine with its buffers at column x0 and three coaches behind it. Returns the engine's rail rows."""
    H = len(ENGINE[art])
    rows = ENGINE[art]
    n = len(rows[0])
    off = offsets(art, x0, n, ENGINE_BREAKS[art])
    if x0 + n > -2 and x0 < N + 2:
        for j in range(1, n):                                   # the dark under the frame
            for r in (1, 2, 3, 4, 5):
                T.dot(x0 + j, off[j] - r, 'de_iron', 4.2)
        for c in AXLES[art]:
            wheel(T, x0 + c, off[c] - 3)
        T.put(box(x0 + 2, off[3] - 4, x0 + (4 if art else 3), off[3] - 2), 'de_cloth_plum', 3.6)       # the cylinder
        T.put(box(x0 + 2, off[3] - 4, x0 + (4 if art else 3), off[3] - 4), 'de_cloth_plum', 5.4)
        for i, row in enumerate(rows):
            for j, ch in enumerate(row):
                if ch in INK:
                    T.dot(x0 + j, off[j] - 6 - (H - 1 - i), *(INK if art or ch not in DARK else DARK)[ch])
        dx, dy = CRANK[p % 8]
        for j in range(AXLES[art][0], AXLES[art][-1] + 1):      # the coupling rod, bright steel, carried round by the crank pins
            T.dot(x0 + j + dx, off[min(max(j + dx, 0), n - 1)] - 3 + dy, 'de_steel', 6.0 if art else 7.4)
    x = x0 + n + 1
    for q, seats in enumerate(RIDERS):
        rows = COACH[art]
        n = len(rows[0])
        off = offsets(art, x, n, COACH_BREAKS[art])
        if x + n > -2 and x < N + 2:
            for r in range(3, len(rows) + 1):                   # the bellows between two carriages
                T.dot(x - 1, off[0] - r, 'de_slate', 3.6 if r > 5 else 2.4)
            for j in range(3, n - 3):
                T.dot(x + j, off[j] - 2, 'de_iron', 3.2)
            for c in BOGIES[art]:
                for e in (c - 1, c + 1):
                    T.put(box(x + e - 1, off[e] - 2, x + e, off[e] - 1), 'de_iron', 3.0)
                    T.dot(x + e, off[e] - 2, 'de_iron', 5.0)
            top = len(rows) + 2
            for i, row in enumerate(rows):
                for j, ch in enumerate(row):
                    if ch in '123':
                        T.dot(x + j, off[j] - top + i, *pane(art, seats[int(ch) - 1], j - row.index(ch), i - 2))
                    elif ch in INK:
                        T.dot(x + j, off[j] - top + i, *INK[ch])
            if q == 0:                                          # somebody stands on the open platform behind the engine
                T.sprite(STAND[art], x + (0 if art else 0), off[1] - 5 - (0 if art else 0), STAND_INK)
        x += n + 1


def pane(art, who, j, i):
    """What shows at column j, row i of a window: lamplight, and the head and shoulders of who sits there, looking out the way the train goes."""
    if who is None:
        return 'de_lamp', 4.2 if i == 0 else 5.6
    hair, skin, coat = who
    if art:
        rows = ['.hhh', '.sSh', '.SSh', '.ccc']
    else:
        rows = ['.hh', '.sh', '.cc']
    ch = rows[i][j]
    return {'.': ('de_lamp', 4.2 if i == 0 else 5.6), 'h': ('de_hair', hair), 's': ('de_skin', skin + 1.0), 'S': ('de_skin', skin), 'k': ('de_skin', skin - 0.4), 'c': (coat, 4.6)}[ch]


STAND = {True: ['.hh.', '.sS.', '.rr.', 'rrr.', '.rr.', '.jj.'], False: ['.h', '.s', '.r', '.r', '.j']}
STAND_INK = dict(h=('de_cloth_yellow', 6.0), s=('de_skin', 5.6), S=('de_skin', 4.6), r=('de_cloth_red', 5.0), j=('de_denim', 2.8))


# ---- the steam

def front(art, p):
    """The column of the engine's buffers at pose p, without wrapping: falling, to the left."""
    return PLAN[art]['start'] - PLAN[art]['step'] * p


def steam(im, art, p, hidden):
    """One long cloud over the line: every few columns the chimney leaves a billow, which swells, climbs a little, stands in the still cold air and thins away. Gold on top where the sun reaches it, blue
    beneath. The billows are melted into one body and shaded as one."""
    P = PLAN[art]
    gap, move = 2.0, P['step']
    lap = BEATS * move
    tall = len(ENGINE[art]) + 5.5
    body, old = np.zeros((N, N)), np.zeros((N, N))
    mouth = front(art, p) + CHIMNEY[art]
    life = 17.0
    per = int(lap / gap)
    for i in range(int(-6 / gap) - 6, int(N / gap) + 12):
        c = i * gap
        k = i % per
        a = ((c - mouth) % lap) / move                         # poses since the chimney was there
        if a > life:
            continue
        j = float(_hash(k, 0, 3))
        g = 1 - np.exp(-a / 2.0)
        r = ((1.7 if art else 1.8) + (3.8 if art else 2.1) * g) * (0.5 + 0.8 * j ** 1.4)
        up = tall + 0.4 + (2.8 if art else 0.0) * g * (1.0 * float(_hash(k, 2, 5)) + 0.05) - (0.0 if art else 0.9 * g + 0.07 * a)
        cx = c + 1.0 + 0.35 * a
        cy = float(rail(art, c)) - up
        q = 1 - ((XX - cx) / (r * 1.5)) ** 2 - ((YY - cy) / r) ** 2
        w = np.clip(q, 0, 1) * (1 - (a / life) ** 1.7)
        body += w
        old = np.maximum(old, np.where(w > 0.02, a, 0))
    n = vn(XX / 4.6 + 0.10 * np.sin(2 * np.pi * p / BEATS), YY / 3.0, 1.0, 61) - 0.5
    n2 = vn(XX / 2.0, YY / 1.7, 1.0, 62) - 0.5
    thin = np.clip(old / life, 0, 1)
    d = body * 1.5 - (0.10 + 0.42 * thin) + (0.6 * n + 0.3 * n2) * (0.35 + 0.9 * thin)
    a = np.clip(d * 1.3, 0, 1) * (1 - 0.45 * thin)
    a *= np.clip((YY - P['fits']) / 1.5 + 0.34, 0, 1) * (body > 0.06)
    on = a > 0.25
    top = np.where(on.any(0), on.argmax(0), N)[None, :]
    deep = np.where(on, np.clip((YY - top) / np.maximum(on.sum(0), 4)[None, :], 0, 1), 0)      # 0 along the cloud's back, 1 at its underside
    a = a * (1 - 0.72 * ease((deep - 0.42) / 0.5))                                             # which frays out over the roofs
    a = whole(a, 5)
    a[(a < 0.2) | hidden] = 0
    lit = 9.6 - (9.0 if art else 8.0) * deep + 2.4 * n + 0.8 * n2 - 4.6 * thin
    c = colours('de_plume', whole(np.clip(np.maximum(lit, 2.4 + 1.8 * n + 0.8 * n2), 1.6, 9.2), 2))
    im[:] = im * (1 - a[..., None]) + c * a[..., None]


# ---- the fox: O coat, o lit coat, D shaded coat, W white, w white in shade, k black stockings and ears, n nose, e eye

HEAD = ['....k..k..............',
        '...kO.kO..............',
        '...OOOOo..............',
        '..OOOOOOo.............',
        '..eOOOOOo.............',
        'nOOWOOOOoo............',
        '.WWWWOOOOOooooooo.....']
TRUNK = ['...WWWOOOOOOOOOOOo....',
         '....WWOOOOOOOOOOOOo...',
         '....WDOOOOOOOOOOOOoo..']
UP = ['...DDDDDDwwwwDOOOOoTT.',
      '..kk.OD......DDOODDTTT',
      '..k..kD......DDOD.DTTT',
      '.....kk......k.kk.DTTT',
      '.....kk......k.kk..WWT',
      '....kkk.....kk.kk..WW.']
DOWN = ['....DDDDDwwwwDOOOOoTT.',
        '....DOD......DDOODDTTT',
        '....DkD......DDOD.DTTT',
        '....kkk......k.kk.DTTT',
        '....k.k......k.kk..WWT',
        '...kk.k.....kk.kk..WW.']
FOX = {
    'watch': HEAD + TRUNK + UP,
    'stand': HEAD + TRUNK + DOWN,
    # snow lands on it: down on its elbows, ears flat
    'duck': ['......................',
             '......................',
             '......................',
             '......................',
             '...OOOkk..............',
             '..OOOOOOkk............',
             '..eOOOOOOoooooo.......',
             'nOOWOOOOOOOOOOOoo.....',
             '.WWWWOOOOOOOOOOOOo....',
             '...WWWOOOOOOOOOOOoo...',
             '...DDWDDOOOOOOOOOOoTT.',
             '...DDDDDDwwwDDOOODDTTT',
             '...kkDkD....DDDOD.DTTT',
             '..kk.kk......kkkk.DTTT',
             '..kkkkk.....kk.kk..WWT',
             '...............kk..WW.'],
    # shaking itself out, every hair on end: two twists
    'shake': ['......................',
              '..kk..k...............',
              '..OOkOOk..............',
              '..OOOOOO..............',
              '.OOOOOOOo.............',
              '..eOOOOOoo.oo.........',
              'nOOWOOOOOooOOooo......',
              '..WWWOOOOOOOOOOOooo...',
              '..WWWWOOOOOOOOOOOOo...',
              '...W.WOOOOOOOOOOOOoTT.',
              '...DDDDDwDwwwDOOOOTTTT',
              '....DOD......DDOODTTTT',
              '....DkD......DDOD..WWT',
              '....kkk......k.kk..W..',
              '....k.k......k.kk.....',
              '...kk.k.....kk.kk.....'],
    'shook': ['......................',
              '....k..kk.............',
              '....kOOkO.............',
              '...OOOOOO.............',
              '...OOOOOOo............',
              '...OeOOOOoo..oo.......',
              '.nOOWWOOOooooOOoo.....',
              '..WWWWOOOOOOOOOOOo....',
              '...WWWOOOOOOOOOOOOo...',
              '....W.DOOOOOOOOOOOoo..',
              '....DDDDDwwDwDOOOOo...',
              '....DOD......DDOODDTT.',
              '....DkD......DDOD.TTTT',
              '....kkk......k.kk.TTTT',
              '....k.k......k.kk..TWW',
              '...kk.k.....kk.kk...W.'],
    # looking back over its shoulder, down the line
    'back': ['....k..k..............',
             '....Ok.Ok.............',
             '...OOOOOo.............',
             '...OOOOOOo............',
             '...OOOOOeo............',
             '...DOOOWOOOn..........',
             '...DDOOWWWWoooooo.....'] + TRUNK + DOWN,
}
STORY = ['watch'] * 8 + ['stand'] * 11 + ['duck'] * 2 + ['shake', 'shook', 'shake', 'shook'] + ['stand'] + ['back'] * 3 + ['stand'] + ['watch'] * 2
FOX_INK = dict(O=('de_fox', 6.0), o=('de_fox', 7.2), D=('de_fox', 4.2), W=('de_fox', 9.6), w=('de_fox', 8.4), k=('de_fox', 0.6), n=('de_iron', 0.4), e=('de_iron', 0.2), T=('de_fox', 5.2))


# ---- the scene

# the drifts' crests: points, first and last column, step of the snow where the sun strikes it
SWELLS = {
    True: [([(4, 43), (14, 46), (24, 45.4), (32, 47), (44, 51)], 5, 40, 7.2, 3.4), ([(10, 60), (20, 56.6), (28, 56), (40, 58), (50, 60)], 12, 50, 6.4, 3.0)],
    False: [([(4, 51), (14, 54), (24, 53.4), (34, 56), (44, 58)], 6, 40, 6.8, 3.0), ([(12, 63), (22, 60), (30, 60), (40, 62)], 14, 44, 5.6, 2.4)],
}
# trees of each version: (column, rows below the rail at that column, tiers, sun, lean, bow)
WOOD = {
    True: [(12, -10, LOW, .15, 1, 0), (36, -10, LOW, .15, 0, 0), (55, -9, MID, .25, 0, 0), (3, -5, MID, .3, 0, 0), (20, -6, MID, .8, -2, 1), (29, -6, FAT, .6, 4, 3), (44, -5, MID, .8, 1, 0)],
    False: [(13, -6, WEE, .15, 1, 0), (36, -6, WEE, .15, 0, 0), (3, -5, MID, .3, 0, 0), (20, -5, LOW, .8, -1, 1), (29, -5, WEE, .6, 3, 2), (43, -5, LOW, .8, 1, 0), (52, -5, WEE, .4, 0, 0)],
}
NEAR = [(0, 1, 1, 2, 2, 3), (4, 3, 3, 4, 3, 3), (8, 6, 4, 5, 2, 4), (14, 6, 3, 8, 4, 5), (20, 11, 6, 8, 4, 5), (29, 8, 3, 11, 5, 6)]
YOUNG = [(0, 1, 1, 2, 3, 3), (3, 3, 2, 4, 4, 3), (7, 4, 2, 6, 4, 4), (12, 7, 4, 6, 2, 4)]
SHED = 4                                 # the tier of the near spruce whose left bough lets go


def ground(T, art):
    """Everything that stands still behind the train: sky, the dark wood, the cutting's bank of snow, the shelf with its rail, and the drifts below."""
    P = PLAN[art]
    T.put(YY < N, 'de_day', whole(np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']]), 4))
    crest = np.round(curve(P['crest'], XX) + 2.4 * (vn(XX, 0 * XX, 2.2, 5) - 0.5))
    r = np.round(rail(art, XX))
    T.put((YY >= crest) & (YY < r), 'de_spruce', whole(2.2 + 1.6 * (vn(XX / 1.4, YY / 2.2, 1.0, 8) - 0.5), 2))
    lip = np.round(rail(art, XX) - 5.5 + 2.4 * (vn(XX, 0 * XX, 5.0, 21) - 0.5))
    T.put((YY >= lip) & (YY < r), 'de_snow', whole(1.9 + 0.8 * vn(XX / 5, YY / 2, 1.0, 9) - 0.2 * (YY - lip), 4))
    for x, d, k, s, lean, bow in WOOD[art]:
        spruce(T, x, round(float(rail(art, x))) + d + 1, k, s, lean, bow)
    T.put((YY == lip) & (vn(XX, 0 * XX, 4.0, 33) > 0.35), 'de_snow', 5.4)
    # low down among the trunks the sun does not reach: the loads there are deep blue, so that the train stands out from them
    low = np.clip((YY - rail(art, XX) + (19 if art else 17)) / 7.0, 0, 1) * (YY < r)
    T.lift(T.isa('de_snow') & (YY < r), -(np.maximum(T.step - 1.0, 0) * 0.90) * low)
    # the drifts: blue in the wood's shadow, a few long soft swells whose crests catch the low sun
    d = YY - rail(art, XX)
    T.put(YY >= r, 'de_snow', whole(1.3 + 0.9 * vn(XX / 14, YY / 5, 1.0, 3), 4))
    for pts, a, b, s, deep in SWELLS[art]:
        c = np.round(curve(pts, XX) + 1.6 * (vn(XX, 0 * XX, 4.0, len(pts) + a) - 0.5))
        u = ease(np.minimum((XX - a) / 9.0, (b - XX) / 9.0)) * (0.75 + 0.5 * vn(XX, 0 * XX, 3.5, a + 2))      # each crest fades out at both ends
        far = deep * (0.6 + 0.8 * vn(XX, 0 * XX, 6.0, a + 5))
        on = (YY >= c) & (YY < c + far + 2) & (d > 5) & (u > 0.12)
        T.put(on, 'de_snow', whole(1.7 + (s - 1.7) * u * np.clip(1 - (YY - c) / far, 0, 1), 4))
    T.put(YY == r, 'de_iron', whole(3.0 + 1.6 * (vn(XX, 0 * XX, 4.0, 51) > 0.6), 2))        # the near rail, and the far one drifted over in places
    T.put((YY == r - 2) & (vn(XX, 0 * XX, 3.0, 52) > 0.3), 'de_iron', 4.4)
    T.put(YY == r - 1, 'de_snow', 0.6)
    T.put(YY == r + 1, 'de_snow', 4.0)
    edge = np.round(rail(art, XX) + 1.6 + 1.2 * (vn(XX, 0 * XX, 6.0, 12) - 0.5))
    deep = 1.6 + 2.6 * vn(XX, 0 * XX, 5.0, 14)
    T.put((YY >= edge + (edge <= r)) & (YY < edge + deep) & (YY > r), 'de_snow', whole(8.6 - 0.9 * (YY - edge) - 3.4 * ease((vn((XX + 1.5 * d) / 6.0, 0 * XX, 1.0, 71) - 0.52) / 0.16), 2))
    T.put((YY >= edge + deep) & (YY < edge + deep + 1), 'de_snow', 5.0)


def near_wood(art, p):
    """The two spruces nearest us, one at each side, and a young one bent over under its load. The left bough of the right-hand one lets go of its snow at pose DROP and whitens again, a few pixels at a time,
    while the next train's steam freezes on it."""
    out = []
    for bald in ((), ((SHED, -1),)):
        F = Tones()
        foot = 50 if art else 54
        spruce(F, -2, foot - 1, NEAR, .45, 2, 0, full=True)
        spruce(F, 9 if art else 8, 64, YOUNG, .75, 3 if art else 2, 2, bare=1)
        spruce(F, 62, foot, NEAR, 1.0, -1, 0, bald=bald, full=True)
        out.append(F)
    full, bare = out
    if DROP <= p < BEATS:
        since = p - DROP
        grown = 0.0 if since < 4 else 0.10 * (since - 4)
    else:
        grown = 0.10 * (p + BEATS - DROP - 4) if p < DROP - 4 else 1.0
    if grown < 1:
        late = 0.25 * vn(XX, YY, 2.0, 77) + 0.75 * np.clip((60 - XX) / 11.0, 0, 1) > min(grown, 0.999) * 1.02
        swap = late & ((full.step != bare.step) | (full.name != bare.name))
        spare = full.copy()
        for i, n in enumerate(bare.names):
            spare.put(swap & (bare.name == i), n, bare.step)
        gone = swap & (bare.step < 0)
        spare.step[gone], spare.name[gone] = -1, -1
        return spare
    return full


DROP = 18


def powder(im, art, p):
    """The load comes down: clods and a veil of fine snow, on the fox's back and round its feet, gone again four poses later."""
    q = p - DROP
    if not 0 <= q <= 4:
        return
    top, low = (39 if art else 43), 62
    # clods and puffs of unlike size: column, row, half width, half height; and how thick the veil is
    puffs, w = [([(55, top + 2, 4.5, 2.4), (59, top + 1, 2.5, 1.8), (51, top + 5, 1.6, 1.8)], 1.0),
                ([(55, top + 9, 5.0, 6.5)], 0.9),
                ([(50, low - 6, 3.4, 2.6), (55, low - 3, 4.6, 3.0), (60, low - 2, 3.4, 2.2)], 0.8),
                ([(51, low - 3, 4.4, 2.4), (58, low - 2, 5.4, 2.2)], 0.55),
                ([(55, low - 1, 8.0, 1.8)], 0.4)][q]
    f = np.zeros((N, N))
    for x, y, rx, ry in puffs:
        f = np.maximum(f, 1.25 - np.hypot((XX - x) / rx, (YY - y) / ry))
    if q == 1:                                                  # in the air it is a ragged fall, every column of it at its own height
        tip = np.array([(5, 7, 10, 9, 13, 14, 12, 14, 10, 8, 5)[min(max(x - 50, 0), 10)] for x in range(N)])[None, :]
        head = np.array([(3, 1, 3, 4, 2, 5, 3, 1, 2, 0, 1)[min(max(x - 50, 0), 10)] for x in range(N)])[None, :]
        r = YY - top
        f = np.where((XX >= 50) & (XX <= 60) & (r >= head) & (r <= tip), 0.25 + 0.75 * (r - head) / np.maximum(tip - head, 1), 0)
    n = vn(XX, YY, 2.0, 81 + q)
    a = whole(np.clip(f * 2.2 + 0.7 * (n - 0.5), 0, 1) * w * (f > 0.05), 5)
    a[a < 0.2] = 0
    c = colours('de_snow', whole(np.clip(5.6 + 2.4 * f + 1.6 * (n - 0.5) - 1.2 * (q > 2), 0, 9), 2))
    im[:] = im * (1 - a[..., None]) + c * a[..., None]


def far_plume(im, art, p):
    """The next engine is still down in the trees, coming round the bend: its steam climbs over the wood's crest, further to the right each pose, and thins."""
    P = PLAN[art]
    body, old = np.zeros((N, N)), np.zeros((N, N))
    for k in range(11):
        born = 18.5 + 0.55 * k
        a = p - born
        if not 0 <= a < 6.5:
            continue
        x = (43 if art else 58) + (2.1 if art else 0.7) * k - 0.35 * a * (1 if art else 0.3)
        g = 1 - np.exp(-a / 2.0)
        r = (1.4 + (2.6 if art else 1.9) * g) * (0.6 + 0.7 * float(_hash(k, 3, 6)))
        y = float(curve(P['crest'], x)) + 0.5 - (2.2 if art else 1.5) * g
        q = 1 - ((XX - x) / (1.4 * r)) ** 2 - ((YY - y) / r) ** 2
        body += np.clip(q, 0, 1) * (1 - (a / 6.5) ** 1.6)
        old = np.maximum(old, np.where(q > 0, a / 6.5, 0))
    n = vn(XX / 3.0, YY / 2.0, 1.0, 64) - 0.5
    a = np.clip((body * 1.6 - 0.2 + 0.8 * n) * 2, 0, 1) * (1 - 0.5 * old)
    if not art:
        a = a * np.clip(np.maximum((YY - 28.0) / 1.5, (XX - 54.0) / 2.0), 0, 1)
    a = whole(a, 5)
    a[(a < 0.3) | (body < 0.06) | (YY >= np.round(curve(P['crest'], XX) + 2.4 * (vn(XX, 0 * XX, 2.2, 5) - 0.5)))] = 0
    over = shifted(body, 0, 1) + shifted(body, 0, 2) + shifted(body, 0, 3)
    c = colours('de_plume', whole(np.clip(9.0 - 1.1 * np.clip(over, 0, 3) + 1.4 * n - 2.5 * (1 - a), 2.4, 9.2), 2))
    im[:] = im * (1 - a[..., None]) + c * a[..., None]


def breath(im, art, p):
    """The fox's breath: a small wisp that leaves its nose, drifts off and is gone, once in four poses while it stands."""
    if STORY[p] not in ('watch', 'stand'):
        return
    fx, fy = PLAN[art]['fox'][0], PLAN[art]['fox'][1] - 10
    for dx, dy, w in (((-2, 0, .5), (-1, 0, .35)), ((-3, -1, .6), (-4, -1, .45), (-2, 0, .35), (-3, 0, .3)), ((-5, -2, .35), (-4, -2, .3), (-5, -1, .25)), ())[p % 4]:
        x, y = fx + dx, fy + dy
        im[y, x] = im[y, x] * (1 - w) + colours('de_snow', np.array(7.0)) * w


def scene(art, p=0):
    P = PLAN[art]
    T = Tones()
    ground(T, art)
    out = np.zeros((N, N, 3))
    T.lay(out)
    far_plume(out, art, p)
    V = Tones()
    train(V, art, p, front(art, p))
    train(V, art, p, front(art, p) + BEATS * P['step'])
    V.lay(out)
    F = near_wood(art, p)
    steam(out, art, p, F.step >= 0)
    F.sprite(FOX[STORY[p]], *P['fox'], FOX_INK)
    F.lay(out)
    if DROP < p <= DROP + 5:                                    # the snow it caught on its back, until it is shaken off
        for dx, dy in ((9, 8), (10, 8), (11, 8), (13, 9), (14, 9), (15, 9), (10, 7), (14, 8)) if p < DROP + 3 else ((12, 7), (15, 6), (9, 4)) if p == DROP + 3 else ((7, 3), (17, 5)):
            x, y = P['fox'][0] + dx, P['fox'][1] - 15 + dy
            out[y, x] = colours('de_snow', np.array(7.6 if dy > 7 else 8.4))
    powder(out, art, p)
    breath(out, art, p)
    return out


def frame_at(p, art):
    return scene(art, p)


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'line')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('de_day', i / 10))) for t in TEXT for i in range(20, 101)) >= 4.55
    skies = {'high winter sky': [(y, pk.shade('de_day', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
