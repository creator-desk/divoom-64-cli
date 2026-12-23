"""speicherstadt-dusk: Hamburg's Speicherstadt at blue hour, brick warehouses straight out of the canal, a low lit bridge and an open launch whose wake shakes the reflections; Germany, on a 64x64 LED panel.

The picture. We look up a canal that runs away from us and bends to the right. On the left the nearest warehouse stands large, its foot in the water: a stepped gable, loading doors one above another under a hoist, narrow dark windows
with a few lamps on, a round stair turret glowing on every landing. Smaller gables, copper roofs and turrets follow on both sides, and a last warehouse closes the view. Lamps along the waterline warm the brick; the sky goes from
cobalt to a pale green-blue behind the roofs. A low iron bridge with small steady lamps along its arch crosses in the middle distance, two people at its rail. The water is calm: broad dark red under the walls, blue between them, and under the
lit turrets, windows and lamps a few level dashes of amber and gold.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat: 32 poses). The launch passes and goes out at the left (pose 14). Its wake opens in a V from the bow and breaks the dashes into short pieces, which join
again in about twelve poses. Behind a loading door a lamp comes on (6-9), a crate is let down on the rope to a lower door (10-20), somebody takes it in, the hook goes up and the lamps go out (24-27). A cyclist rides over the bridge (8-30). The
gull leaves its pile when the wash comes (12) and glides back to it (19-23).

How the loop closes. The launch that comes round the bend and under the bridge late in the loop is the next one, drawn the same, a whole loop behind the one that left; the wake of the first is still worked out while the second
sets out hidden behind the right row. The cyclist comes out of one street and goes into the other. The gull goes out at the right edge and comes back in there. The water's noise slides whole periods.

The face. Clock and date stand on plain sky, de_blue 2.4 to 5.4; the scene is built again for a lower horizon, with the tall rows in the side columns and every gable between them below row 28.

The place, from written sources, and one photograph looked at for facts of shape: warehouses about 28 m deep with five to seven floors of 2.75-2.95 m and a winch at each gable, doors to the water and to the street, copper
roofs and turrets, canals 20-25 m wide, low bridges; a harbour launch of 1926 was 13.4 m by 3.15 m, open, with a small deckhouse forward. This is an invented canal in that manner: no real block, bridge or boat, no name, and
nothing modern in sight.

Scale. One pinhole camera for each version, 9 m over the water. The canal is drawn 36 m wide in the art and 47 m on the face, not 20-25, so that the fronts can be seen at all. Floors 3 m, eaves 19.5-22 m, gables to 29 m. The launch, 13.4 m,
goes through the same camera as the walls and so is true to them. People on board are about one and a half times their true height, those on the bridge about three times, so that they read. The gull stands close to us, and is about twice life.

From the series' opener (rhine_castle.py): the de_* ramps, the light text pair, beat, vn, pvn, ease, whole, colours, Tones, box, shifted. Its own: `row_of_warehouses` and `details` (a wall in perspective, column by column),
`bridge`, `doubles` and `water` (the reflections, made simple once and then stirred), `quiet` (no lone pixels in the water), `wake` (worked out in metres), `launch` (a small solid model through the camera, by majority of points), `moustache`, `riders`, `folk`, `hoist`, `pile`."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'speicherstadt-dusk'
FRAMES, SPEED = 48, 200
META = {"title": "Warehouse City", "category": "creative",
        "description": "Blue hour in Hamburg's Speicherstadt: brick warehouses rise straight out of the canal, a launch comes under the lit bridge, and its wake shakes the amber reflections until they close again behind it. "
                       "#hamburg #speicherstadt #pixelart"}
# the series' light text pair, for dusk and the blue hour
TEXT = ('#FFF6EA', '#FFD482')

pk.register_ramps({                     # copied from rhine_castle.py, the series' opener
    'de_blue': pk.make_ramp(['#0A1230', '#142250', '#243C72', '#3F6190', '#7C9CB4', '#C8D8D6']),
    'de_canal': pk.make_ramp(['#070C20', '#101B38', '#1E3252', '#3A5470', '#7A8C98', '#D2CDB8']),
    'de_foam': pk.make_ramp(['#3C546A', '#6C8898', '#A0B6BA', '#CEDAD4', '#EEECDE', '#FFFAEC']),
    'de_slate': pk.make_ramp(['#141A2E', '#2A3248', '#485268', '#727E90', '#A6AEB2', '#DEDCCC']),
    'de_sandstone': pk.make_ramp(['#2A2840', '#524E62', '#807472', '#AE9678', '#DABD90', '#FBE6BE']),
    'de_brick': pk.make_ramp(['#22142A', '#4A2236', '#7C363A', '#AA5442', '#D68A62', '#F6C89C']),
    'de_yellowbrick': pk.make_ramp(['#2E2838', '#5E4C46', '#947648', '#C4A05A', '#E6C884', '#FFECBC']),
    'de_copper': pk.make_ramp(['#14303A', '#26525A', '#44807C', '#74A898', '#AECCB4', '#E6EED6']),
    'de_plaster': pk.make_ramp(['#42547E', '#7288B0', '#A2B4CE', '#D2D0CC', '#F6E3BC', '#FFF5DE']),
    'de_timber': pk.make_ramp(['#1A1420', '#38282E', '#5E4238', '#8C664A', '#BE946A', '#EECC9C']),
    'de_limewood': pk.make_ramp(['#3C2830', '#745040', '#AC7E54', '#D8AE74', '#F4D6A2', '#FFF2D4']),
    'de_iron': pk.make_ramp(['#0C1020', '#1E2434', '#363E4E', '#5A626C', '#8E9090', '#D0C8B4']),
    'de_steel': pk.make_ramp(['#182234', '#364458', '#5E6E80', '#8E9CA6', '#C0C6C4', '#F0ECDC']),
    'de_hull': pk.make_ramp(['#0E1E30', '#17344A', '#265468', '#4A7E8A', '#8CB0B0', '#D8E4D4']),
    'de_lamp': pk.make_ramp(['#3A2234', '#7E4434', '#C87C34', '#F8B44A', '#FFDC8C', '#FFF7DC']),
    'de_paint_yellow': pk.make_ramp(['#4E3038', '#966430', '#DA9C2C', '#FCCB46', '#FFE78C', '#FFF9D4']),
    'de_heron': pk.make_ramp(['#141A2C', '#303C54', '#56687E', '#8496A6', '#BEC8CA', '#F8F2E4']),
    'de_skin': pk.make_ramp(['#30162A', '#66342E', '#A05C3C', '#D69262', '#F6C29A', '#FFE8D2']),
    'de_hair': pk.make_ramp(['#120E16', '#2C1E22', '#563628', '#885A38', '#C0905C', '#ECD8B0']),
    'de_denim': pk.make_ramp(['#141C34', '#263654', '#42587C', '#6C84A0', '#A2B4C0', '#DEE4DE']),
    'de_cloth_red': pk.make_ramp(['#34122E', '#701A32', '#AC2A32', '#DA4E3E', '#F6906E', '#FFD8BE']),
    'de_cloth_yellow': pk.make_ramp(['#4C303A', '#926232', '#D49A30', '#F8C84C', '#FFE692', '#FFF8D6']),
    'de_cloth_green': pk.make_ramp(['#10262A', '#1C4A3A', '#306E44', '#5C9A54', '#A0C680', '#E4F0C8']),
    'de_cloth_teal': pk.make_ramp(['#0E2A48', '#125870', '#1C8C92', '#4EC0B4', '#A2E2CE', '#EAF8EA']),
    'de_cloth_navy': pk.make_ramp(['#0E1430', '#1C284E', '#344672', '#6076A0', '#9EB2CA', '#E4EAEC']),
    'de_cloth_plum': pk.make_ramp(['#22143E', '#482A66', '#76468C', '#A67CB6', '#D6B6D8', '#F6ECF0']),
})
FINE = ('de_blue', 'de_canal', 'de_foam')                 # quarter steps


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


def pvn(x, y, period, seed=0):
    """Smooth value noise that repeats every `period` cells in x, so that what drifts by whole periods closes its loop."""
    x0, y0 = np.floor(x), np.floor(y)
    tx, ty = x - x0, y - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    a, b = _hash(x0 % period, y0, seed), _hash((x0 + 1) % period, y0, seed)
    c, d = _hash(x0 % period, y0 + 1, seed), _hash((x0 + 1) % period, y0 + 1, seed)
    return (a + (b - a) * tx) * (1 - ty) + (c + (d - c) * tx) * ty


# ---- the plan of each version: one pinhole camera, looking straight up the canal

# f: pixels; v: the column the canal runs to; h: the horizon's row; e: the eye's height over the water, m; a, b: from the eye's line to the left and the right row, m; end: how far off the left row stops at the
# warehouse that closes the view; turn: how far off the right row stops, where the canal bends away behind it; near, off: the two bridges; sky: (row, step) on de_blue
PLAN = {
    True: dict(f=52.0, v=49.0, h=29.0, e=9.0, a=26.0, b=10.5, end=125.0, turn=80.0, near=50.0, off=98.0, sky=[(0, 2.6), (8, 4.0), (16, 6.0), (23, 7.6), (30, 8.6)],
               path=[(0, 26, 104), (6, 13, 91), (9, 3, 74), (12, 1, 58), (15, 0, 44), (18, -1.5, 31.5), (21, -4.2, 24.5), (24.5, -7.6, 20.8), (28, -11.6, 18), (31.5, -16.2, 15.8), (35, -21.4, 14.2), (39, -28, 12.7)], pile=(53, 53)),
    False: dict(f=52.0, v=45.0, h=42.0, e=9.0, a=33.0, b=14.5, end=130.0, turn=84.0, near=52.0, off=100.0, sky=[(0, 2.4), (12, 3.6), (25, 5.4), (32, 7.2), (42, 8.8)],
                path=[(0, 34, 108), (6, 17, 95), (9, 4, 78), (12, 2, 62), (15, 1, 48), (18.5, -3, 36), (21, -8, 31), (24.5, -14, 27.6), (28, -20.5, 25.4), (31.5, -27.5, 24), (35, -35, 23), (39, -44, 22.4)], pile=(54, 55)),
}
FLOOR = 3.0                            # metres from floor to floor


def zcol(P, x, side):
    """How far off the wall of a side (-1 left, 1 right) stands at the column position x, in metres."""
    return P['f'] * (P['a'] if side < 0 else P['b']) / np.maximum(side * (np.asarray(x, float) - P['v']), 1e-3)


def xcol(P, z, side):
    """The column position where a wall's point at distance z stands."""
    return P['v'] + side * P['f'] * (P['a'] if side < 0 else P['b']) / z


