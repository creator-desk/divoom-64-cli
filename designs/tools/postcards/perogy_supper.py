"""perogy-supper: a community hall kitchen in full swing on a summer evening, for the Manitoba series on a 64x64 LED panel.

The picture. Near us, in a wide black cast-iron pan, six plump perogies fry golden among brown onions round a pat of butter. Each is a half-moon of 12 to 13 px: a smooth belly, a dark crease, a thin rim and crimps of 1 px along its
round edge, each at an angle of its own. Beside the pan stands a tall steel pot at a rolling boil with pale perogies bobbing in it, and a bowl of sour cream with dill. Behind runs a floured wooden table with a steel tray of fresh perogies
in two rows, a rolling pin, a heap of flour and a red bowl of boiled ones. Three cooks work at it: a grandmother with silver hair, a girl with a black ponytail and a tall man with a beard, in everyday clothes and plain aprons. The room has
a cream wall over mint boards, a lamp, a shelf of jars and a hatch to a deep blue evening over a field of canola. There is no writing anywhere.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat, so 32 poses). A wooden turner slides in and flips one perogy: it turns right over in the air and lands golden side up. The man takes the last perogy of the
back row from the tray and drops it into the pot; the girl pinches hers shut and sets it in the empty place, so the row is whole again. He lifts a boiled one out on a slotted spoon and lays it behind the heap in the red bowl, and another bobs
up in its place. The grandmother tosses a pinch of flour, the butter has melted, and the turner brings a new pat.

The face. The wall behind the clock is even mint and the lamp, the shelf and the hatch stand in the side columns; table, tray, pot and pan lie lower, and the tall cook is drawn with four rows fewer. Nothing at x 10-54 above row 28 changes.

How it is made. `perogy` draws one at any size and angle on the pixel grid: belly and rim from its own measures, then the crimps one by one, from the middle of the round edge outward, so that no two touch. `strand` lays a curl of onion,
`butter` and `turner` the pat and its wooden blade, `pan` and `pot` the vessels. `cook` is a fixed drawing from head to table and `arm` adds each arm from shoulder, elbow and hand, so a hand is always on what it holds. `steam` and `puff` move
each pixel toward a pale tint of its own colour, so nothing turns grey. PLAN holds both layouts; `girl`, `left_hand`, `right_hand`, `up_float`, AIR and `frying` hold the story by pose."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'perogy-supper'
FRAMES, SPEED = 48, 200
META = {"title": "Perogy Supper", "category": "creative",
        "description": "Perogies fry golden with onions and butter in a cast-iron pan while a pot boils and three cooks fill the trays in a Manitoba hall kitchen. #manitoba #perogies #pixelart"}
# the series' dark pair, for pale grounds (canola_horizon.py): a clock in storm blue and a date in deep berry
TEXT = ('#101E5A', '#5C0E34')
TEXT_MIN_LUMA = 0.315

pk.register_ramps({
    # the series' ramps (canola_horizon.py)
    'mb_canola': pk.make_ramp(['#9A4420', '#DC7C16', '#F8AC10', '#FFCE12', '#FFE63C', '#FFF8A4']),
    'mb_storm': pk.make_ramp(['#0C1848', '#18306E', '#284C94', '#4470B4', '#78A0D0', '#BCD4E8']),
    'mb_evening': pk.make_ramp(['#3C66C4', '#7C98DE', '#BCB8E0', '#F6C4B8', '#FFD884', '#FFEE9C']),
    'mb_prairie': pk.make_ramp(['#102C5A', '#145660', '#268450', '#62B042', '#B4D84C', '#FAF28C']),
    'mb_wood': pk.make_ramp(['#281A48', '#58345A', '#945E50', '#CC925C', '#F2C686', '#FFEEC6']),
    'mb_white': pk.make_ramp(['#4660B0', '#7A94D4', '#B2C2EC', '#E2DCF0', '#FFF0DA', '#FFFEF4']),
    'mb_red': pk.make_ramp(['#38104A', '#7E1C4E', '#C62E3C', '#F05A3E', '#FF9C6E', '#FFDEB8']),
    'mb_lamp': pk.make_ramp(['#1A2060', '#5A2E6C', '#C05054', '#FF9030', '#FFD05C', '#FFF6CC']),
    'mb_bison': pk.make_ramp(['#1C123C', '#4A2644', '#864840', '#BE7C48', '#EAB678', '#FFE8C0']),
    'mb_skin': pk.make_ramp(['#38182E', '#6C3434', '#A65C3C', '#DA9062', '#FAC098', '#FFE8D2']),
    'mb_warm': pk.make_ramp(['#40143C', '#8E2C42', '#D6543C', '#F8944C', '#FFCE8C', '#FFF4DA']),
    'mb_cool': pk.make_ramp(['#101A42', '#1C3E76', '#3270AA', '#62A4D0', '#AAD6EA', '#FAF6E6']),
    # this design's own. Dough fried in butter: burnt edge (0-1), brown (2-3), amber (4-5), gold (6-7), pale gold (8), butter cream (9-10)
    'mb_perogy_gold': pk.make_ramp(['#4A1A1C', '#96421A', '#D07A1C', '#F2AC34', '#FFD66E', '#FFF4C4']),
    # fresh and boiled dough: lilac shade (0-2), rose (3-4), warm cream (5-7), white (8-10)
    'mb_perogy_dough': pk.make_ramp(['#6E5A96', '#A88CB0', '#D8B8B4', '#F2DCC0', '#FFF0D2', '#FFFBEE']),
    # onions fried brown: plum (0-1), russet (2-3), caramel (4-5), amber (6-7), glaze (8-10)
    'mb_perogy_onion': pk.make_ramp(['#3A1424', '#74281E', '#AE4C1C', '#D87E28', '#F6BE58', '#FFF0BC']),
    # black iron: near black (0-2), slate (3-5), blue sheen (6-8), lamplit edge (9-10)
    'mb_perogy_iron': pk.make_ramp(['#100E22', '#1C1A34', '#30304E', '#525878', '#8E94B0', '#F4E0C4']),
    # a steel pot: navy (0-1), slate blue (2-3), steel (4-5), silver (6-7), shine (8-10)
    'mb_perogy_steel': pk.make_ramp(['#26305E', '#4A5A8A', '#7C8CB2', '#B0BCD2', '#E2E4E4', '#FFFCEE']),
    # milky boiling water: blue (0-2), pale blue (3-5), pearl (6-8), foam (9-10)
    'mb_perogy_water': pk.make_ramp(['#46648E', '#7496B4', '#A2C0CC', '#CCDCD8', '#EEF2E4', '#FFFFF8']),
    # the cream wall: mauve shade (0-1), tan rose (2-3), apricot cream (4-5), cream (6-8), lamplit (9-10)
    'mb_perogy_wall': pk.make_ramp(['#6E5C86', '#A4848C', '#D0A884', '#E8CA94', '#F8E2B0', '#FFF6D8']),
    # mint boards and enamel: deep teal (0-1), teal (2-3), mint (4-6), pale mint (7-10)
    'mb_perogy_mint': pk.make_ramp(['#22506A', '#3E7C80', '#68A696', '#98C8AC', '#C8E4C4', '#F2FADC']),
})
FINE = ('mb_storm', 'mb_evening', 'mb_perogy_wall', 'mb_perogy_mint')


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
    """Round tones to whole steps, so that shapes stay crisp."""
    return np.round(step * per) / per


YY, XX = np.mgrid[0:N, 0:N].astype(float)


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour, so that light (a shaft of sun, a lamp, a
    shadow) can be laid on afterwards along each material's own ramp and never turns grey. A step of -1: nothing."""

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

    def sprite(self, rows, x0, foot, legend, flip=False, light=0.0):
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}."""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in legend:
                    self.dot(x0 + i, foot - len(rows) + 1 + j, legend[ch][0], legend[ch][1] + light)

    def lay(self, im, lift=None, only=None):
        """Colour it over im. lift: steps added per pixel; only: the ramps that take the lift."""
        for i, name in enumerate(self.names):
            on = self.name == i
            s = self.step
            if lift is not None and (only is None or name in only):
                s = s + lift
            im[on] = colours(name, whole(s, 4 if name in FINE else 2))[on]


def over(A, B, on=None):
    """Lay the painting B over A, where `on` is true."""
    on = (B.step >= 0) if on is None else (B.step >= 0) & on
    A.step[on] = B.step[on]
    for i, n in enumerate(B.names):
        A.name[on & (B.name == i)] = A.index(n)


def poly(pts, jog=0):
    """The pixels whose middles lie inside a polygon of (x, row) corners; jog: columns each pixel is moved by first (an array), which roughens the edges."""
    on, at = np.zeros((N, N), bool), XX + jog
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi > YY) != (yj > YY)) & (at < (xj - xi) * (YY - yi) / (yj - yi) + xi)
        j = i
    return on


def uncross(T, lum=12, rounds=4):
    """Break every small plus of five pixels that stands out from its four corners: its left arm takes the tone of the corner above it."""
    for _ in range(rounds):
        im = np.zeros((N, N, 3))
        T.lay(im)
        g = im @ np.array([0.299, 0.587, 0.114])
        c = np.stack([g[1:-1, 1:-1], g[:-2, 1:-1], g[2:, 1:-1], g[1:-1, :-2], g[1:-1, 2:]])
        d = np.stack([g[:-2, :-2], g[:-2, 2:], g[2:, :-2], g[2:, 2:]])
        whole_ = (T.step[1:-1, 1:-1] >= 0) & (T.step[:-2, :-2] >= 0) & (T.step[1:-1, :-2] >= 0)
        hits = list(zip(*np.where(whole_ & ((c.min(0) > d.max(0) + lum) | (c.max(0) < d.min(0) - lum)))))
        if not hits:
            return
        for y, x in hits:
            T.step[y + 1, x], T.name[y + 1, x] = T.step[y, x], T.name[y, x]


def inks(ramp, light=0.0, **more):
    """The legend of a sprite drawn in one ramp: j .. s its steps 0 .. 9; more: other letters, each (ramp, step)."""
    return dict({ch: (ramp, i + light) for i, ch in enumerate('jklmnopqrs')}, **more)


def ellipse(cx, cy, rx, ry):
    """How far out each pixel is, 0 the middle and 1 the edge."""
    return np.hypot((XX - cx) / rx, (YY - cy) / ry)


# ---- perogies

def perogy(T, x, y, r=6.2, turn=math.pi, ramp='mb_perogy_gold', light=0.0, flat=0.9, toast=0, dusk=True):
    """One perogy about (x, y): a half-moon `r` to each side of its middle, its fold straight and its other edge round. turn: how far it is turned from lying with the round edge down (pi: round edge up);
    flat: how much we see it from the side. The belly is a smooth dome in four tones, then a dark crease, a thin rim, and crimps of 1 px with gaps of 1 px. toast: which browned patch it has (0 none)."""
    dx, dy = XX - x, (YY - y) / flat
    c, s = math.cos(turn), math.sin(turn)
    u, v = dx * c + dy * s, -dx * s + dy * c + 0.42 * r
    half = v > -0.30 * r * np.sqrt(np.clip(1 - (u / (0.98 * r)) ** 2, 0, 1))
    o = np.hypot(u, v / 1.12)
    base = half & (o < r - 0.55)
    if dusk:                                                         # its shadow on whatever it lies on
        b = np.pad(base, 2)
        under = (b[1:-3, 1:-3] | b[1:-3, 2:-2] | b[2:-2, 1:-3]) & ~base
        T.step[under] = np.clip(T.step[under] - 2.5, 0.5, 10)
    sun = ((u * c - v * s) * -0.62 + (u * s + v * c) * -0.78) / r
    bu, bv = u / (r - 1.4), (v - 0.22 * r) / (0.60 * r)
    nx, ny = bu * c - bv * s, bu * s + bv * c
    d = np.hypot(nx + 0.30, ny + 0.36)
    t = np.select([d < 0.36, d < 0.74, d < 1.15], [9.0, 8.0, 7.0], 6.0)
    t = np.where(nx * -0.62 + ny * -0.78 < -0.55, 5.0, t)
    if toast:
        brown = np.hypot(bu - (0.25, -0.30, 0.05)[toast - 1], (bv - (0.10, -0.05, 0.25)[toast - 1]) * 1.5) + 0.5 * (_hash(XX, YY, toast) - 0.5) < 0.40
        t = np.where(brown, t - 2.0, t)
    t = np.where(base & (o < r - 1.6) & (o >= r - 2.55) & (v > 0.16 * r), np.where(sun < -0.3, 3.0, 4.0), t)
    t = np.where(base & (o >= r - 1.6) & (v > -0.05 * r), np.select([sun > 0, sun > -0.6], [8.0, 6.0], 5.0), t)
    T.put(base, ramp, t + light)
    # the crimps, from the middle of the round edge outward to both ends
    a = np.arctan2(v / 1.12, u) - math.pi / 2
    near = np.pad(base, 1)
    touch = near[:-2, 1:-1] | near[2:, 1:-1] | near[1:-1, :-2] | near[1:-1, 2:]
    ring = ~base & touch & (v > 0.05 * r) & (o < r + 0.75)
    took = []
    for _, j, i in sorted((round(abs(float(a[j, i])), 3), int(j), int(i)) for j, i in zip(*np.where(ring))):
        if all(max(abs(j - m), abs(i - n)) > 1 for m, n in took):
            took.append((j, i))
            T.dot(i, j, ramp, (9.0 if sun[j, i] > 0 else 7.0 if sun[j, i] > -0.6 else 5.0) + light)
    return base


# small perogies on the trays, the round edge toward us or away; r pale, q plain, p shade, o crease
SMALL = {'up': ['.rsr.', 'rsrrq', 'opqpo'], 'down': ['qrsrq', 'prrqp', '.opo.']}


# ---- the room

def wall(T, P):
    """A cream wall, warmest round the lamp, over mint boards with a pale rail."""
    lx, ly = P['lamp']
    far = np.hypot(XX - lx, (YY - ly) * 1.15)
    T.put(YY < N, P['paint'], whole(np.clip(P['cream'] + 1.7 * np.exp(-(far / 15.0) ** 2) - P['dim'] * np.clip(far - 12, 0, 40), 0, 9.5), 4))
    top = P['rail']
    T.put(YY >= top, 'mb_perogy_mint', 3.7 - 0.8 * (XX % 6 == 1) + 0.4 * (XX % 6 == 2))
    T.put(YY == top, 'mb_perogy_mint', 8.0)
    T.put(YY == top + 1, 'mb_perogy_mint', 2.8)
    if P.get('beam'):
        T.put(YY < P['beam'], 'mb_perogy_wall', 4.0)
        T.put(YY == P['beam'], 'mb_perogy_mint', 3.0)


def window(T, x0, y0, x1, y1):
    """A hatch to the summer evening: deep blue above, a last band of light, and a field of canola. One plain pane."""
    on = (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)
    T.put(on, 'mb_perogy_wall', 8.0)
    T.put(on & (XX == x1), 'mb_perogy_wall', 3.4)
    T.put(on & (YY == y1), 'mb_perogy_wall', 9.0)
    T.put((YY == y1 + 1) & (XX >= x0) & (XX <= x1), 'mb_perogy_wall', 2.4)
    pane = (XX > x0) & (XX < x1) & (YY > y0) & (YY < y1)
    f = (YY - y0) / (y1 - y0)
    T.put(pane, 'mb_storm', whole(np.interp(f, [0, 0.75], [2.4, 5.6]), 4))
    T.put(pane & (f > 0.66), 'mb_evening', whole(np.interp(f, [0.66, 0.85], [3.5, 7.2]), 4))
    T.put(pane & (f > 0.84), 'mb_canola', 5.0)
    trees = y0 + 0.84 * (y1 - y0) - 1.5 * vn(XX, 0 * XX, 2.2, 5)
    T.put(pane & (f <= 0.86) & (YY > trees), 'mb_prairie', 1.6)


LAMP = ['...k....', '...k....', '..lmm...', '.lmmnml.', 'lmmnnmmk', 'lmmmmmlk', '.yccccy.', '...yy...']


def lamp(T, x, foot, cord):
    for y in range(cord):
        T.dot(x + 3, y, 'mb_perogy_mint', 1.2)
    T.sprite(LAMP, x, foot, inks('mb_perogy_mint', y=('mb_lamp', 8.0), c=('mb_lamp', 10.0)))


# jars on a plank: l the lid, the rest what is in them (beets, pickles, honey), w glass shine
JARS = ['.ll......ll......', 'bBBb.ll.gGGg.uUUu', 'bwBb.yY.gwGg.uUUu', 'bBBb.wY.gGGg..uu.', 'bBBb.yY.gGGg..uu.']
JAR_INK = dict(l=('mb_perogy_steel', 6.0), b=('mb_red', 1.8), B=('mb_red', 3.4), w=('mb_white', 7.5), y=('mb_canola', 2.4), Y=('mb_canola', 4.6), g=('mb_prairie', 3.4), G=('mb_prairie', 5.2), u=('mb_cool', 4.4), U=('mb_cool', 6.4))


def shelf(T, x, row, cut=None):
    rows = [r[:cut] for r in JARS]
    T.sprite(rows, x, row - 1, JAR_INK)
    wide = len(rows[0])
    for i in range(-1, wide + 1):
        T.dot(x + i, row, 'mb_wood', 6.4)
        T.dot(x + i, row + 1, 'mb_wood', 2.8)


# ---- the cooks. Capitals are lit tones, lowercase the same thing in shade: H hair, S skin, C shirt, A apron, e eye, m mouth

COOKS = {
    # a grandmother with short silver hair, broad, lilac shirt, yellow apron
    'gran': (['...HHHHH....', '..HHHHHHH...', '.HHHhSSSS...', '.HHhSSSSS...', '.hHSSeSeS...', '..hSSSSSS...', '...sSSmS....', '....sSS.....',
              '..CCAsSAC...', '.CCCAAAACC..', 'CCCAAAAAACC.', 'CCCAAAAAACC.', 'CCcAAAAAACC.', 'CCcAAAAAAcC.', 'cCcaAAAAAc..', '.ccaaaaaa...', '..cAAAAAA...', '..cAAAAAAa..', '..AAAAAAAa..', '..AAAAAAAa..'],
             dict(H=('mb_white', 6.4), h=('mb_white', 3.6), S=('mb_skin', 8.2), s=('mb_skin', 6.4), e=('mb_bison', 0.6), m=('mb_skin', 5.2), C=('mb_evening', 2.6), c=('mb_evening', 1.2), A=('mb_canola', 6.8), a=('mb_canola', 3.2))),
    # a girl with a black ponytail, rose shirt, white apron
    'girl': (['...HHHH...', '..HHHHHH..', '.HHHHHHHH.', 'HhHSSSSH..', 'HhSeSSeS..', 'hhSSSSSS..', 'h..SSmS...', '....sS....',
              '..CASSAC..', '.CCAAAACC.', '.CCAAAACC.', '.CcAAAAcC.', '..caaaac..', '..cAAAAc..', '..AAAAAA..', '..AAAAAA..'],
             dict(H=('mb_bison', 1.0), h=('mb_bison', 0.0), S=('mb_skin', 7.2), s=('mb_skin', 5.4), e=('mb_bison', 0.0), m=('mb_skin', 4.2), C=('mb_red', 5.6), c=('mb_red', 3.6), A=('mb_storm', 4.6), a=('mb_storm', 2.8))),
    # a tall man with dark brown skin, short black hair and beard, navy shirt, red apron
    'man': (['....HHHH....', '...HHHHHH...', '...HSSSSH...', '...hSSSSS...', '...SeSSeS...', '...SSSSSs...', '...hhmmhh...', '....hhhh....', '....sSSs....',
             '..CCASSACC..', '.CCCAAAACCC.', 'CCCCAAAACCCC', 'CCcAAAAAAcCC', 'CCcAAAAAAcCC', 'CC.AAAAAA.CC', 'cc.aaaaaa.cc', '...AAAAAA...', '...AAAAAA...', '..AAAAAAAA..', '..AAAAAAAA..', '..AAAAAAAA..'],
            dict(H=('mb_bison', 0.4), h=('mb_bison', 1.2), S=('mb_skin', 4.6), s=('mb_skin', 3.2), e=('mb_bison', 0.0), m=('mb_skin', 2.4), C=('mb_white', 6.6), c=('mb_white', 4.6), A=('mb_warm', 4.4), a=('mb_warm', 2.4))),
}


def cook(T, who, x, foot, drop=()):
    rows, ink = COOKS[who]
    rows = [r for i, r in enumerate(rows) if i not in drop]
    T.sprite(rows, x, foot, ink)


# ---- arms, hands and what they hold

def limb(T, pts, wide, ramp, step):
    """A bent limb through (x, row) points, `wide` pixels thick, its lower right side a step darker."""
    best, side = np.full((N, N), 99.0), np.zeros((N, N))
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        dx, dy = x1 - x0, y1 - y0
        t = np.clip(((XX - x0) * dx + (YY - y0) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
        px, py = XX - x0 - t * dx, YY - y0 - t * dy
        d = np.hypot(px, py)
        side = np.where(d < best, 0.5 * px + 0.9 * py, side)
        best = np.minimum(best, d)
    T.put(best <= wide / 2.0, ramp, np.where(side > 0.45, step - 1.6, step))


def arm(T, who, shoulder, elbow, hand):
    """A sleeve to the elbow, a bare forearm, and a hand."""
    ink = COOKS[who][1]
    limb(T, [shoulder, elbow], 2.9, ink['C'][0], ink['C'][1])
    limb(T, [elbow, hand], 1.9, ink['S'][0], ink['S'][1])
    x, y = int(round(hand[0])), int(round(hand[1]))
    for i, j, up in ((0, 0, 0.7), (1, 0, 0.2), (0, 1, 0.0), (1, 1, -1.2)):
        T.dot(x + i, y + j, ink['S'][0], ink['S'][1] + up)


DOUGH = {'round': ['.qrq.', 'rrrrq', 'qrrqq', '.ppp.'], 'fold': ['.rsr.', 'rsrrq', 'pqqqp'], 'half': ['.rsr.', 'rsrrq', 'opopo']}


def dough(T, kind, x, y, light=0.0, ramp='mb_perogy_dough'):
    """A piece of dough in somebody's hands, its upper left corner at (x, y): a flat round, half folded, or a small perogy."""
    T.sprite(DOUGH[kind], x, y + len(DOUGH[kind]) - 1, inks(ramp, light))


