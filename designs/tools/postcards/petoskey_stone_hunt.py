"""petoskey-stone-hunt: people look for fossil stones along a pebble beach on Lake Michigan in the last sun, part of the Michigan series on a 64x64 LED panel.

The picture. The eye is low over the stones at the water's edge, so the near pebbles are large and the people along the beach small, their heads over the horizon. Among slate, rust, cream, plum and green-grey pebbles lie two Petoskey
stones, fossil coral from a Devonian sea: smooth, grey-brown, covered in six-sided cells with thin pale walls and a dark eye in each. A plain blue pail with a few finds stands above the wash line. Farther along one person
crouches, one bends with a hand down to the stones and one holds a find up to the light, in plain modern clothes with bare feet. The sun stands just over the lake and throws long violet shadows up the beach; small clean waves run in
at a slant, and a low wooded point lies beyond.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). In frame 0 the stones have just been wetted and the honeycomb shines. They dry from the top of the beach down and grow pale, until the pattern hardly shows; a
small wave slides up over them behind a thin foam edge, darkens them again and drains back. Meanwhile the far figure in the white cap stands up with a stone, looks at it in the light and bends again. Three waves out on the lake each
move into the place of the next one, and the nearest becomes the wash.

The face. The horizon lies twelve rows lower, so that the people and the sun stay under the text; nothing at x 10-54 above row 28 changes.

The light is low on the left, over the lake. Every stone keeps a dry and a wet step for each pixel, and wetness() moves it between the two along its own ramp. Helpers and the plain ramps are the Michigan opener's
(sleeping_dunes_overlook.py); `mi_hunt_*` are this picture's own."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'petoskey-stone-hunt'
FRAMES, SPEED = 48, 200
META = {"title": "Stone Hunting", "category": "nature",
        "description": "A small wave slides over a pebble beach on Lake Michigan and a Petoskey stone's honeycomb pattern shines out, while people with rolled trousers look for more in the last sun. "
                       "#michigan #beach #pixelart"}
# the series' dark pair, for pale skies: a clock in deep lake blue and a date in dark cherry
TEXT = ('#06304C', '#66062C')
SAFE = {'mi_hunt_sky': 0.0}          # the lowest step of a ramp allowed behind the text: the whole sky is
# The series' ramps (from sleeping_dunes_overlook.py): shadow .. full light, 11 steps (0-10); mi_hunt_* are this picture's own.
pk.register_ramps({
    # Great Lakes water by day: deep blue (0-2), strong blue (3), blue-green (4-5), turquoise (6-7), pale turquoise over sand (8), shine (9-10)
    'mi_lake': pk.make_ramp(['#0C3478', '#1558A6', '#1488BE', '#22B8C4', '#86E0D0', '#F6FCE8']),
    # honey dune sand: violet shade (0-1), mauve (2-3), rose honey (4), honey (5-6), pale honey (7-8), sunlit cream (9-10)
    'mi_sand': pk.make_ramp(['#5C5098', '#9474A6', '#E0A46E', '#F6C070', '#FFDC94', '#FFF4CE']),
    # its manganese streaks, roofs, glass, dark hair, crows and tyres: ink (0-2), blue black (3-4), slate blue (5-6), sheen (7-8), pale (9-10)
    'mi_ink': pk.make_ramp(['#080A24', '#161A46', '#2C366E', '#566AA4', '#98A8D6', '#E2E8F6']),
    # cherry red, geraniums and cloth: wine (0-1), dark cherry (2-3), cherry (4-5), bright red (6), rose (7-8), pale (9-10)
    'mi_cherry': pk.make_ramp(['#440634', '#860C40', '#C8143E', '#F43C4C', '#FF8C8E', '#FFDCD4']),
    # white paint, sails, foam and cranes' light: blue (0-2), pale blue (3-5), cool white (6-7), warm white (8-10)
    'mi_white': pk.make_ramp(['#4474BE', '#78A2DC', '#B0CEEE', '#DCEAF6', '#FFF8E8', '#FFFFFA']),
    # car paint and cloth, butter: plum (0-1), amber (2-4), yellow (5-7), butter (8-10)
    'mi_butter': pk.make_ramp(['#6A2A4C', '#BC6044', '#F29E3A', '#FFCC4C', '#FFE890', '#FFFBD8']),
    # car paint and cloth, aqua: navy teal (0-1), teal (2-3), aqua (4-6), pale aqua (7-8), shine (9-10)
    'mi_teal': pk.make_ramp(['#12305E', '#14688A', '#26A0AA', '#5ED0C6', '#AEEEDC', '#F2FEF2']),
    # brown fur, horses, moose, bark and hair: ink plum (0-1), dark brown (2-3), chestnut (4-5), russet (6), tan (7-8), pale (9-10)
    'mi_fur': pk.make_ramp(['#22102E', '#542430', '#8C4230', '#C26C3E', '#EEA870', '#FFE6C4']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'mi_skin': pk.make_ramp(['#36162E', '#6A3234', '#A45A3C', '#DA9062', '#FAC09A', '#FFE8D4']),
    # denim and blue cloth: navy (0-1), denim (2-3), blue (4-5), sky blue (6-7), pale (8-10)
    'mi_denim': pk.make_ramp(['#121E58', '#224488', '#3A72BA', '#6CA4DE', '#AAD2F2', '#F0F8F6']),
    # the sky of the last hour: soft blue (0-1), lilac (2-3), rose pearl (4-5), peach (6-7), apricot gold (8), pale gold (9-10)
    'mi_hunt_sky': pk.make_ramp(['#7A9AE6', '#9CA6EC', '#C8A8DE', '#F6AEAC', '#FFAE70', '#FFE49C']),
    # the stones: violet shade (0-1), their own colour (2-6, wet below 4 and dry above), low gold light (7-10)
    'mi_hunt_slate': pk.make_ramp(['#1C1C48', '#36447A', '#5C709E', '#8E9CB8', '#CCC8CC', '#FFF2D2']),
    'mi_hunt_rust': pk.make_ramp(['#341038', '#7A2A40', '#B8503E', '#D8845E', '#F2B888', '#FFEAC2']),
    'mi_hunt_cream': pk.make_ramp(['#3E2C5E', '#7E6284', '#BC9486', '#E2C09C', '#F8DFB4', '#FFF8DC']),
    'mi_hunt_plum': pk.make_ramp(['#281242', '#562A62', '#86507E', '#B07E96', '#DCB0A8', '#FFE6C6']),
    'mi_hunt_moss': pk.make_ramp(['#14284A', '#2C5462', '#5A8274', '#92AA8A', '#CCCEA4', '#FFF4C8']),
    # the Petoskey stone, grey-brown: ink violet eyes (0-1), wet umber grey (2-4), dry grey buff (5-6), its pale cell walls (7-9), shine (10)
    'mi_hunt_fossil': pk.make_ramp(['#1E1634', '#4A3C50', '#7C6C68', '#AC9C88', '#E6D8B4', '#FFFBE6']),
    # the wooded point in evening haze: violet blue (0-2), dusk green (3-5), gold rim (6-10)
    'mi_hunt_point': pk.make_ramp(['#4A4A8C', '#5E68A6', '#7C84B4', '#A89CA8', '#E0B498', '#FFE0A8']),
})
FINE = ('mi_hunt_sky',)          # laid in quarter steps; the others in half steps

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


def over(A, B, on=None):
    """Lay the painting B over A, where `on` is true."""
    on = (B.step >= 0) if on is None else (B.step >= 0) & on
    A.step[on] = B.step[on]
    for i, n in enumerate(B.names):
        A.name[on & (B.name == i)] = A.index(n)


def sky(T, stops, glow=None, ramp='mi_day'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


# ---- the beach

# The stones lie right under our eyes and the people far off, so their feet stand only a few rows under the horizon and their heads well over it.
WOODS = (1, 1, 1, 1, 2, 2, 2, 2, 2, 3, 3, 3, 3, 3, 4, 4, 4, 4, 3, 3, 4, 4, 4, 5, 5, 5, 5, 4, 4, 5, 5)          # the far trees' heights, column by column
PLAN = {
    True: dict(H=24, sky=[(0, 0.0), (6, 0.75), (12, 2.25), (17, 4.75), (21, 7.25), (23, 8.75)], sun=(8, 20),
               rest=[(-6, 51), (8, 47), (18, 41), (26, 34), (30, 29), (34, 25)], high=[(-6, 92), (28, 86), (51, 68), (49, 58), (45, 50), (40, 42), (34, 32), (34, 25)],
               hero=(26, 51), twin=(42, 57), pail=(55, 47), land=33, trees=WOODS, grow=0.170, field=[(24, 30), (34, 31.5), (48, 35), (64, 36)],
               clouds=((37, 7, 13), (43, 8, 18), (52, 9, 8), (3, 4, 9), (7, 5, 8), (17, 12, 10), (14, 13, 6)),
               people=(('hold', 53, 33), ('pick', 35, 30), ('stoop', 44, 30))),
    False: dict(H=36, sky=[(0, 0.0), (14, 0.5), (23, 1.25), (28, 3.0), (32, 5.75), (35, 8.5)], sun=(6, 32),
                rest=[(-6, 56), (8, 53), (18, 48.5), (26, 43), (30, 40), (34, 37)], high=[(-6, 94), (28, 88), (51, 70), (49, 62), (45, 55.5), (40, 49.5), (34.5, 43), (34, 37)],
                hero=(26, 56), twin=(41, 60), pail=(56, 57), land=33, trees=WOODS, grow=0.200, field=[(24, 42), (34, 43), (48, 46), (64, 47)],
                clouds=((57, 19, 7), (55, 20, 6), (0, 26, 6), (2, 27, 5)),
                people=(('hold', 53, 44), ('pick', 35, 42), ('stoop', 44, 42))),
}
KINDS = ('mi_hunt_slate', 'mi_hunt_rust', 'mi_hunt_cream', 'mi_hunt_plum', 'mi_hunt_moss')


def smooth(pts, per=8):
    """A rounded line through hand-laid (column, row) corners."""
    P = np.array(pts, float)
    out = []
    for i in range(len(P) - 1):
        a, b, c, d = P[max(0, i - 1)], P[i], P[i + 1], P[min(len(P) - 1, i + 2)]
        t = np.linspace(0, 1, per, endpoint=False)[:, None]
        out.append(0.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3))
    return np.vstack(out + [P[-1:]])


def poly(pts):
    """The pixels whose middles lie inside a polygon of (column, row) corners."""
    on = np.zeros((N, N), bool)
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi > YY) != (yj > YY)) & (XX < (xj - xi) * (YY - yi) / (yj - yi) + xi)
        j = i
    return on


def reach(P):
    """How far up the beach each pixel lies: 0 at the water's edge at rest, 1 where the wave turns back, under 0 out in the lake, 9 on dry land above."""
    a, b = smooth(P['rest'], 12), smooth(P['high'], 12)
    a = np.stack([np.interp(np.linspace(0, 1, 60), np.linspace(0, 1, len(a)), a[:, k]) for k in (0, 1)], 1)
    b = np.stack([np.interp(np.linspace(0, 1, 60), np.linspace(0, 1, len(b)), b[:, k]) for k in (0, 1)], 1)
    out = np.full((N, N), 9.0)
    for r in np.linspace(1, 0, 41):
        line = a + (b - a) * r
        line[:, 1] += 1.1 * np.sin(line[:, 0] / 4.6 + 1.0) * r
        out[poly([tuple(q) for q in line] + [(line[-1, 0], P['H'] - 0.5), (-8, P['H'] - 0.5)])] = r
    out[(out <= 0)] = -0.01
    return out


