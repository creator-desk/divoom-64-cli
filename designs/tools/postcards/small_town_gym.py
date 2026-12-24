"""small-town-gym: a basketball lies on the rim and will not drop, whatever the bleachers stamp, until a single piece of popcorn lands on it; Iowa, for 7 February 2028, on a 64x64 LED panel.

The picture. A small, packed gym in the evening. Honey-coloured maple boards shine under yellow gym lamps; the painted wall is dusk blue. At the left stand wooden bleachers with people of all ages in jumpers, close behind the court. At the right hangs the hoop, near us and seen from a little above: a white backboard at a slant, a red rim, a white net. Under it are a green door with blue snow in its pane and a red popcorn machine, its glass box lit. In front lies the heap of winter coats, a blue parka on top, and a child sits in it with a paper tub of popcorn. Two players stand below the hoop and look up: red curls and a plum shirt, black hair and a teal shirt.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The ball lies on the rim. The two rows of the bleachers stamp in turn, four times; the ball rocks once and stays. But the stamping shakes the popcorn machine: the corn hops, the roof lifts, and one piece flies out. It lands on top of the ball. Nobody breathes. That is enough: the ball tips over the edge and goes through the net with its popcorn on top.

How the loop closes. The piece of popcorn falls into the child's tub. The ball drops on the soft coats, hops off them into the hands of the player in teal, who bends the knees and throws it up again; it comes down on the far side of the rim, rolls round it and lies still where it lay. The machine is full of popcorn, one piece more or less does not show.

The face. The hoop hangs lower and smaller, its board in the side column; four people sit in the upper row and one in the lower, and the wall above them is plain and dark for the clock and date in the light text pair. Nothing changes at x 10-54 above row 28.

Facts. The top of the rim is 3.05 m (10 feet) above the floor and 0.46 m across, the backboard 1.83 by 1.07 m, the ball about 0.24 m (Wikipedia, Backboard; an Ohio high school athletic association's page of court dimensions). Small gyms of the Midwest with wooden bleachers on three sides close to the court, a stage at one end and a floor of maple stood in many small towns (National Register nomination of the New Providence School Gymnasium in Hardin County, Iowa, 1935-36; Stadium Journey on the Pine Village gym in Indiana; Green & Main on the maple floor of the school gym in Cambria, Iowa).

Sizes. The hoop, in the art 11 px across the rim and so 24 px to the metre: the ball 6 px (true 5.8), the board 26 rows high (true 25.6) and 10 wide, seen at a slant (44 px if square on). On the face 9 px across, 20 px to the metre: the ball 5 (4.7), the board 22 rows (21). The players: 30 rows in the art and 25 on the face, about 17 and 14 px to the metre for someone of 1.75 m; they stand a little farther off than the hoop, and the floor under the hoop lies below the picture. The door 15 rows, 7 px to the metre, the popcorn machine 16.

Where it departs from them. The people on the bleachers are drawn about one and a half times too large for their distance, so that they have faces. All heads are larger than life. The hoop's near place would put its floor below the picture's edge, yet the ball drops on coats that lie in it. After a basket the other side would get the ball. A piece of popcorn is 2-3 px, some five times too large, and could hardly tip a ball that did not want to fall. There are no numbers, letters, marks or scoreboard anywhere, and the two shirt colours stand for no school.

Set here for the series: the ramps ia_gymwall, ia_ball, ia_popcorn; `hall`, `lamps`, `bleachers`, `spectator` with `FACES` and `CROWD`, `board`, `net`, `ball`, `corn`, `machine`, `heap` with `PARKA`, `lap`, `player` with `ARMS`, `child`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'small-town-gym'
FRAMES, SPEED = 48, 200
META = {"title": "Home Game", "category": "creative",
        "description": "A basketball lies on the rim in a packed little Iowa gym and will not drop. The wooden bleachers stamp in vain, until one piece of popcorn hops out of the machine by the door and lands on the ball. A child in the heap of coats is ready. "
                       "#basketball #iowa #pixelart"}
# the series' light text pair, for walls and skies in the dark
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'ia_gymfloor': pk.make_ramp(['#3A1E22', '#7A4526', '#B67838', '#DCA65A', '#F4D08E', '#FFF2D0']),
    'ia_gymwall': pk.make_ramp(['#161A3A', '#2C3860', '#4C5E88', '#8E8E94', '#D8C088', '#FFE9AC']),
    'ia_ball': pk.make_ramp(['#3C1628', '#8A3222', '#D85E22', '#F68E3A', '#FFC480', '#FFEDCC']),
    'ia_popcorn': pk.make_ramp(['#6A3A34', '#B8763A', '#EDB856', '#FBDD92', '#FFF2CC', '#FFFBEE']),
    'ia_ginger': pk.make_ramp(['#3C1A24', '#7C3626', '#C2642C', '#E8924A', '#F8CA90', '#FFF0D8']),
    'ia_silverhair': pk.make_ramp(['#34364E', '#5A5E74', '#878B9A', '#B0B4BC', '#D2D6D8', '#F2F2EC']),
    'ia_raspberry': pk.make_ramp(['#36103E', '#7A1C58', '#BC2C6C', '#E65C8E', '#F8A6BC', '#FFE6E2']),
    'ia_moonsnow': pk.make_ramp(['#0E1A44', '#20366E', '#3E5C98', '#7090BE', '#B0C0D4', '#F6EACE']),
    # ---- from Wisconsin (wi_*) and through it from earlier series, unchanged
    'ia_barnred': pk.make_ramp(['#2C0E24', '#641A2C', '#A82A30', '#D84C40', '#F28E74', '#FCD2BC']),
    'ia_iron': pk.make_ramp(['#1C1626', '#3C2A34', '#6A4238', '#9E6444', '#D09468', '#F6D2A2']),
    'ia_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'ia_darkwood': pk.make_ramp(['#1A1426', '#3A2A32', '#66483C', '#967050', '#C8A074', '#F0D6A8']),
    'ia_lamp': pk.make_ramp(['#44243C', '#8C4838', '#D48436', '#F8BA54', '#FFE092', '#FFF9DE']),
    'ia_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
    'ia_paint_blue': pk.make_ramp(['#121C4A', '#20407C', '#3A6CAE', '#6C9CC8', '#AACADC', '#ECF2E8']),
    'ia_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'ia_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'ia_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'ia_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'ia_wool': pk.make_ramp(['#2E2A3E', '#5A5058', '#8E7E74', '#BEAC94', '#E4D6BC', '#FCF6E4']),
    'ia_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'ia_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'ia_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'ia_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'ia_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'ia_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
})
# drawn in quarter steps
FINE = ('ia_gymwall', 'ia_moonsnow',)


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


def sky_steps(stops, rows):
    """The sky's step at each row, from (row, step) stops."""
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])