# ---- the table

def table(T, P):
    a, b = P['table']
    T.put((YY >= a) & (YY <= b + 8), 'mb_wood', 5.8 - 0.10 * (YY - a) + 0.5 * (vn(XX, YY * 5, 7.0, 3) > 0.6))
    T.put(YY == a, 'mb_wood', 7.6)
    flour = vn(XX, YY * 1.8, 5.0, 12) + 0.25 * (vn(XX, YY, 1.5, 4) - 0.5)
    T.put((YY > a) & (YY <= b + 8) & (flour > 0.64), 'mb_wood', 7.4)


def heap(T, x, foot):
    """A small heap of flour."""
    T.sprite(['...ss....', '..ssrr...', '.srrrqq..', 'srrqqqpq.'], x, foot, inks('mb_perogy_dough', 1.0))


def pin(T, x, y):
    """A rolling pin: a fat pale roller between two red handles."""
    T.sprite(['..qqrrrrrq..', 'RRrssssrrqRR', 'kkqqqqqqppkk', '..jjjjjjjj..'], x, y, inks('mb_wood', 0.0, R=('mb_red', 5.0), k=('mb_red', 2.4)))


def tray(T, x0, y0, x1, y1):
    """A steel baking tray lying on the table, seen a little from the front."""
    for y in range(y0, y1 + 1):
        k = (y - y0) // 3
        for x in range(x0 - k, x1 + k + 1):
            edge = x in (x0 - k, x1 + k) or y in (y0, y1)
            T.dot(x, y, 'mb_perogy_steel', (7.2 if y == y1 else 5.4) if edge else 2.0)


