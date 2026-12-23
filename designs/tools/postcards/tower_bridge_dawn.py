"""tower-bridge-dawn: the bridge lifts for a sailing barge on the Thames on a frosty morning, mist on the water, cormorants on a buoy; United Kingdom, on a 64x64 LED panel.

The picture. Tower Bridge from a small boat on the river, downstream and near the north bank, looking south-west along it at a slant: the near tower large on the right, the far one smaller on the left,
the two level walkways running back between them, both halves of the road raised, the blue chains falling away on the landward sides. The first sun, low at our left, has reached the towers'
upper stone and slates and turned the downstream faces honey gold; the faces that look along the road, the lower stone, the piers and the river are still blue. Pale mist lies on the water and hides the
banks and the city. An old sailing barge with rust-red sails (one mast, a sprit slanting up across the main sail, a small topsail, a dark hull) comes through the open middle. In front two
cormorants stand on a plain mooring buoy, one hunched, one holding its wings half open.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: the road is open and the barge has just come through between the towers. It sails out to the left, its small wake
breaking the reflections; the halves come down together, the road lies closed for a moment over an empty river and the cormorant folds its wings; the halves rise again and the next barge comes out from
behind the near pier, bow and foresail first, into the first one's place. The mist drifts all the while, thick in places and thin in others, where the far bank shows faintly.

The face. The sky holds the clock; the whole bridge, its finials too, stays below row 28, small enough that the chains and the near side span show.
Its buoy lies at the right, clear of the barge's way, with one cormorant on it; the second swims low in the water beside it.

The place. Published measures: 65 m to the towers' tops, 61 m clear between the piers, each pier 21 m by 56 m, the walkways 43.5 m over high water, the road about 9-10 m, side spans of 82 m, each half
turning on a pivot just inside its pier. The shields and crowns of the real towers are left out, and so is every other building.

Scale. The bridge is a model in metres (`Bridge`), seen through one pinhole camera per version 2.2 m over the water, so the halves are equal and open by the same angle and only perspective tells them
apart. Art: f = 86 px a metre at 1 m, horizon on row 45; the near tower 130 m away (0.66 px a metre: 43 rows), the far one 176 m (0.49: 32 rows), the road turned 34 degrees. The barge's hull is 25 m
and its topmast 27 m up: 12-15 rows between the towers, 17-20 as it leaves. Face: f = 54, horizon on row 55, 0.42 and 0.31 px a metre; the barge 8-9 rows. The art's buoy is 1.8 m
across and 11 m away; the cormorants (0.9 m long) would be 7 px and are drawn 10. The face's birds and buoy are drawn about twice their size, to be read at all.

The halves open to 74 degrees. The towers' heads, windows, stone bands and shafts and the walkways' rails and panels are set by hand in whole pixels over the traced model.

From the series' opener (cotswold_frost.py): the uk_* ramps, the light text pair, `Tones` and the small helpers. Added here: uk_tb_stone and uk_tb_slate."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'tower-bridge-dawn'
FRAMES, SPEED = 48, 200
META = {"title": "Tower Bridge", "category": "creative",
        "description": "First sun on a frosty morning on the Thames: Tower Bridge opens for an old sailing barge with rust-red sails, mist lies on the water and cormorants dry their wings on a buoy. "
                       "#london #towerbridge #pixelart"}
# the series' light text pair, on the deep blue of the dawn sky
TEXT_LIGHT = ('#FFF6EA', '#FFD482')

pk.register_ramps({
    'uk_dawn': pk.make_ramp(['#34466E', '#5E759E', '#8A9FC2', '#C2B4C4', '#F0CDB0', '#FFECC8']),
    'uk_mist': pk.make_ramp(['#4A5876', '#7082A0', '#98A8BE', '#C0C6CE', '#E6DCCC', '#FFF2DC']),
    'uk_foam': pk.make_ramp(['#33486A', '#647E9C', '#98AEC0', '#C8D4D6', '#ECEAE0', '#FFFAEC']),
    'uk_sea': pk.make_ramp(['#101C34', '#203654', '#3A5674', '#627E94', '#9CB0B8', '#DCE0DA']),
    'uk_iron': pk.make_ramp(['#0A0C18', '#1A1E2E', '#303646', '#50545E', '#848078', '#C8B898']),
    'uk_steelblue': pk.make_ramp(['#101E3C', '#1E3C68', '#346496', '#6494BA', '#A4C2D2', '#E6ECE4']),
    'uk_sail': pk.make_ramp(['#26121E', '#542028', '#8A342C', '#B85636', '#DE8A54', '#F8C692']),
    'uk_wood': pk.make_ramp(['#181420', '#342A34', '#584640', '#84684E', '#B69468', '#E8CE9C']),
    'uk_hull': pk.make_ramp(['#0C1626', '#183048', '#28506A', '#547E8C', '#9CB6B4', '#EEEEDE']),
    'uk_bill': pk.make_ramp(['#3A2A2A', '#7A5628', '#B88A2C', '#E0B840', '#F4DA7C', '#FFF2C0']),
    'uk_jackdaw': pk.make_ramp(['#06080E', '#141824', '#282E3C', '#484E5E', '#7C828E', '#BEBEBC']),
    'uk_frost': pk.make_ramp(['#24345C', '#45608E', '#7492BC', '#AFC2DA', '#F4D9A8', '#FFF3D4']),
    # this picture's own: the towers' pale granite and Portland stone, blue in shade, honey to cream in the first sun; their slates, blue-grey in shade, warm in the sun
    'uk_tb_stone': pk.make_ramp(['#1C274A', '#38466E', '#64729A', '#B08E88', '#ECC07E', '#FFEDBE']),
    'uk_tb_slate': pk.make_ramp(['#141C36', '#263452', '#42547A', '#76809A', '#A89C9C', '#E4C8A0']),
})
FINE = ('uk_dawn', 'uk_mist', 'uk_sea', 'uk_foam')   # quarter steps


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


# ---- the camera, the sun and the bridge's own frame

class Camera:
    """A pinhole at the eye, looking level: f px a metre at 1 m; the horizon on row `h`; the eye `eye` m over the river (Y = 0); the axis on column cx. World: X right, Y up, Z away.
    `mirrored()` is the same eye's view of the world turned upside down about the water."""

    def __init__(self, f, h, eye, cx=31.5, flip=False):
        self.f, self.h, self.eye, self.cx, self.flip = f, h, eye, cx, flip

    def mirrored(self):
        return Camera(self.f, self.h, self.eye, self.cx, True)

    def row(self, y, z):
        return self.h - self.f * ((-y if self.flip else y) - self.eye) / z

    def col(self, x, z):
        return self.cx + self.f * x / z