# ---- the plan of each version

# wall: the wall's steps by row; foot: the row where wall and floor meet; hoop: the rim's middle and row, its half width; board: columns and rows of the backboard
# seats: rows of the bleachers' seat boards; end: the bleachers' last column; players' columns and the row of their soles
PLAN = {
    True: dict(wall=[(0, 2.6), (8, 3.2), (24, 3.6), (46, 2.6)], foot=45, hoop=(47, 20, 5), board=(53, 62, -2, 23), seats=(21, 33), end=38, a=(1, 63), b=(24, 62), heap=(38, 50), kid=(54, 48), stand=(54, 30), door=(41, 51, 31),
              lamps=[(11, 0), (36, 0)]),
    False: dict(wall=[(0, 1.6), (12, 2.0), (25, 2.4), (34, 3.2), (52, 2.8)], foot=53, hoop=(48, 35, 4), board=(54, 62, 17, 38), seats=(44, 53), end=38, a=(0, 63), b=(24, 63), heap=(38, 51), kid=(54, 50), stand=(54, 39), door=(41, 50, 41),
                lamps=[(4, 0), (59, 0)]),
}


def at_pose(table, p):
    """The last entry at or before a pose."""
    return table[max(q for q in table if q <= p)]


def thick(a, b, ra, rb):
    """The pixels of a limb from a to b, half widths ra and rb."""
    (x0, y0), (x1, y1) = a, b
    dx, dy = x1 - x0, y1 - y0
    t = np.clip(((XX - x0) * dx + (YY - y0) * dy) / max(dx * dx + dy * dy, 1e-6), 0, 1)
    return np.hypot(XX - x0 - t * dx, YY - y0 - t * dy) <= ra + (rb - ra) * t


def edge(T, on, up, down):
    """Light along the upper edge of a shape and shade along its lower one, in runs, never a lone dot."""
    a, b = on & ~shifted(on, 0, 1), on & ~shifted(on, 0, -1)
    T.lift(a & (shifted(a, 1, 0) | shifted(a, -1, 0)), up)
    T.lift(b & (shifted(b, 1, 0) | shifted(b, -1, 0)), down)


# ---- the hall
def hall(T, art):
    """The painted wall under its lamps, the varnished floor with their light in it, and the door to the snow."""
    P = PLAN[art]
    st = sky_steps(P['wall'], YY)
    for x, y in P['lamps']:
        st = st + (3.6 if art else 2.6) * np.clip(1 - np.hypot((XX - x) / (13.0 if art else 8.0), (YY - y - 4) / (12.0 if art else 14.0)), 0, 1)
    T.put(YY < P['foot'], 'ia_gymwall', whole(st, 4))
    T.put(YY == P['foot'] - 1, 'ia_darkwood', 2.6)
    d = (YY - P['foot']) / (64.0 - P['foot'])
    floor = YY >= P['foot']
    st = 4.3 + .7 * d + .5 * (vn(XX / 9.0, YY * 1.7, 1.0, 5) - .5)
    for x, k in ((14, 1.3), (38, 1.6)):
        st = st + k * np.clip(1.15 - np.hypot((XX - x) / 9.0, (YY - P['foot'] - 9) / 8.0), 0, 1)
    T.put(floor, 'ia_gymfloor', whole(st, 2))
    for r in (3, 7, 12):                                                       # seams between the boards, broken
        T.lift(floor & (YY == P['foot'] + r) & (vn(XX / 7.0, YY, 1.0, 9) > .42), -.6)
    a, b, top = P['door']                                                      # a door with a pane, and the blue snow behind it
    T.put(box(a - 1, top - 1, b + 1, P['foot'] - 1), 'ia_darkwood', 4.4)
    T.put(box(a, top, b, P['foot'] - 1), 'ia_cloth_green', 2.6)
    T.put(box(a, top, a, P['foot'] - 1), 'ia_cloth_green', 1.8)
    T.put(box(a + 2, top + (3 if art else 2), b - 2, top + (8 if art else 6)), 'ia_moonsnow', 3.0)
    T.put(box(a + 2, top + (7 if art else 5), b - 2, top + (8 if art else 6)), 'ia_moonsnow', 6.2)
    T.put(box(a + 2, top + (7 if art else 5), a + 4, top + (7 if art else 5)), 'ia_moonsnow', 3.6)       # the drift slopes
    T.put(box(a + 1, P['foot'] - 4, b - 1, P['foot'] - 4), 'ia_steel', 6.0)    # the push bar and the kick plate
    T.put(box(a + 1, P['foot'] - 2, b, P['foot'] - 1), 'ia_steel', 3.0)