# a bowl of boiled perogies: r to p pale dough, o creases, E enamel, e its shade, k its foot
BOWL = ['...rsr....', '..rrqrsr..', '.rsropqrr.', 'qrrqrsropq', 'EEEEEEEEEE', 'EEEEEEEEee', '.EEEEEEee.', '..kkkkkk..']


def bowl(T, x, foot):
    ink = inks('mb_perogy_dough', 0.4, E=('mb_red', 5.0), e=('mb_red', 3.2), k=('mb_red', 1.6))
    T.sprite(BOWL, x, foot, ink)


# ---- the pan

ARCS = {'a': [(0, 2), (0, 1), (1, 0), (2, 0), (3, 0), (4, 1), (5, 2)], 'b': [(0, 0), (0, 1), (1, 2), (2, 3), (3, 3), (4, 2)], 'c': [(0, 0), (1, 0), (2, 1), (3, 1), (4, 2)], 'd': [(1, 0), (0, 1), (0, 2), (0, 3), (1, 4)],
        'e': [(0, 2), (1, 1), (2, 1), (3, 0), (4, 0)], 'f': [(0, 0), (1, 0), (2, 1), (2, 2), (2, 3)]}


def strand(T, kind, x, y, s, on=None):
    """One curl of fried onion: 1 px wide, glazed where it faces the lamp, with a dark line under it."""
    for a, b in ARCS[kind]:
        if 0 <= y + b + 1 < N and 0 <= x + a < N and (on is None or on[y + b, x + a]):
            T.step[y + b + 1, x + a] = 0.8
    for i, (a, b) in enumerate(ARCS[kind]):
        if 0 <= y + b < N and 0 <= x + a < N and (on is None or on[y + b, x + a]):
            T.dot(x + a, y + b, 'mb_perogy_onion', s + (0.0, 1.0, 2.4, 1.0, 0.5, 0.0, -0.5)[i])