def rowof(P, z, h):
    """The row position of a point h metres over the water at distance z."""
    return P['h'] + (P['e'] - h) * P['f'] / z


# the warehouses from near to far: (from, to, eave, gable, turret places, hoist places, brick step). Distances and heights in metres. gable: (middle, half width, rise, 'step' or 'point') or None
LEFT = [
    (20, 46.5, 20.5, [(35.8, 6.4, 5.6, 'step')], [43.6], [35.8], 3.2),
    (53.5, 76, 19.5, [(61.0, 6.0, 6.5, 'point')], [70.0], [61.0], 2.7),
    (76, 100, 22.0, [(86.0, 7.0, 7.0, 'step')], [], [86.0], 3.3),
    (100, 125, 20.0, [(112.0, 7.0, 6.0, 'point')], [105.0], [], 2.7),
]
RIGHT = [
    (12, 46.5, 21.5, [(33.0, 5.5, 7.0, 'point')], [42.0], [33.0], 2.5),
    (53.5, 80, 19.5, [(64.0, 7.0, 6.5, 'step')], [74.0], [64.0], 2.8),
]
LIT = {(0, 1, 1), (0, 1, 4), (0, 3, 2), (0, 4, 5), (0, 6, 0), (0, 7, 3), (0, 2, 5), (0, 9, 1), (0, 5, 3), (1, 1, 3), (1, 4, 1), (1, 5, 4), (2, 2, 2), (2, 5, 4), (3, 3, 3), (5, 1, 2), (5, 4, 4), (5, 7, 1), (5, 10, 3), (5, 12, 5), (6, 2, 3), (6, 5, 5),
       (6, 7, 2)}


def rows_of(art, side):
    """The warehouses of one side; on the face the nearest one's gable, hoist and turret stand a little further along, so that they are in view."""
    if side > 0:
        return RIGHT
    if art:
        return LEFT
    z0, z1, eave, ((_, half, rise, kind),), _, _, tone = LEFT[0]
    return [(z0, z1, eave, [(39.4, half, rise, kind)], [44.2], [39.9], tone)] + LEFT[1:]


STEPS = {**dict.fromkeys((3, 4, 5, 16, 17), 7), **dict.fromkeys((6, 7, 8, 13, 14, 15), 4), **dict.fromkeys((9, 10, 11, 12), 1)}      # the art's nearest gable: {column: its top row}


def skyline(house, z):
    """The height of a warehouse's top edge at distance z along it: the ridge of its copper roof, or the brick gable in front of it. Returns (height, whether it is gable)."""
    z0, z1, eave, gables = house[:4]
    top = np.full(np.shape(z), eave + 4.2)
    brick = np.zeros(np.shape(z), bool)
    for c, half, rise, kind in gables:
        d = np.abs(z - c)
        if kind == 'step':
            g = eave + 1.2 + (rise - 1.2) * (1 - np.floor(d / half * 3) / 3.0)
        else:
            g = eave + 0.8 + (rise - 0.8) * (1 - d / half)
        on = d < half
        brick |= on
        top = np.where(on, np.where(kind == 'step', g, np.maximum(g, eave + 0.8)), top)
    return top, brick


