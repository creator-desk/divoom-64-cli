"""deep-dish-pizza: in a tavern booth on a snowy evening a wedge of deep-dish pizza goes up and up, and its one string of cheese will not break; Illinois, on a 64x64 LED panel.

The picture. We sit at the open end of the booth, low over the table. The pie stands close to us in its dark steel pan: a high golden crust, orange-red tomato with herbs on top, pale cheese inside where the wedge is missing. Behind it the window: deep blue evening, low roofs under snow, slow flakes. A plain cone lamp, a half-full pitcher of water, a tumbler for each of the two at the table.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). One of the two lifts a wedge on a server. The string of cheese holds; up goes the wedge, up out of the seat goes the lifter, arm out, and the string still hangs. The other reaches in calmly with a fork and winds. Every turn of the fork makes the string shorter, so wedge, arm and lifter are reeled in like a fish, down into the seat and into the pan. Only then does it snap. The friend eats the ball of cheese with eyes shut; the lifter looks at us, and tries again.

How the loop closes. The wedge comes all the way back into its gap in view, wound down by the string, and gives one small hop as it settles; the server never leaves it, so the next lift starts from there. What is eaten each time is one string. The flakes fall half a row a pose, 16 rows in a loop, and each track repeats every 16 rows in the art and every 8 on the face.

The face. The window's glass, without flakes, lies behind the clock and date; nothing changes at x 10-54 above row 28. The table stands lower, the lift is 13 rows instead of 25, and the flakes are seen only from row 28 down, over the roofs.

Facts, from written sources (pizza.guide on deep dish, recipes by PizzaBlab and Del's Cooking Twist). The pan is round, of steel, about two inches (5 cm) deep and 9 to 12 inches (23 to 30 cm) across. The dough is pressed up its wall; cheese lies on the dough, the crushed tomato on top.

Sizes. The pan is 43 px across in the art, 41 on the face: 143 and 137 px to the metre for a pan of 0.30 m. It is about 5 px deep there, 0.04 m. The heads are 13 and 9 px high, which at 0.22 m is 59 and 41 px to the metre: they sit two and a half to three and a half times as far from us as the pie. The pitcher shows 8 to 10 rows above the pie, the rest of it is hidden; the tumblers, near us, 10 and 8 px, are 0.07 m, half their true height. The wedge goes up 25 rows, 0.19 m at the pie's scale, 13 on the face.

Where it departs from them. The crust stands three rows above the pan's rim, higher than most, so that it reads. A wound string would hardly pull a slice down out of a strong hand: that is the joke. No beer, no name, no lettering, and nothing of the day's holiday.

Made here: `pie` and `cast` (a pie as a solid, seen by one slant line of sight through each of nine samples a pixel, with a loose wedge that lifts and turns), `trace`, `bend`, `jug`, `glasses`, `arm`; heads after the bakers of Pretzel Twist.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'deep-dish-pizza'
FRAMES, SPEED = 48, 200
META = {"title": "Deep Dish", "category": "creative",
        "description": "In a tavern booth on a snowy evening a wedge of deep-dish pizza goes up and up, and its one string of cheese will not break. Help comes with a fork. "
                       "#pizza #winter #pixelart"}
# the light text pair, for the dark evening pane behind the clock
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new for this design
    'il_rosewool': pk.make_ramp(['#2A1430', '#582A48', '#8C4A62', '#BA7480', '#E0AAA6', '#F8DED0']),   # the lifter's jumper: dusty rose wool
    'il_booth': pk.make_ramp(['#0C1A22', '#16302E', '#264A40', '#44705A', '#86A484', '#D8E0BE']),   # the booth's padded leather, bottle green
    # ---- from the opener of Illinois, unchanged
    'il_crust': pk.make_ramp(['#4A2418', '#8A4A20', '#C0782C', '#E2A24C', '#F4CA84', '#FEECC4']),
    'il_tomato': pk.make_ramp(['#4A1018', '#8C2018', '#C83A1E', '#E8602C', '#F69660', '#FFD0A4']),
    'il_bluehour': pk.make_ramp(['#0E1C4E', '#1C3678', '#325E9E', '#6490B4', '#AEC0B8', '#F6DCA8']),
    'il_nightsnow': pk.make_ramp(['#101A3C', '#20305A', '#384E7C', '#5C76A0', '#92A6C2', '#D4DCE4']),
    'il_brickshade': pk.make_ramp(['#181630', '#342442', '#5A3850', '#865866', '#B48C8C', '#E4CCC0']),
    'il_shutter_black': pk.make_ramp(['#0A0C1A', '#1A1C2C', '#303442', '#545A66', '#8C9094', '#D0D0C8']),
    'il_iron': pk.make_ramp(['#1C1626', '#3C2A34', '#6A4238', '#9E6444', '#D09468', '#F6D2A2']),
    'il_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'il_timber': pk.make_ramp(['#1A1426', '#3A2A32', '#66483C', '#967050', '#C8A074', '#F0D6A8']),
    'il_lamp': pk.make_ramp(['#44243C', '#8C4838', '#D48436', '#F8BA54', '#FFE092', '#FFF9DE']),
    'il_glass': pk.make_ramp(['#0E1A34', '#203858', '#406280', '#7298AC', '#B0CACC', '#ECF4EA']),
    'il_cheese': pk.make_ramp(['#6A4030', '#B27C34', '#E8B846', '#FAD870', '#FFEEA8', '#FFFCE0']),
    'il_greens': pk.make_ramp(['#0C2428', '#1A4A30', '#388040', '#74B050', '#BCD880', '#F0F8CC']),
    'il_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'il_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'il_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'il_wool': pk.make_ramp(['#2E2A3E', '#5A5058', '#8E7E74', '#BEAC94', '#E4D6BC', '#FCF6E4']),
})
FINE = ('il_bluehour', 'il_nightsnow')   # quarter steps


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


def sky_steps(stops, rows):
    """The sky's step at each row, from (row, step) stops."""
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])