def shine(k, p):
    """The steps a slow glint adds to onion number k: one swell a loop, each at its own time."""
    d = (p - 7 * k) % BEATS
    return (0.5, 1.0, 1.5, 1.0, 0.5)[d] if d < 5 else 0.0


# a pat of butter as it melts, from fresh to gone: t lit, r plain, o shade
BUTTER = [['.tttt.', 'tttttr', 'orrrrq', '.oooo.'], ['.ttt..', 'ttttr.', 'orrrq.'], ['......', '.ttt..', 'orrq..'], ['......', '..tt..', '.orq..'], []]


def butter(T, x, y, state):
    """The pat and the bright ring of melted butter round it."""
    if state < 2:
        T.put(ellipse(x + 2.5, y + 2.2, 3.7, 2.1) <= 1, 'mb_perogy_onion', 6.4)
    T.put(ellipse(x + 2.2, y + 2.4, 3.0 - 0.2 * state, 1.5 - 0.15 * state) <= 1, 'mb_perogy_onion', 7.6)
    if BUTTER[state]:
        T.sprite(BUTTER[state], x, y + len(BUTTER[state]) - 1, dict(t=('mb_canola', 9.6), r=('mb_canola', 8.2), q=('mb_canola', 6.6), o=('mb_canola', 4.6)))


