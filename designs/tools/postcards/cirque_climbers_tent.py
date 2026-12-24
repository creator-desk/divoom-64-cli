"""Cirque of the Unclimbables: sheer granite walls round a green meadow, climbers' tents between boulders, a pinpoint headlamp high on the rock. Northwest Territories series.

The picture: dusk in the Cirque of the Unclimbables, in the Nahanni country. One tall slim tower, its rounded head fluted by long straight cracks that end below the top, stands between lower, notched neighbours; the last warm light lies on the top of one
of them, old snow at their feet. In the meadow three low dome tents glow amber, orange and blue-green between fallen blocks, a thin stream runs past, one climber sits by a small stove and another coils a rope.

Scale, measured on the drawing: the eye is 3 m above the meadow, the horizon at row 38.3, so a metre is (row - 38.3) / 3 px. A standing climber at row 60 is 7.2 px to the metre and 12 px tall with the hat (1.7 m); the tents, at rows 56, 53 and 47, are
1.4 m high, 2.7 m long. The tower's face is about 670 m high and 40 px here, so it stands roughly a hundred times further off than the near tent; at that tent's own distance it would be about 3,950 px, 62 panels high.

The story, one a loop: a far climber's headlamp leaves its ledge, climbs two pixels and rests; somebody moves inside the amber tent, a soft shadow; the climber with the rope looks up and raises a lamp; the one on the wall dips in reply; the lamp in the meadow
goes out, the rope is taken up again, the far climber comes back down to the ledge. Steam rises from the pot all the while.

The face: the tower at the left edge, the warm wall at the right one, plain sky for the clock and date between them, the same camp below. Nothing moves at columns 10 to 54 above row 28: the headlamp stands at column 8, on the tower's shaded side.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'cirque-climbers-tent'
FRAMES, SPEED = 48, 200
META = {"title": "Cirque of the Unclimbables", "category": "nature",
        "description": "Sheer granite walls ring a green meadow in the Nahanni at dusk. Climbers' tents glow between the boulders, and one headlamp shines high on the rock. #nahanni #northwestterritories #pixelart"}
# the series' light pair: a clock in green-white and a date in birch gold
TEXT_LIGHT = ('#F4FFEE', '#FFD98A')

# the opener's ramps that this picture uses, as they are, then its own: shadow .. full light, 11 steps (0-10)
pk.register_ramps({
    # cold clear river: ink blue (0-1), deep blue green (2-3), river blue (4-5), clear pale blue (6-7), shine (8-10)
    'nt_river': pk.make_ramp(['#0A2A50', '#105274', '#2484A0', '#5EB2C0', '#B2DCDC', '#FCF6DC']),
    # sheer mountain granite: blue ink (0-1), slate (2-3), grey (4-5), pale grey (6-7), sunlit buff (8-10)
    'nt_wall': pk.make_ramp(['#20284C', '#465478', '#7C889E', '#B0B4B8', '#DED4C0', '#FFF2D4']),
    # tundra rust: plum brown (0-1), russet (2-3), rust orange (4-5), amber (6-7), straw (8-10)
    'nt_rust': pk.make_ramp(['#34204A', '#743640', '#B85E34', '#E2923C', '#FAC86C', '#FFEFC0']),
    # sedge and tundra gold: teal brown (0-1), olive (2-3), old gold (4-5), gold (6-7), straw (8-10)
    'nt_sedge': pk.make_ramp(['#24384C', '#565C40', '#968A3C', '#D0B44A', '#F2DA80', '#FFF6CC']),
    # white paint, snow on far peaks: blue shade (0-1), lilac blue (2-3), pearl (4-5), cream (6-8), white (9-10)
    'nt_white': pk.make_ramp(['#4660A2', '#849CCC', '#C0CCE2', '#EEE8E2', '#FFF6E2', '#FFFFF8']),
    # a tent lit from inside: night plum (0-1), wine brown (2-3), orange (4-5), amber (6-7), gold (8), cream (9-10)
    'nt_tent_lit': pk.make_ramp(['#221E56', '#6C3654', '#CC6C3C', '#FAA844', '#FFD880', '#FFF8D4']),
    # roofs, iron, boots, dark glass: ink (0-2), slate (3-5), sheen (6-7), pale (8-10)
    'nt_iron': pk.make_ramp(['#080A28', '#1C2446', '#3A466A', '#6E7E9A', '#B0BAC8', '#F2EEE0']),
    # headlamp, cold white: indigo (0-1), blue (2-4), ice blue (5-6), white (7-10)
    'nt_headlamp': pk.make_ramp(['#141C50', '#345090', '#7EA2D8', '#C8E0F8', '#F4FCFF', '#FFFFFF']),
    # skin, every tone: deep brown (1-2), brown (3-4), warm mid tones (5-6), light tan (7), fair (8-9)
    'nt_skin': pk.make_ramp(['#341A30', '#6C3C36', '#A66A48', '#D69A6C', '#F4C69C', '#FFEAD4']),
    # dark hair: black (0-1), dark brown (2-4), brown (5-6), chestnut light (7-10)
    'nt_hair': pk.make_ramp(['#0A0A22', '#241A30', '#4C303A', '#805644', '#B88860', '#EAC496']),
    # red cloth: plum (0-1), crimson (2-3), red (4-5), warm red (6-7), pink light (8-10)
    'nt_red_cloth': pk.make_ramp(['#3A1242', '#8C1E42', '#D63A3C', '#F86C50', '#FFAA86', '#FFE4CC']),
    # blue cloth, jeans: navy (0-1), denim (2-3), blue (4-5), light blue (6-7), pale (8-10)
    'nt_blue_cloth': pk.make_ramp(['#121A4C', '#244480', '#4476B4', '#7CA8D8', '#BCD6EC', '#F8F8F0']),
    # yellow cloth and rubber: plum brown (0-1), ochre (2-3), mustard (4-5), yellow (6-7), butter (8-10)
    'nt_yellow_cloth': pk.make_ramp(['#4C2C50', '#9C5E3C', '#E0A034', '#FED04E', '#FFEA98', '#FFFCE0']),
    # violet cloth: ink violet (0-1), plum (2-3), violet (4-5), lilac (6-7), pale (8-10)
    'nt_violet_cloth': pk.make_ramp(['#221856', '#4C3286', '#8058B4', '#B492D8', '#E2CAEE', '#FFF6FA']),
    # the last cool light: deep blue (0-2), clear dusk blue (3-5), pale blue-green (6-8), thin lemon at the horizon (9-10)
    'nt_cirque_sky': pk.make_ramp(['#0F1B50', '#1E3A7C', '#3C6AA6', '#74A4C2', '#B4D2C8', '#EEECC4']),
    # granite where the last warm light lies: plum shade (0-2), mauve (3-4), dusty rose (5-6), apricot (7-8), pale gold (9-10)
    'nt_cirque_glow': pk.make_ramp(['#2C2858', '#5E4C7A', '#98708C', '#D0988E', '#F2C2A0', '#FFE6C4']),
    # meadow at dusk: ink blue (0-1), deep blue-green (2-3), soft green (4-5), sage (6-7), in tent light (8-10)
    'nt_cirque_grass': pk.make_ramp(['#0C2242', '#15464E', '#2C6E54', '#5C9A5C', '#A2C070', '#F0EAAC']),
    # orange tent lit from inside: plum (0-1), wine (2-3), red orange (4-5), orange (6-7), peach (8), cream (9-10)
    'nt_cirque_orange': pk.make_ramp(['#2A1A50', '#742A50', '#CC4636', '#F87A3C', '#FFB978', '#FFEECC']),
    # blue-green tent lit from inside: indigo (0-1), deep teal (2-3), teal (4-5), aqua (6-7), pale mint (8-10)
    'nt_cirque_teal': pk.make_ramp(['#14225A', '#135A74', '#1C9498', '#52CCB8', '#A8F0CC', '#F2FFDC']),
})
FINE = ('nt_cirque_sky',)          # laid in quarter steps; the others in half steps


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
    """Break every small plus of five pixels that stands out from its four corners: its left arm takes the tone of the corner above it. Run it on the still picture only."""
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


def sky(T, stops, glow=None, ramp='nt_day'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


def stars(T, spots, ramp='nt_night'):
    """Single stars by hand: (column, row, step), only where the night sky lies; never one above or beside another."""
    for x, y, step in spots:
        if T.names[T.name[y, x]] == ramp:
            T.dot(x, y, ramp, step)


# ---- rock

def inside(line, side):
    """The pixels to the right (side 1) or left (-1) of a hand-laid (column, row) line that runs down the panel."""
    at = np.interp(YY, [q[1] for q in line], [q[0] for q in line])
    return (XX - at) * side >= 0


def wall(T, M, light=0.0):
    """A sheer granite wall: its outline as corners, then hand-laid faces (polygon, step), one flat tone each, far-reaching planes of light and shade; slabs: thin slanting breaks (column, row, length, columns a row, step) a little lighter or darker than the
    face; cracks: (points, steps taken away), one pixel wide, of unlike length, ending below the top; warm: (line of (column, row) points, deepest lift) where the last light still lies above a shadow edge."""
    on = poly(M['out'])
    T.put(on, M.get('ramp', 'nt_wall'), M['dark'] + light)
    for pts, step in M['faces']:
        T.put(on & poly(pts), M.get('ramp', 'nt_wall'), step + light)
    s = T.step.copy()
    s = s + np.where(on, 0.5 * (vn(XX * 1.4 - 0.1 * YY, YY / 3.0, 2.4, M['seed']) > 0.76) - 0.5 * (vn(XX * 1.4 - 0.1 * YY, YY / 3.0, 2.4, M['seed'] + 1) < 0.20), 0)
    for pts, much in M['cracks']:
        xs, ys = [q[0] for q in pts], [q[1] for q in pts]
        for y in range(int(ys[0]), int(ys[-1]) + 1):
            x = math.floor(np.interp(y, ys, xs) + 0.5)
            for c, take in ((x, much), (x + 1, -0.5)):          # the crack, and the lit edge of the rib beside it
                if 0 <= c < N and 0 <= y < N and on[y, c]:
                    s[y, c] -= take
    for x, y, long, lean, step in M['slabs']:
        for i in range(long):
            a, b = x + i, math.floor(y + lean * i + 0.5)
            if 0 <= a < N and 0 <= b < N and on[b, a]:
                s[b, a] += step
    T.step = np.where(on, np.clip(s, 0.5, 9), T.step)
    if 'warm' in M:
        edge = np.interp(XX, *zip(*M['warm'])) + 1.6 * (vn(XX, YY, 2.0, 31) - 0.5)
        hot = on & (YY < edge)
        T.put(hot, 'nt_cirque_glow', np.clip(T.step + 0.9 - 0.5 * (edge - YY < 2), 0, 9))
    return on


def snow(T, pts, light=0.0):
    """An old snow patch: cool lilac white, its lower right in blue shade."""
    on = poly(pts)
    if on.any():
        low = np.where(on, YY, -1).max(0)
        T.put(on, 'nt_white', np.where((low - YY < 1) | (vn(XX, YY, 2.2, 12) > 0.74), 2.6, 4.0) + light)


def meadow(T, P):
    """The meadow: blue-green far off under the walls, soft green in the middle, deeper toward us, in broad slanting drifts broken by short upright blades; each lit tent lifts the grass round its foot."""
    top = np.interp(XX, *zip(*P['edge'])) + 1.2 * (vn(XX, 0 * XX, 1.6, 8) - 0.5)
    s = np.interp(YY, [39, 43, 50, 57, 63], [3.2, 3.9, 3.6, 2.9, 2.0])
    n, m = vn((XX + 1.6 * YY) / 3.2, YY * 1.1, 2.0, 21), _hash(XX, np.floor((YY + 2 * (XX % 2)) / 2), 23)
    s = s + 0.7 * (n > 0.64) - 0.7 * (n < 0.32) + np.where(YY > 45, 0.5 * (m > 0.88) - 0.5 * (m < 0.12), 0)
    for x, y, reach, much in P['pools']:
        s = s + much * np.exp(-((XX - x) / reach) ** 2 - ((YY - y) / (0.30 * reach)) ** 2)
    T.put(YY >= top, 'nt_cirque_grass', whole(np.clip(s, 0, 7.5), 2))


def stream(T, pts):
    """A thin cold stream: (column, row, width) points, rounded; the dusk sky in it as level pieces, a dark bank on its left."""
    ys = [q[1] for q in pts]
    for y in range(ys[0], min(N - 1, ys[-1]) + 1):
        x, w = np.interp(y, ys, [q[0] for q in pts]), np.interp(y, ys, [q[2] for q in pts])
        a = math.floor(x - w / 2 + 0.5)
        b = max(a, math.floor(x + w / 2 - 0.5))
        T.dot(a - 1, y, 'nt_cirque_grass', 1.4)
        for c in range(a, b + 1):
            T.dot(c, y, 'nt_river', 4.0 if y % 2 and c < a + (b - a) * 0.45 else 6.6 if (c + y) % 5 < 3 else 5.2)


def stone(T, B, light=0.0):
    """A fallen block of granite: hand-laid flat faces (polygon, step), the sunny side on the left, with a ragged dark foot on the grass."""
    on = np.zeros((N, N), bool)
    for pts, step in B:
        f = poly(pts)
        on |= f
        T.put(f, 'nt_wall', step + light)
    T.step = np.where(on, np.clip(T.step - 0.5 * (vn(XX * 1.3, YY, 2.0, 12) > 0.72) + 0.5 * (vn(XX, YY * 1.3, 2.0, 15) > 0.76), 0.5, 9), T.step)
    low = np.where(on, YY, -1).max(0)
    T.put(on & (YY == low) & (_hash(XX, 0 * YY, 4) > 0.45), 'nt_cirque_grass', 1.2)


def scrub(T, clumps):
    """Dark dwarf willow at the foot of the walls: hand-laid low mounds (column, foot row, half width, height), each with a paler ragged top."""
    for k, (x, y, a, b) in enumerate(clumps):
        u, v = (XX - x) / a, (y - YY) / b
        n = vn(XX, YY, 1.4, 60 + k)
        T.put((u * u + v * v + 0.7 * (n - 0.5) < 1) & (YY <= y), 'nt_cirque_grass', np.where(v + 0.5 * (n - 0.5) > 0.5, 3.6, 2.2))


def tufts(T, spots):
    """Low autumn plants: (column, foot row, kind): hand-drawn clumps, wider than tall, gold or rust."""
    for x, y, kind in spots:
        rows = {'g': ['.qp..', 'oqpn.'], 'r': ['..p..', 'onpon'], 's': ['pn'], 'G': ['..q.p..', '.oqpqo.', 'noponnm'], 'R': ['..po...', '.oponp.', 'nmonmnl']}[kind]
        T.sprite(rows, x, y, inks('nt_rust' if kind in 'rRs' else 'nt_sedge', -1.6 if kind in 'gG' else -2.0))


# ---- the camp

# three low dome tents, each lit from inside: poles arch over it to a flat foot, the door is a pale panel between two seams, and the fly runs out lower at one end
TENTS = {
    'near': ['.....oppoo......',
             '...oppqnqppoo...',
             '..opqqnrnqqppo..',
             '.opqqnrrrnqqopo.',
             '.pqqnrrsrrnqqopn',
             'opqnrrsssrnqqpop',
             'pqqnrsssssrnqqop',
             'kllmpqqqqqpmllkk'],
    'mid': ['....oppo.....',
            '..opqnqppo...',
            '.opqnrnqqpo..',
            '.pqnrsrnqpop.',
            'opqnrssrnqpop',
            'pqnrsssrrnqpo',
            'kllpqqqpmllkk'],
    'far': ['..oppo..',
            '.pqrqpo.',
            'oqnrsnpo',
            'kllqqllk'],
}


def dome(T, x, foot, kind, ramp, light=0.0, dim=None):
    """One tent on row `foot`. dim: (column, half width, steps) of a soft shadow moving inside it."""
    rows = TENTS[kind]
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch != '.':
                s = 'jklmnopqrs'.index(ch) + light
                if dim and 0 < j < len(rows) - 1:
                    s -= dim[2] * max(0.0, 1 - abs(i - dim[0]) / dim[1]) * (0.6 if j == 1 else 1)
                T.dot(x + i, foot - len(rows) + 1 + j, ramp, max(s, 1))


# the two climbers, 1.7 m: 12 px standing, 10 px on a stone
# the standing one's arms are 5 px from shoulder over elbow to hand in every pose: the near one, in shade, keeps hold of the coil; the far one takes the rope or the lamp L
STAND = {
    'coil': ['.....hhh..', '....hhhhh.', '....kkkkk.', '....sesbb.', '.....sss..', '.ss.cccdd.', '.oc.cccddd', 'o.occccddd', 'o.ossddqq.', 'o.o..tt.q.', '.o...tt.q.', '....uu.uu.'],
    'draw': ['.....hhh..', '....hhhhh.', '....kkkkk.', '....sesbb.', '.ss..sss..', '.oc.cccdd.', '.occcccddd', 'o.o.cccddd', 'o.ossddqq.', 'o.o..tt.q.', '.o...tt.q.', '....uu.uu.'],
    'look': ['......hhh.', '....shhhhh', '....eskkkk', '....sssbb.', '.....sss..', '.ss.cccdd.', '.oc.cccddd', 'o.occccddd', 'o.ossddqq.', 'o.o..tt.q.', '.o...tt.q.', '....uu.uu.'],
    'half': ['......hhh.', '....shhhhh', '....eskkkk', 'L...sssbb.', 'ss...sss..', '.c..cccdd.', '.occcccddd', 'o.o.cccddd', 'o.ossddqq.', 'o.o..tt.q.', '.o...tt.q.', '....uu.uu.'],
    'lift': ['.L....hhh.', '.ss.shhhhh', '..c.eskkkk', '..ccsssbb.', '...c.sss..', '....cccdd.', '.o..cccddd', 'o.o.cccddd', 'o.ossddqq.', 'o.o..tt.q.', '.o...tt.q.', '....uu.uu.'],
}
STAND_INK = dict(h=('nt_violet_cloth', 6.2), k=('nt_violet_cloth', 4.6), s=('nt_skin', 7.0), e=('nt_skin', 2.6), b=('nt_hair', 3.0), c=('nt_yellow_cloth', 5.4), d=('nt_yellow_cloth', 3.4), t=('nt_iron', 5.0), q=('nt_iron', 3.6),
                 u=('nt_iron', 1.6), o=('nt_red_cloth', 6.4), L=('nt_iron', 6.0))
SIT = ['..hhh......', '.hhhhh.....', '.kkkkk.....', '.bsses.....', '..sss......', '.ddccc.....', 'ddcccccss..', 'ddcttttt...', '.dttttqqt..', '..rrRR.qt..', '..rrRR.uu..']
SIT_INK = dict(h=('nt_blue_cloth', 7.6), k=('nt_blue_cloth', 5.6), s=('nt_skin', 4.2), e=('nt_skin', 1.2), b=('nt_hair', 0.8), c=('nt_red_cloth', 5.0), d=('nt_red_cloth', 3.4), t=('nt_blue_cloth', 3.6), q=('nt_blue_cloth', 2.4), u=('nt_iron', 1.6),
               r=('nt_wall', 4.6), R=('nt_wall', 2.6))
STOVE = ['.vvw.', '.vvw.', '.bBb.', '.x.x.']


def stove(T, x, foot, p):
    """A pot on a small gas stove, its blue flame breathing slowly."""
    up = 0.8 * math.sin(2 * math.pi * p / 16)
    T.sprite(STOVE, x, foot, dict(v=('nt_iron', 7.2), w=('nt_iron', 5.0), x=('nt_iron', 2.4), b=('nt_headlamp', 3.6 + up), B=('nt_headlamp', 5.4 + up)))


def steam(im, x, y, p):
    """Steam from the pot: three small soft puffs a loop and a half apart on one leaning path, widening as they wear away."""
    a = np.zeros((N, N))
    for k in range(4):
        u = ((p + 8 * k) % 32) / 32
        cx, cy, r = x + 1.6 * u + 0.8 * math.sin(5 * u + 1), y - 9 * u, 0.7 + 1.5 * u
        d = np.hypot((XX - cx) / r, (YY - cy) / (1.2 * r))
        a = np.maximum(a, 0.62 * math.sin(math.pi * min(1, u * 1.15 + 0.04)) * np.clip(1.4 - d, 0, 1))
    a = whole(np.clip(a, 0, 0.6), 12)[..., None]
    return im * (1 - a) + np.array(rgb('#C6D6DC'), float) * a


def shine(im, x, y, level, reach=1):
    """A headlamp: one warm white pixel with a faint even tint round it. level 0 to 1."""
    if level <= 0:
        return
    warm = np.array(rgb('#FFF6DA'), float)
    for dy in range(-reach, reach + 1):
        for dx in range(-reach, reach + 1):
            if 0 <= x + dx < N and 0 <= y + dy < N:
                a = level if dx == dy == 0 else level * {1: 0.13, 2: 0.11}.get(dx * dx + dy * dy, 0.0)
                im[y + dy, x + dx] = im[y + dy, x + dx] * (1 - a) + warm * a


# ---- the picture

PLAN = {
    True: dict(
        sky=[(0, 0.75), (8, 2.0), (16, 4.0), (22, 6.0), (27, 8.0)],
        stars=((4, 4, 8.0), (13, 7, 6.5), (37, 3, 8.5), (46, 4, 6.5), (57, 2, 7.5), (10, 1, 6.0)),
        far=dict(out=((8, 26), (12, 23), (16, 22), (32, 24), (36, 21), (39, 22), (42, 24), (42, 44), (8, 44)), dark=4.0, seed=41,
                 faces=(((( 36, 21), (39, 22), (41, 44), (37, 44)), 3.2),), cracks=(), slabs=()),
        walls=(
            dict(out=((-2, 14), (1, 12), (4, 13), (5, 16), (7, 15), (10, 17), (12, 21), (14, 27), (17, 44), (-2, 44)), dark=2.0, seed=51,
                 faces=((((-2, 14), (1, 12), (3, 13), (2, 20), (4, 28), (2, 44), (-2, 44)), 4.0), (((5, 16), (7, 15), (9, 17), (8, 24), (10, 32), (7, 44), (5, 30), (6, 22)), 4.3)),
                 cracks=((((4, 15), (4, 24), (5, 31)), 1.2), (((11, 22), (12, 31)), 0.8)), slabs=((6, 25, 4, 0.5, -0.8), (-1, 22, 4, -0.4, 0.7))),
            dict(out=((34, 26), (36, 20), (39, 16), (41, 12), (43, 11), (45, 12), (46, 15), (48, 14), (51, 9), (54, 7), (57, 8), (59, 11), (61, 10), (65, 12), (65, 44), (32, 44)), dark=2.0, seed=61,
                 faces=((((36, 20), (39, 16), (41, 12), (43, 11), (43, 18), (42, 26), (44, 44), (32, 44), (34, 26)), 4.0),
                        (((48, 14), (51, 9), (54, 7), (54, 14), (52, 22), (54, 31), (52, 44), (46, 44), (48, 30), (47, 21)), 4.6),
                        (((61, 10), (65, 12), (65, 44), (61, 44), (62, 25)), 3.2)),
                 cracks=((((40, 17), (39, 27), (40, 35)), 1.1), (((46, 15), (46, 24), (45, 33)), 1.0), (((51, 13), (50, 21)), 1.0), (((57, 12), (58, 24), (57, 30)), 0.9)),
                 slabs=((48, 25, 5, 0.5, -0.9), (55, 19, 5, 0.6, 0.8), (36, 29, 4, -0.5, 0.8), (56, 33, 6, 0.3, 0.7)),
                 warm=((34, 10), (44, 15), (50, 15), (57, 17), (64, 19)))),
        tower=dict(out=((23.4, 3), (25, 1.6), (27.6, 2), (29, 4), (30, 8), (31, 12), (33, 14), (34, 19), (35, 25), (37, 31), (38.4, 36), (40, 44), (11, 44), (13, 34), (15, 28), (16.6, 21), (18, 15), (20, 9), (21.8, 5)), dark=2.0, seed=71,
                   faces=((((23.4, 3), (25, 1.6), (26.6, 1.8), (26, 6), (25, 12), (27, 19), (25.4, 26), (27, 33), (25, 44), (11, 44), (13, 34), (15, 28), (16.6, 21), (18, 15), (20, 9), (21.8, 5)), 5.0),
                          (((21.8, 5), (22, 9), (20, 16), (19, 24), (17, 32), (17, 44), (11, 44), (13, 34), (15, 28), (16.6, 21), (18, 15), (20, 9)), 3.8),
                          (((31, 12), (33, 14), (34, 19), (35, 25), (37, 31), (40, 44), (35, 44), (33, 31), (32, 22)), 3.0)),
                   cracks=((((23, 8), (22, 17), (22, 30)), 1.2), (((25, 6), (24, 15), (25, 22)), 1.0), (((20, 14), (19, 25), (18, 34)), 1.0), (((24, 26), (24, 38)), 1.1), (((28, 6), (29, 13)), 0.7), (((30, 21), (31, 35)), 0.7)),
                   slabs=((19, 30, 4, 0.5, -0.7), (27, 28, 3, 0.5, 0.7), (28, 17, 3, 0.0, 1.0), (15, 37, 5, 0.3, 0.6))),
        snows=(((11, 41), (12, 33), (13.4, 31), (15, 36), (19, 41)), ((44, 44), (45.6, 35), (46.6, 31), (48, 36), (51, 39), (53, 44))),
        lamp=(29, 17),
        edge=((0, 38.4), (7, 40), (14, 41.4), (24, 40), (31, 41), (38, 41.4), (46, 39.6), (54, 41), (63, 39)),
        stream=((37, 41, 1), (38, 42, 1), (41, 43, 1), (45, 45, 1.2), (46, 47, 1.6), (46, 49, 1.8), (45.5, 51, 2), (45.6, 53, 2.4), (47, 56, 3.2), (49, 59, 4), (51, 63, 5.2)),
        pools=((10, 57, 13, 1.8), (54, 53, 10, 1.2), (34, 48, 8, 0.8)),
        scrub=((5, 41, 4, 3), (19, 42, 5, 2.4), (30, 42, 3, 1.8), (50, 42, 5, 2.6)),
        stones=(((((54, 47), (54, 43), (57, 40), (60, 47)), 4.8), (((57, 40), (61, 39.4), (64, 42), (65, 47.6), (60, 47.6), (59, 43)), 2.6), (((54, 43), (57, 40), (61, 39.4), (63, 41), (58, 42)), 6.2)),
                ((((11, 48), (12, 44), (15, 43), (16, 49)), 4.6), (((15, 43), (19, 44), (21, 48), (16, 49)), 2.6), (((12, 44.4), (15, 42.6), (19, 43.6), (16, 45)), 6.2)),
                ((((56, 64), (57, 58), (60, 55), (61, 64)), 4.8), (((60, 55), (65, 54), (65, 64), (61, 64)), 2.4), (((57, 58), (60, 54.6), (65, 53.4), (65, 56), (61, 57)), 6.4)),
                ((((-1, 64), (-1, 59), (4, 60), (5, 64)), 4.6), (((4, 60), (8, 60), (11, 64), (5, 64)), 2.4), (((-1, 58), (3, 57.4), (8, 60), (4, 61)), 6.2))),
        tents=((24, 47, 'far', 'nt_cirque_teal'), (48, 53, 'mid', 'nt_cirque_orange'), (2, 56, 'near', 'nt_tent_lit')),
        tufts=((33, 45, 's'), (50, 45, 's'), (1, 46, 'r'), (44, 57, 'r'), (54, 57, 'R'), (13, 63, 'G'), (40, 63, 'g'), (20, 48, 's')),
        stander=(34, 60), sitter=(18, 61), pot=(29, 61),
    ),
}
# the face: the same camp, the tower at the left edge and the warm wall at the right one, plain sky for the clock between them
PLAN[False] = dict(
    PLAN[True],
    sky=[(0, 0.75), (12, 1.75), (24, 2.9), (27, 5.0), (30, 7.5), (33, 9.5)],
    stars=((2, 1, 6.5), (16, 2, 6.5), (27, 1, 7.0), (48, 2, 8.5), (60, 3, 7.0), (54, 6, 6.0)),
    far=dict(out=((12, 29), (16, 28), (18, 30), (22, 33), (25, 31), (27, 30), (29, 31), (32, 34), (36, 33.4), (40, 29), (42, 28.4), (44, 31), (47, 30), (50, 44), (12, 44)), dark=4.0, seed=41,
             faces=((((22, 34), (25, 31), (27, 29), (28, 32), (26, 37), (29, 44), (20, 44)), 4.6), (((39, 28), (43, 28.6), (47, 30), (50, 44), (41, 44)), 3.2), (((15, 27), (18, 30), (20, 36), (18, 44), (14, 44)), 3.0)), cracks=(), slabs=()),
    walls=(
        dict(out=((45, 31), (46, 26), (48, 21), (49, 16), (51, 13), (53, 12), (54, 14), (56, 12), (58, 9), (61, 8), (65, 10), (65, 44), (43, 44)), dark=2.0, seed=61,
             faces=((((46, 26), (48, 21), (49, 16), (51, 13), (52, 12), (51, 20), (52, 28), (50, 35), (52, 44), (43, 44), (45, 31)), 4.0),
                    (((56, 12), (58, 9), (61, 8), (60, 15), (58, 22), (60, 31), (58, 44), (54, 44), (56, 30), (55, 21)), 4.6)),
             cracks=((((49, 20), (48, 30), (49, 36)), 1.1), (((54, 15), (53, 24), (54, 33)), 0.9), (((58, 14), (57, 24)), 1.0), (((62, 13), (62, 30)), 0.8)),
             slabs=((55, 26, 4, 0.5, -0.8), (46, 33, 4, -0.5, 0.8), (60, 35, 5, 0.3, 0.7)),
             warm=((46, 15), (52, 16), (57, 17), (64, 20))),),
    tower=dict(out=((3.4, 3), (5, 1.6), (7.6, 2), (9, 4), (10, 8), (11, 12), (13, 14), (14, 19), (15, 24), (17, 29), (20, 35), (23, 44), (-3, 44), (-3, 13), (0, 9), (1.8, 5)), dark=2.0, seed=71,
               faces=((((3.4, 3), (5, 1.6), (6.4, 1.8), (6, 6), (4.6, 12), (6, 19), (5, 26), (7, 33), (6, 44), (-3, 44), (-3, 13), (0, 9), (1.8, 5)), 5.0),
                      (((1.8, 5), (2, 9), (0, 16), (-1, 24), (-3, 30), (-3, 13), (0, 9)), 3.8),
                      (((11, 12), (13, 14), (14, 19), (15, 24), (17, 29), (20, 35), (23, 44), (17, 44), (14, 32), (12, 22)), 3.0)),
               cracks=((((3, 8), (2, 17), (2, 30)), 1.2), (((5, 6), (4, 15), (4, 23)), 1.0), (((4, 26), (3, 38)), 1.1), (((8, 5), (9, 12)), 0.7), (((10, 20), (11, 35)), 0.7)),
               slabs=((7, 28, 3, 0.5, 0.7), (7, 18, 3, 0.0, 1.0), (0, 33, 5, 0.3, 0.6))),
    snows=(((20, 36), (22, 36), (24, 37.6), (28, 39), (34, 41.6), (35, 44), (20, 44)),),
    lamp=(8, 17),
)

# ---- the loop

def level(p, points):
    """A value that moves in straight lines between hand-set (pose, value) points."""
    return float(np.interp(p, *zip(*points)))


def stander(p):
    """The pose of the standing climber: coiling, a look up, the lamp raised for seven poses, and back to the rope."""
    for first, pose in ((24, None), (22, 'look'), (21, 'half'), (13, 'lift'), (12, 'half'), (10, 'look'), (0, None)):
        if p >= first:
            return pose or ('draw' if p // 2 % 2 else 'coil')
    return 'coil'


UP = ((0, 0), (3, 0), (5, 1), (7, 1), (9, 2), (25, 2), (27, 1), (28, 1), (30, 0), (32, 0))                  # how many rows the far climber stands above the ledge
FAR_LAMP = ((0, 1), (16, 1), (18, 0.45), (20, 0.45), (22, 1), (32, 1))          # the lamp on the wall: it dips once in reply
NEAR_LAMP = ((0, 0), (12, 0), (15, 1), (19, 1), (22, 0), (32, 0))               # the lamp in the meadow
STIR = ((0, 0), (3, 0), (6, 1), (9, 1), (12, 0), (32, 0))                       # somebody moves inside the amber tent


def land(P):
    """Everything that never moves."""
    T = Tones()
    sky(T, P['sky'], ramp='nt_cirque_sky')
    stars(T, P['stars'], 'nt_cirque_sky')
    wall(T, P['far'])
    for m in P['walls']:
        wall(T, m)
    wall(T, P['tower'])
    for q in P['snows']:
        snow(T, q)
    meadow(T, P)
    scrub(T, P['scrub'])
    stream(T, P['stream'])
    tufts(T, P['tufts'])
    for q in P['stones']:
        stone(T, q)
    return T


def scene(art, p=0):
    """One pose as a picture."""
    P = PLAN[art]
    T = land(P)
    for x, foot, kind, ramp in P['tents']:
        dome(T, x, foot, kind, ramp, dim=(4 + 8 * p / 12, 3.2, 1.6 * level(p, STIR)) if kind == 'near' else None)
    uncross(T)
    T.sprite(SIT, *P['sitter'], SIT_INK)
    stove(T, *P['pot'], p)
    pose, (x, foot) = stander(p), P['stander']
    T.sprite(STAND[pose], x, foot, STAND_INK)
    im = np.zeros((N, N, 3))
    T.lay(im)
    im = steam(im, P['pot'][0] + 2, P['pot'][1] - 4, p)
    for j, row in enumerate(STAND[pose]):
        if 'L' in row:
            shine(im, x + row.index('L'), foot - len(STAND[pose]) + 1 + j, level(p, NEAR_LAMP), 2)
    x, y = P['lamp']
    up, lit = level(p, UP), level(p, FAR_LAMP)
    low = math.floor(up)
    shine(im, x, y - low, lit * (1 - (up - low)))
    if up > low:
        shine(im, x, y - low - 1, lit * (up - low))
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        pose = {p: np.clip(scene(art, p), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([pose[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'cirque')


if __name__ == '__main__':
    skies = {'dusk': [(y, pk.shade('nt_cirque_sky', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