def row_of_warehouses(T, art, side):
    """One side of the canal: each column of the panel looks at one distance along the wall and so at one height scale."""
    P, houses, first = PLAN[art], rows_of(art, side), 0 if side < 0 else 5
    last = P['end'] if side < 0 else P['turn']
    cols = [x for x in range(N) if side * (x + 0.5 - P['v']) > 0 and zcol(P, x + 0.5, side) < last]
    for x in cols:
        z = float(zcol(P, x + 0.5, side))
        s = P['f'] / z
        house = next((q for q in houses if q[0] <= z < q[1]), None)
        ys = np.arange(N)
        h = P['e'] - (ys + 0.5 - P['h']) / s                    # the height each pixel of the column looks at
        far = np.clip((z - 30) / 80.0, 0, 1)
        if house is None:                                       # the street that comes to the bridge: a darker wall further back
            on = (h < 16.5) & (h >= 0)
            for y in ys[on]:
                T.dot(x, y, 'de_brick', (1.4 if h[y] > 4 else 1.0) + 1.6 * np.exp(-((h[y] - 9.5) / 2.0) ** 2))
            continue
        top, brick = skyline(house, np.array(z))
        eave, tone = house[2], house[6]
        if art and house is houses[0] and side < 0:             # the nearest gable by hand: the camera pulls its steps out of true
            brick = x in STEPS
            top = P['e'] - (STEPS.get(x, 6) - 0.01 - P['h']) / s if x < 18 else eave + 1.0
            eave = 20.5 if not brick else -9.0
        for y in ys[(h < top) & (h >= 0)]:
            if h[y] > eave and not brick:                       # copper
                T.dot(x, y, 'de_copper', 3.2 - 0.6 * (x % 3 == 0) * (s > 1) - 0.5 * (side > 0) + 0.9 * (h[y] > float(top) - 1.0 / s) + 0.4 * far)
                continue
            grain = 0.9 * (float(vn(np.array(z / 1.6), np.array(h[y] / 0.7), 1.0, 3 + side)) - 0.5)
            up = 2.7 * np.exp(-h[y] / 4.0) * (0.45 + 0.55 * np.cos(z * 2 * np.pi / 6.5) ** 2)       # lamps along the waterline
            step = tone - 0.4 * (side > 0) + grain + up + 0.3 * far
            if brick and h[y] > float(top) - 1.0 / s:
                step += 1.3                                     # the coping
            if abs(h[y] - eave) < 0.5 / s:
                step += 0.8
            elif s > 1 and abs(h[y] - 6.9) < 0.5 / s:
                step += 0.9                                     # a string course
            T.dot(x, y, 'de_brick', whole(step, 2))
        foot = int(np.floor(P['h'] + P['e'] * s - 0.5 + 1e-6))
        if 0 <= foot < N:
            T.dot(x, foot, 'de_sandstone', 2.0)
    for i, house in enumerate(houses):
        details(T, P, side, i + first, house, last)


def details(T, P, side, n, house, last):
    """Windows, loading doors under their hoist and lit stair turrets, each laid as whole columns about its own middle."""
    z0, z1, eave, gables, turrets, hoists = house[:6]
    k = P['f'] * (P['a'] if side < 0 else P['b'])
    floors = int((eave - 1.5) // FLOOR)
    taken = [(c, 2.6) for c in turrets] + [(c, 2.0) for c in hoists]
    # windows: in twos, a pier between the pairs
    j = 0
    z = z0 + 1.6
    while z < z1 - 1 and z < last:
        for q in (0.0, 1.9):
            zc = z + q
            j += 1
            wide = k / zc ** 2
            s = P['f'] / zc
            if zc >= z1 - 0.8 or zc > last or any(abs(zc - c) < w for c, w in taken) or (wide < 0.36 and j % 2) or wide < 0.17:
                continue
            x = int(np.floor(xcol(P, zc, side)))
            for f in range(floors):
                lit = (n, j, f) in LIT
                a, b = rowof(P, zc, 2.4 + FLOOR * f + 1.8), rowof(P, zc, 2.4 + FLOOR * f)
                y0, y1 = int(round(a)), max(int(round(a)), int(round(b)) - 1)
                if s < 0.8:
                    y1 = y0
                for y in range(y0, y1 + 1):
                    if 0 <= x < N and 0 <= y < N and T.step[y, x] >= 0:
                        T.dot(x, y, *(('de_lamp', 6.0 if y > y0 or y1 == y0 else 5.0) if lit else ('de_slate', 1.8 if s > 0.8 else 2.4)))
        z += 4.9
    for c in hoists:                                            # double doors one above another, the hoist's beam and its little roof over them
        if c > last:
            continue
        s, wide = P['f'] / c, max(1, int(round(2.2 * k / c ** 2)))
        x0 = int(round(xcol(P, c, side) - wide / 2.0))
        for f in range(floors + 1):
            y0, y1 = int(round(rowof(P, c, 1.6 + FLOOR * f + 2.4))), int(round(rowof(P, c, 1.6 + FLOOR * f))) - 1
            for y in range(y0, max(y0, y1) + 1):
                for x in range(x0, x0 + wide):
                    T.dot(x, y, *(('de_copper', 2.2) if f % 2 else ('de_timber', 3.0)))
            if y1 - y0 >= 1:
                for x in range(x0, x0 + wide):
                    T.dot(x, y1 + 1, 'de_sandstone', 4.4)
        if s > 1.0:
            y = int(round(rowof(P, c, 1.6 + FLOOR * floors + 2.4))) - 2
            for x in range(x0 - 1, x0 + wide + 1):
                T.dot(x, y, 'de_brick', 5.6)
            for x in range(x0, x0 + wide):
                T.dot(x, y + 1, 'de_iron', 1.6)
    for c in turrets:                                           # a round stair turret, lit from each of its balconies, under a cap of copper
        if c > last:
            continue
        s, wide = P['f'] / c, max(1, int(round(3.4 * k / c ** 2)))
        x0 = int(round(xcol(P, c, side) - wide / 2.0))
        top = eave + 1.5
        for x in range(x0, x0 + wide):
            u = (x - x0 + 0.5) / wide
            for y in range(max(0, int(round(rowof(P, c, top)))), min(N, int(round(rowof(P, c, 3.0))) + 1)):
                h = P['e'] - (y + 0.5 - P['h']) / s
                g = (h - 3.0) / FLOOR % 1.0
                T.dot(x, y, 'de_yellowbrick', whole(7.2 - (2.6 * g if wide > 1 else 1.4 + 0.10 * h) - 1.6 * abs(u - 0.4) * (wide > 2), 2))
        for f in range(int((top - 3.0) / FLOOR) + 1 if wide > 1 else 0):
            y = int(round(rowof(P, c, 3.0 + FLOOR * f)))
            for x in range(x0 - 1, x0 + wide):
                T.dot(x, y, 'de_timber', 3.4)
        tip = 2.6 * s
        base = int(round(rowof(P, c, top)))
        for i in range(int(round(tip)) + 1):
            w = (wide + 1.0) * (1 - i / (tip + 0.5))
            for x in range(int(round(x0 + wide / 2.0 - w / 2)), max(int(round(x0 + wide / 2.0 + w / 2)), int(round(x0 + wide / 2.0 - w / 2)) + 1)):
                T.dot(x, base - i, 'de_copper', 5.2 if x < x0 + wide / 2.0 else 4.0)


def pair_x(P):
    """The first column of the two people on the bridge."""
    return int(np.ceil(xcol(P, 46.5, -1))) + (32 if P['a'] < 30 else 34)


def far_end(T, P):
    """The warehouse that closes the view where the canal bends to the right, broadside on, small and hazed into the evening."""
    z = P['end']
    s = P['f'] / z
    x0 = xcol(P, z, -1)
    foot = P['h'] + P['e'] * s
    x = (XX + 0.5 - x0) / s
    top = np.where(x % 26 < 13, 18 + 1.6 * np.floor(3.99 * np.clip(1 - np.abs(x % 26 - 6.5) / 6.5, 0, 0.999)), 19.0)
    h = (foot - YY - 0.5) / s
    on = (XX + 0.5 > x0) & (h >= 0) & (h < top)
    roof = on & (h > 16.0) & (x % 26 >= 13)
    T.put(on, 'de_brick', whole(3.0 + 1.6 * np.exp(-h / 4.0) + 0.8 * (vn(XX, YY, 2.0, 9) - 0.5), 2))
    T.put(on & (XX.astype(int) % 3 == 1) & (YY.astype(int) % 3 == 0) & (h < 15), 'de_slate', 2.6)
    T.put(roof, 'de_copper', 4.0)
    for wx, wy in ((3, 7), (7, 4), (12, 5), (16, 7), (20, 3)):
        x = int(round(x0 + wx))
        if not -2 <= x - pair_x(P) <= 6:                        # a lit window at somebody's elbow is a hand
            T.dot(x, foot - 1 - wy * (s / 0.56), 'de_lamp', 5.0)


def bridge(T, P, z, lit=5.5):
    """A low iron bridge from side to side at distance z: a flat arch of plate with small lamps along its edge, the deck, a low parapet. Returns the mask of the bridge."""
    s = P['f'] / z
    x0, x1 = xcol(P, z, -1), xcol(P, z, 1)
    c, half = (x0 + x1) / 2, (x1 - x0) / 2
    deck = P['h'] + (P['e'] - 6.6) * s
    u = (XX + 0.5 - c) / half
    arch = P['h'] + (P['e'] - (5.5 - 3.6 * u * u)) * s
    y = YY + 0.5
    on = (np.abs(u) < 1) & (y > deck - 1.0 * s) & (y < arch)
    if z < 60:                                                  # the street runs on over the quay to the corners of the warehouses
        on |= (XX >= np.ceil(xcol(P, 46.5, -1))) & (XX < np.floor(xcol(P, 46.5, 1))) & (y > deck - 1.0 * s) & (y < deck + 1)
    T.put(on, 'de_steel', 1.8)
    T.put(on & (np.floor(deck - 1.0 * s) == YY), 'de_steel', 3.6)
    T.put(on & (np.floor(deck) == YY), 'de_steel', 5.6)
    rim = on & ~shifted(on, 0, -1)
    T.put(rim, 'de_steel', 4.6)
    gap = 4 if z < 60 else 3
    m = int(round(c))
    for x in range(int(np.ceil(x0)), int(np.floor(x1)) + 1):
        if (x - m) % gap == 0:
            ys = np.nonzero(rim[:, x])[0] if 0 <= x < N else []
            if len(ys):
                T.dot(x, ys[-1], 'de_lamp', lit)
    return on


_STILL = {}


def still(art):
    """Everything that stands over the water, as three paintings from back to front: the sky and the warehouses, the far bridge, the near bridge."""
    if art not in _STILL:
        P = PLAN[art]
        back, off, near = Tones(), Tones(), Tones()
        back.put(YY < N, 'de_blue', whole(sky_steps(P['sky'], YY), 4))
        far_end(back, P)
        row_of_warehouses(back, art, -1)
        row_of_warehouses(back, art, 1)
        bridge(off, P, P['off'], 4.6)
        bridge(near, P, P['near'], 6.4)
        _STILL[art] = (back, off, near)
    return _STILL[art]


def sky_steps(stops, rows):
    """The sky's step at each row, from (row, step) stops."""
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])