def turner(T, x, y, tx, ty):
    """A wooden turner reaching in from the corner of the panel: its blade at (x, y), the end of its handle toward (tx, ty)."""
    limb(T, [(x + 2, y + 1), (tx, ty)], 1.8, 'mb_wood', 6.6)
    limb(T, [(x - 2.5, y - 0.6), (x + 1.5, y + 0.8)], 3.4, 'mb_wood', 7.4)


def pan(T, P, p=0):
    cx, cy, rx, ry = P['pan']
    # the handle, running off at the lower left
    for x in range(0, 9):
        for y in range(7):
            hy = P['handle'] - x * 0.55 + y
            if y < 6:
                T.dot(x, hy, 'mb_perogy_iron', (6.0, 4.0, 3.0, 2.4, 2.0, 1.0)[y])
    for deep in (3, 2, 1):
        on = ellipse(cx, cy + deep, rx, ry) <= 1
        T.put(on, 'mb_perogy_iron', np.where(XX < cx - 0.55 * rx, 3.4, 1.4) - 0.4 * (deep == 3))
    rim = ellipse(cx, cy, rx, ry) <= 1
    T.put(rim, 'mb_perogy_iron', np.clip(5.6 - 1.6 * (XX - cx) / rx - 0.8 * (YY - cy) / ry, 3, 7.4))
    T.put(ellipse(cx, cy + 0.2, rx - 1.1, ry - 1.1) <= 1, 'mb_perogy_iron', np.where(YY < cy, 1.0, 2.6))
    floor = ellipse(cx, cy + 1.0, rx - 2.4, ry - 2.2) <= 1
    oil = vn(XX, YY * 1.5, 4.0, 21)
    T.put(floor, 'mb_perogy_onion', np.where(oil > 0.55, 2.0, 1.2))
    for k, (kind, x, y, s) in enumerate(P['onions']):
        strand(T, kind, x, y, s + 0.6 + shine(k, p), floor)
    return floor


FLOAT = ['..rss..', '.rooop.', 'sosrqoq', 'rrsrqqp', '.qqppo.']
OUT, NEW = 18, 27                                  # the poses at which a boiled perogy is lifted out of the pot, and at which the next one starts to come up


def up_float(p):
    """Rows the perogy that will be lifted still lies under the water: 5 is out of sight."""
    return 5 if OUT <= p < NEW else max(0, 3 - (p - NEW)) if p >= NEW else 0