# the sun: just up in the south-east, at our left and a little behind us; it meets the towers' downstream faces and leaves the faces that look along the road in shade
SUN = np.array([-0.93, 0.11, -0.35])
LIGHT = 27.0                         # the first sun has come down to about this height over the river

# metres, from the published measures: 61 m clear between the piers, each pier 21 m by 56 m, towers 65 m to the finials, the walkways 43.5 m over high water, the road 9-10 m over it,
# the halves pivoting at the towers' faces, chains over side spans of 82 m
TOWER = 41.2                         # each tower's middle from mid-span
HALF_A, HALF_V = 7.2, 10.5           # half a tower's body, along the road and along the river
HINGE = TOWER - HALF_A - 0.3         # each half's pivot, and so its length to mid-span
ROAD = 10.0
WALK = (43.5, 48.0)
STEEP = 74.0                         # degrees, fully open


class Bridge:
    """The bridge's own frame: a point (a, v, y) is a m from mid-span along the road (toward the far tower), v m downstream (toward us) and y m over the water. `near` is the near tower's
    middle in the world (X, Z); the road runs back into the picture `turn` degrees off square."""

    def __init__(self, near, turn):
        t = np.radians(turn)
        self.u = np.array([-np.cos(t), 0.0, np.sin(t)])
        self.w = np.array([-np.sin(t), 0.0, -np.cos(t)])
        self.o = np.array([near[0], 0.0, near[1]]) + self.u * TOWER

    def __call__(self, a, v, y):
        return self.o + self.u * a + self.w * v + np.array([0.0, y, 0.0])


SS = 4                               # each pixel is seen at SS x SS points and takes the commonest tone, so that edges stay crisp
_yy, _xx = np.mgrid[0:N * SS, 0:N * SS].astype(float)
SX, SY = (_xx + 0.5) / SS - 0.5, (_yy + 0.5) / SS - 0.5


class Seen:
    """What the camera sees at every sample point: the material, whether that face looks to the sun, its depth and its point in the world."""

    def __init__(self, cam):
        self.cam = cam
        self.mat = np.full((N * SS, N * SS), -1)
        self.sun = np.zeros((N * SS, N * SS), bool)
        self.z = np.full((N * SS, N * SS), 1e9)
        self.P = np.zeros((N * SS, N * SS, 3))

    def copy(self):
        o = Seen(self.cam)
        o.mat, o.sun, o.z, o.P = self.mat.copy(), self.sun.copy(), self.z.copy(), self.P.copy()
        return o

    def face(self, pts, mat):
        """A flat polygon of world corners in a material (one of MATS)."""
        c = self.cam
        p = np.array(pts, float)
        n = np.cross(p[1] - p[0], p[2] - p[0])
        n /= np.linalg.norm(n) + 1e-12
        toward = np.array([0, c.eye, 0]) - p[0]
        lit = (n if n @ toward > 0 else -n) @ SUN > 0.1
        q = p.copy()
        if c.flip:
            q[:, 1] = -q[:, 1]
            n = n * [1, -1, 1]
        xs, ys = c.cx + c.f * q[:, 0] / q[:, 2], c.h - c.f * (q[:, 1] - c.eye) / q[:, 2]
        x0, x1 = int(max(0, np.floor((xs.min() + 0.5) * SS))), int(min(N * SS, np.ceil((xs.max() + 0.5) * SS) + 1))
        y0, y1 = int(max(0, np.floor((ys.min() + 0.5) * SS))), int(min(N * SS, np.ceil((ys.max() + 0.5) * SS) + 1))
        if x0 >= x1 or y0 >= y1:
            return
        sx, sy = SX[y0:y1, x0:x1], SY[y0:y1, x0:x1]
        on = np.zeros(sx.shape, bool)
        j = len(xs) - 1
        for i in range(len(xs)):
            if ys[i] != ys[j]:
                on ^= ((ys[i] > sy) != (ys[j] > sy)) & (sx < (xs[j] - xs[i]) * (sy - ys[i]) / (ys[j] - ys[i]) + xs[i])
            j = i
        ray = np.stack([(sx - c.cx) / c.f, (c.h - sy) / c.f, np.ones(sx.shape)], -1)
        den = ray @ n
        den = np.where(np.abs(den) < 1e-9, 1e-9, den)
        z = ((q[0] - [0, c.eye, 0]) @ n) / den
        m = on & (z < self.z[y0:y1, x0:x1] - 1e-6) & (z > 0.5)
        pt = ray * z[..., None] + [0, c.eye, 0]
        if c.flip:
            pt[..., 1] = -pt[..., 1]
        self.z[y0:y1, x0:x1][m] = z[m]
        self.mat[y0:y1, x0:x1][m] = MATS.index(mat)
        self.sun[y0:y1, x0:x1][m] = lit
        self.P[y0:y1, x0:x1][m] = pt[m]


MATS = ['stone', 'turret', 'roof', 'cap', 'tip', 'pier', 'coping', 'steel', 'walk', 'under', 'road', 'chain', 'rod', 'arch', 'gable', 'walk2']
VOTE = dict(tip=3.0, chain=1.7, rod=1.6, cap=1.25, coping=1.8, walk=1.1, walk2=0.9, road=1.4, turret=1.1)