# ---- stones

def stone(S, x, y, a, b, lean, kind, seed=0, cut=2.3):
    """One smooth pebble, centre (x, y), half sizes a and b, turned by `lean`: lit along its upper left by the low sun, its foot in violet shade. S keeps a dry and a wet tone for every pixel."""
    c, s = math.cos(lean), math.sin(lean)
    u, v = ((XX - x) * c + (YY - y) * s) / a, (-(XX - x) * s + (YY - y) * c) / b
    ang = np.arctan2(v, u)
    r = (np.abs(u) ** cut + np.abs(v) ** cut) ** (1 / cut) / (1 + 0.07 * np.sin(2 * ang + seed) + 0.05 * np.sin(3 * ang + 2.0 * seed))
    on = r < 1
    uu, vv = (XX - x) / a, (YY - y) / b
    lit = -0.50 * uu - 0.86 * vv
    tone = np.select([lit > 0.62, lit > 0.10, lit > -0.52], [0, 1, 2], 3)
    foot = on & ~np.roll(on, -1, 0) & (vv > 0.1)
    if b < 1.6:
        tone = np.where(vv < 0.1, 1, 2)
    tone = np.where(foot & (b >= 2.0), 4, tone)
    dark = (seed * 7.3) % 1.0 - 0.5                                     # no two of one colour quite alike
    dry, wet = np.array([7.4, 6.0, 4.9, 3.4, 1.4])[tone] + 0.8 * dark, np.array([6.6, 4.4, 3.2, 2.0, 0.8])[tone] + 0.8 * dark
    S['dry'][on], S['wet'][on], S['kind'][on] = dry[on], wet[on], S['names'].index(kind)
    S['id'][on] = S['next']
    if b >= 2.4:                                                        # the wet shine: a short bar of gold sky high on its sunny side
        gx, gy = int(round(x - 0.34 * a)), int(round(y - 0.50 * b))
        for i in range(3 if a > 4 else 2):
            if 0 <= gx + i < N and 0 <= gy < N and on[gy, gx + i]:
                S['wet'][gy, gx + i] = 9.2
    S['next'] += 1
    return on