def pot(T, P, p=0):
    """A tall steel pot: upright bands of shine, a thick lip, and milky water at a rolling boil."""
    cx, cy, rx, ry = P['pot']
    foot = P['potfoot']
    u = (XX - cx) / rx
    body = (np.abs(u) <= 1) & (YY >= cy) & (YY <= foot + ry * 0.7 * np.sqrt(np.clip(1 - u * u, 0, 1)))
    band = np.interp(u, [-1, -0.82, -0.66, -0.42, -0.2, 0.1, 0.4, 0.62, 0.84, 1.0], [2.6, 5.0, 8.4, 6.2, 4.4, 3.2, 2.2, 1.6, 3.0, 5.0])
    T.put(body, 'mb_perogy_steel', whole(band, 1))
    T.put(body & (YY > foot + ry * 0.7 * np.sqrt(np.clip(1 - u * u, 0, 1)) - 1.2), 'mb_perogy_steel', 1.2)
    T.put(body & (np.abs(YY - cy - ry * np.sqrt(np.clip(1 - u * u, 0, 1)) - 1.0) < 0.6), 'mb_perogy_steel', whole(band - 2.4, 1))
    T.put(ellipse(cx, cy, rx + 0.4, ry) <= 1, 'mb_perogy_steel', np.clip(7.4 - 2.0 * u, 5, 9))
    T.put(ellipse(cx, cy, rx - 1.0, ry - 1.0) <= 1, 'mb_perogy_steel', 1.6)
    water = ellipse(cx, cy + 0.8, rx - 1.0, ry - 1.2) <= 1
    boil = pn(XX * 1.0, YY * 1.9 + 0.5 * p, 2.4, 2.0, 8, 31)
    T.put(water, 'mb_perogy_water', np.select([boil > 0.70, boil > 0.45], [5.0, 2.8], 1.4))
    for k, (x, y, flip) in enumerate(P['floats']):
        low = 0 if k else up_float(p)
        if low < 5:
            y0 = int(round(cy + y)) + (low if not k else (0, 0, 0, 1, 1, 1, 1, 0)[(p // 2 + 3 * k) % 8])
            rows = [r[::-1] if flip else r for r in FLOAT]
            for b, row in enumerate(rows[:len(rows) - low]):
                for a, ch in enumerate(row):
                    r_, c_ = y0 - 3 + b, int(round(cx + x)) - 3 + a
                    if ch != '.' and 0 <= c_ < N and water[r_, c_]:
                        T.dot(c_, r_, 'mb_perogy_dough', 'jklmnopqrs'.index(ch) + 0.4)
                        if b == len(rows) - low - 1 and water[min(r_ + 1, N - 1), c_]:
                            T.dot(c_, r_ + 1, 'mb_perogy_water', 9.0 if (a + p // 2) % 3 else 2.6)
    return water


# a bowl of sour cream with dill: k blue rim, b the bowl's side
CREAM = ['.....GG.......', '...rsGgrrr....', '.krsssssgsrrk.', 'kbrGsssrrsrqbk', 'kbbqrrrrrqqbbk', '.kbbbbbbbbbbk.', '..kbbbbbbbbk..', '...kkbbbbkk...', '.....kkkk.....']


def cream(T, x, foot):
    T.sprite(CREAM, x, foot, inks('mb_perogy_dough', 0.6, G=('mb_prairie', 5.6), g=('mb_prairie', 3.8), b=('mb_cool', 5.4), k=('mb_cool', 3.2)))


# ---- steam and flour

def pn(x, y, sx, sy, rows, seed):
    """Smooth noise that repeats every `rows` cells downward, for things that rise and must close the loop."""
    fx, fy = x / sx, y / sy
    x0, y0 = np.floor(fx), np.floor(fy)
    tx, ty = fx - x0, fy - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    a, b, c, d = _hash(x0, y0 % rows, seed), _hash(x0 + 1, y0 % rows, seed), _hash(x0, (y0 + 1) % rows, seed), _hash(x0 + 1, (y0 + 1) % rows, seed)
    return (a + (b - a) * tx) * (1 - ty) + (c + (d - c) * tx) * ty


def steam(im, plumes, p, free=1.0):
    """Soft ragged wisps that lean as they rise. Each pixel moves toward a pale tint of its own colour, in six strengths, so nothing turns grey. plumes: (column, row it rises from, rows it climbs, lean, half width, strength, seed)."""
    thick = np.zeros((N, N))
    for x, y, tall, lean, half, power, seed in plumes:
        h = (y - YY) / tall                                                   # 0 at the foot, 1 at the top
        mid = x + lean * np.clip(h, 0, 1.2) ** 1.3 * tall + 1.6 * np.sin(2 * math.pi * (h * 1.1 - p / BEATS) + seed)
        wide = half * (0.75 + 0.8 * np.clip(h, 0, 1))
        rag = pn(XX - lean * (y - YY), YY + p, 2.6, 4.0, 8, seed)
        body = np.clip(1 - ((XX - mid) / wide) ** 2, 0, 1) * np.clip(h * 5, 0, 1) * np.clip((1.05 - h) * 1.6, 0, 1)
        thick = np.maximum(thick, power * body * np.clip(0.15 + 1.5 * (rag - 0.25), 0, 1) * ((h > 0) & (h < 1.05)))
    s = np.round(np.clip(thick * free, 0, 1) * 6) / 6 * 0.8
    tint = 0.35 * im + 0.65 * np.array([250.0, 246.0, 238.0])
    im += (tint - im) * s[..., None]


def puff(im, x, y, age, free=1.0):
    """A pinch of flour in the air: a soft ragged cloud that opens, sinks a little and thins. age in poses."""
    if not 0 <= age < 9:
        return
    r = (1.5, 2.5, 3.2, 3.7, 4.0, 4.3, 4.5, 4.6, 4.6)[age]
    power = (1.0, 1.0, 0.95, 0.85, 0.7, 0.55, 0.4, 0.26, 0.13)[age]
    d = np.hypot((XX - x) / r, (YY - y - 0.6 * age) / r)
    s = np.clip(1.6 - 1.5 * d, 0, 1) * np.clip(0.55 + 0.9 * (vn(XX, YY - 0.4 * age, 2.0, 8) - 0.3), 0, 1.2) * power
    s = np.round(np.clip(s * free, 0, 1) * 6) / 6 * 0.9
    im += (np.array([255.0, 250.0, 240.0]) - im) * s[..., None]


# ---- the story

def at(table_, p):
    """The entry of {pose: value} that holds at pose p."""
    k = max([q for q in table_ if q <= p])
    return table_[k]


def elbow(a, b, out, down=1.6):
    return ((a[0] + b[0]) / 2 + out, (a[1] + b[1]) / 2 + down)


SPOON = ['mnknknm', '.lkkkl.']


def girl(T, K, slot, p):
    """She pinches a perogy shut, sets it at the end of the row, and folds the next."""
    x, y = K['hands']
    a, b = (x - 3, y - 5), (x + 3, y - 5)
    l, r = (x - 3, y), (x + 2 + (0, 0, 0, 1, 1, 1)[p % 6] * (p < 12 or p > 25), y)
    sx, sy = slot[0], slot[1] - 4
    hold, spot = 'half', (x - 1, y - 1)
    if p == 13:
        r, spot = ((x + 2 + sx) / 2 + 1, (y + sy) / 2), ((x + sx) // 2, (y + sy) // 2)
    elif p in (14, 15):
        r, hold = (sx + 2, sy + (p == 14)), None
    elif p in (16, 17, 18):
        hold, l = None, (x - 4, y + 1)
    elif 19 <= p <= 21:
        hold, spot = 'round', (x - 1, y - 2)
    elif 22 <= p <= 24:
        hold = 'fold'
    arm(T, 'girl', a, elbow(a, l, -1.5, 1.0), l)
    arm(T, 'girl', b, elbow(b, r, 1.5, 1.0), r)
    if hold:
        dough(T, hold, *spot)


TAKE = 8                                           # the pose at which the tall cook reaches for the tray


def left_hand(M, P, p):
    """(where his left hand is, whether it holds a perogy)."""
    cx, cy = P['pot'][:2]
    sx, sy, _ = P['slots'][P['end']]
    hx, hy = M['left']
    q = p - TAKE
    way = {0: (sx + 4, sy - 4), 1: (sx + 4, sy - 5), 2: (hx, hy - 3), 3: (hx + 5, hy - 3), 4: (cx - 8, cy - 7), 5: (cx - 8, cy - 7), 6: (hx + 4, hy - 2)}
    return way.get(q, (hx, hy)), 1 <= q <= 4


def right_hand(M, P, p):
    """(his right hand, the spoon's bowl, whether a perogy lies on it)."""
    cx, cy = P['pot'][:2]
    bx, by = P['bowl'][0] + 5, P['bowl'][1] - 8
    rest, up, mid, over_ = ((cx - 5, cy - 8), (cx, cy - 1)), ((cx - 4, cy - 13), (cx + 3, cy - 6)), ((cx - 5, cy - 14), (cx - 2, cy - 7)), ((cx - 6, cy - 14), (bx, by))
    q = p - OUT
    way = {0: up, 1: up, 2: mid, 3: over_, 4: over_, 5: mid, 6: up}
    return way.get(q, rest) + (0 <= q <= 3, q in way)


ONIONS = [('a', 15, 41, 5), ('e', 13, 46, 6), ('d', 31, 40, 5), ('c', 32, 43, 5), ('b', 13, 48, 5), ('a', 16, 47, 6), ('d', 30, 45, 6), ('b', 30, 49, 5), ('c', 2, 47, 5),
          ('a', 37, 53, 5), ('d', 41, 49, 5), ('c', 23, 52, 6), ('b', 22, 55, 5), ('a', 18, 59, 6), ('e', 11, 58, 5), ('f', 39, 54, 5), ('c', 24, 60, 5), ('a', 28, 54, 5), ('c', 33, 57, 6), ('d', 35, 54, 5)]
PLAN = {
    True: dict(lamp=(32, 5), paint='mb_perogy_wall', dim=0.030, cream=4.5, rail=14, window=(48, 1, 62, 17), lamps=(29, 7, 0), shelf=(3, 8, None), table=(28, 37), pan=(22.0, 49.6, 22.0, 12.0), handle=61, onions=ONIONS, pot=(53.0, 33.5, 10.4, 4.6), potfoot=52,
               gran=dict(x=1, foot=30, drop=(), hands={0: ((10, 21), (12, 25), (12, 28)), 21: ((10, 21), (13, 23), (14, 20)), 23: ((10, 21), (14, 22), (15, 18)), 25: ((10, 21), (13, 23), (14, 21)), 27: ((10, 21), (12, 25), (12, 28))}),
               girl=dict(x=19, foot=29, drop=(), hands=(23, 26)),
               man=dict(x=33, foot=30, drop=(), l=(35, 20), r=(43, 20), left=(34, 27)),
               tray=(16, 29, 32, 37), slots=[(16, 32, 'up'), (22, 32, 'up'), (28, 32, 'up'), (15, 36, 'down'), (21, 36, 'down'), (27, 36, 'down')],
               bowl=(35, 35), heap=(5, 32), pin=(1, 37),
               fry=[(9.5, 44.5, 5.8, 2.7, 1), (24, 43.0, 5.9, 3.25, 2), (37, 47, 5.8, 4.1, 3), (17.5, 53.0, 5.9, 2.85, 3), (31.5, 56.0, 5.9, 0.2, 1), (6.5, 53.0, 5.5, 1.0, 0)], cream_at=(49, 63), end=2, butter=(24, 47), flip=4, tool=(47, 66), floats=[(-3.8, 1.6, False), (4.4, 2.4, True)], toss=(16, 18),
               steam=[(56, 33, 31, 0.10, 4.0, 1.0, 3), (51, 33, 20, 0.22, 2.6, 0.8, 8), (14, 41, 27, 0.06, 2.6, 0.55, 5)]),
}
PLAN[False] = dict(PLAN[True], lamp=(4, 6), paint='mb_perogy_mint', dim=0.018, cream=4.6, rail=26, beam=2, window=(55, 2, 67, 18), lamps=(1, 7, 0), shelf=(0, 18, 9), table=(40, 46), pan=(22.0, 54.4, 22.0, 9.4), handle=62,
                   onions=[('a', 15, 47, 5), ('d', 30, 47, 5), ('c', 31, 50, 5), ('b', 12, 53, 5), ('a', 15, 52, 6), ('d', 29, 53, 6), ('c', 2, 54, 5), ('a', 37, 57, 5), ('c', 22, 57, 6), ('b', 23, 59, 5), ('e', 8, 59, 5), ('f', 39, 57, 5), ('a', 28, 57, 5), ('c', 32, 60, 5)],
                   pot=(54.0, 43.2, 9.8, 4.4), potfoot=57,
                   gran=dict(x=1, foot=42, drop=(), hands={0: ((10, 33), (12, 37), (12, 40)), 21: ((10, 33), (13, 35), (14, 33)), 23: ((10, 33), (14, 34), (15, 31)), 25: ((10, 33), (13, 35), (14, 33)), 27: ((10, 33), (12, 37), (12, 40))}),
                   girl=dict(x=19, foot=41, drop=(), hands=(23, 38)),
                   man=dict(x=34, foot=42, drop=(1, 13, 18, 19), l=(36, 35), r=(44, 35), left=(35, 39)),
                   tray=(15, 41, 32, 45), slots=[(16, 44, 'up'), (22, 44, 'up'), (28, 44, 'up')], bowl=(35, 46), heap=(5, 44), pin=(1, 48), flat=0.78,
                   fry=[(9.5, 50.8, 5.7, 2.75, 1), (24, 49.6, 5.8, 3.25, 2), (37, 52.2, 5.7, 3.9, 3), (6.5, 56.6, 5.3, 0.9, 0), (17.5, 58.0, 5.8, 2.9, 3), (31.0, 59.2, 5.8, 0.2, 1)],
                   cream_at=(50, 64), flip=5, butter=(24, 53), tool=(47, 67), floats=[(-3.6, 1.6, False), (4.4, 2.2, True)], toss=(16, 32),
                   steam=[(60, 42, 34, 0.02, 3.6, 1.0, 3), (52, 42, 12, 0.25, 2.6, 0.8, 8), (14, 48, 19, 0.06, 2.6, 0.55, 5)])


FLIP = 2                                           # the pose at which the turner slides under a perogy
# the turn in the air, by pose: (columns, rows) from its place, how far it is tilted, how flat it shows, which side
AIR = {2: (0, -2, 0.25, 0.75, 0), 3: (-1, -8, 0.5, 0.45, 0), 4: (-1, -13, 3.3, 0.9, 1), 5: (-1, -14, 2.8, 0.9, 1), 6: (0, -10, -0.5, 0.45, 0), 7: (0, -3, -0.2, 0.8, 0)}


def frying(T, P, p):
    """The perogies in the pan, the onions on them, the butter, and the turner's two visits."""
    tx, ty = P['tool']
    q = p - FLIP
    fx, fy = P['fry'][P['flip']][:2]
    bx, by = P['butter']
    state = 0 if p < 5 else 1 if p < 12 else 2 if p < 18 else 3 if p < 23 else 4
    if p >= 29:
        state = 0
    butter(T, bx, by, state)
    for k, (x, y, r, turn, toast) in enumerate(P['fry']):
        if k == P['flip'] and q in AIR:
            continue
        perogy(T, x, y, r, turn, toast=toast, flat=P.get('flat', 0.9))
    for n, (x, y) in {0: (fx + 9, fy + 5), 1: (fx + 4, fy + 3), 2: (fx + 2, fy + 1), 3: (fx + 4, fy + 2), 4: (fx + 9, fy + 5)}.items():
        if q == n:
            turner(T, x, y, tx, ty)
    if q in AIR:
        a, b, tilt, flat, side = AIR[q]
        x, y, r, turn, toast = P['fry'][P['flip']]
        perogy(T, x + a, y + b, r, turn + tilt, 'mb_perogy_dough' if side else 'mb_perogy_gold', flat=flat * P.get('flat', 0.9) / 0.9, toast=0 if side else toast, dusk=False)
    for n, (x, y, full) in {27: (bx + 12, by + 8, 1), 28: (bx + 5, by + 2, 1), 29: (bx + 8, by + 5, 0), 30: (bx + 15, by + 12, 0)}.items():
        if p == n:
            turner(T, x, y, tx, ty)
            if full:
                T.sprite(BUTTER[0], x - 4, y, dict(t=('mb_canola', 9.6), r=('mb_canola', 8.2), q=('mb_canola', 6.6), o=('mb_canola', 4.6)))


def scene(art, p=0):
    P = PLAN[art]
    T = Tones()
    wall(T, P)
    window(T, *P['window'])
    shelf(T, *P['shelf'])
    lamp(T, *P['lamps'])
    G, K, M = P['gran'], P['girl'], P['man']
    cook(T, 'gran', G['x'], G['foot'], G['drop'])
    cook(T, 'girl', K['x'], K['foot'], K['drop'])
    cook(T, 'man', M['x'], M['foot'], M['drop'])
    table(T, P)
    heap(T, *P['heap'])
    pin(T, *P['pin'])
    tray(T, *P['tray'])
    for k, (x, foot, kind) in enumerate(P['slots']):
        if k != P['end'] or not TAKE + 1 <= p < 14:
            T.sprite(SMALL[kind], x, foot, inks('mb_perogy_dough'))
    arm(T, 'gran', *at(G['hands'], p))
    girl(T, K, P['slots'][P['end']], p)
    T.put(YY >= P['table'][1] + 1, 'mb_perogy_mint', 1.7)
    right, tip, loaded, raised = right_hand(M, P, p)
    if p == OUT + 4:                                             # it drops behind the front of the heap
        dough(T, 'half', P['bowl'][0] + 3, P['bowl'][1] - 9)
    bowl(T, *P['bowl'])
    left, holds = left_hand(M, P, p)
    if not raised:
        pot(T, P, p)
    arm(T, 'man', M['l'], elbow(M['l'], left, -1.0), left)
    if holds:
        dough(T, 'half', int(round(left[0])) - 1, int(round(left[1])) + 1)
    if raised:
        pot(T, P, p)
    if p == TAKE + 5:
        cx, cy = P['pot'][:2]
        dough(T, 'half', int(cx) - 8, int(cy) - 2)
    arm(T, 'man', M['r'], elbow(M['r'], right, 1.0), right)
    for x, y in pk.line(right[0] + 1, right[1] + 1, *tip):
        if not (not raised and y > P['pot'][1]):
            T.dot(x, y, 'mb_perogy_steel', 2.4)
    if raised:
        x, y = int(round(tip[0])), int(round(tip[1]))
        T.sprite(SPOON, x - 3, y + 1, inks('mb_perogy_steel'))
        if loaded:
            T.sprite(FLOAT, x - 3, y - 1, inks('mb_perogy_dough', 0.4))
    pan(T, P, p)
    frying(T, P, p)
    cream(T, *P['cream_at'])
    return T


def frame_at(p, art):
    P = PLAN[art]
    im = np.zeros((N, N, 3))
    scene(art, p).lay(im)
    free = 1.0 if art else np.maximum(np.clip((XX - 54) / 3.0, 0, 1), np.clip((YY - 28) / 3.0, 0, 1))          # nothing moves behind the text
    steam(im, P['steam'], p, free)
    puff(im, *P['toss'], p - 23, free)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'supper')


if __name__ == '__main__':
    ground = film(False)[0]
    skies = {'wall': [(y, hexc(min((ground[y, x] for x in range(17, 46)), key=lambda c: float(c @ np.array([0.2126, 0.7152, 0.0722]))))) for y in range(4, 25)]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