def lamps(T, art):
    for x, y in PLAN[art]['lamps']:
        T.put(box(x - 3, y, x + 3, y + 1), 'ia_steel', 2.4)
        T.put(box(x - 1, y, x + 1, y), 'ia_steel', 3.6)
        T.put(box(x - 3, y + 2, x + 3, y + 2), 'ia_lamp', 7.0)
        T.put(box(x - 2, y + 2, x + 2, y + 3), 'ia_lamp', 9.4)


def bleachers(T, art):
    """Wooden bleachers: seat boards with a lit edge, foot boards, planks in the shade between them; the end in steps."""
    P = PLAN[art]
    s0, s1 = P['seats']
    e, f = P['end'], P['foot'] + (1 if art else 4)
    for x1, y0, y1 in ((e - 4, s0 - 1, s1 - 1), (e, s1 - 1, f)):
        T.put(box(0, y0, x1, y1), 'ia_darkwood', 3.7)
        for y in range(y1 - 2, y0, -4):
            T.lift(box(0, y, x1, y), -.8)
    for s, x in ((s0, e - 4), (s1, e)):
        T.put(box(0, s, x, s), 'ia_gymfloor', 4.4)
        T.put(box(0, s + 1, x, s + 1), 'ia_gymfloor', 3.0)
    T.put(box(0, f - 1, e, f - 1), 'ia_gymfloor', 3.6)
    T.put(box(0, f, e, f), 'ia_gymfloor', 1.0)
    for x, y0, y1 in ((e - 4, s0 + 2, s1 - 1), (e, s1 + 2, f)):
        T.put(box(x, y0, x, y1), 'ia_gymfloor', 3.4)


# ---- the crowd: small heads in profile, 7 or 8 columns wide, everybody looking up to the right. h hair, H its light, s skin, S its shade, l lit, n nose, e eye, m mouth, c a cap, x a second colour
FACES = {
    'elder': ['..sss...', '.hssss..', '.hsssel.', '.hhSssn.', '..hSsm..', '..SSs...'],
    'puffs': ['.hh.....', 'hHhhhh..', 'hhhhhss.', '.xhSsel.', '..hSssn.', '...ssm..', '...SS...'],
    'long': ['..hhhh..', '.hHhhhh.', '.hhhsel.', '.hhSssn.', '.hhSsm..', '.hhSS...', '.hh.....'],
    'beard': ['..hhhh..', '.hHhhhh.', '.hhhsel.', '.hhSssn.', '..hhhm..', '..Shh...'],
    'hat': ['...x....', '..cccc..', '.cccccc.', '.xxxxxx.', '..hssel.', '..hSssn.', '...ssm..', '...SS...'],
    'bun': ['hh.hhh..', 'hhhHhhh.', '.hhhhss.', '..hssel.', '..hSssn.', '...ssm..', '...SS...'],
    'bob': ['..hhhh..', '.hHHhhh.', '.hhhhss.', '.hhhsel.', '.hhhssn.', '..hhsm..', '...SS...'],
    'cap': ['..cccc..', '.cccccc.', '.ccccccc', '.hhssel.', '..hSssn.', '...ssm..', '...SS...'],
}
# who sits where: face, skin, hair (ramp, step), coat (ramp, step), trousers, second colour, column by version (None: not there), row of seats
CROWD = [
    dict(face='elder', skin=6.6, hair=('ia_silverhair', 5.0), top=('ia_barnred', 3.8), legs=('ia_wool', 2.6), at={True: (0, 0), False: (0, 0)}, wait=0),
    dict(face='puffs', skin=2.9, hair=('ia_hair', .8), top=('ia_cloth_yellow', 4.4), legs=('ia_denim', 3.0), x=('ia_raspberry', 6.0), at={True: (9, 0), False: (9, 0)}, wait=2),
    dict(face='long', skin=7.4, hair=('ia_ginger', 3.0), top=('ia_paint_blue', 3.8), legs=('ia_cloth_plum', 2.4), at={True: (18, 0), False: (18, 0)}, wait=1),
    dict(face='beard', skin=5.4, hair=('ia_hair', 1.0), top=('ia_cloth_green', 4.0), legs=('ia_denim', 2.4), at={True: (27, 0), False: (27, 0)}, wait=1, up=1),
    dict(face='bun', skin=4.0, hair=('ia_silverhair', 6.6), top=('ia_wool', 5.8), legs=('ia_darkwood', 2.6), at={True: (4, 1), False: None}, wait=1),
    dict(face='hat', skin=6.2, hair=('ia_hair', 2.4), top=('ia_raspberry', 4.0), legs=('ia_denim', 3.2), c=('ia_cloth_teal', 4.4), x=('ia_wool', 7.0), at={True: (13, 1), False: (14, 1)}, wait=2),
    dict(face='bob', skin=6.8, hair=('ia_hair', .8), top=('ia_cloth_teal', 6.0), legs=('ia_cloth_plum', 2.4), at={True: (22, 1), False: None}, wait=3),
    dict(face='cap', skin=3.4, hair=('ia_hair', .8), top=('ia_denim', 4.6), legs=('ia_darkwood', 3.7), c=('ia_cloth_green', 4.4), at={True: (31, 1), False: None}, wait=0, up=1),
]