def block(S, B, a0, a1, v0, v1, y0, y1, mat, top=None):
    """An upright box in the bridge's frame."""
    c = [(a0, v0), (a1, v0), (a1, v1), (a0, v1)]
    for (a, v), (b, w) in zip(c, c[1:] + c[:1]):
        S.face([B(a, v, y0), B(b, w, y0), B(b, w, y1), B(a, v, y1)], mat)
    S.face([B(a, v, y1) for a, v in c], top or mat)


def spire(S, B, a, v, ra, rv, y0, y1, mat, ka=0.0, kv=0.0):
    """A steep hipped roof on a rectangle (half sides ra, rv) from y0 up to a ridge (half sides ka, kv) at y1."""
    ka, kv = ka + 0.02, kv + 0.02
    c = [(-1, -1), (1, -1), (1, 1), (-1, 1)]
    for (p, q), (r, s) in zip(c, c[1:] + c[:1]):
        S.face([B(a + p * ra, v + q * rv, y0), B(a + r * ra, v + s * rv, y0), B(a + r * ka, v + s * kv, y1), B(a + p * ka, v + q * kv, y1)], mat)


def tower(S, B, side):
    """One tower on its pier; side -1 the near one, 1 the far one."""
    m = side * TOWER
    hexa = [(-10.6, -18), (0, -28), (10.6, -18), (10.6, 18), (0, 28), (-10.6, 18)]
    for (a, v), (b, w) in zip(hexa, hexa[1:] + hexa[:1]):
        S.face([B(m + a, v, 0), B(m + b, w, 0), B(m + b, w, 6.2), B(m + a, v, 6.2)], 'pier')
        S.face([B(m + a, v, 6.2), B(m + b, w, 6.2), B(m + b, w, 7.6), B(m + a, v, 7.6)], 'coping')
    block(S, B, m - HALF_A, m + HALF_A, -HALF_V, HALF_V, 6, 46.5, 'stone')
    for p in (-1, 1):
        for q in (-1, 1):
            a, v = m + p * (HALF_A - 0.6), q * (HALF_V - 0.6)
            block(S, B, a - 1.9, a + 1.9, v - 1.9, v + 1.9, 6, 50.5, 'turret')
            spire(S, B, a, v, 2.1, 2.1, 50.5, 58.0, 'cap')
    spire(S, B, m, 0, HALF_A - 0.6, HALF_V - 0.6, 46.5, 61.5, 'roof', 1.4, 3.6)
    block(S, B, m - 0.55, m + 0.55, 2.6, 3.7, 60.0, 65.0, 'tip')
    for q in (-1, 1):                                                     # a stone gable in the middle of each side, before the roof
        v = q * (HALF_V + 0.2)
        S.face([B(m - 2.4, v, 44), B(m + 2.4, v, 44), B(m + 2.4, v, 47.5), B(m, v, 51.5), B(m - 2.4, v, 47.5)], 'gable')
        a = m + q * (HALF_A + 0.2)
        S.face([B(a, -3.2, 44), B(a, 3.2, 44), B(a, 3.2, 47.5), B(a, 0, 52.0), B(a, -3.2, 47.5)], 'gable')
        a = m + q * (HALF_A + 0.1)                                        # the road's arch through it
        S.face([B(a, -4.6, ROAD), B(a, 4.6, ROAD), B(a, 4.6, 17), B(a, 2.6, 20), B(a, 0, 21.4), B(a, -2.6, 20), B(a, -4.6, 17)], 'arch')


CHAIN = [(0, 42.0), (10, 34.6), (20, 28.2), (30, 22.8), (40, 18.4), (50, 15.2), (58, 14.0), (66, 16.0), (76, 21.0), (82, 25.0)]      # m from the tower's landward face, height


def landward(S, B, side):
    """The side span: its road, the two chains and their rods, and the small tower on the bank."""
    s0 = TOWER + HALF_A
    block(S, B, side * s0, side * (s0 + 82), -9, 9, 8.2, ROAD, 'steel', 'road')
    for v in (-9.0, 9.0):
        for (s, y), (t, z) in zip(CHAIN, CHAIN[1:]):
            S.face([B(side * (s0 + s), v, y - 1.2), B(side * (s0 + t), v, z - 1.2), B(side * (s0 + t), v, z + 1.2), B(side * (s0 + s), v, y + 1.2)], 'chain')
    for s in range(7, 80, 7):
        y = np.interp(s, [c[0] for c in CHAIN], [c[1] for c in CHAIN])
        S.face([B(side * (s0 + s - 0.3), 9, ROAD), B(side * (s0 + s + 0.3), 9, ROAD), B(side * (s0 + s + 0.3), 9, y), B(side * (s0 + s - 0.3), 9, y)], 'rod')
    m = side * (s0 + 88)
    block(S, B, m - 5, m + 5, -11, 11, 0, 27, 'stone')
    spire(S, B, m, 0, 5, 11, 27, 36, 'roof', 0.6, 5)


def walkways(S, B):
    r = TOWER - HALF_A + 0.5
    for v, mat in ((-7.4, 'walk2'), (7.4, 'walk')):
        block(S, B, -r, r, v - 1.8, v + 1.8, WALK[0], WALK[1], mat, 'road')


def halves(S, B, angle):
    """The two halves of the road, alike and opened by the same angle about their hinges."""
    c, s = np.cos(np.radians(angle)), np.sin(np.radians(angle))
    prof = [(0, 1.6), (HINGE, 1.6), (HINGE, 0.2), (HINGE * 0.62, -1.0), (HINGE * 0.28, -2.6), (0, -4.2)]      # along the half and up from its hinge

    def at(side, l, h, v):
        return B(side * (HINGE - l * c + h * s), v, ROAD - 1.6 + l * s + h * c)

    for side in (-1, 1):
        for v in (-7.6, 7.6):
            S.face([at(side, *q, v) for q in prof], 'steel')
        for i, (p, q) in enumerate(zip(prof, prof[1:])):
            S.face([at(side, *p, -7.6), at(side, *q, -7.6), at(side, *q, 7.6), at(side, *p, 7.6)], 'road' if i == 0 else 'under')