def shore(P):
    """The row position of the water's edge in each column: the foot of the left row, of the closing warehouse or of the right row."""
    x = np.arange(N) + 0.5
    z = np.where(x < P['v'], zcol(P, x, -1), zcol(P, x, 1))
    z = np.where((x < P['v']) & (z > P['end']), P['end'], z)
    z = np.where((x >= P['v']) & (z > P['turn']), P['end'], z)
    return P['h'] + P['e'] * P['f'] / z


_DOUBLE = {}


def doubles(art):
    """What the still picture gives to the water, made simple once: the colour of every pixel (dark red under the warehouses, the sky between), and the lights as (column, row, half width, ramp, step)."""
    if art in _DOUBLE:
        return _DOUBLE[art]
    P, edge = PLAN[art], shore(PLAN[art])
    back = still(art)[0]
    wall, brick = ~back.isa('de_blue'), back.isa('de_brick')
    total, count = np.zeros((N, N)), np.zeros((N, N))
    for dy in range(-3, 4):                                      # the walls' own tone, with windows, doors and mortar smoothed away
        for dx in range(-2, 3):
            total += shifted(np.where(brick, back.step, 0.0), dx, dy)
            count += shifted(brick, dx, dy)
    tone = np.where(count > 0, total / np.maximum(count, 1), 2.0)
    sky = np.zeros((N, N, 3))
    sky[:] = colours('de_blue', whole(sky_steps(P['sky'], YY), 2))
    yb = np.clip(np.round(2 * edge[None, :] - 1 - YY).astype(int), 0, N - 1)
    xs = XX.astype(int)
    depth = np.clip((YY + 0.5 - edge[None, :]) / 26.0, 0, 1)
    red = colours('de_brick', whole(np.clip(0.75 * tone[yb, xs] + 0.4 - 0.9 * depth, 1.0, 4.0), 1))
    solid = wall[yb, xs] | (yb > edge[None, :] - 3)               # a gap at the very foot of a wall is no sky
    im = np.where(solid[..., None], 0.62 * red + 0.38 * colours('de_canal', np.array(2.6)), 0.55 * sky[yb, xs] + 0.45 * colours('de_canal', np.array(3.0)))
    lights = []
    gold = back.isa('de_yellowbrick')
    cols = np.nonzero(gold.any(0))[0]
    for run in np.split(cols, np.nonzero(np.diff(cols) > 1)[0] + 1):      # a turret: a string of dashes of unlike length, further apart and shorter with depth
        c = (run[0] + run[-1]) / 2.0
        s = (float(edge[int(c)]) - P['h']) / P['e']
        y, k = float(edge[int(c)]) + 2.0 * s, int(c)
        while y < min(N, edge[int(c)] + 15.0 * s):
            lights.append((c + (_hash(k, 1, 3) - 0.5) * 1.6, int(y), (1.0 + 2.4 * _hash(k, 2, 3)) * (1.0 if s > 1.2 else 0.7), 'de_yellowbrick', 6.0))
            y, k = y + 2.0 + round(2.6 * float(_hash(k, 3, 3))) + (s < 1.2) + 0.7 * (k - int(c)), k + 1
    lamp = back.isa('de_lamp')
    for y, x in zip(*np.nonzero(lamp & ~shifted(lamp, 0, 1))):   # a lit window: one dash
        r = int(round(2 * edge[x] - 1 - y))
        if edge[x] < r < N and all(abs(r - q[1]) > 2 or abs(x - q[0]) > 9 for q in lights) and _hash(x, y, 9) > 0.42:
            lights.append((x + 0.0, r, 1.2 + 1.7 * float(_hash(x, y, 5)), 'de_lamp', 4.6))
    line = float(rowof(P, P['near'], 0))
    front = still(art)[2]
    lamps = [(x, y) for y, x in zip(*np.nonzero(front.isa('de_lamp')))]
    for x, y in sorted(lamps)[2::4]:
        r = int(round(2 * line - 1 - y))
        for k, down in enumerate((0, 5, 11)):                    # a lamp's light is drawn out toward us, into the launch's way; none beside the gull
            u, v = x + (0, 1.5, -1.5)[k], r + down + x % 3 * (k > 0)
            if v < N - 1 and (k == 0 or u < 44) and all(abs(v - q[1]) > 1 or abs(u - q[0]) > 7 for q in lights):
                lights.append((u, v, 1.6 + 1.3 * float(_hash(x, 2 + k, 7)), 'de_lamp', 5.0 - 0.3 * k))
    _DOUBLE[art] = (im, lights)
    return _DOUBLE[art]