def spectator(T, art, who, dy, foot, arm, eye, mouth):
    """One on the bleachers, seated, the head turned to the hoop. dy: rows up (a stamp); foot: which boot is lifted (0 none, 1, 2); arm: 0 in the lap, 1 half up or both hands clasped, 2 up."""
    if who['at'][art] is None:
        return
    x, row = who['at'][art]
    seat = PLAN[art]['seats'][row]
    last = seat + (5 if art or not row else 3)                                 # the row of the soles
    name, v = who['legs']
    for i, dx in ((1, 1), (2, 5)):                                             # thighs, shins and boots
        up = 2 if foot == i else 0
        T.put(box(x + dx, seat - 1, x + dx + 2, last - 1 - up), name, v - .6 * (i == 1))
        T.put(box(x + dx, seat - 1, x + dx + 2, seat), name, v + .8)
        T.put(box(x + dx, last - 1 - up, x + dx + 2, last - up), 'ia_iron', 1.8 + 1.4 * (i == 2))
    y = seat - 1 - dy
    name, v = who['top']
    on = box(x + 1, y - 4, x + 7, y) | box(x + 2, y - 6, x + 6, y - 5) | box(x, y - 4, x + 8, y - 1) | box(x + 1, y - 5, x + 7, y - 5)
    T.put(on, name, v)
    T.lift(on & ~shifted(on, 1, 0), -1.0)
    T.lift(on & ~shifted(on, 0, 1), .8)
    T.lift((XX == x + 8) & on, -.5)
    sk = who['skin']
    ink = dict(h=who['hair'], H=(who['hair'][0], who['hair'][1] + 1.0), s=('ia_skin', sk), S=('ia_skin', sk - .7), l=('ia_skin', sk + .5), n=('ia_skin', sk + .7), m=('ia_skin', sk - 1.6), e=('ia_hair', 0), c=who.get('c', ('ia_wool', 5)), x=who.get('x', ('ia_wool', 6)))
    rows = [list(r) for r in FACES[who['face']]]
    k = next(j for j, r in enumerate(rows) if 'e' in r)
    i = rows[k].index('e')
    if eye == 'down':
        rows[k][i], rows[k + 1][i] = 's', 'e'
    if mouth:
        q = next(j for j, r in enumerate(rows) if 'm' in r)
        rows[q][rows[q].index('m') - 1] = 'm'
    T.sprite([''.join(r) for r in rows], x, y - 6, ink)
    if arm == 0:                                                               # hands in the lap
        T.put(box(x + 2, y - 1, x + 7, y), name, v + .5)
        T.lift(box(x + 2, y - 2, x + 6, y - 2), -.7)
        T.put(box(x + 4, y, x + 6, y), 'ia_skin', sk + .2)
    elif who.get('up'):                                                        # the front arm thrown up, where there is room for it
        h = (y - 4, y - 9)[arm - 1]
        T.put(thick((x + 7, y - 3), (x + 9.4, h + 1.4), 1.2, 1.0), name, v + .7)
        T.put(box(x + 9, h - 1, x + 10, h), 'ia_skin', sk + .4)
    else:                                                                      # hands clasped before the chest
        T.put(thick((x + 1.6, y - 1), (x + 4, y - 2.4), 1.0, .9) | thick((x + 7.4, y - 1), (x + 6, y - 2.4), 1.0, .9), name, v - 1.0)
        T.put(box(x + 4, y - 4, x + 6, y - 3), 'ia_skin', whole(sk + .6 - .7 * (XX - x - 4) - .5 * (YY == y - 3), 2))


# ---- hoop, net, board and ball
def board(T, art):
    """The backboard, white, seen at a slant, with its small painted frame and the bracket that holds the rim."""
    x0, x1, y0, y1 = PLAN[art]['board']
    slant = np.round(-.22 * (XX - x0))
    on = (XX >= x0) & (XX <= x1) & (YY >= y0 + 2 + slant) & (YY <= y1 + slant)
    T.put(on, 'ia_paint_cream', whole(5.4 - .05 * (YY - y0), 2))
    rim = on & ((XX == x0) | (XX == x1) | (YY == y0 + 2 + slant) | (YY == y1 + slant))
    T.put(rim, 'ia_steel', 4.6)
    x, r, w = PLAN[art]['hoop']
    a, b, c, d = x0 + 2, x0 + (7 if art else 6), r - (10 if art else 9), r - 3
    fr = box(a, c, b, d)
    T.put(fr & ~box(a + 1, c + 1, b - 1, d - 1), 'ia_ball', 4.0)
    T.put(box(x + w + 1, r, x0 + 1, r + 1), 'ia_cloth_red', 3.4)


def rim_back(T, art):
    x, r, w = PLAN[art]['hoop']
    T.put(box(x - w + 2, r - 1, x + w - 2, r - 1), 'ia_cloth_red', 3.0)


def rim_front(T, art):
    x, r, w = PLAN[art]['hoop']
    T.put(box(x - w, r, x - w + 1, r) | box(x + w - 1, r, x + w, r), 'ia_cloth_red', 4.6)
    T.put(box(x - w + 1, r + 1, x + w - 1, r + 1), 'ia_cloth_red', 5.4)


def net(T, art, how):
    """The net: threads that draw together toward the foot, the air between them a little paler than the wall. how: 0 hanging, 1 the ball is in it, 2 kicking up."""
    x, r, w = PLAN[art]['hoop']
    tall = (9 if art else 7) - 3 * (how == 2)
    for i in range(tall):
        t = i / (tall - 1.0)
        half = (w - .6) * (1 - (.36 if art else .3) * t) + (1.0 * np.sin(np.pi * t) if how == 1 else 0) + (.8 * t if how == 2 else 0)
        row = r + 2 + i
        inside = box(int(np.ceil(x - half - .5)), row, int(np.floor(x + half + .5)), row)
        T.put(inside & T.isa('ia_darkwood'), 'ia_cloth_green', 2.6)            # no frame behind the threads
        T.lift(inside & T.isa('ia_gymwall', 'ia_cloth_green'), .9)
        for q in ((-1, -.5, 0, .5, 1) if art else (-1, -.3, .3, 1)):
            T.dot(np.floor(x + q * half + .5), row, 'ia_paint_cream', 7.4 - 2.4 * (abs(q) in (.3, .5)) - .8 * t)