# each material's ramp, its step in the first sun and in the blue shade
LOOK = dict(stone=('uk_tb_stone', 7.8, 3.0), turret=('uk_tb_stone', 8.8, 3.7), gable=('uk_tb_stone', 8.6, 3.6), roof=('uk_tb_slate', 6.2, 2.4), cap=('uk_tb_slate', 6.6, 3.0),
            tip=('uk_tb_stone', 9.0, 7.6), pier=('uk_tb_stone', 3.4, 2.2), coping=('uk_frost', 4.6, 4.0), steel=('uk_steelblue', 6.4, 4.4), walk=('uk_steelblue', 7.6, 5.0), walk2=('uk_steelblue', 4.4, 4.0),
            under=('uk_steelblue', 5.0, 2.2), road=('uk_tb_slate', 5.0, 3.6), chain=('uk_steelblue', 7.0, 5.0), rod=('uk_steelblue', 6.0, 4.6), arch=('uk_iron', 1.4, 1.4))


def tones(S):
    """The commonest tone among each pixel's samples, as Tones, and each pixel's depth. A pixel less than half covered stays open."""
    P, mat = S.P, S.mat
    names = sorted(set(v[0] for v in LOOK.values()))
    ramp, step, vote = np.zeros(mat.shape, int), np.zeros(mat.shape), np.ones(mat.shape)
    along = P[..., 0] * SUN[0] + P[..., 2] * SUN[2]
    line = LIGHT + 1.3 * np.sin(along * 0.16 + 1.0)
    sun = S.sun & (P[..., 1] > line)
    edge = sun & (P[..., 1] < line + 3.2)
    grain = whole(1.2 * (vn(P[..., 0] * 0.55 + P[..., 2] * 0.4, P[..., 1] * 0.5, 1.0, 5) - 0.5), 2)
    for i, m in enumerate(MATS):
        on = mat == i
        r, lit, dim = LOOK[m]
        st = np.where(sun, lit, dim)
        if m == 'stone':
            st = np.where(edge, 6.4, st) + grain
        elif m == 'turret':
            st = np.where(edge, 6.8, st)
        elif m == 'walk':                                                 # its lattice: a pale top rail, a blue web, a paler foot
            st = np.where(P[..., 1] < 46.4, 5.8, st)
        elif m == 'under':                                                # the cross girders under the road
            st = np.where(np.floor(P[..., 1] / 3.2) % 2 == 0, 3.4, 2.4)
        elif m == 'steel':
            st = np.where(S.sun & ~sun, 5.0, st)
        ramp[on], step[on], vote[on] = names.index(r), st[on], VOTE.get(m, 1.0)
    code = np.where(mat >= 0, ramp * 100 + np.round(step * 2).astype(int), -1)

    def cells(a):
        return a.reshape(N, SS, N, SS).transpose(0, 2, 1, 3).reshape(N, N, SS * SS)

    C, V, Z = cells(code), cells(vote), cells(S.z)
    best, tone = np.zeros((N, N)), np.full((N, N), -1)
    for c in np.unique(C):
        if c >= 0:
            w = ((C == c) * V).sum(-1)
            up = w > best
            best, tone = np.where(up, w, best), np.where(up, c, tone)
    tone = np.where(((C >= 0) * V).sum(-1) >= SS * SS / 2, tone, -1)
    T = Tones()
    for c in np.unique(tone):
        if c >= 0:
            T.put(tone == c, names[c // 100], (c % 100) / 2)
    return T, np.where(tone >= 0, Z.min(-1), 1e9)


# ---- the barge: hand-drawn at four sizes, sailing toward us and to the left. m mast and spars, s the sprit slanting up across the main sail, T topsail, M main sail, L its lit cloths,
# F foresail, h hull, H the hull's lit rail, w its pale waterline, d deck and hatches

BARGE = [
    ['.....m....',
     '.....mT...',
     '.....mTT..',
     '.....mTTs.',
     '....FmMsM.',
     '....FmMsM.',
     '...FFmsMM.',
     '...FFmsMM.',
     '..FFFsMMM.',
     '.HHHHHHHHH',
     '.hhhhhhhhh',
     '..hhhhhhh.'],
    ['......m.....',
     '......mT....',
     '......mTT...',
     '......mTTT..',
     '......mTTTs.',
     '.....FmMMsM.',
     '.....FmMMsM.',
     '....FFmMsMM.',
     '....FFmMsMM.',
     '...FFFmsMMM.',
     '...FFFmsMMM.',
     '..FFFFsMMMM.',
     'HHHHHHHHHHHH',
     '.hhhhhhhhhhh',
     '..hhhhhhhhh.'],
    ['.......m......',
     '.......mT.....',
     '.......mTT....',
     '.......mTTT...',
     '.......mTTTT..',
     '.......mTTTTs.',
     '......FmMMMsM.',
     '......FmMMMsM.',
     '.....FFmMMsMM.',
     '.....FFmMMsMM.',
     '....FFFmMsMMM.',
     '....FFFmMsMMM.',
     '...FFFFmsMMMM.',
     '..FFFFFsMMMMM.',
     'HHHHHHHHHHHHHH',
     '.hhhhhhhhhhhhh',
     '..hhhhhhhhhhh.'],
    ['........m........',
     '........mT.......',
     '........mTT......',
     '........mTTT.....',
     '........mTTTT....',
     '........mTTTTT...',
     '........mTTTTTs..',
     '.......FmMMMMsM..',
     '.......FmMMMMsMM.',
     '......FFmMMMsMMM.',
     '......FFmMMMsMMM.',
     '.....FFFmMMsMMMM.',
     '.....FFFmMMsMMMM.',
     '....FFFFmMsMMMMM.',
     '....FFFFmMsMMMMM.',
     '...FFFFFmsMMMMMM.',
     'H..FFFFFsMMMMMMMH',
     'HHHHHHHHHHHHHHHHH',
     '.hhhhhhhhhhhhhhhh',
     '..hhhhhhhhhhhhhh.'],
]
BARGE_INK = dict(m=('uk_wood', 2.4), s=('uk_wood', 7.2), T=('uk_sail', 6.6), M=('uk_sail', 5.0), F=('uk_sail', 4.0), h=('uk_hull', 0.4), H=('uk_hull', 3.4))
SMALL = [
    ['...m...',
     '...mT..',
     '...mTs.',
     '..FmsM.',
     '..FmsM.',
     '.FFsMM.',
     'HHHHHHH',
     '.hhhhh.'],
    ['....m...',
     '....mT..',
     '....mTT.',
     '...FmMs.',
     '...FmsM.',
     '..FFmsM.',
     '..FFsMM.',
     'HHHHHHHH',
     '.hhhhhh.'],
    ['.....m...',
     '.....mT..',
     '.....mTT.',
     '.....mTTs',
     '....FmMsM',
     '....FmsMM',
     '...FFmsMM',
     '..FFFsMMM',
     'HHHHHHHHH',
     '.hhhhhhh.'],
]

# ---- the cormorants and their buoy: k dark plumage, K its sheen, b bill, c pale cheek, f feet

BIRDS = {
    'hunched': ['..kk..',
                'bbckk.',
                '...kk.',
                '..kkk.',
                '..kkkK',
                '.kkkKK',
                '..kkKK',
                '..kkkK',
                '...kkk',
                '...f.f'],
    'wings': ['....kk...',
              '....kkcbb',
              '....kk...',
              '...kk....',
              'KKkkkkK..',
              'KKkkkkKK.',
              'Kkkkkk.KK',
              'K.kkkk..K',
              '...kkk...',
              '...f.f...'],
    'folding': ['....kk...',
                '....kkcbb',
                '....kk...',
                '...kk....',
                '.Kkkkk...',
                'KKkkkkK..',
                'KKkkkkK..',
                '.Kkkkk...',
                '...kkk...',
                '...f.f...'],
    'wings_s': ['..kk....',
                'cckk....',
                'b..k....',
                '.WkkkWW.',
                'WWkkkkWW',
                'W.kkkk.W',
                '...kkk..',
                '...f.f..'],
    'folding_s': ['..kk....',
                  'cckk....',
                  'b..k....',
                  '..kkk...',
                  '..kkkW..',
                  '..kkkWW.',
                  '...kkWW.',
                  '...f.f..'],
    'swimming': ['..kk....',
                 'cckk....',
                 '...k....',
                 '...kkWW.',
                 '..kkkkWW'],
}
BIRD_INK = dict(k=('uk_jackdaw', 1.0), K=('uk_jackdaw', 3.6), W=('uk_jackdaw', 4.6), b=('uk_bill', 3.0), c=('uk_bill', 5.4), f=('uk_jackdaw', 0.4))
BUOY = {
    True: ['...TTTTTTTT...',
           '.TTTTTTTTTTTT.',
           'ETTTTTTTTTTTTd',
           'REETTTTTTTTEDd',
           'RrrEEEEEEEEDDd',
           'RrrrrrrrrrrDDd',
           'RrrrrrrrrrrDDd',
           'wwrrrrrrrrrDww',
           '..wwwwwwwwww..'],
    False: ['.TTTTTT.',
            'ETTTTTTd',
            'RREEEEDd',
            'RrrrrDDd',
            'wwwwwwww'],
}
POST = {True: (4, ['oO', 'oO', 'oO'])}                                    # the low mooring post on the art's
BUOY_INK = dict(T=('uk_bill', 3.7), E=('uk_bill', 4.6), R=('uk_bill', 2.6), r=('uk_bill', 1.9), D=('uk_bill', 1.3), d=('uk_bill', 0.8), w=('uk_jackdaw', 1.8),
                o=('uk_iron', 8.0), O=('uk_iron', 6.0))

# ---- the towers' heads, drawn by hand over the traced ones: (first column, first row, rows). t the gilded finial, s slates in the sun, S in shade, c a turret's cap, C its shaded side,
# g a turret in the sun, b in shade, G the wall in the sun, B in shade, '.' open sky

HEADS = {
    True: [(37, 2, ['.........t.........',
                    '.........t.........',
                    '........sSS........',
                    '........ssS........',
                    '.......sssSS.......',
                    '..c....sssSc.......',
                    '..c...ssssSc.......',
                    '.ccC..ssgsccC...c..',
                    '.ccC.ssgGgccC...c..',
                    '.ccCssgGGGccCSSccC.',
                    '.gggsgGGGGggbBBccC.',
                    '.gggGGGGGGggbBBggb.',
                    '.gggGGGGGGggbBBggb.']),
           (1, 13, ['......t......',
                    '......t......',
                    '.....sS......',
                    '.....sSS.....',
                    '.c..ssSSS....',
                    '.cC.ssScSSc..',
                    '.cCsgsccSSScC',
                    '.gbsGGggbBBbb'])],
    False: [(34, 29, ['.....t......',
                      '.....sS.....',
                      '....ssS.....',
                      '.c..ssSc....',
                      '.cC.sssc..c.',
                      '.cCsgscc.cc.',
                      '.gggGggghgg.']),
            (11, 35, ['....t....',
                      '....sS...',
                      '.c.ssSS..',
                      '.cCsgcSSc',
                      '.gbgGgbBb'])],
}
HEAD_INK = dict(h=('uk_tb_stone', 5.5), t=('uk_tb_stone', 9.0), s=('uk_tb_slate', 6.2), S=('uk_tb_slate', 2.4), c=('uk_tb_slate', 7.0), C=('uk_tb_slate', 3.0), g=('uk_tb_stone', 9.0), b=('uk_tb_stone', 3.6),
                G=('uk_tb_stone', 7.8), B=('uk_tb_stone', 3.0))
# single pixels the tracing leaves unclear, set by hand: (first column, first row, last column, last row, tone or open sky)
PATCHES = {True: [(15, 19, 15, 19, None), (6, 20, 6, 21, ('uk_tb_stone', 7.8)), (52, 15, 53, 16, ('uk_tb_stone', 8.5)), (14, 22, 16, 34, ('uk_tb_stone', 3.7))],
           False: [(36, 36, 36, 44, ('uk_tb_stone', 8.5)), (12, 40, 12, 41, ('uk_tb_stone', 8.5)), (13, 40, 13, 41, ('uk_tb_stone', 7.8)), (42, 36, 42, 36, ('uk_tb_stone', 5.5)), (43, 36, 44, 36, ('uk_tb_stone', 8.5)), (43, 37, 44, 37, ('uk_tb_stone', 7.0)), (44, 38, 44, 46, ('uk_tb_stone', 3.7))]}


# ---- the plan of each version

PLAN = {
    True: dict(cam=(86.0, 45, 2.2), near=(23.0, 130.0), turn=34.0, sky=[(0, 0.0), (14, 0.7), (24, 1.2), (32, 2.6), (38, 5.4), (45, 7.0)], barge=BARGE, sizes=(0.50, 0.56, 0.62), mist=(44.5, 8.0, 5.0),
               buoy=(3, 62), birds=[('hunched', -2), ('wings', 6)]),
    False: dict(cam=(54.0, 55, 2.2), near=(20.0, 130.0), turn=32.0, sky=[(0, 0.0), (12, 0.3), (25, 0.6), (32, 1.1), (42, 3.0), (48, 5.4), (55, 7.0)], barge=SMALL, sizes=(0.32, 0.37), mist=(54.5, 5.0, 3.0),
                buoy=(45, 62), birds=[('wings_s', 0)], swimmer=(55, 60)),
}


def sky_steps(stops, rows):
    return np.interp(rows, [s[0] for s in stops], [s[1] for s in stops])


def opening(p):
    """How far the halves are open at pose p, in degrees: open, down, a moment of road, up again."""
    if p < 6 or p >= 28:
        return STEEP
    if p < 16:
        return STEEP * (1 - float(ease((p - 5) / 11)))
    if p < 19:
        return 0.0
    return STEEP * float(ease((p - 18) / 10))


def sailed(p):
    """The barge's place, in metres downstream of the bridge."""
    return 9.0 + 5.2 * ((p + 16) % BEATS - 16)


def mist(P, rows, p, side=1):
    """How thick the mist is at each pixel: a pale layer lying on the water, ragged on top, drifting slowly along it, whole waves a loop."""
    mid, up, down = P['mist']
    a, ph = 2 * np.pi * XX / 64, 2 * np.pi * p * side / BEATS
    n = 0.5 + 0.22 * np.sin(2 * a - ph + 0.6) + 0.16 * np.sin(5 * a - 2 * ph + rows * 0.25) + 0.08 * np.sin(9 * a + ph + 2.0)
    d = np.where(rows < mid, (mid - rows) / (up * (0.55 + 0.9 * n)), (rows - mid) / (down * (0.6 + 0.8 * n)))
    return whole(np.clip(1 - d, 0, 1) ** 0.8, 10)


def wisps(p, rows, side=1):
    """How the mist gathers and thins along the river, 0 to 1: long soft drifts, unlike from row to row, moving sideways, whole waves a loop."""
    a, ph = 2 * np.pi * XX / 64, 2 * np.pi * p * side / BEATS
    w = 0.5 + 0.24 * np.sin(3 * a - ph + rows * 0.55 + 1.2) + 0.18 * np.sin(5 * a - ph - rows * 0.8) + 0.12 * np.sin(8 * a - ph + rows * 1.3 + 2.2)
    return np.clip(w, 0, 1)


def haze(im, P, rows, p):
    """What lies behind the bridge over the water: a faint low bank of trees, and the mist in a few close tones, thick in drifts and thin between them, where the bank and the water's far edge show."""
    h = P['cam'][1]
    w = wisps(p, rows)
    bank = h - 1.4 - 2.4 * vn(XX / 5.0, 0 * XX, 1.0, 61)
    on = np.clip(rows - bank + 0.5, 0, 1) * 0.8
    im = im * (1 - on[..., None]) + colours('uk_mist', np.where(rows >= h, 3.4, 2.4)) * on[..., None]
    a = whole(np.clip(1.25 * mist(P, rows, p), 0, 1) * (0.30 + 0.62 * w), 8)[..., None]
    return im * (1 - a) + colours('uk_mist', whole(3.6 + 2.2 * w - 0.6 * (rows >= h - 1.5), 2)) * a


_STILL = {}


def still(art, cam, key):
    """The bridge without its halves, seen once."""
    if (art, key) not in _STILL:
        P = PLAN[art]
        B = Bridge(P['near'], P['turn'])
        S = Seen(cam)
        for side in (-1, 1):
            tower(S, B, side)
            landward(S, B, side)
        walkways(S, B)
        _STILL[art, key] = S
    return _STILL[art, key].copy()


_TONES = {}


def bridge(art, cam, key, angle):
    k = (art, key, round(angle, 2))
    if k not in _TONES:
        S = still(art, cam, key)
        halves(S, Bridge(PLAN[art]['near'], PLAN[art]['turn']), angle)
        _TONES[k] = tones(S)
    T, d = _TONES[k]
    return T.copy(), d


# the towers' windows, few and dim: which face ('down' the downstream one, 'land' the near tower's landward one, 'span' the far tower's face to the opening), the height of the sill,
# columns and rows in whole pixels
WINDOWS = {
    True: [(-1, 'down', 33.0, 2, 5), (-1, 'down', 15.0, 2, 4), (-1, 'land', 29.0, 1, 4), (1, 'down', 34.0, 1, 3), (1, 'down', 15.0, 1, 3), (1, 'span', 27.0, 1, 3)],
    False: [(-1, 'down', 33.0, 1, 3), (-1, 'down', 15.0, 1, 2), (1, 'down', 34.0, 1, 2)],
}
COURSES = {True: (24.5, 31.0, 41.0), False: (24.5,)}      # the stone bands round them


def dress(T, depth, art, cam):
    """Windows and stone bands, laid in whole pixels on the towers' faces wherever nothing stands before them."""
    B = Bridge(PLAN[art]['near'], PLAN[art]['turn'])
    at = {'down': (0, HALF_V), 'land': (-HALF_A, 0), 'span': (-HALF_A, 0)}
    stone = T.isa('uk_tb_stone')
    blue = T.isa('uk_steelblue')

    def lay(x, y, z, step_in, step_out):
        if 0 <= x < N and 0 <= y < N and stone[y, x] and abs(depth[y, x] - z) < 9:
            T.step[y, x] = step_in if T.step[y, x] >= 5 else step_out

    if art and not cam.flip:                                              # a shaft's quiet shade down the inner edge of each corner turret of the near tower
        for v in (-3.9, 6.0):
            for y in np.arange(20.0, 47.0, 0.7):
                X, Y, Z = B(-TOWER - v, HALF_V, y)
                lay(int(round(cam.col(X, Z))), int(round(cam.row(Y, Z))), Z, 7.3, 3.4)
    for side in (-1, 1):
        for y in COURSES[art]:
            for v in np.linspace(-HALF_A, HALF_A, 40):
                X, Y, Z = B(side * TOWER + v, HALF_V, y)
                lay(int(round(cam.col(X, Z))), int(round(cam.row(Y, Z))), Z, 6.6, 3.8)
    for side, face, y, w, n in WINDOWS[art]:
        a, v = at[face]
        X, Y, Z = B(side * TOWER + a, v, y)
        x0, foot = int(round(cam.col(X, Z) - (w - 1) / 2)), int(round(cam.row(Y, Z)))
        for i in range(w):
            for j in range(n):
                lay(x0 + i, foot - j if not cam.flip else foot + j, Z, 4.0 if j < n - 1 else 5.0, 1.4)
        if art and side < 0 and face == 'down' and y > 30:                 # the tall window's two narrow side lights, and the shaft down each corner
            for dx in (-2, 3):
                for j in range(4):
                    lay(x0 + dx, foot - j, Z, 5.2, 2.0)
    if cam.flip:
        return
    r = TOWER - HALF_A + 0.4                                              # the walkways: a pale top rail, a panelled web, a dark foot, and the second one, duller, behind
    for v, (rail, web, post, sill) in ((-7.4 + 1.8, (4.6, 4.6, 3.2, 4.6)), (7.4 + 1.8, (8.2, 5.0, 7.4, 2.4))):
        a = np.linspace(-r, r, 600)
        X, _, Z = (B.o[:, None] + B.u[:, None] * a + B.w[:, None] * v)
        cols = np.round(cam.col(X, Z)).astype(int)
        posts = [int(round(cam.col(*(B(k, v, 0)[[0, 2]])))) for k in np.arange(-28, 29, 8.0)]
        for x in range(max(0, cols.min()), min(N - 1, cols.max()) + 1):
            if not (cols == x).any():
                continue
            z = Z[cols == x].mean()
            r0, r1 = cam.row(WALK[1], z), cam.row(WALK[0], z)
            ys = [y for y in range(int(r0) - 1, int(r1) + 3) if r0 - 1.2 <= y <= r1 + 0.7 and T.step[y, x] >= 0 and blue[y, x] and abs(depth[y, x] - z) < 4.5]
            for y in ys:
                T.step[y, x] = rail if y == ys[0] else sill if y == ys[-1] else post if x in posts else web


def view(art, p):
    """All that stands over the water, and the same upside down for the river to show."""
    P = PLAN[art]
    f, h, eye = P['cam']
    cam = Camera(f, h, eye)
    B = Bridge(P['near'], P['turn'])
    v = sailed(p)
    X, _, Z = B(0, v, 0)
    c, foot, per = int(round(cam.col(X, Z))), int(round(cam.row(0, Z) - 0.3)), f / Z
    rows = P['barge'][int(np.searchsorted(P['sizes'], per))]
    left = c - len(rows[0]) // 2
    pier = min(cam.col(B(a, u, 0)[0], B(a, u, 0)[2]) for a, u in ((-TOWER + 10.6, 18), (-TOWER, 28), (-TOWER + 10.6, -18)))
    clear = pier - 5                                                      # the pier and the tower hide the barge until its bow and foresail are clear of them
    out = []
    for flip in (False, True):
        cm = cam.mirrored() if flip else cam
        T, depth = bridge(art, cm, flip, opening(p))
        dress(T, depth, art, cm)
        if not flip:
            for x0, y0, head in HEADS[art]:
                for j, line in enumerate(head):
                    for i, ch in enumerate(line):
                        if ch == '.':
                            T.step[y0 + j, x0 + i] = -1
                T.sprite(head, x0, y0 + len(head) - 1, HEAD_INK)
            if art:                                                       # the walkway stops at the near tower's corner, and leaves no crumb under its far end
                T.put((XX == 38) & (YY >= 14) & (YY <= 19) & T.isa('uk_steelblue'), 'uk_tb_stone', 8.5)
                T.put((XX == 16) & (YY == 24) & T.isa('uk_steelblue'), 'uk_steelblue', 4.6)
                T.put((XX == 16) & (YY == 25) & T.isa('uk_steelblue') & (opening(p) < 60), 'uk_tb_stone', 3.7)
            else:                                                         # the chain starts behind the near tower's rear turret, whose foot stands whole on the tower's corner
                T.put((XX >= 42) & (XX <= 44) & (YY >= 36) & (YY <= 40) & T.isa('uk_steelblue'), 'uk_tb_stone', 3.7)
            for x0, y0, x1, y1, ink in PATCHES[art]:
                at = (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)
                if ink:
                    T.put(at & T.isa('uk_tb_stone', 'uk_tb_slate') & (T.step >= 0), *ink)
                else:
                    T.step[at] = -1
        r = 2 * h + 1 - YY if flip else YY
        im = colours('uk_dawn', whole(sky_steps(P['sky'], (h - 1.5 * (YY - h)) if flip else YY), 4))
        im = haze(im, P, r, p)
        ic = im.copy()
        T.lay(ic)
        on = T.step >= 0
        im[on] = ic[on]
        S = Tones()
        S.sprite(rows[::-1] if flip else rows, left, foot + len(rows) if flip else foot, BARGE_INK)
        ship = (S.step >= 0) & (depth > Z) & (left <= clear) & ((XX < pier + 0.5) | (left + 0.75 * len(rows[0]) <= pier))
        w = wisps(p, r, -1)
        near = whole(np.where(on, 0.25 + 0.7 * w, 0) * mist(P, r, p, -1), 12)
        im = im * (1 - near[..., None]) + colours('uk_mist', whole(3.8 + 1.4 * w, 2)) * near[..., None]
        soft = np.clip((r - h + 4.5) / 3, 0, 0.85) * (r <= h)               # low down the mist wraps the piers' edges, so that none stands cut out against it
        e = np.pad(im, ((0, 0), (3, 3), (0, 0)), mode='edge')
        wide = sum(k * e[:, 3 + d:3 + d + N] for d, k in ((-3, 0.08), (-2, 0.14), (-1, 0.18), (0, 0.2), (1, 0.18), (2, 0.14), (3, 0.08)))
        im = im * (1 - soft[..., None]) + wide * soft[..., None]
        sc = im.copy()
        S.lay(sc)
        thin = 0.2 * mist(P, r, p, -1)[..., None]
        im[ship] = (sc * (1 - thin) + colours('uk_mist', np.array(4.4)) * thin)[ship]
        out.append((im, ship, depth > Z))
    return out[0][0], out[1][0], dict(left=left, foot=foot, w=len(rows[0]), open=out[1][2] & (left <= clear))


def blur(a):
    b = np.concatenate([a[:1], a, a[-1:]])
    return 0.25 * b[:-2] + 0.5 * a + 0.25 * b[2:]


def scene(art, p=0):
    P = PLAN[art]
    h = P['cam'][1]
    im, ref, ship = view(art, p)
    water = YY > h
    dep = np.clip((YY - h) / (N - h), 0, 1)
    ph = 2 * np.pi * p / BEATS
    pair = np.floor((YY - h) / 2)
    q = (p + 0.0) / BEATS
    stir = 0.5 + 1.6 * np.sin(np.pi * np.clip((q * BEATS + 3) / 16.0, 0, 1)) ** 2      # the wake reaches the reflections, then they settle
    slide = np.round((0.4 + stir * dep) * np.sin(ph * 2 + 2 * np.pi * _hash(pair, 0 * pair, 7))).astype(int)
    r2 = blur(ref)[YY.astype(int), np.clip(XX.astype(int) + slide, 0, N - 1)]
    k = (0.30 + 0.24 * dep)[..., None]
    rip = vn(XX / 6.0, YY / 1.0, 1.0, 11) - 0.5
    w = 0.82 * r2 * (1 - k) + colours('uk_sea', whole(2.4 - 1.0 * dep + 1.6 * rip, 4)) * k
    lie = np.clip(mist(P, YY, p, -1), 0, 1) * (0.5 + 0.45 * wisps(p, 2 * h + 1 - YY)) * (YY > h)
    w = w * (1 - lie[..., None]) + colours('uk_mist', np.clip(5.9 - 0.6 * (YY - h), 3.6, 6)) * lie[..., None]
    im[water] = w[water]
    # the barge's wake: a bright lip at the bow and two broken lines falling back from it
    foam = colours('uk_foam', np.array(6.0))
    if ship['left'] + ship['w'] > 0:
        w = ship['w']
        for i in range(w + 11):
            x = ship['left'] + i
            lip = 0.75 if i < 3 else 0.4 * (i % 4 != 2) if i < w else 0.0
            arm = 0.55 * (1 - i / (w + 11)) * (i % 5 < 3) * (i > 1)
            for y, a in ((ship['foot'] + 1, lip), (ship['foot'] + 2 + i // 8, arm)):
                if 0 <= x < N and h < y < N and ship['open'][y, x]:
                    im[y, x] = im[y, x] * (1 - a) + foam * a
    # the buoy and its birds
    x0, foot = P['buoy']
    rows = BUOY[art]
    T = Tones()
    T.sprite(rows, x0, foot, BUOY_INK)
    top = foot - len(rows) + (2 if art else 1)                                            # their feet are on its round top
    if art:
        T.sprite(POST[art][1], x0 + POST[art][0], top - 1, BUOY_INK)
    for name, dx in P['birds']:
        if name.startswith('wings') and 15 <= p <= 20:
            name = name.replace('wings', 'folding')
        T.sprite(BIRDS[name], x0 + dx, top, BIRD_INK)
    n = len(rows[0])
    for i in range(2, n - 2):                                             # its own dark image and a thin ring of light at its foot
        for d, a in ((1, 0.55), (2, 0.3)):
            if foot + d < N:
                im[foot + d, x0 + i] = im[foot + d, x0 + i] * (1 - a) + colours('uk_sea', np.array(0.8)) * a
    for x in (x0 - 1, x0, x0 + n - 1, x0 + n):
        if 0 <= x < N:
            im[foot, x] = 0.5 * im[foot, x] + 0.5 * foam
    if 'swimmer' in P:                                                    # the face's second bird is on the water beside the buoy, in a short ripple that widens and closes twice a loop
        x1, y1 = P['swimmer']
        T.sprite(BIRDS['swimming'], x1, y1, BIRD_INK)
        w = 1 + (p // 4) % 2
        for y, a, b in ((y1, x1 - w, x1), (y1, x1 + 8, x1 + 7 + w), (y1 + 1, x1 + 2 - w, x1 + 6 + w)):
            for x in range(a, min(N - 1, b) + 1):
                im[y, x] = 0.55 * im[y, x] + 0.45 * foam
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(art, p), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'bridge')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('uk_dawn', i / 10))) for t in TEXT_LIGHT for i in range(0, 11)) >= 4.5
    skies = {'thames dawn': [(y, pk.shade('uk_dawn', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies,
                                 keep=[pk.shade(*ink) for ink in HEAD_INK.values()])   # the slates and the lit stone, exact in the colour fit
    pk.finish(problems, code)