def pvn(x, y, period, seed=0):
    """Smooth value noise that repeats every `period` cells in x, so that what drifts by whole periods closes its loop."""
    x0, y0 = np.floor(x), np.floor(y)
    tx, ty = x - x0, y - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    a, b = _hash(x0 % period, y0, seed), _hash((x0 + 1) % period, y0, seed)
    c, d = _hash(x0 % period, y0 + 1, seed), _hash((x0 + 1) % period, y0 + 1, seed)
    return (a + (b - a) * tx) * (1 - ty) + (c + (d - c) * tx) * ty


# ---- the plan of each version

# cx, cy: the pie's middle on the table (column, row); R: the pan's radius; S, C: sine and cosine of how far we look down; far: the table's far edge; pane: the window's glass (columns, last row); rest, stand: the row of the lifter's hair sitting and standing
PLAN = {
    True: dict(cx=36.5, cy=53.0, R=21.5, S=0.41, C=0.91, far=34, pane=(14, 48, 32), lifter=(5, 16, 5), friend=(58, 15), lamp=(44, 0), jug=(41, 40), glass=((1, 62), (58, 62)), drift=4.0),
    False: dict(cx=34.5, cy=55.0, R=20.5, S=0.38, C=0.925, far=40, pane=(10, 54, 38), lifter=(4, 28, 21), friend=(60, 28), lamp=(59, 0), jug=(43, 44), glass=((1, 62), (58, 62)), drift=4.0),
}
WEDGE = (186.0, 250.0)                                                      # the wedge between two bearings: 180 is left, 270 towards us
# how many rows the wedge hangs over its place in each of the 32 poses (whole rows keep its drawing the same); then the lifter's way out of the seat
UP = {True: [17, 19, 21, 22, 23, 24, 25, 25, 25, 25, 24, 22, 20, 18, 16, 14, 12, 10, 8, 6, 3, 0, 1, 0, 0, 1, 3, 5, 7, 10, 12, 15],
      False: [10, 11, 11, 12, 12, 13, 13, 13, 13, 13, 13, 12, 11, 10, 9, 8, 7, 5, 4, 2, 1, 0, 1, 0, 0, 1, 2, 3, 4, 6, 7, 9]}
STAND = [0, 1, 2, 3, 5, 7, 9, 10, 11, 11, 11, 11, 11, 10, 9, 8, 6, 6, 5, 5, 4, 2] + [0] * 10


# ---- the pie: every pixel looks down along a slant line into a round pan, a pie and one loose wedge

def noise1(a, k, seed):
    """Unlike heights round a circle: value noise over the angle `a` (degrees), k cells to the round."""
    return pvn(np.asarray(a) / 360.0 * k, 0.5 * np.ones_like(np.asarray(a, float)), k, seed)


HERBS = [(18, .46), (58, .66), (97, .40), (124, .68), (152, .50), (205, .60), (222, .36), (232, .70), (262, .60), (287, .34), (306, .70), (338, .58)]
CHEESE = [(4, .70), (38, .40), (78, .62), (110, .20), (140, .70), (176, .52), (212, .74), (228, .52), (250, .30), (278, .72), (318, .44), (350, .28)]
SOLIDS = [('il_shutter_black', 'pan'), ('il_crust', 'crust'), ('il_cheese', 'cheese'), ('il_tomato', 'tomato'), ('il_greens', 'herb'), ('il_steel', 'server')]