BALL = {True: ['.bbkb.', 'bBBbkb', 'bBbbkb', 'kbbbbk', 'dkkbbd', '.ddkd.'],
        False: ['.bkb.', 'bBbkb', 'bBbkb', 'kbbbd', '.kkd.']}
BINK = dict(b=('ia_ball', 5.6), B=('ia_ball', 7.4), k=('ia_ball', 1.6), d=('ia_ball', 4.2))


def ball(T, art, x, y, turn=0):
    """The ball, its middle at x, y; turn: quarter turns of the seams as it rolls. The light stays at the upper left."""
    rows = np.array([list(r) for r in BALL[art]])
    seam = np.rot90(rows == 'k', -turn)
    n = len(rows)
    flat = np.array([list(r) for r in (['.bbbb.', 'bBBbbb', 'bBBbbb', 'bbbbbd', 'dbbbdd', '.dddd.'] if art else ['.bbb.', 'bBBbb', 'bBbbb', 'bbbbd', '.ddd.'])])
    T.sprite([''.join(r) for r in np.where(seam & (flat != '.'), 'k', flat)], round(x - (n - 1) / 2.0), round(y + (n - 1) / 2.0), BINK)


def corn(T, x, y, big=True):
    T.sprite(['ww.', 'www', '.wy'] if big else ['ww', 'wy'], round(x - (1 if big else .5)), round(y + (1 if big else .5)), dict(w=('ia_popcorn', 9.4), y=('ia_popcorn', 6.0)))


# ---- the popcorn machine
def machine(T, art, hop, lid):
    """The popcorn machine: a red roof, a lit glass box with a heap of popcorn and the kettle, a red cupboard."""
    x, y = PLAN[art]['stand']
    w, n = 9, 16 if art else 14
    T.put(box(x + 1, y + 10, x + w - 1, y + n - 2), 'ia_cloth_red', 3.4)
    T.put(box(x + 1, y + 10, x + 1, y + n - 2), 'ia_cloth_red', 2.4)
    T.put(box(x + 1, y + n - 1, x + 2, y + n - 1) | box(x + w - 2, y + n - 1, x + w - 1, y + n - 1), 'ia_steel', 1.6)
    T.put(box(x, y + 9, x + w, y + 9), 'ia_paint_yellow', 5.4)
    T.put(box(x, y + 2, x + w, y + 8), 'ia_lamp', 6.4)
    T.put(box(x, y + 2, x, y + 8) | box(x + w, y + 2, x + w, y + 8), 'ia_cloth_red', 4.0)
    T.put(box(x + 4, y + 2, x + 7, y + 3), 'ia_steel', 4.0)                    # the kettle
    T.put(box(x + 4, y + 2, x + 6, y + 2), 'ia_steel', 6.4)
    top = (7, 6, 5, 6, 5, 6, 6, 7) if not hop else (5, 6, 4, 6, 4, 5, 6, 4)
    for i, h in enumerate(top):
        T.put(box(x + 1 + i, y + (h if not hop else max(h, 6)), x + 1 + i, y + 8), 'ia_popcorn', 8.0)
        T.dot(x + 1 + i, y + h, 'ia_popcorn', 9.6)
    for i, j in ((2, 8), (4, 7), (7, 8)):
        T.dot(x + i, y + j, 'ia_popcorn', 4.2)
    T.put(box(x, y + 1 - lid, x + w, y + 1 - lid), 'ia_cloth_red', 4.2)
    T.put(box(x + 1, y - lid, x + w - 1, y - lid), 'ia_cloth_red', 5.6)
    if lid:
        T.put(box(x + 1, y + 1, x + w - 1, y + 1), 'ia_lamp', 4.6)


# ---- the coats: winter coats thrown on a heap, each with a collar, a sleeve or a hood in sight
# the parka on top of the heap, on its side: the hood with a fur edge and a dark lining, the slanting zip, one sleeve hanging down in front
PARKA = ['.......bbbb..',
         '..ffbbbBBBbb.',
         '.ffkkbBBBBBbb',
         '.fkkkbbBBBBbb',
         '.ffkkbzbbbbbb',
         '..ffbzbdBBdbb',
         '..bbbzbdBBdbb',
         '.bbbbzbdBBdbb',
         '.bbbzbbdBBddb',
         '.bbbzbdBBd...',
         '......ccc....']
PINK = dict(b=('ia_paint_blue', 3.8), B=('ia_paint_blue', 5.4), d=('ia_paint_blue', 2.2), f=('ia_wool', 7.2), k=('ia_paint_blue', 2.6), c=('ia_wool', 7.6), z=('ia_steel', 6.6))