def quiet(im, on, rounds=3):
    """The water without lone pixels: one that differs from both its neighbours along the row takes the nearer neighbour's colour."""
    out = im.copy()
    for _ in range(rounds):
        a, b = np.roll(out, 1, 1), np.roll(out, -1, 1)
        da, db = np.abs(out - a).sum(-1), np.abs(out - b).sum(-1)
        lone = on & (da > 14) & (db > 14)
        lone[:, 0] = lone[:, -1] = False
        lone &= ~shifted(lone, 1, 0)
        out[lone] = np.where((da < db)[..., None], a, b)[lone]
    return out


def water(art, p, boat=None):
    """The canal: broad soft columns of dark red under the walls, quiet blue between them, and under each light a few level dashes. Where the launch has been the dashes fall into short pieces that stray, and join again
    as the water closes. boat: the launch's own double, as a mask of its hull and one of its windows."""
    P = PLAN[art]
    im, lights = doubles(art)
    high, stir, foam = wake(art, p)
    depth = np.clip((YY + 0.5 - P['h'] - 5) / (N - P['h'] - 5), 0, 1)
    roll = pvn((XX + p) / 16.0, np.floor(YY / 2) * 0.9, 2, 21) - 0.5              # long level ripples; they bend the edges of the red and nothing else
    xs = np.clip(XX.astype(int) + np.round(roll * (1.5 + 3.5 * depth)).astype(int), 0, N - 1)
    out = im[YY.astype(int), xs].copy()
    swellings = whole(np.clip(3.6 * high, -1.6, 3.0) + 1.0 * (pvn((XX + p) / 16.0, YY * 1.0, 2, 27) > 0.74) - 0.6 * (pvn((XX - p) / 16.0, YY * 1.0, 2, 29) > 0.76), 2)
    lift = np.abs(swellings)[..., None] * 0.16
    out = np.where(swellings[..., None] > 0, out * (1 - lift) + colours('de_canal', np.array(7.0)) * lift, out * (1 - lift) + colours('de_canal', np.array(1.0)) * lift)
    if boat is not None:                                                          # the hull's dark double and a dash or two of its windows
        hull, panes = (m[YY.astype(int), xs] for m in boat)
        out[hull] = 0.45 * out[hull] + 0.55 * colours('de_hull', np.array(1.4))
        out[panes] = 0.68 * out[panes] + 0.32 * colours('de_lamp', np.array(4.4))
    for k, (x, r, half, name, step) in enumerate(lights):
        q = float(stir[r, int(np.clip(x, 0, N - 1))])
        x = x + 0.9 * np.sin(2 * np.pi * (p / 32.0 + k * 0.37))
        c, fade = colours(name, np.array(step)), 0.68 - 0.30 * float(depth[r, 0])
        if q < 0.12:
            bits = [(x - half, x + half, r)]
        elif q < 0.36:                                                            # in two, a gap between
            bits = [(x - half - 1, x - 1, r), (x + 1.4, x + half + 1, min(r + 1, N - 1))]
        else:                                                                     # three scraps of two pixels, strayed apart
            d = 3.0 + 2.0 * q
            bits = [(x - d - 1, x - d, r), (x - 0.4, x + 0.6, min(r + 1, N - 1)), (x + d, x + d + 1, r - 1)]
            fade *= 0.8
        for u, v, y in bits:
            a, b = max(0, int(round(u))), min(N - 1, int(round(v)))
            for i in range(a, b + 1):
                if y + 0.5 > shore(P)[i]:
                    out[y, i] = out[y, i] * (1 - fade) + c * fade
    k = np.round(foam * 5)[..., None] / 5
    out = out * (1 - k) + colours('de_foam', np.array(6.4)) * k
    return out


# ---- the launch

def glide(art, t):
    """Where the launch is at t poses after it set out: (X, Z) in metres, a smooth curve through the way points of PLAN."""
    pts = np.array(PLAN[art]['path'], float)
    k = int(np.clip(np.searchsorted(pts[:, 0], t, 'right') - 1, 0, len(pts) - 2))
    a, b, c, d = pts[max(k - 1, 0)], pts[k], pts[k + 1], pts[min(k + 2, len(pts) - 1)]
    u = (t - b[0]) / (c[0] - b[0])
    m0, m1 = (c - a)[1:] / max(c[0] - a[0], 1e-6) * (c[0] - b[0]), (d - b)[1:] / max(d[0] - b[0], 1e-6) * (c[0] - b[0])
    return (2 * u ** 3 - 3 * u ** 2 + 1) * b[1:] + (u ** 3 - 2 * u ** 2 + u) * m0 + (3 * u ** 2 - 2 * u ** 3) * c[1:] + (u ** 3 - u ** 2) * m1


START = 21                             # the launch is this many poses out at pose 0


def since(p):
    """Poses since the launch in view set out; the one before it is a whole loop ahead."""
    return (p + START) % BEATS


LAST = 39                              # poses until a launch is out of the picture; the next one, behind the right row until its sixth pose, has set out by then