def pie(x, y, z, R):
    """What lies at points of a pie in its own axes (y away from us, z up): (material or -1, step)."""
    z = np.broadcast_to(z, x.shape)
    r, a = np.hypot(x, y), np.degrees(np.arctan2(y, x)) % 360
    m, s = np.full(x.shape, -1), np.zeros(x.shape)
    top = 7.6 + 1.5 * noise1(a, 26, 3)                                        # the crust's uneven edge
    edge = (r < R - 0.9) & (r > R - 3.9) & (z < top)
    fill = (r <= R - 3.9) & (z < 6.7 + 0.7 * (vn(x + 40, y * 0.6 + 40, 4.0, 5) - 0.5))
    m[edge] = 1
    s[edge] = (4.6 + 1.9 * (z > top - 1.3) + 1.5 * (noise1(a, 34, 8) - 0.5) - 0.5 * (r > R - 1.6) * (z < top - 1.3))[edge]
    base = fill & (z < 1.3)
    m[base], s[base] = 1, 3.4
    mid = fill & (z >= 1.3) & (z < 5.4)
    m[mid] = 2
    s[mid] = (5.0 + 1.0 * (z > 3.6) - 1.0 * (z < 2.0))[mid]
    sauce = fill & (z >= 5.4)
    m[sauce] = 3
    s[sauce] = (4.9 + 2.2 * (vn(x + 60, y * 0.55 + 60, 3.6, 21) - 0.5) - 0.5 * (r > R - 5.2))[sauce]
    for pts, k, v, rad in ((CHEESE, 2, 5.6, 1.15), (HERBS, 4, 4.2, 1.25)):
        for i, (q, d) in enumerate(pts):
            u, w = np.cos(np.radians(q)) * d * R, np.sin(np.radians(q)) * d * R
            on = fill & (z >= 5.9) & (np.hypot((x - u) * (1.0, 0.72, 1.25)[i % 3], (y - w + (x - u) * (0.0, 0.9, -0.9)[i // 2 % 3]) * (0.62, 0.8, 0.5)[i % 3]) < rad)
            m[on], s[on] = k, v
    return m, s


def cast(P, high, turn, side):
    """Look into the scene of pan, pie and wedge for every pixel; high: how far the wedge is lifted (px), turn: how far it is turned (degrees), side: how far it moved right (px)."""
    R, S, C = P['R'], P['S'], P['C']
    n = 3
    o = (np.arange(n) + 0.5) / n
    sx = (np.arange(N)[None, :, None, None] + o[None, None, None, :]) - P['cx']
    sy = P['cy'] - (np.arange(N)[:, None, None, None] + o[None, None, :, None])
    sx, sy = np.broadcast_arrays(sx, sy)
    shape = sx.shape
    near, mat, tone = np.full(shape, 1e9), np.full(shape, -1), np.zeros(shape)
    for z in np.arange(9.4, -1.6, -0.3):                                      # down through the pan and the pie that stays
        y = (sy - z * C) / S
        if z >= 0:
            r, a = np.hypot(sx, y), np.degrees(np.arctan2(y, sx)) % 360
            m, s = pie(sx, y, z, R)
            gone = (a > WEDGE[0]) & (a < WEDGE[1]) if high > 0.3 else np.zeros(shape, bool)
            seam = (m >= 0) & ((np.abs(a - WEDGE[0]) * r < 34) | (np.abs(a - WEDGE[1]) * r < 34)) & (r > 3) & (z > 5)
            s = s - 0.7 * seam
            m[gone] = -1
            if high > 0.3:                                                    # the wedge's shadow on the pie below it
                c, d = np.cos(np.radians(-turn)), np.sin(np.radians(-turn))
                u, w = (sx - side) * c - y * d, (sx - side) * d + y * c
                q = np.degrees(np.arctan2(w, u)) % 360
                s = s - (1.4 - 0.9 * min(1.0, high / 14.0)) * ((q > WEDGE[0]) & (q < WEDGE[1]) & (np.hypot(u, w) < R) & (z > 4))
            wall = (r >= R - 0.9) & (r < R) & (z < 5.2)
            floor = (r < R) & (z < 0.6) & (m < 0)
            m[wall | floor] = 0
            s = np.where(wall, 1.6 + 2.6 * (z > 4.2) + 0.9 * (sx > R * .5) * (z <= 4.2), np.where(floor, 1.6, s))
            new = (m >= 0) & (y * C - z * S < near)
            near, mat, tone = np.where(new, y * C - z * S, near), np.where(new, m, mat), np.where(new, s, tone)
    c, d = np.cos(np.radians(-turn)), np.sin(np.radians(-turn))
    mid = np.radians(sum(WEDGE) / 2)
    for z in np.arange(9.4, -1.6, -0.3):                                      # and through the wedge with the server under it
        y = (sy - (z + high) * C) / S
        x = sx - side
        u, w = x * c - y * d, x * d + y * c                                   # turned back into the pie's own axes
        a = np.degrees(np.arctan2(w, u)) % 360
        along, across = u * np.cos(mid) + w * np.sin(mid), -u * np.sin(mid) + w * np.cos(mid)
        m, s = pie(u, w, z, R) if z >= 0 else (np.full(shape, -1), np.zeros(shape))
        m[~((a > WEDGE[0]) & (a < WEDGE[1]))] = -1
        if high <= 0.3:
            m[:] = -1
        blade = (high > 4) & (z < 0) & (z > -1.0) & (along > 5) & (along < R - 2) & (np.abs(across) < 0.30 * along)
        m[blade], s[blade] = 5, 5.0
        new = (m >= 0) & (y * C - (z + high) * S < near)
        near, mat, tone = np.where(new, y * C - (z + high) * S, near), np.where(new, m, mat), np.where(new, s, tone)
    return mat, tone


_CAST = {}


def pie_layer(T, art, high, turn, side):
    """Each pixel takes the material most of its nine samples show, and their middle tone."""
    key = (art, round(high, 2), round(turn, 1), round(side, 2))
    if key not in _CAST:
        mat, tone = cast(PLAN[art], *key[1:])
        votes = np.stack([(mat == k).sum((2, 3)) for k in range(-1, len(SOLIDS))])
        win = votes.argmax(0) - 1
        on = mat == win[..., None, None]
        _CAST[key] = win, (tone * on).sum((2, 3)) / np.maximum(1, on.sum((2, 3)))
    win, step = _CAST[key]
    for k, (ramp, _) in enumerate(SOLIDS):
        T.put(win == k, ramp, whole(step, 2))


# ---- the room

FLAKES = {True: [(18, 3), (23, 9), (28, 1), (31, 12), (36, 6), (41, 14), (46, 4), (49, 10)],
          False: [(12, 2), (16, 7), (21, 4), (26, 0), (30, 6), (34, 3), (38, 7), (41, 1), (47, 5), (51, 2)]}


def pane(T, art, p):
    """The evening outside: deep blue, roofs under snow, a drift on the sill, slow flakes."""
    P = PLAN[art]
    x0, x1, low = P['pane']
    glass = box(x0, 3 if art else 0, x1, low)
    T.put(glass, 'il_bluehour', whole(sky_steps([(0, 0.8), (low * .55, 1.6), (low, 2.8)], YY), 4))
    roof = np.full((N, N), low - 4.0)
    for a, b, up in ((0, 17, 7), (18, 24, 5), (27, 35, 8), (36, 41, 6), (47, 63, 9)):
        roof[(XX >= a) & (XX <= b)] = low - up
    T.put(glass & (YY >= roof), 'il_nightsnow', 5.4)
    T.put(glass & (YY >= roof + 1), 'il_brickshade', 1.4)
    drift = low - 1.6 - 1.6 * vn(XX, 0 * XX, 9.0, 12) - 2.2 * np.clip((x0 + 6 - XX) / 6, 0, 1) - 2.8 * np.clip((XX - x1 + 7) / 7, 0, 1)
    T.put(glass & (YY >= drift), 'il_nightsnow', whole(6.6 - 1.2 * (YY > drift + 1.4), 2))
    for n, (x, y) in enumerate(FLAKES[art]):
        for k in range(0, 48, 16 if art else 8):                              # half a row a pose: after 32 poses each flake lies where the one 16 rows further down lay
            row = (y + n % 2 / 2 + p / 2) % 16 + k - 13
            i, j = int(round(x + 1.6 * np.sin((row + x) / 5.0))), int(np.floor(row))
            if x0 <= i <= x1 and (3 if art else 28) <= j < float(drift[0, min(63, i)]):
                T.dot(i, j, 'il_nightsnow', min(6.4 if art or j > 29 else 4.4 + 0.9 * (j - 28), 5.0 if n % 3 == 1 else 9))


def room(T, art):
    """Dark boards, the window's frame, the padded backs of the booth and the lamp."""
    P = PLAN[art]
    x0, x1, low = P['pane']
    glass = box(x0, 3 if art else 0, x1, low)
    wall = ~glass
    T.put(wall, 'il_timber', whole(1.7 + 0.5 * vn(XX, YY / 6, 3.0, 2), 2))
    T.put(wall & (np.isin(XX, (5, 59))), 'il_timber', 1.0)
    frame = box(x0 - 2, 1 if art else -1, x1 + 2, low + 2) & wall
    T.put(frame, 'il_timber', 3.4)
    T.put(box(x0 - 2, low + 1, x1 + 2, low + 1), 'il_timber', 4.6)
    top = P['friend'][1] - 3
    for on in (XX <= x0 - 3, XX >= x1 + 3):
        T.put(on & (YY >= top), 'il_booth', whole(2.6 - 0.05 * (YY - top), 2))
        T.put(on & (YY >= top) & (YY < top + 1), 'il_timber', 4.0)


def lamp(T, art):
    x, y = PLAN[art]['lamp']
    T.put(box(x, 0, x, 2), 'il_shutter_black', 2.0)
    for j, w in enumerate((1, 2, 3, 4, 5) if art else (1, 2, 3)):
        T.put(box(x - w, y + 3 + j, x + w, y + 3 + j), 'il_iron', whole(4.6 - 1.4 * ((XX - x) / w), 2))
    k = 5 if art else 3
    T.put(box(x - k + 1, y + 3 + k, x + k - 1, y + 3 + k), 'il_lamp', 8.5)


def table(T, art):
    P = PLAN[art]
    f = P['far']
    edge = (YY - f) * 0.62
    on = (YY >= f) & (XX >= 12 - edge) & (XX <= 60 + edge)
    glow = np.exp(-(((XX - P['cx'] - 3) / 26) ** 2 + ((YY - f - 8) / 15) ** 2))
    plank = np.round((XX - P['cx']) / (0.55 + (YY - f) * 0.022) / 11.0)
    seam = shifted(plank, 1, 0) != plank
    T.put(on, 'il_timber', whole(3.2 + 1.7 * glow - 0.8 * seam, 2))
    T.put(on & (YY < f + 1), 'il_timber', 5.2)


JUG = {True: ['rrrrrrrr...',
              '..ottttohh.',
              '..otttto..h',
              '.oWWWWWo..h',
              'olwwwwwwo.h',
              'olwwwwwwohh',
              'olwwwwwwo..',
              'olwwwwwwo..',
              'owwwwwwwo..',
              '.offfffo...'],
       False: ['rrrrrr...',
               '.otttohh.',
               '.ottto..h',
               '.oWWWo..h',
               'olwwwwo.h',
               'olwwwwohh',
               'olwwwwo..',
               'olwwwwo..',
               'owwwwwo..',
               '.offfo...']}


def jug(T, art):
    """A clear pitcher half full of water: spout to the left, handle to the right, the table seen through its empty neck."""
    x, foot = PLAN[art]['jug']
    T.sprite(JUG[art], x, foot, {k: ('il_glass', v) for k, v in dict(r=9.0, o=7.4, h=7.4, W=8.4, w=4.0, l=5.6, f=5.0).items()} | {'t': ('il_timber', 5.0)})


TUMBLER = {True: ['rrrrrr', 'o....u', 'o....u', 'oWWWWu', 'oiiwwu', 'oiiwwu', '.owwu.', '.owwu.', '.owwu.', '.ffff.'],
           False: ['rrrrr', 'o...u', 'oWWWu', 'oiiwu', 'oiiwu', '.owu.', '.owu.', '.fff.']}


def glasses(T, art):
    """A tumbler of water with ice for each, near us at the corners of the table; the table shows through where it is empty."""
    for x, foot in PLAN[art]['glass']:
        T.sprite(TUMBLER[art], x, foot, {k: ('il_glass', v) for k, v in dict(r=8.0, w=4.4, W=7.0, i=6.4, o=6.8, u=5.6, f=6.2).items()})


# ---- the two at the table: h, H hair; s skin, S its shade; e eye; n nose; m mouth; d a shut eye
SIDE = {True: ['...hhhhh.....',
               '..hhHHHhh....',
               '.hhhhHhhhhh..',
               '.hhhhhhhHhh..',
               '.hhHhsssss...',
               '.hhhssssss...',
               '.hhSssssess..',
               '..hSsssssssn.',
               '..hssssssss..',
               '...ssssssss..',
               '...ssssssss..',
               '...ssssssss..',
               '....ssssss...'],
        False: ['..hhhh...',
                '.hhHHhh..',
                '.hhhhhhh.',
                '.hhsssss.',
                '.hSssses.',
                '..hsssssn',
                '..ssssss.',
                '...sssss.',
                '...ssss..']}
# the friend's: short silver curls, a high forehead, the hair low behind the ear
CURLS = {True: ['...hhhhh.....',
                '..hhHHhhh....',
                '.hhhhHhhhh...',
                '.hhhhhhhhs...',
                '.hhHHhssss...',
                '.hhhhsssss...',
                '.hhhssssess..',
                '..hhsssssssn.',
                '..hhsssssss..',
                '...ssssssss..',
                '...ssssssss..',
                '...ssssssss..',
                '....ssssss...'],
         False: ['..hhhh...',
                 '.hhHHhh..',
                 '.hhhhhss.',
                 '.hhhssss.',
                 '.hhssses.',
                 '..hsssssn',
                 '..hsssss.',
                 '...sssss.',
                 '...ssss..']}
FRONT = {True: ['...hhhhhh...',
                '..hhHHHhhh..',
                '.hhhhHhhhhh.',
                '.hhhhhhhhhh.',
                '.hsshsshssh.',
                '.hssssssssh.',
                'SssessssessS',
                'SsssssnssssS',
                '.sssssnssss.',
                '.ssssssssss.',
                '.ssssssssss.',
                '..ssssssss..',
                '...ssssss...'],
         False: ['..hhhhh..',
                 '.hhHHhhh.',
                 '.hhhhhhh.',
                 '.hsshssh.',
                 'SsesssesS',
                 'SsssnsssS',
                 '.sssssss.',
                 '.sssssss.',
                 '..sssss..']}
# one pixel at the front edge, and its corner one pixel back: up for a smile, down for a worry
MOUTH = {(True, 'front'): {'flat': [(5, 10), (6, 10)]}, (False, 'front'): {'flat': [(4, 7)]},
         (True, 'side'): {'flat': [(10, 10)], 'glad': [(10, 10), (9, 9)], 'worry': [(10, 10), (9, 11)], 'none': []},
         (False, 'side'): {'flat': [(7, 7)], 'glad': [(7, 7), (6, 6)], 'worry': [(7, 7), (6, 8)], 'none': []}}


def skin(v):
    """One tone for the whole face; only the ear's shade, the nose, the mouth and a shut eye leave it, each by a step (the mouth's corner by half)."""
    return dict(s=('il_skin', v), S=('il_skin', v - 0.9), n=('il_skin', v + 1.2), m=('il_skin', v - 1.0), c=('il_skin', v - 0.5), d=('il_skin', v - 1.0), e=('il_hair', 0.0))


INK = {'lifter': dict(skin(6.5), h=('il_hair', 4.2), H=('il_hair', 5.6)), 'friend': dict(skin(4.0), h=('il_hair', 7.8), H=('il_hair', 8.8))}


def head(T, art, who, x, y, front=False, mood='flat', shut=False):
    """One head: x its middle, y its top row; in profile the lifter looks right and the friend left."""
    rows = [list(r) for r in (FRONT if front else SIDE if who == 'lifter' else CURLS)[art]]
    if shut:
        rows = [['d' if c == 'e' else c for c in r] for r in rows]
    for k, (i, j) in enumerate(MOUTH[art, 'front' if front else 'side'][mood]):
        rows[j][i] = 'c' if k and not front else 'm'
    rows = [''.join(r) for r in rows]
    w = len(rows[0])
    left = who == 'friend'
    T.sprite(rows, x - (w - 1 - w // 2 if left else w // 2), y + len(rows) - 1, INK[who], flip=left)


CLOTH = dict(lifter=('il_rosewool', 4.0), friend=('il_wool', 5.4))


def torso(T, art, who, x, y):
    """Shoulders under a head whose top row is y."""
    n = y + (13 if art else 9)
    w = 8 if art else 6
    f = w - (3 if who == 'friend' and art else 0)                             # the friend's chest leaves the pitcher's handle free
    name, v = CLOTH[who]
    T.put(box(x - 2, n - 1, x + 1, n), 'il_skin', INK[who]['S'][1])
    body = poly([(x - 3, n), (x + 4, n), (x + w - 1, n + 2), (x + w + 1, n + 5), (x + w + 1, 64), (x - f, 64), (x - f, n + 5), (x - f + 2, n + 2)])
    T.put(body, name, whole(v - 0.5 * (YY + 0.5 * np.abs(XX - x) > n + 11) - 0.5 * (YY + 0.5 * np.abs(XX - x) > n + 22) - 0.8 * (np.abs(XX - x) > w - 2) + 0.7 * (YY <= n + 1), 2))
    if who == 'friend':
        T.put(body & (YY >= n + 5) & (YY < n + 8), 'il_denim', 2.4)


def thick(a, b, ra, rb):
    """The pixels of a limb from a to b, half widths ra and rb."""
    (x0, y0), (x1, y1) = a, b
    dx, dy = x1 - x0, y1 - y0
    t = np.clip(((XX - x0) * dx + (YY - y0) * dy) / max(dx * dx + dy * dy, 1e-6), 0, 1)
    return np.hypot(XX - x0 - t * dx, YY - y0 - t * dy) <= ra + (rb - ra) * t


BONE = {True: 8.5, False: 6.5}                                              # the upper arm, and the forearm to the wrist: no arm changes length


def elbow(a, c, bone, turn):
    """The elbow between shoulder a and wrist c for two bones of one length, on the side `turn` (1 or -1)."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    far = np.hypot(dx, dy)
    if far > 2 * bone:
        raise ValueError(f'the wrist at {c} is {far:.1f} from the shoulder at {a}, the arm is {2 * bone}')
    k = np.sqrt(bone ** 2 - far ** 2 / 4) / max(far, 1e-6) * turn
    return a[0] + dx / 2 - dy * k, a[1] + dy / 2 + dx * k


def arm(T, art, who, a, c, hand, flat=False):
    """A sleeve from shoulder a to wrist c, its elbow low and away from the table's middle, and the hand's sprite on it, its middle at c."""
    turn = 1 if who == 'lifter' else -1
    b, other = (elbow(a, c, BONE[art], t) for t in (turn, -turn))
    if b[1] < min(a[1] - 1, other[1]):                                        # never up over the shoulder when it can hang under it
        b = other
    name, v = CLOTH[who]
    r = 2.1 if art else 1.6
    sl = thick(a, b, r, r) | thick(b, c, r, r - 0.4)
    near = shifted(sl, 0, 1) | shifted(sl, 0, -1) | shifted(sl, 1, 0) | shifted(sl, -1, 0)
    T.lift(near & ~sl & T.isa(name) & (YY > a[1]), -1.2)                      # a darker edge, where the sleeve lies over the same wool
    T.put(sl, name, v)
    T.lift(sl & ~shifted(sl, 0, 1), 0.5)
    T.lift(sl & ~shifted(sl, 0, -1), -0.6)
    rows = (REST if flat else HAND)[art]
    s = INK[who]['s'][1]
    cuff = thick(((b[0] + 3 * c[0]) / 4, (b[1] + 3 * c[1]) / 4), c, r - 0.6, r - 0.6)
    T.lift(cuff & T.isa(name), 1.4 if who == 'friend' else -0.9)
    T.sprite(rows, int(round(hand[0] - (len(rows[0]) - 1) / 2)), int(round(hand[1])) + len(rows) // 2, dict(s=('il_skin', s), l=('il_skin', s + 0.8), S=('il_skin', s - 0.9)), flip=who == 'friend')


HAND = {True: ['.ll.', 'lsss', 'ssSs', '.SS.'], False: ['.ll', 'lss', 'sS.']}
REST = {True: ['llll', 'sssS'], False: ['lll', 'ssS']}                         # a hand lying on the table


# ---- string, fork and the tale

def trace(T, pts, name, step, wide=0):
    """A line one pixel wide through points, with no doubled corners."""
    out = []
    for x, y in pts:
        q = (int(round(x)), int(round(y)))
        if not out or q != out[-1]:
            out.append(q)
    k = 1
    while k < len(out) - 1:
        a, b = out[k - 1], out[k + 1]
        if max(abs(a[0] - b[0]), abs(a[1] - b[1])) <= 1:
            out.pop(k)
        else:
            k += 1
    for i, (x, y) in enumerate(out):
        T.dot(x, y, name, step)
        if i < wide or i >= len(out) - wide:
            T.dot(x + 1, y, name, step - 1.2)
    return out


def bend(a, q, b, n=80):
    t = np.linspace(0, 1, n)[:, None]
    a, q, b = (np.array(v, float) for v in (a, q, b))
    return (1 - t) ** 2 * a + 2 * t * (1 - t) * q + t * t * b


def lifted(art, p):
    P = PLAN[art]
    u = UP[art][p]
    s = u / max(UP[art])
    return u / P['C'], -62.0 * float(ease(s * 2.0)), float(round(P['drift'] * s))


# the friend's hand, the fork's tines (None: it lies out of sight in the lap) and how much cheese is wound on them; pose 0 is the rest
FORK = {True: {0: ((58.5, 43), None, 0), 7: ((55, 40), None, 0), 8: ((51, 41), (46, 37), 0), 21: ((50, 35), (46, 30), 1), 22: ((53, 32), (51, 26), 1), 23: ((53, 32), (51, 26), 0.5), 24: ((53, 36), (50, 31), 0), 25: ((55, 40), (51, 36), 0)},
        False: {0: ((58, 48), None, 0), 7: ((55, 45), None, 0), 8: ((50, 44), (46, 41), 0), 21: ((51, 41), (47, 37), 1), 22: ((55, 41), (55, 36), 1), 23: ((55, 41), (55, 36), 0.5), 24: ((55, 43), (54, 39), 0), 25: ((55, 45), (52, 42), 0)}}
for _art, _q, _f in ((True, (47, 41), (42, 37)), (False, (47, 44), (42, 41))):
    for _p in range(9, 21):
        FORK[_art][_p] = _q, _f, (_p - 8) / 12


def scene(p, art):
    p %= BEATS
    P = PLAN[art]
    T = Tones()
    room(T, art)
    pane(T, art, p)
    lamp(T, art)
    high, turn, side = lifted(art, p)
    lx, low, up = P['lifter']
    ly = low - int(round((low - up) * STAND[p] / 11))
    fx, fy = P['friend']
    torso(T, art, 'lifter', lx, ly)
    torso(T, art, 'friend', fx, fy)
    front = 22 <= p <= 24
    head(T, art, 'lifter', lx, ly, front, 'flat' if front or 6 <= p <= 9 else 'worry' if 10 <= p <= 21 else 'glad', p == 23)
    head(T, art, 'friend', fx, fy, False, 'none' if p in (22, 23) else 'flat' if p in (21, 25) else 'glad', 22 <= p <= 26)
    table(T, art)
    name, v = CLOTH['friend']                                                 # the friend leans on the table's edge
    T.put(box(fx - (5 if art else 4), P['far'], 63, P['far'] + (6 if art else 4)) & T.isa('il_timber'), name, v - 0.5)
    jug(T, art)
    glasses(T, art)
    pie_layer(T, art, high, turn, side)
    R, S, C = P['R'], P['S'], P['C']
    mid = np.radians(sum(WEDGE) / 2 + turn)

    def at(r, z):                                                              # a point on the server's own line
        return P['cx'] + side + r * np.cos(mid), P['cy'] - (z + high) * C - r * np.sin(mid) * S
    reach = float(np.clip(1.15 - high / 9.0, 0, 1))                           # down at the pan: the handle stands up to the hand and the shoulder dips
    a, b = at(R - 1, 7.5 if high < 6 else 1.0), at(R + 5, 8.5 + (4.0 if art else 2.4) * reach)
    for d, v in ((1, 4.4), (0, 7.4)):
        trace(T, bend((a[0], a[1] + d), ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + d), (b[0], b[1] + d)), 'il_steel', v)
    n = ly + (13 if art else 9)
    sh = (lx + (4.5 if art else 4) + reach, n + 4 + (2.0 if art else 1.2) * reach)
    hand = (b[0] - 1, b[1])
    arm(T, art, 'lifter', sh, (hand[0] - 1, hand[1] + 1), hand)
    # the string
    tip = (P['cx'] + side - 1, P['cy'] - (high + 2.5) * C)
    root = (P['cx'] - 1, P['cy'] - 5.5 * C)
    if high > 5 and (p < 9 or p > 24):                                       # thick while it is short, thin when it is long
        trace(T, bend(tip, (tip[0] + 1.5, root[1] + 1), root), 'il_cheese', 8.4, {29: 6, 30: 6, 31: 5, 0: 4, 1: 3}.get(p, 2))
    q, f, ball = FORK[art].get(p, FORK[art][0])                                 # the hand, the tines, the cheese on them
    if 9 <= p <= 20:
        if high > 0.3:
            trace(T, bend(tip, (max(tip[0], f[0]) + 1, (tip[1] + f[1]) / 2 + 2), f), 'il_cheese', 8.4, 1)
        trace(T, bend(f, (f[0] - 1, root[1]), root), 'il_cheese', 8.4, 1)
    if p == 21:                                                               # it has snapped: one end hangs from the fork, one stands on the pie
        trace(T, bend(f, (f[0], f[1] + 5), (f[0] - 1, f[1] + 6)), 'il_cheese', 8.4)
        trace(T, bend(root, (root[0] + 2, root[1]), (root[0] + 2, root[1] - 2)), 'il_cheese', 8.4)
    if f:
        trace(T, bend(f, f, q, 20), 'il_steel', 8.8)
    if f and not ball:                                                        # two tines
        T.dot(f[0] + 1, f[1] - 1, 'il_steel', 8.8)
    if ball:
        w = 0.8 + (1.5 if art else 0.9) * ball
        on = box(f[0], f[1], f[0] + (w >= 1), f[1] + (w >= 1)) if w < 1.42 else np.hypot(XX - f[0], YY - f[1]) < (w if w < 1.9 else 2.3)      # never a small disc: that is a plus sign
        T.put(on, 'il_cheese', whole(6.4 - 0.5 * (XX - f[0] + YY - f[1]) - 1.2 * ((np.round(XX - f[0] - YY + f[1]) + p) % 3 == 0), 2))
    rest = q == FORK[art][0][0]
    fsh = (fx - (1 if art else 0), fy + (18 if art else 13))
    arm(T, art, 'friend', fsh, (q[0] + (3.5 if rest and art else 2), q[1] - 0.5 * rest), q, rest)
    im = np.zeros((N, N, 3))
    T.lay(im)
    x, y = P['lamp']
    glow = np.exp(-(((XX - x) / (15.0 if art else 5.0)) ** 2 + ((YY - y - 11) / (9.0 if art else 6.0)) ** 2)) * np.clip((YY - y - (8 if art else 6)) / 4.0, 0, 1) * 0.22
    glow = whole(glow, 24)[..., None]
    return im * (1 - glow) + np.array(rgb('#F8BA54'), float) * glow


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'deep dish')


if __name__ == '__main__':
    skies = {'evening pane': [(y, pk.shade('il_bluehour', 0.8 + 0.8 * y / 21)) for y in range(0, 26, 5)]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