def heap(T, art, sag, swing=0):
    """The coats, thrown one over the other. sag: rows the yellow one gives way under the ball; swing: how far a sleeve swings."""
    x, y = PLAN[art]['heap']
    s = sag

    def coat(pts, name, v):
        on = poly([(x + a, y + b) for a, b in pts])
        T.put(on, name, v)
        edge(T, on, 1.0, -.8)
        T.lift(on & ~shifted(on, 1, 0), -.8)
        return on
    coat([(13, 9), (19, 10), (24, 9), (25, 0), (28, 0), (28, 16), (11, 16)], 'ia_denim', 2.6)
    wool = coat([(8, 8), (19, 8), (19, 16), (8, 16)], 'ia_cloth_green', 4.2)
    T.lift(wool & (np.mod(XX + YY, 4) == 0), -1.0)                              # a slanting weave
    coat([(-1, 12), (1, 8), (5, 6), (9, 7), (10, 16), (-2, 16)], 'ia_raspberry', 3.8)
    for a, b in ((1.4, 10.4), (2.4, 13)):                                      # its two pockets
        T.put(box(round(x + a + 1), round(y + b), round(x + a + 3), round(y + b)), 'ia_raspberry', 2.4)
    T.put(thick((x + 1, y + 11), (x - 2 - swing, y + 12.6), 1.5, 1.2), 'ia_raspberry', 5.0)          # a sleeve that trails on the floor, its cuff
    T.put(box(x - 4 - swing, y + 12, x - 4 - swing, y + 13), 'ia_wool', 7.4)
    T.sprite(PARKA, x + 1, y + 9 + s, PINK)


def lap(T, art):
    """The last coat, over the child's knees: whoever sits there sits in the heap, not behind it."""
    x, y = PLAN[art]['heap']
    f = 13 if art else 12
    on = poly([(x + 10, y + f + 1), (x + 13, y + f - .6), (x + 20, y + f - 1.4), (x + 27, y + f - 2), (x + 27, y + 16), (x + 9, y + 16)])
    T.put(on, 'ia_cloth_yellow', 4.0)
    edge(T, on, 1.2, 0)
    T.lift(on & (np.mod(XX - x, 5) == 1), -1.0)


# ---- the players and the child, drawn by hand looking right
def skin(v):
    return dict(s=('ia_skin', v), l=('ia_skin', v + .7), S=('ia_skin', v - .8), n=('ia_skin', v + 1.0), m=('ia_skin', v - 1.8), c=('ia_skin', v - .8), d=('ia_skin', v - 1.6), e=('ia_hair', 0))


AHEAD = ['....hhHh...',
         '..hhHHhhhh.',
         '.hHhhhhHhh.',
         '.hhhhhhsss.',
         '.hhhSsssel.',
         '..hhSsssss.',
         '..hSsssssln',
         '...Ssssss..',
         '....sssm...',
         '....SSs....']
AINK = dict(skin(6.8), h=('ia_ginger', 3.4), H=('ia_ginger', 4.8))
BHEAD = ['....hhhh...',
         '..hhHhhhh..',
         '.hhhhHhhhh.',
         'rrhhhhhsss.',
         'hhhhSsssel.',
         'hhhhSsssss.',
         'hhhSsssssln',
         'hh..ssssss.',
         'hh..Ssssm..',
         'hh...SSs...']
BINKH = dict(skin(3.2), h=('ia_hair', .8), H=('ia_hair', 2.4), r=('ia_paint_yellow', 6.4))
KHEAD = ['..xxxxxx..',
         '.xhhhhhhx.',
         '.xhhhhhhh.',
         'yyhhhhsss.',
         'yyhhSssel.',
         'yyhhsssssn',
         '..hhsssss.',
         '..hhsssm..',
         '....sss...']
KINK = dict(skin(5.0), h=('ia_hair', .9), x=('ia_cloth_teal', 5.4), y=('ia_cloth_teal', 6.4))


def head(T, rows, ink, x, y, eye='up', mood='flat', flip=False):
    """A head in profile. Eye: up (as drawn), on, down, shut; mood: flat, glad, open."""
    r = [list(q) for q in rows]
    k = next(j for j, q in enumerate(r) if 'e' in q)
    i = r[k].index('e')
    if eye in ('on', 'down'):
        r[k][i], r[k + 1][i] = 's', 'e'
    elif eye == 'shut':
        r[k][i], r[k + 1][i] = 's', 'd'
    q = next(j for j, w in enumerate(r) if 'm' in w)
    j = r[q].index('m')
    if mood == 'glad':
        r[q][j - 1], r[q - 1][j - 2] = 'm', 'c'
    elif mood == 'open':
        r[q][j - 1] = 'm'
    T.sprite([''.join(w) for w in r], x, y + len(r) - 1, ink, flip)


def limb(T, a, b, c, sleeve, arm, wide=1.6, hand=True):
    """A bare arm with a short sleeve: shoulder a, elbow b, wrist c. Returns where the hand is."""
    a, b, c = (np.array(q, float) for q in (a, b, c))
    low = thick(a, b, wide * .8, wide * .7) | thick(b, c, wide * .7, wide * .6)
    T.put(low, *arm)
    edge(T, low, .6, -.8)
    up = thick(a, a + (b - a) * .55, wide, wide)
    T.put(up, *sleeve)
    edge(T, up, .8, -1.0)
    d = (c - b) / max(1e-6, np.hypot(*(c - b)))
    q = c + d * 1.3
    if hand:
        on = thick(q - d * .4, q + d * .4, 1.2, 1.1)
        T.put(on, *arm)
        T.lift(on & ~shifted(on, 0, 1), .7)
    return q


SHIRT = {'a': ('ia_cloth_plum', 4.6), 'b': ('ia_cloth_teal', 4.2)}
SHORTS = {'a': ('ia_cloth_plum', 3.0), 'b': ('ia_cloth_teal', 2.4)}
SHOE = {'a': ('ia_wool', 7.4), 'b': ('ia_paint_yellow', 6.0)}
SKIN = {'a': 6.8, 'b': 3.2}
TALL = {True: 30, False: 25}