def wake(art, p):
    """The launch's wake over the canal's surface, worked out in metres: how high the water stands, how much it is stirred (0..1) and how white it is. Two crests leave its line in a V, lower and wider with time, and the
    water closes behind them. The wake of the launch before is still dying away while the next one sets out."""
    P = PLAN[art]
    z = P['e'] * P['f'] / np.maximum(YY + 0.5 - P['h'], 0.5)
    x = (XX + 0.5 - P['v']) * z / P['f']
    high, stir, foam = np.zeros((N, N)), np.zeros((N, N)), np.zeros((N, N))
    for lap in (0, 1):
        now = since(p) + BEATS * lap
        ts = np.arange(max(0.0, now - 17), min(now, LAST) + 1e-6, 0.25)
        if not len(ts):
            continue
        q = np.array([glide(art, t) for t in ts])
        run = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(q, axis=0).T))]) if len(q) > 1 else np.zeros(1)
        d = np.hypot(x[..., None] - q[:, 0], z[..., None] - q[:, 1])
        i = d.argmin(-1)
        near, age = np.take_along_axis(d, i[..., None], -1)[..., 0], now - ts[i]
        lag = age + 2.2 - near / 0.85                            # poses since the crest went by here (it leaves the bow, 2.2 poses ahead of the middle)
        fade = np.clip(1 - age / 15.0, 0, 1) * (age > 0.1)
        far = np.clip(1.25 - z / 90.0, 0.15, 1)
        high += fade * far * (np.exp(-((lag - 0.5) / 0.7) ** 2) - 0.6 * np.exp(-((lag - 2.0) / 0.8) ** 2) + 0.4 * np.exp(-((lag - 3.6) / 1.0) ** 2))
        stir = np.maximum(stir, ease(lag / 1.4) * (1 - ease((lag - 5) / 7.0)) * fade * far)
        behind = run[-1] - run[i]                                # metres back along the track from the middle of the launch
        grain = vn(x / 2.6, z / 1.3, 1.0, 31)
        crest = 0.5 * np.exp(-((lag - 0.4) / 0.6) ** 2) * (grain > 0.34) * np.clip(1 - age / 9.0, 0, 1)
        churn = 0.62 * (near < 1.35) * (behind > 5.8) * np.clip((13.5 - behind) / 5.0, 0, 1) * (vn(x / 1.6, z / 1.2, 1.0, 33) > 0.3)
        foam = np.maximum(foam, fade * far * np.maximum(crest, churn))
    return high, stir, foam


# stations along the hull from stern to bow: (metres from the middle, half the beam, height of the side)
HULL = [(-6.5, 0.55, 0.85), (-6.1, 1.1, 0.9), (-5.0, 1.5, 0.95), (-3.0, 1.62, 1.0), (0.0, 1.65, 1.1), (2.6, 1.5, 1.3), (4.2, 1.15, 1.65), (5.5, 0.62, 2.1), (6.4, 0.2, 2.5), (6.9, 0.03, 2.75)]


def launch_faces():
    """An open harbour launch 13.4 m long and 3.3 m wide, invented: a dark blue-green hull that rises and narrows to a raked bow and ends in a low rounded stern, a cream strake, a varnished half-cabin forward with lit windows, benches down both sides behind it.
    Faces as (material, step, corners), a corner being (along, across, up) in metres."""
    def foot(l):                                                  # the stem rakes: the hull meets the water well behind the top of the bow
        return l if l < 2 else 2 + (l - 2) * 0.66
    F = []
    for (l0, w0, s0), (l1, w1, s1) in zip(HULL, HULL[1:]):
        for q in (-1, 1):
            shade = 0.7 if q > 0 else 0.0
            d0, d1 = (0.32 + 0.03 * max(l - 2.6, 0) for l in (l0, l1))      # the strake deepens a little toward the bow
            F.append(('de_hull', 3.0 + shade, [(foot(l0), q * w0 * 0.8, 0), (foot(l1), q * w1 * 0.8, 0), (l1, q * w1, s1 - d1), (l0, q * w0, s0 - d0)]))
            F.append(('de_plaster' if l0 > -6.0 else 'de_hull', 6.0 + shade if l0 > -6.0 else 4.4, [(l0, q * w0, s0 - d0), (l1, q * w1, s1 - d1), (l1, q * w1, s1), (l0, q * w0, s0)]))
            if l1 <= 2.7:
                F.append(('de_timber', 3.6, [(l0, q * w0 * 0.76, 0.35), (l1, q * w1 * 0.76, 0.35), (l1, q * (w1 - 0.1), s1), (l0, q * (w0 - 0.1), s0)]))
        if l0 >= 2.5:
            F.append(('de_timber', 5.4, [(l0, -w0, s0), (l1, -w1, s1), (l1, w1, s1), (l0, w0, s0)]))
        else:
            F.append(('de_timber', 2.6, [(l0, -w0 * 0.76, 0.35), (l1, -w1 * 0.76, 0.35), (l1, w1 * 0.76, 0.35), (l0, w0 * 0.76, 0.35)]))
    F.append(('de_hull', 2.6, [(-6.5, -0.55, 0), (-6.5, 0.55, 0), (-6.5, 0.55, 0.85), (-6.5, -0.55, 0.85)]))
    a, b, wa, wb = 1.0, 4.2, 1.25, 1.0                            # the cabin
    ring = [(a, -wa), (b, -wb), (b, wb), (a, wa)]
    for (l0, w0), (l1, w1), t in zip(ring, ring[1:] + ring[:1], (0.0, 0.8, 0.5, 0.2)):
        F.append(('de_timber', 5.6 + t, [(l0, w0, 1.0), (l1, w1, 1.0), (l1, w1, 1.6), (l0, w0, 1.6)]))
        m = 3 if abs(l1 - l0) > 2 else 2                          # panes between uprights
        for i in range(m):
            for u0, u1, name, step in ((0.0, 0.3, 'de_timber', 5.0), (0.3, 1.0, 'de_lamp', 6.4 - 0.6 * (i % 2))):
                q0, q1 = (i + u0) / m, (i + u1) / m
                A, B = (l0 + (l1 - l0) * q0, w0 + (w1 - w0) * q0), (l0 + (l1 - l0) * q1, w0 + (w1 - w0) * q1)
                F.append((name, step, [(*A, 1.6), (*B, 1.6), (*B, 2.35), (*A, 2.35)]))
        F.append(('de_steel', 5.4, [(l0 * 1.0, w0 * 1.1, 2.35), (l1, w1 * 1.1, 2.35), (l1, w1 * 1.1, 2.65), (l0, w0 * 1.1, 2.65)]))
    for q in (-1, 1):                                             # somebody at the wheel, dark against the lamp
        F.append(('de_hair', 1.6, [(3.1, q * 1.16, 1.55), (3.55, q * 1.14, 1.55), (3.55, q * 1.14, 2.15), (3.1, q * 1.16, 2.15)]))
    F.append(('de_steel', 3.8, [(a - 0.2, -wa * 1.1, 2.65), (b + 0.2, -wb * 1.1, 2.65), (b + 0.2, wb * 1.1, 2.65), (a - 0.2, wa * 1.1, 2.65)]))
    return F


# who sits where: (metres along, across, coat, hat, skin). Two of them share a rug at the stern
CREW = [(-0.2, 0.3, ('de_cloth_red', 5.0), ('de_cloth_teal', 6.0), 8.0), (-1.9, -0.9, ('de_cloth_yellow', 6.0), ('de_cloth_plum', 6.6), 3.6), (-3.0, 1.0, ('de_cloth_teal', 5.6), ('de_cloth_red', 5.6), 6.4),
        (-4.4, -0.7, ('de_cloth_plum', 5.4), ('de_paint_yellow', 6.0), 5.0), (-5.6, 0.5, ('de_cloth_green', 5.6), ('de_plaster', 6.4), 7.6)]
RIDER = ['...HH..',
         '...hs..',
         '..CCC..',
         'vwCpawv',
         'w.wpw.w',
         'vwv.vwv']