def comb(x, y, small=False):
    """The honeycomb at whole pixels from the stone's middle: 1 on the wall of a cell, 2 in its dark eye, 3 on a fine ray beside the eye, 0 in its flesh. Cells are 6 columns by 4 rows, or 4 by 3, the rows half a cell out of
    step and off the middle: one whole cell with its six neighbours round it, since two eyes over one make a face."""
    w, h, tall = (4, 3, 1) if small else (6, 4, 2)
    row, j = divmod(y + (0 if small else 1), h)
    k, i = divmod(x + 2 + (w // 2 if row % 2 else 0), w)
    if j < tall:
        if i == 0:
            return 1
        mid = i - w // 2
        if small:
            return 2 if mid == 0 else 0
        turn = 1 if _hash(float(row), float(k), 5) > 0.5 else -1        # the eyes lean one way or the other
        return 2 if mid == 0 or (mid, j) == (turn, 0) else 3 if (mid, j) == (-turn, 1) else 0
    k = j - tall + 1                                                    # the slanting walls under it
    return 1 if i in (k, w - k) else 0


def fossil(S, x, y, a, b, lean, small=False, seed=4):
    """A Petoskey stone: a smooth grey-brown pebble of fossil coral, its six-sided cells parted by thin pale walls, each with a dark eye. The rows climb a little to the left and the cells crowd together where the stone rounds away."""
    on = stone(S, x, y, a, b, lean, 'mi_hunt_fossil', seed, 2.2)
    u, v = (XX - x) / a, (YY - y) / b
    lit = -0.50 * u - 0.86 * v
    shade = np.select([lit > 0.5, lit > -0.1, lit > -0.62], [1.0, 0.4, -0.3], -0.9)
    foot = S['wet'] < 0.9
    inner = on & np.roll(on, 1, 0) & np.roll(on, 1, 1)                    # a plain rim toward the light, so that it stays a stone and not a net
    for j, i in zip(*np.where(on)):
        dx, dy = i - x, j - y
        far = 0 if small else (abs(dx) > 6)                             # the outermost cells are a column narrower
        what = comb(dx + int(math.copysign(far, dx)), dy - math.floor(dx * (0.0 if small else 0.10) + 0.5), small) if inner[j, i] else 4
        S['wet'][j, i] = (3.7, 7.0, 0.5, 2.5, 5.2)[what] + shade[j, i] * (0.2 if what == 2 else 1.0)
        S['dry'][j, i] = (5.5, 6.3, 4.8, 5.3, 6.0)[what] + 0.8 * shade[j, i]
    S['wet'][on & foot], S['dry'][on & foot] = 1.0, 2.2
    under = ~on & (np.roll(on, 1, 0) | np.roll(on, 1, 1) | np.roll(on, (1, 1), (0, 1))) & (S['kind'] >= 0)
    S['wet'][under], S['dry'][under] = np.minimum(S['wet'], 1.2)[under], np.minimum(S['dry'], 2.4)[under]           # the dark gap beside it, away from the sun


def stones(P, art):
    """Every stone of the beach, the farthest first, as a dry and a wet tone for each pixel."""
    S = dict(dry=np.full((N, N), -1.0), wet=np.full((N, N), -1.0), kind=np.full((N, N), -1), id=np.full((N, N), -1), names=list(KINDS) + ['mi_hunt_fossil'], next=0)
    H, todo = P['H'], []
    (hx, hy), (tx, ty), (bx, by) = P['hero'], P['twin'], P['pail']
    top = P['field']
    for size, gap in ((0.50, 1.15), (1.0, 1.62)):                       # small ones first, then the large ones that lie on them
        y, i = H + 4.0, 0
        while y < N + 6:
            a = P['grow'] * (y - H) * size
            x = -4 + a * 1.2 * float(_hash(float(i), 1.0, 3))
            while x < N + 6:
                q = [float(_hash(x * 1.7, y * 2.3, k + 9 * size)) for k in (1, 2, 3, 4, 5, 6)]
                k = a * (0.72 + 0.62 * q[0])
                sx, sy = x + a * 0.5 * (q[1] - 0.5), y + a * 0.5 * (q[2] - 0.5)
                kind = KINDS[int(np.searchsorted([0.34, 0.46, 0.66, 0.84], q[3]))]
                if kind == 'mi_hunt_cream' and np.hypot((sx - hx) / 17, (sy - hy) / 12) < 1:
                    kind = KINDS[0] if q[5] > 0.4 else KINDS[3]         # nothing of its own colour beside the fossil
                clear = np.hypot((sx - hx) / (8.2 + 0.75 * k), (sy - hy) / (6.2 + 0.6 * k)) > 1 and np.hypot((sx - tx) / (5.3 + 0.75 * k), (sy - ty) / (4 + 0.6 * k)) > 1
                if (clear or size < 1) and sy > np.interp(sx, *zip(*top)) + 1.5 * q[5]:
                    todo.append((sy + 0.62 * k - (40 if size < 1 else 0), 'stone', (sx, sy, max(0.8, k), max(0.7, 0.64 * k), 0.5 * (q[4] - 0.5), kind, 6.0 * q[5])))
                x += gap * a * (0.8 + 0.4 * q[1]) + 0.3
            y += 1.02 * a * (gap / 1.62) + 0.2
            i += 1
    todo += [(hy + 5.4, 'fossil', (hx, hy, 8.8, 6.6, -0.16)), (ty + 2.6, 'fossil', (tx, ty, 5.7, 4.3, 0.2, True, 2))]
    for _, what, at in sorted(todo, key=lambda q: q[0]):
        (stone if what == 'stone' else fossil)(S, *at)
    return S


# ---- the pail and the people

# W its pale rim, L sunny side, M middle, D shaded side, K dark inside, h handle; r, c, g finds
PAIL = ['....hhhhh....',
        '..hh.....hh..',
        '.h.........h.',
        '.h...ccg...h.',
        'WWprcccggrrWW',
        'WKpprccgrrrKW',
        'LWWWWWWWWWWWD',
        'LLLMMMMMMMMDD',
        '.LLMMMMMMMDD.',
        '.LLMMMMMMMDD.',
        '.LLMMMMMMDDD.',
        '..LMMMMMMDD..',
        '..LLMMMMDDD..',
        '...LMMMMDD...']

# k cap or hat, K its band or peak in shade, h hair, s skin, z skin in shade, c top, d top in shade, t trousers, q the far leg, o a stone. Seen from the side, facing the lake and the sun
FOLK = {
    'hold': ['o........',
             's...kkk..',
             's..kkkkK.',
             '.s..ssh..',
             '.c..ssh..',
             '..ccczd..',
             '...cccd..',
             '...cccd..',
             '...cccd..',
             '...ttqq..',
             '...tt.q..',
             '...t..q..',
             '...s..z..',
             '..ss.zz..'],
    'stoop': ['..hhh....',
              '.hhhh....',
              '.ssh.....',
              '.sscc....',
              '...cccd..',
              '..c.cccd.',
              '.s..tttq.',
              '.s.tt.q..',
              '....s.z..',
              '...ss.zz.'],
    'squat': ['..kkk....',
              '.Kkkkk...',
              '..ssh....',
              '..sscd...',
              '...cccd..',
              '..c.ccd..',
              '.z.tttq..',
              'z..s.tq..',
              '..ss.zz..'],
    'rise': ['..kkk....',
             '.Kkkkk...',
             '..ssh....',
             '..sscd...',
             '..ccccd..',
             '.c..ccd..',
             '.z.tttq..',
             '...tt.q..',
             '...s..z..',
             '..ss.zz..'],
    'look': ['...kkk...',
             '..Kkkkk..',
             'o..ssh...',
             'z..ssh...',
             '.zzcccd..',
             '...cccd..',
             '....ccd..',
             '....ccd..',
             '....ttq..',
             '....t.q..',
             '....s.z..',
             '...ss.zz.'],
}
WEAR = {
    'hold': dict(k=('mi_butter', 8.6), K=('mi_butter', 5.0), h=('mi_fur', 1.6), s=('mi_skin', 7.4), z=('mi_skin', 5.4), c=('mi_cherry', 5.0), d=('mi_cherry', 2.8), t=('mi_denim', 3.0), q=('mi_denim', 1.4), o=('mi_hunt_fossil', 9.6)),
    'stoop': dict(h=('mi_fur', 1.4), s=('mi_skin', 5.4), z=('mi_skin', 3.6), c=('mi_butter', 7.0), d=('mi_butter', 4.0), t=('mi_ink', 4.0), q=('mi_ink', 2.4)),
    'pick': dict(k=('mi_white', 8.4), K=('mi_white', 4.4), h=('mi_fur', 2.0), s=('mi_skin', 6.0), z=('mi_skin', 4.2), c=('mi_teal', 5.0), d=('mi_teal', 2.6), t=('mi_fur', 4.6), q=('mi_fur', 2.6), o=('mi_hunt_fossil', 1.6)),
}


def pick_pose(p):
    """The far figure's round: bends for a stone, stands and looks at it in the light, and bends again."""
    return 'rise' if p in (5, 17) else 'look' if 5 < p < 17 else 'squat'


def shadows(T, P, rows, x, foot):
    """The long violet shadow of a figure, away from the low sun and a little toward us."""
    sx = P['sun'][0]
    slope = (foot - P['H']) / max(8.0, x + 4 - sx)
    for i in range(len(rows) + 2):
        a, b = x + 4 + i, foot + slope * i
        for j in ((0,) if i < 3 or i > len(rows) - 2 else (-1, 0)):
            q = int(round(b)) + j + 1
            if 0 <= a < N and 0 <= q < N and T.step[q, a] >= 0:
                T.step[q, a] = max(1.0, T.step[q, a] - 2.4)


# ---- the picture

def rollers(T, P, at, p):
    """The lake: deep blue far out to clear green at the stones, the sun's broken path, and three small waves, each moving into the place of the one before it."""
    H = P['H']
    a = smooth(P['rest'])
    edge = np.interp(XX, a[:, 0], a[:, 1])
    sea = (at <= 0) & (YY >= H)
    v = np.clip((YY - H) / np.maximum(edge - H, 1.0), 0, 1)
    s = np.interp(v, [0, 0.15, 0.5, 0.85, 1.0], [1.8, 2.6, 3.8, 5.2, 6.4]) + 0.5 * (vn(XX / 7.0, YY * 1.3, 1.0, 5) > 0.62)
    T.put(sea, 'mi_lake', whole(s, 2))
    sx = P['sun'][0]
    for y in range(H + 1, min(N, H + 30)):                                  # the path of the sun
        j = y - H
        for m in range(1 + j // 7):
            q = [float(_hash(float(j), float(m), c)) for c in (1, 2, 3)]
            long = 2 + int(3.5 * q[0])
            x0 = int(sx - long / 2 + (2 + 0.36 * j) * 2 * (q[1] - 0.5))
            if j < 2 or q[2] > 0.30:
                for x in range(x0, x0 + long):
                    if 0 <= x < N and sea[y, x]:
                        T.dot(x, y, 'mi_hunt_sky', 9.2 if j < 4 or 0 < x - x0 < long - 1 else 7.4)
    for i in range(3):
        u = (i + ((p - 19) % BEATS) / BEATS) / 3
        row = H + (edge - H) * u ** 1.5 + 0.5 * np.sin(XX / 5.0 + 2.1 * i) * u
        r = np.round(row)
        deep = 1 if u < 0.45 else 2
        T.put(sea & (YY > r) & (YY <= r + deep) & (u > 0.2), 'mi_lake', whole(s - 1.6, 2))
        T.put(sea & (YY == r) & (u > 0.2) & (vn(XX / 3.2, 0 * XX + i * 9.0, 1.0, 4) > 0.46 - 0.45 * u), 'mi_white', 5.6 + 2.2 * u)


WASH = {19: .10, 20: .28, 21: .48, 22: .67, 23: .84, 24: .96, 25: 1.0, 26: .95, 27: .82, 28: .62, 29: .40, 30: .20, 31: .06}


def wetness(at, p):
    """1 where a stone is wet, 0 where it has dried: the wave wets it as it passes, and it dries for seventeen poses after the water has left it, from the top of the beach down."""
    came, left = np.full((N, N), 99.0), np.full((N, N), 0.0)
    for q in sorted(WASH):
        under = at <= WASH[q]
        came = np.where(under & (came == 99), q, came)
        left = np.where(under, q + 1.0, left)
    w = np.where((came <= p) & (p < left), 1.0, 1 - np.clip((np.mod(p - left, BEATS) - 4.0) / 13.0, 0, 1))
    return np.where(at > 1.0, 0.0, np.where(at <= 0.10, 1.0, w))


_STILL = {}


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        _STILL[art] = (reach(P), stones(P, art))
    return _STILL[art]


def scene(art, p=0):
    """The picture at pose p, and the thin sheet of water to lay over it: (mask, how deep, its foam edge)."""
    P = PLAN[art]
    H = P['H']
    at, S = still(art)
    T = Tones()
    sky(T, P['sky'], glow=(P['sun'][0], P['sun'][1] + 1, 12, 1.0, 0.6), ramp='mi_hunt_sky')
    for x, y, long in P['clouds']:                                      # thin streaks, lit from below
        for i in range(long):
            if x + i < N:
                T.dot(x + i, y, 'mi_hunt_sky', T.step[y, x + i] + 1.75)
    sx, sy = P['sun']
    T.put(np.hypot(XX - sx, YY - sy) < 3.5, 'mi_hunt_sky', 10)
    for x in range(P['land'], N):                                       # the low wooded point
        tall = P['trees'][x - P['land']] if x - P['land'] < len(P['trees']) else 4
        for j in range(tall):
            T.dot(x, H - 1 - j, 'mi_hunt_point', 1.6 + 1.6 * (j == tall - 1) - 0.8 * (vn(x, j, 2.0, 5) > 0.6))
    shore = (at > 0) & (YY >= H)
    T.put(shore, 'mi_sand', whole(4.5 + 0.9 * (vn(XX / 5.0, YY * 1.2, 1.0, 9) - 0.5) - 0.8 * (vn(XX / 1.6, YY * 1.4, 1.0, 19) > 0.80) + 1.2 * (vn(XX / 1.4, YY * 1.4, 1.0, 29) > 0.84), 2))
    rollers(T, P, at, p)
    w = wetness(at, p)
    far = YY < H + 3.5
    thick = shore & (YY > np.interp(XX, *zip(*P['field'])) + 3)
    T.put(thick, 'mi_sand', 1.6)
    for i, name in enumerate(S['names']):
        on = (S['kind'] == i) & ((at > 0.0) | ((at > -1) & (YY > 63))) & ~far
        T.put(on, name, S['dry'] + (S['wet'] - S['dry']) * w)
    for who, x, foot in P['people']:
        pose = pick_pose(p) if who == 'pick' else who
        shadows(T, P, FOLK[pose], x, foot)
    folk = np.zeros((N, N), bool)
    for who, x, foot in sorted(P['people'], key=lambda q: q[2]):
        pose = pick_pose(p) if who == 'pick' else who
        F = Tones()
        F.sprite(FOLK[pose], x, foot, WEAR[who])
        folk |= F.step >= 0
        over(T, F)
    bx, by = P['pail']
    for i in range(12):
        for j in range(3):
            a, b = bx + 2 + i, by - 1 + j + i // 5
            if a < N and b < N:
                T.step[b, a] = max(0.8, T.step[b, a] - 2.6)
    T.sprite(PAIL, bx - 6, by, dict(h=('mi_ink', 4.0), W=('mi_denim', 9.0), L=('mi_denim', 7.6), M=('mi_denim', 5.4), D=('mi_denim', 3.0), K=('mi_denim', 1.0),
                                    c=('mi_hunt_cream', 8.0), r=('mi_hunt_rust', 5.4), g=('mi_hunt_moss', 5.6), p=('mi_hunt_plum', 5.0)))
    r = WASH.get(p, 0.0)
    sheet = (at <= r) & (at > 0) & (YY >= H) & ~folk
    rim = np.zeros((N, N), bool)
    if r:
        out = at > r
        near = np.roll(out, -1, 0) | np.roll(out, -1, 1)
        near[-1], near[:, -1] = False, False
        rim = sheet & near
    return T, sheet, np.clip(r - at, 0, 1), rim


def frame_at(p, art):
    T, sheet, deep, rim = scene(art, p)
    im = np.zeros((N, N, 3))
    T.lay(im)
    coming = 19 <= p <= 25
    a = np.where(sheet, np.where(deep > 0.5, 0.44, np.where(deep > 0.25, 0.34, 0.24)), 0)[..., None]
    water = colours('mi_lake', np.full((N, N), 6.0))
    im = im * (1 - a) + water * a
    streak = sheet & (vn(XX / 5.0 - 0.2 * p, YY * 1.1 + 0.5 * p, 1.0, 12) > 0.84)
    im[streak] = im[streak] * 0.65 + np.array(rgb(pk.shade('mi_lake', 8.5))) * 0.35
    close = YY > PLAN[art]['H'] + 8                                      # far off the foam is only a paler edge, or it stands there like a pole
    if coming:
        on = rim & close & (vn(XX / 2.2, YY / 2.2, 1.0, 6) > 0.10)
        im[on] = rgb(pk.shade('mi_white', 8.4))
        rim = rim & ~close
    else:
        rim = rim & close
    im[rim] = im[rim] * 0.6 + np.array(rgb(pk.shade('mi_white', 6.4))) * 0.4
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'shore')


if __name__ == '__main__':
    for n, low in SAFE.items():
        assert min(pk.contrast(rgb(t), rgb(pk.shade(n, i / 10))) for t in TEXT for i in range(round(low * 10), 101)) >= 4.55
    skies = {'last hour': [(y, pk.shade('mi_hunt_sky', s)) for y, s in PLAN[False]['sky'][:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