def player(T, art, who, x, f, how, eye, mood, dip=0, hop=0, held=None):
    """A player facing right: x the head's left column, f the row of the soles, dip: rows the body sinks as the knees bend, hop: rows off the floor."""
    f = f - hop
    b = f - TALL[art] + 1 + dip                                                # the top row of the head
    hem = b + 22 - (2 if not art else 0)                                       # the lower edge of the shorts
    sk = ('ia_skin', SKIN[who])
    kn = 1 if dip else 0
    for dx, dim, w in ((6, -1.0, 1), (2, 0, 0)):                               # far leg, near leg
        T.put(box(x + dx + kn, hem - 1, x + dx + 1 + kn, f - 2), sk[0], sk[1] + dim)
        T.put(box(x + dx, f - 3, x + dx + 1, f - 2), 'ia_cloth_white', 5.4 + dim)
        T.put(box(x + dx, f - 1, x + dx + 2, f) | box(x + dx, f, x + dx + 3, f), SHOE[who][0], SHOE[who][1] + 1.4 * dim)
    sh = poly([(x + 1.4, b + 16), (x + 9, b + 16), (x + 9.8 + kn, hem + 1), (x + 5.8, hem + 1), (x + 5.3, hem - 1), (x + 4.7, hem + 1), (x + .8 + kn, hem + 1)])
    T.put(sh, SHORTS[who][0], SHORTS[who][1])
    T.lift(sh & ~shifted(sh, 1, 0), -.8)
    arms(T, who, how, x, b, True)
    body = poly([(x + 1.4, b + 18), (x + 1.2, b + 12.5), (x + 3.4, b + 9.8), (x + 7.4, b + 9.8), (x + 9.2, b + 12), (x + 9.2, b + 18)])
    T.put(body, SHIRT[who][0], SHIRT[who][1])
    T.lift(body & ~shifted(body, 1, 0), -1.0)
    T.lift(body & ~shifted(body, -1, 0), .8)
    head(T, AHEAD if who == 'a' else BHEAD, AINK if who == 'a' else BINKH, x, b, eye, mood)
    if held:
        ball(T, art, *held)
    arms(T, who, how, x, b, False)


# what the arms do: elbow and wrist of the far and of the near arm, from the head's left column and top row
ARMS = {
    'hips': [((12.6, 15.4), (9.6, 17.4)), ((.2, 15.6), (2.8, 17.6))],
    'ready': [((11.4, 14.6), (13.4, 11.6)), ((8.4, 16.4), (12, 14.6))],
    'hold': [((11, 14.6), (13, 13)), ((8, 17), (11.6, 16.4))],
    'low': [((9.6, 16), (12, 17.6)), ((6.4, 17.2), (10, 19))],
    'up': [((12.4, 9.4), (14, 5)), ((11, 10.8), (13, 7))],
    'after': [((12.6, 8.4), (15.4, 4.4)), ((11.2, 10.4), (14.4, 7.6))],
    'pump': [((12.4, 14.4), (12.4, 12)), ((3.2, 16.6), (6.4, 17.6))],
}


def arms(T, who, how, x, b, far):
    e, w = ARMS[how][0 if far else 1]
    s = (x + 7.4, b + 12.2) if far else (x + 4.4, b + 12.4)
    v = SHIRT[who][1] + (-1.0 if far else .5)
    limb(T, s, (x + e[0], b + e[1]), (x + w[0], b + w[1]), (SHIRT[who][0], v), ('ia_skin', SKIN[who] + (-.6 if far else .2)), 1.5)
    if far and how == 'pump':                                                  # the fist
        X, Y = round(x + 12), round(b + 10)
        T.put(box(X - 1, Y - 1, X + 1, Y + 1), 'ia_skin', SKIN[who] + .3)
        T.put(box(X, Y + 1, X + 1, Y + 1), 'ia_skin', SKIN[who] - 1.2)


def child(T, art, eye, mood, tub):
    """The child in the heap of coats, looking up to the left, a paper tub of popcorn held out."""
    x, y = PLAN[art]['kid']
    T.put(poly([(x - 1, y + 16), (x - .4, y + 10), (x + 2, y + 8), (x + 7, y + 8), (x + 10, y + 11), (x + 10, y + 16)]), 'ia_cloth_plum', 5.4)
    head(T, KHEAD, KINK, x, y, eye, mood, True)
    tx, ty = x - 4, y + 8 - tub
    T.put(poly([(tx - 2, ty), (tx + 3, ty), (tx + 2.4, ty + 6), (tx - 1.4, ty + 6)]), 'ia_cloth_red', 4.6)
    T.put(box(tx, ty, tx, ty + 5), 'ia_paint_cream', 7.0)
    T.put(box(tx - 1, ty - 1, tx + 1, ty - 1) | box(tx - 2, ty, tx + 2, ty), 'ia_popcorn', 9.2)
    T.dot(tx + 1, ty, 'ia_popcorn', 5.0)
    limb(T, (x + 3, y + 10.6), (x + 1.2, y + 13), (x - 1.6, y + 12 - tub * .6), ('ia_cloth_plum', 6.2), ('ia_skin', 5.4), 1.3)