RINK = dict(H=('de_cloth_red', 6.0), h=('de_hair', 1.0), s=('de_skin', 5.6), C=('de_cloth_yellow', 6.4), a=('de_cloth_yellow', 5.4), p=('de_denim', 5.4), w=('de_steel', 0.4), v=('de_brick', 0.4))
PAIR = ['HH.gg', 'sh.sg', 'TT.PP', 'Tt.Pp', 'nn.dd']
PINK = dict(H=('de_plaster', 5.0), s=('de_skin', 7.0), h=('de_hair', 3.0), g=('de_hair', 0.8), T=('de_cloth_teal', 5.0), t=('de_cloth_teal', 3.6), P=('de_cloth_plum', 5.4), p=('de_cloth_plum', 4.2), n=('de_denim', 3.4), d=('de_denim', 2.4))


def folk(T, art, p):
    """On the near bridge: two people stopped at the far rail to watch the launches, and a cyclist who comes out of one street and rides over into the other."""
    P = PLAN[art]
    y = int(np.floor(P['h'] + (P['e'] - 7.6) * P['f'] / P['near'])) - 1
    a, b = int(np.ceil(xcol(P, 46.5, -1))), int(np.floor(xcol(P, 46.5, 1)))
    x = a - 7 + 2 * (p - 7)
    q, two = Tones(), Tones()
    if a - 7 < x < b:
        q.sprite(RIDER, x, y, RINK)
        q.step[:, :a] = -1
        q.step[:, b:] = -1
    two.sprite(PAIR, pair_x(P), y, PINK)
    rides = q.step >= 0
    body = rides & (YY < y + 3)
    two.step[rides | shifted(body, 1, 0) | shifted(body, -1, 0)] = -1        # a column between them and the rider's back, so that the rider stays whole in front
    for u in (0, 3):                                              # nobody is left as a stray hat: whoever is nearly hidden is hidden
        i = pair_x(P) + u
        if (two.step[:, i:i + 2] >= 0).sum() < 4:
            two.step[:, i:i + 2] = -1
    for part in (two, q):
        for i, n in enumerate(part.names):
            T.put((part.step >= 0) & (part.name == i), n, part.step)


def hoist(T, art, p):
    """At the nearest warehouse a lamp comes on behind a loading door high up, a crate is swung out and let down on the rope to a lower door, somebody takes it in, the hook goes up again and the lamps go out."""
    P = PLAN[art]
    c = rows_of(art, -1)[0][5][0]
    wide = max(1, int(round(2.2 * P['f'] * P['a'] / c ** 2)))
    x0 = int(round(xcol(P, c, -1) - wide / 2.0))
    for f, up, full, down, out in ((5, 6, 9, 24, 27), (1, 15, 18, 24, 27)):
        g = swell(p, up, full, down, out)
        if g <= 0:
            continue
        y0, y1 = int(round(rowof(P, c, 1.6 + FLOOR * f + 2.4))), int(round(rowof(P, c, 1.6 + FLOOR * f))) - 1
        for y in range(y0, y1 + 1):
            for x in range(x0, x0 + wide):
                T.dot(x, y, 'de_lamp', 1.6 + 5.0 * g)
        if g > 0.9:                                              # somebody in the doorway
            T.dot(x0 + wide - 1, y0 + 1, 'de_skin', 4.6)
            for y in range(y0 + 2, y1 + 1):
                T.dot(x0 + wide - 1, y, 'de_cloth_navy', 3.0)
    top, a, b = int(round(rowof(P, c, 1.6 + FLOOR * 6))) + 1, int(round(rowof(P, c, 1.6 + FLOOR * 5))) - 2, int(round(rowof(P, c, 1.6 + FLOOR))) - 2
    if 9 <= p <= 27:
        y = np.interp(p, [10, 18, 21, 27], [a, b, b, a - 2])
        y = int(round(y))
        for r in range(top, y):
            T.dot(x0, r, 'de_limewood', 2.0)
        if p <= 20:
            T.dot(x0, y, 'de_limewood', 7.0)
            T.dot(x0 + 1, y, 'de_limewood', 6.0)
            T.dot(x0, y + 1, 'de_limewood', 5.0)
            T.dot(x0 + 1, y + 1, 'de_limewood', 4.0)
        else:
            T.dot(x0, y, 'de_iron', 6.0)


def swell(p, up, full, down, end):
    """0 to 1 and back over poses, eased: rises from `up` to `full`, falls from `down` to `end`."""
    return float(ease((p - up) / (full - up)) * (1 - ease((p - down) / (end - down))))


GULL = {'sit': ['...ww....',
                '.ywww....',
                '...wGGG..',
                '...wwGGkk',
                '....l.l..'],
        'up': ['.....kg..',
               '....gGg..',
               '.wwwGgw..',
               'ywwwwwwwg',
               '...www...'],
        'down': ['.ww......',
                 'ywwwwwwwg',
                 '...wGGg..',
                 '....Ggk..',
                 '.........']}
GINK = dict(w=('de_heron', 9.0), G=('de_heron', 5.8), g=('de_heron', 7.0), k=('de_heron', 3.4), y=('de_paint_yellow', 5.4), l=('de_skin', 6.4))
# poses in the air: (pose, columns and rows from its place on the pile, sprite, going right)
AIR = {12: (2, -3, 'up', 1), 13: (6, -5, 'down', 1), 14: (11, -6, 'up', 1), 19: (11, -9, 'up', 0), 20: (8, -8, 'down', 0), 21: (5, -6, 'up', 0), 22: (3, -4, 'down', 0), 23: (1, -2, 'up', 0)}


def pile(T, art, p):
    """A cluster of three mooring piles close to us, and the gull that stands on it: it leaves when the wash comes, goes out at the right and glides back in to settle again."""
    x0, y0 = PLAN[art]['pile']
    for i, (a, w, top) in enumerate(((-2, 2, 4), (0, 3, 0), (3, 3, 2))):      # three trunks of unlike height, each lit from the left
        for x in range(w):
            for y in range(y0 + top, N):
                T.dot(x0 + a + x, y, 'de_timber', (5.0, 3.8, 2.2)[x] - (0.8 if i != 1 else 0) + 1.2 * (y == y0 + top) - 0.04 * (y - y0))
    if p in AIR:
        dx, dy, name, right = AIR[p]
        T.sprite(GULL[name], x0 - 1 + dx, y0 - 1 + dy, GINK, bool(right))
    elif p < 12 or p > 23:
        T.sprite(GULL['sit'], x0 - 2, y0 - 1, GINK)


SUB = 6                                # each pixel is worked out from SUB x SUB points