# ---- the tale by pose
STAMP = {0: 0, 3: 1, 4: 0, 5: 2, 6: 0, 7: 1, 8: 0, 9: 2, 10: 0}                # which row of the bleachers is off its seats: 1 the lower, 2 the upper
POP = {0: 0, 5: 1, 6: 0, 9: 1, 10: 0}                                          # the popcorn hops in the machine
LID = {0: 0, 9: 1, 11: 0}
# the ball's middle, counted from the rim's middle, and its seams' quarter turns; the numbers for the face stand second
BALL_AT = {0: ((-2, -2.5), (-2, -2), 0), 7: ((-1, -2.5), (-1, -2), 0), 8: ((-2, -2.5), (-2, -2), 0), 17: ((0, -1.5), (0, -1), 1), 18: ((0, 2.5), (0, 2), 1), 19: ((0, 6.5), (0, 5), 1), 20: ((-1, 16.5), (-1, 12), 1),
           21: ((-2, 28.5), (-2, 14.5), 2), 22: ((-6, 22.5), (-6, 11.5), 2), 23: 'hands', 28: ((-5, -7.5), (-5, -4), 3), 29: ((1, -7.5), (0, -4), 3), 30: ((2, -2.5), (2, -2), 0), 31: ((0, -1.5), (0, -1), 0)}
# the one piece of popcorn: its middle from the rim's middle
CORN_AT = {0: None, 10: ((9, 5), (9, 2)), 11: ((6, -8), (10, -7)), 12: ((2, -14), (8, -10)), 13: ((-1, -12), (1, -6)), 14: 'on', 20: ((1, 9), (1, 7)), 21: ((2, 20), (2, 13)), 22: 'tub', 23: None}
A_AT = {0: ('hips', 'up', 'flat'), 14: ('hips', 'up', 'open'), 20: ('hips', 'on', 'glad'), 21: ('pump', 'on', 'glad'), 25: ('hips', 'on', 'glad'), 28: ('hips', 'up', 'flat')}
B_AT = {0: ('ready', 'up', 'flat', 0), 14: ('ready', 'up', 'open', 0), 20: ('ready', 'on', 'glad', 0), 21: ('ready', 'down', 'glad', 0), 22: ('hold', 'on', 'glad', 0), 24: ('hold', 'up', 'flat', 0), 25: ('low', 'up', 'flat', 2), 27: ('up', 'up', 'flat', 0), 28: ('after', 'up', 'flat', 0),
        30: ('ready', 'up', 'flat', 0)}
K_AT = {0: ('up', 'flat', 0), 12: ('up', 'open', 0), 19: ('up', 'open', 0), 21: ('up', 'open', 1), 22: ('on', 'glad', 1), 23: ('on', 'glad', 0), 27: ('up', 'flat', 0)}
LEAP = 1
UP = [(20, 1), (21, 2), (26, 1), (27, 0)]                                      # an arm thrown up; the others clasp their hands and hop, each some poses later


def still(art):
    """Everything that never moves, painted once."""
    if art not in _STILL:
        T = Tones()
        hall(T, art)
        lamps(T, art)
        bleachers(T, art)
        board(T, art)
        _STILL[art] = T
    return _STILL[art].copy()


_STILL = {}


def crowd(T, art, p):
    up = at_pose(STAMP, p)
    for who in sorted((w for w in CROWD if w['at'][art]), key=lambda w: w['at'][art][1]):
        mine = up and up == 2 - who['at'][art][1]
        q = p - who['wait']
        arm = (max([(0, 0)] + [u for u in UP if u[0] <= q])[1] if who.get('up') else 1) if 20 <= q < 28 else 0
        joy = 21 <= q < 23
        spectator(T, art, who, LEAP if mine or joy else 0, (1 + (p // 4 + who['wait']) % 2) if mine else 0, arm, 'down' if 20 <= p < 24 else 'up', 14 <= p < 26)


def scene(p, art):
    p %= BEATS
    P = PLAN[art]
    T = still(art)
    machine(T, art, at_pose(POP, p), at_pose(LID, p))
    crowd(T, art, p)
    x, r, w = P['hoop']
    how, eye, mood, dip = at_pose(B_AT, p)
    at = at_pose(BALL_AT, p)
    if at == 'hands':
        e = ARMS[how][1][1]
        bx, by, turn = P['b'][0] + e[0] + 2.4, P['b'][1] - TALL[art] + 1 + dip + e[1] - (3.4 if how in ('up', 'after') else 1.6), 2
    else:
        bx, by, turn = x + at[0 if art else 1][0], r + at[0 if art else 1][1], at[2]
    inside = 18 <= p <= 19
    rim_back(T, art)
    if not inside:
        rim_front(T, art) if 30 <= p <= 31 else None
    if p < 20 or p >= 28:
        ball(T, art, bx, by, turn)
    net(T, art, 1 if p == 19 else 2 if p == 20 else 0)
    if not p == 31:
        rim_front(T, art)
    c = at_pose(CORN_AT, p)
    kid = at_pose(K_AT, p)
    if c == 'on':
        cx, cy = bx + (0 if art else .5), by - (4.5 if art else 3.5)
    elif c == 'tub':
        cx, cy = P['kid'][0] - 4, P['kid'][1] + 5
    elif c:
        cx, cy = x + c[0 if art else 1][0], r + c[0 if art else 1][1]
    if c and p < 20:
        corn(T, cx, cy, art)
    player(T, art, 'a', *P['a'], *at_pose(A_AT, p))
    heap(T, art, 2 if p == 21 else 1 if p == 22 else 0, 1 if at_pose(STAMP, p) == 1 else 0)
    if 20 <= p <= 22:
        ball(T, art, bx, by, turn)
    child(T, art, *kid)
    lap(T, art)
    if c and p >= 20:
        corn(T, cx, cy, art)
    hands = 23 <= p < 28
    player(T, art, 'b', *P['b'], how, eye, mood, dip, held=(bx, by, turn) if hands else None)
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'home game')


if __name__ == '__main__':
    skies = {'gym wall': [(y, pk.shade('ia_gymwall', s)) for y, s in PLAN[False]['wall'] if y < 26]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