def launch(art, t, upside=1):
    """The launch t poses after it set out, seen through the camera of PLAN, turned as its path turns, or (upside -1) its double in the water. Returns its Tones."""
    P, T = PLAN[art], Tones()
    if t > LAST:
        return T
    c = glide(art, t)
    g = glide(art, min(t + 0.5, LAST)) - glide(art, max(t - 0.5, 0))
    g = g / np.hypot(*g)
    side = np.array([g[1], -g[0]])
    n = N * SUB
    depth, face = np.full((n, n), 1e9), np.full((n, n), -1)
    F = launch_faces()

    def put(q):
        w = c + g * q[0] + side * q[1]
        z = max(w[1], 3.0)
        return P['v'] + w[0] * P['f'] / z, P['h'] + (P['e'] - upside * q[2]) * P['f'] / z, z
    for k, (_, _, corners) in enumerate(F):
        v = np.array([put(q) for q in corners])
        for tri in ((0, 1, 2), (0, 2, 3)):
            (x0, y0, z0), (x1, y1, z1), (x2, y2, z2) = v[list(tri)]
            det = (y1 - y2) * (x0 - x2) + (x2 - x1) * (y0 - y2)
            if abs(det) < 1e-9:
                continue
            xa, xb = int(max(0, np.floor(min(x0, x1, x2) * SUB))), int(min(n - 1, np.ceil(max(x0, x1, x2) * SUB)))
            ya, yb = int(max(0, np.floor(min(y0, y1, y2) * SUB))), int(min(n - 1, np.ceil(max(y0, y1, y2) * SUB)))
            if xa > xb or ya > yb:
                continue
            gy, gx = np.mgrid[ya:yb + 1, xa:xb + 1]
            gx, gy = (gx + 0.5) / SUB, (gy + 0.5) / SUB
            a = ((y1 - y2) * (gx - x2) + (x2 - x1) * (gy - y2)) / det
            b = ((y2 - y0) * (gx - x2) + (x0 - x2) * (gy - y2)) / det
            inside = (a >= -1e-6) & (b >= -1e-6) & (a + b <= 1 + 1e-6)
            z = a * z0 + b * z1 + (1 - a - b) * z2
            hit = inside & (z < depth[ya:yb + 1, xa:xb + 1])
            depth[ya:yb + 1, xa:xb + 1][hit] = z[hit]
            face[ya:yb + 1, xa:xb + 1][hit] = k
    names = sorted({f[0] for f in F})
    kind = np.array([names.index(f[0]) for f in F] + [-1])[face]
    tone = np.array([f[1] for f in F] + [0.0])[face]
    kc = kind.reshape(N, SUB, N, SUB).swapaxes(1, 2).reshape(N, N, -1)
    tc = tone.reshape(N, SUB, N, SUB).swapaxes(1, 2).reshape(N, N, -1)
    zc = depth.reshape(N, SUB, N, SUB).swapaxes(1, 2).reshape(N, N, -1)
    for y, x in zip(*np.nonzero((kc >= 0).mean(-1) >= 0.5)):
        count = np.bincount(kc[y, x][kc[y, x] >= 0], minlength=len(names)).astype(float)
        count[names.index('de_lamp')] *= 1.3                      # the windows and the cream line are thin and must hold together
        count[names.index('de_plaster')] *= 1.5
        i = int(count.argmax())
        T.dot(x, y, names[i], whole(np.median(tc[y, x][kc[y, x] == i]), 2))
    if upside > 0:
        front = np.where((kc >= 0).any(-1), np.median(np.where(kc >= 0, zc, 1e9), -1), 1e9)
        riders(T, P, put, front)
    return T


def moustache(art, t):
    """The pale water at the foot of the launch's stem, once it is near enough to show: pixels as (column, row, step)."""
    P = PLAN[art]
    if t > LAST:
        return []
    c = glide(art, t)
    g = glide(art, min(t + 0.5, LAST)) - glide(art, max(t - 0.5, 0))
    g = g / np.hypot(*g)
    side = np.array([g[1], -g[0]])
    if c[1] > min(P['near'], 38):
        return []
    got = {}
    for u in np.linspace(0, 1, 40):                              # one curl along the near bow, two rows deep at the stem
        q = c + g * (5.4 - 2.1 * u) - side * (0.05 + 1.15 * u)
        x, y = int(np.floor(P['v'] + q[0] * P['f'] / q[1])), int(np.floor(P['h'] + P['e'] * P['f'] / q[1]))
        for down in range(2 if u < 0.3 and c[1] < 21 else 1):
            if 0 <= x < N and 0 <= y + down < N:
                got[(x, y + down)] = max(got.get((x, y + down), 0), 7.6 - 2.6 * u - 1.4 * down)
    return [(x, y, step) for (x, y), step in got.items()]


def riders(T, P, put, front):
    """The passengers, farthest first, hidden by whatever of the boat stands nearer than they do."""
    for a, w, coat, hat, skin in sorted(CREW, key=lambda q: -put((q[0], q[1], 0))[2]):
        x, y, z = put((a, w, 1.75))
        s = P['f'] / z
        size = 3 if s > 2.3 else 2 if s > 1.45 else 1
        rows = {3: ['HHH', 'ssh', 'CCC', 'CCc'], 2: ['HH', 'sh', 'Cc'], 1: ['H', 'C']}[size]      # the hat comes down over the neck: dark hair there is an eye
        ink = dict(H=hat, h=(hat[0], hat[1] - 1.6), s=('de_skin', skin), C=coat, c=(coat[0], coat[1] - 1.4))
        x0, y0 = int(np.floor(x - size / 2.0 + 0.5)), int(np.floor(y))
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if 0 <= x0 + i < N and 0 <= y0 + j < N and front[y0 + j, x0 + i] > z - 0.7:
                    T.dot(x0 + i, y0 + j, *ink[ch])


def scene(art, p=0):
    P = PLAN[art]
    bank = np.zeros((N, N, 3))
    paints = still(art)
    paints[0].lay(bank)
    spans = []
    for T, z in ((paints[1], P['off']), (paints[2], P['near'])):
        q = np.zeros((N, N, 3))
        T.lay(q)
        spans.append((q, T.step >= 0, z))
    t = since(p) + (BEATS if since(p) + BEATS <= LAST else 0)      # while one launch goes out at the left the next is still hidden round the bend
    double = launch(art, t, -1)
    out = water(art, p, ((double.step >= 0), double.isa('de_lamp') & (double.step >= 0)))
    dry = YY + 0.5 < shore(P)[None, :]
    out[dry] = bank[dry]
    a, b, deck = xcol(P, P['near'], -1), xcol(P, P['near'], 1), rowof(P, P['near'], P['e'])
    out[dry & (YY > deck) & (XX > a + 1) & (XX < b - 1)] = colours('de_brick', np.array(1.0))      # the foot of the far walls, dark under the arch
    out = quiet(out, ~dry)
    boat, z = launch(art, t), glide(art, min(t, LAST))[1]
    hidden = z > P['turn'] - 2
    if hidden:
        boat.step[:, int(np.floor(xcol(P, P['turn'], 1))):] = -1
        boat.name[:, int(np.floor(xcol(P, P['turn'], 1))):] = -1
    for (q, on, far) in spans:
        if z >= far:
            boat.lay(out)
            boat = Tones()
        out[on] = q[on]
    boat.lay(out)
    for x, y, step in moustache(art, t):
        if boat.step[y, x] < 0 or boat.isa('de_hull')[y, x]:
            out[y, x] = colours('de_foam', np.array(step))
    T = Tones()
    hoist(T, art, p)
    folk(T, art, p)
    pile(T, art, p)
    T.lay(out)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'canal')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('de_blue', i / 10))) for t in TEXT for i in range(0, 57)) >= 4.55
    skies = {'blue hour': [(y, pk.shade('de_blue', s)) for y, s in PLAN[False]['sky'] if y < 28]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
