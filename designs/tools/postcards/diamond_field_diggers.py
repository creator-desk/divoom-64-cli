"""diamond-field-diggers: a child holds a tiny bright stone up to the low sun in a ploughed field where anyone may dig for diamonds, while a parent looks up from the sieve; Arkansas, on a 64x64 LED panel.

The picture. The search field at Crater of Diamonds near Murfreesboro on a November afternoon: a wide field of grey-green ploughed earth, its furrows running together toward a wood of copper oaks, gold
hickories and tall pines, rain standing in the low places with the sky in it, long shadows lying across it. Near us one family: a child in a yellow jacket and red rubber boots, one arm bent up with
something bright between the fingers, and a parent in a plum jacket and teal boots, on one knee with a wooden-framed sieve on a low stand, muddy at the knees, a red bucket beside them. Farther off other visitors of
unlike sizes, well apart: one with a sieve, one with a blue bucket, one sitting back on both hands, a grown-up with a small child, and in the art someone far off by the trees.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The stone flashes in the sun twice, slowly, and both of them smile; the child brings it down and tucks it into a pocket; the
parent shakes the sieve and the earth runs through; something glints on the ground, the child squats, picks it up, stands and holds it to the sun while the parent trowels in more earth and then looks up.
The visitor with the bucket carries it a few steps to the far sieve, tips it, walks back and digs again; the one who sits looks round at the shout; a cloud's shadow crosses the field and the wood.

How the loop closes. The child finds another stone each time: the one in the pocket stays there, and nobody sees how many there are. The sieve is emptied and filled again in view, from the hole the
trowel works in; the heap under it does not grow, which is the one thing left out. The visitor with the bucket ends where they began, and the shadow comes in from beyond the left edge after the start
and is gone past the right one before the end.

The face. Plain sky holds the clock, the wood stands low behind the date with its tall pines at the sides, and nothing above row 29 changes.

The place. The park ploughs its search field of about 15 hectares (37 acres), the top of an old volcanic pipe, every month or so; visitors hire a bucket, a trowel and a screen, sieve the earth dry or
wet, and keep what they find. The wood here is an invented one, and the park's shelters and wash pavilions are left out.

Scale. One pinhole camera per version, f = 60 px a metre at 1 m. Art: the eye 2.15 m up, the horizon on row 18; face: 1.6 m and row 31. The family is 3.1 m away, 19 px a metre: the child, 1.15 m, is 22
rows, the kneeling parent, 1.25 m, 24, the sieve, 0.5 m, 10 px, the bucket, 0.3 m, 7. The others stand 8 to 21 m away, 7 to 3 px a metre, and are drawn up to half as large again, so that they
have heads; the trees are 15 to 20 m tall.

The sun is low, to the right and behind us, so every shadow falls to the left and away (`CAST`), laid along the ground pixel by pixel from the figure that casts it. The ar_* ramps, the text pair,
`Tones`, `tidy`, `vn` and `beat` are the series' opener's (hawksbill_crag.py); `field`, `wood`, `cast`, `flash` and the people are this picture's own."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'diamond-field-diggers'
FRAMES, SPEED = 48, 200
META = {"title": "Finders Keepers", "category": "nature",
        "description": "Low sun over the ploughed diamond field near Murfreesboro, Arkansas, where anyone may dig and keep what they find: a child holds a tiny bright stone up to the light while a parent looks up "
                       "from the sieve. #arkansas #diamonds #pixelart"}
TEXT = ('#081640', '#4C0C2A')          # the series' dark pair, for pale day skies

pk.register_ramps({
    'ar_day': pk.make_ramp(['#33527A', '#5880A6', '#86AAC6', '#B6CBD2', '#E8DCC0', '#FFF1D2']),
    'ar_oak': pk.make_ramp(['#26203C', '#4E2E40', '#883F34', '#C0652F', '#EA9C48', '#FFDC92']),
    'ar_hickory': pk.make_ramp(['#2A2440', '#5C3E48', '#A06C38', '#D2A038', '#F2CC64', '#FFF0B4']),
    'ar_pine': pk.make_ramp(['#0E1C2A', '#183440', '#2A5048', '#4A6E4A', '#829258', '#C6C286']),
    'ar_bark': pk.make_ramp(['#191524', '#322A36', '#544642', '#7E6854', '#B0946E', '#E6CC9C']),
    'ar_hay': pk.make_ramp(['#30304A', '#625650', '#987C50', '#C8A45C', '#E8CC86', '#FFF0C0']),
    'ar_furrow': pk.make_ramp(['#20262E', '#3C4644', '#62685A', '#8E8E72', '#BCB490', '#E8DCB8']),
    'ar_gravel': pk.make_ramp(['#2A2E3E', '#50545E', '#7E7C7A', '#AEA490', '#D8C8A6', '#F8EACA']),
    'ar_white': pk.make_ramp(['#38425E', '#6A7896', '#9EA8BA', '#CED0CE', '#F0E8D6', '#FFFAEC']),
    'ar_wood': pk.make_ramp(['#1A1622', '#382C32', '#5E4A40', '#8C6E50', '#BE9C6E', '#ECD4A2']),
    'ar_paint_blue': pk.make_ramp(['#162040', '#28426C', '#446C98', '#7498B4', '#AEC6CE', '#E8EEE4']),
    'ar_lamp': pk.make_ramp(['#38202E', '#80442E', '#CC7C30', '#FAB648', '#FFDE8E', '#FFF8E0']),
    'ar_skin': pk.make_ramp(['#30162A', '#66342E', '#A05C3C', '#D69262', '#F6C29A', '#FFE8D2']),
    'ar_hair': pk.make_ramp(['#120E16', '#2C1E22', '#563628', '#885A38', '#C0905C', '#ECD8B0']),
    'ar_denim': pk.make_ramp(['#141C34', '#263654', '#42587C', '#6C84A0', '#A2B4C0', '#DEE4DE']),
    'ar_cloth_red': pk.make_ramp(['#34122E', '#701A32', '#AC2A32', '#DA4E3E', '#F6906E', '#FFD8BE']),
    'ar_cloth_yellow': pk.make_ramp(['#4C303A', '#926232', '#D49A30', '#F8C84C', '#FFE692', '#FFF8D6']),
    'ar_cloth_green': pk.make_ramp(['#10262A', '#1C4A3A', '#306E44', '#5C9A54', '#A0C680', '#E4F0C8']),
    'ar_cloth_teal': pk.make_ramp(['#0E2A48', '#125870', '#1C8C92', '#4EC0B4', '#A2E2CE', '#EAF8EA']),
    'ar_cloth_navy': pk.make_ramp(['#0E1430', '#1C284E', '#344672', '#6076A0', '#9EB2CA', '#E4EAEC']),
    'ar_cloth_plum': pk.make_ramp(['#22143E', '#482A66', '#76468C', '#A67CB6', '#D6B6D8', '#F6ECF0']),
})
FINE = ('ar_day',)               # painted in quarter steps, the rest in halves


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


def sky_steps(stops, rows):
    """The sky's step at each row, from (row, step) stops."""
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])


class Camera:
    """A pinhole at the eye, looking level over flat ground: f px a metre at 1 m, the horizon on row `h`, the eye `eye` metres up, the axis on column 31.5. World: X right, Z away, metres."""

    def __init__(self, f, h, eye):
        self.f, self.h, self.eye = f, h, eye

    def row(self, z):
        return self.h + self.f * self.eye / z

    def col(self, x, z):
        return 31.5 + self.f * x / z

    def ground(self):
        """The world (X, Z) of the ground each pixel shows; Z is huge at and above the horizon."""
        z = self.f * self.eye / np.maximum(YY - self.h, 1e-3)
        return (XX - 31.5) * z / self.f, z

    def place(self, x, foot):
        """The world (X, Z) of something that stands at column x with its foot on row `foot`."""
        z = self.f * self.eye / (foot + 0.5 - self.h)
        return (x - 31.5) * z / self.f, z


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


# ---- the sun and the field

# afternoon sun, low, to the right and behind us: something h metres tall lays a shadow this far to the left and away, per metre of h
CAST = (-2.6, 2.0)
AIM = 0.10                              # the furrows run away from us a little to the right: metres right per metre away
PITCH = 0.92                            # from one furrow to the next, metres


def field(cam, seed, dips):
    """The ploughed ground: a tone of ar_furrow for each pixel, how deep it lies in a furrow (0 crest, 1 trough), and its place in the world."""
    X, Z = cam.ground()
    per = cam.f / Z                                        # pixels a metre
    wob = 0.15 * (vn(X * 0.5 + 40, Z * 0.32, 1.0, seed) - 0.5) + 0.10 * (vn(X * 1.7, Z * 0.9, 1.0, seed + 1) - 0.5)
    u = (X - AIM * Z) / PITCH + wob
    a = 2 * np.pi * u
    trough = 0.5 - 0.5 * np.cos(a)
    crisp = np.clip((per * PITCH - 2.2) / 4.0, 0, 1)       # far off the furrows run together
    big = vn(X * 0.35, Z * 0.13, 1.0, seed + 2) - 0.5      # wide drier and damper patches
    clod = vn(XX, YY * 1.5, 2.3, seed + 3) - 0.5           # clods on the crests
    near = np.clip((per - 3) / 9, 0, 1)
    worn = np.clip(1.5 * vn(X * 0.8, Z * 0.5, 1.0, seed + 5), 0.35, 1)      # trodden places where a crest has gone
    s = 4.8 + 0.9 * big + crisp * worn * (-1.25 * np.sin(a) - 1.3 * trough + 0.5) + clod * (0.6 + 1.3 * near)
    s = s + np.interp(Z, [8, 30, 90], [0.0, 0.35, 0.9])    # paler toward the trees, with haze and low light
    # rain stands where the ground dips: the furrows fill first and run together in the middle of a dip
    level = np.max([d * np.exp(-((X - AIM * Z - x) / rx) ** 2 - ((Z - z) / rz) ** 2) for x, z, rx, rz, d in dips], axis=0)
    height = 0.62 * (1 - trough) + 0.75 * (vn(X * 1.6, Z * 0.8, 1.0, seed + 7) - 0.3)
    pool = tidy((height < level) & (YY > cam.h + 1) & (Z < 11.5))
    for x, z, r in PITS:                                   # where somebody has dug: a hollow, and its earth beside it
        dx, dz = X - AIM * Z - x, Z - z
        s = np.where((dx / r) ** 2 + (dz / (1.6 * r)) ** 2 < 1, s - 1.6, s)
        s = np.where(((dx - 1.5 * r) / (0.8 * r)) ** 2 + (dz / (1.5 * r)) ** 2 < 1, s + 1.3, s)
    return s, pool, X, Z


# dips with water in them, in the art and on the face: metres right of the middle furrow, metres away, half width, half length, depth
DIPS = {True: [(-0.1, 7.6, 1.5, 1.7, 0.72)], False: [(-1.45, 8.9, 0.75, 1.9, 0.95), (2.4, 5.6, 0.4, 0.9, 0.7)]}
PITS = [(-2.6, 9.0, 0.30), (2.6, 7.4, 0.26), (-0.9, 12.5, 0.34)]


# ---- the trees at the field's end

# (column, height in rows, width, kind), back ones first: loblolly pines stand over the oaks
WOOD = {True: [(1, 14, 6, 'p'), (8, 11, 5, 'p'), (22, 10, 5, 'p'), (28, 13, 6, 'p'), (44, 9, 5, 'p'), (50, 12, 6, 'p'), (55, 10, 5, 'p'), (62, 14, 6, 'p'),
               (5, 7, 7, 'o'), (13, 9, 9, 'o'), (19, 5, 6, 'h'), (25, 6, 7, 'o'), (34, 8, 8, 'o'), (40, 5, 6, 'o'), (46, 6, 7, 'h'), (53, 7, 8, 'o'), (59, 5, 6, 'o'), (0, 5, 6, 'o'), (64, 7, 6, 'h')],
        False: [(1, 13, 6, 'p'), (7, 9, 5, 'p'), (13, 6, 5, 'p'), (24, 5, 4, 'p'), (29, 5, 5, 'p'), (45, 5, 5, 'p'), (51, 6, 5, 'p'), (57, 11, 5, 'p'), (62, 15, 6, 'p'),
                (4, 7, 7, 'o'), (15, 4, 7, 'o'), (20, 3, 6, 'h'), (27, 4, 7, 'o'), (34, 5, 8, 'o'), (40, 3, 7, 'o'), (47, 4, 6, 'h'), (54, 6, 7, 'o'), (60, 6, 6, 'h'), (0, 6, 6, 'o')]}


def wood(T, cam, art):
    """A line of autumn wood on the horizon: a dark floor, pines with a bare stem and a ragged crown, copper and gold oaks lit from the right."""
    base = cam.h + 1
    T.put((YY <= base) & (YY > base - 4 - 2 * (vn(XX, 0 * XX, 5.0, 8) - 0.5)), 'ar_pine', 2.2)
    for i, (cx, tall, wide, kind) in enumerate(WOOD[art]):
        top = base - tall
        if kind == 'p':
            for y in range(int(top), int(base) + 1):
                T.dot(cx, y, 'ar_bark', 3.6)
            v = (YY - top) / (tall * 0.68)
            w = wide / 2 * np.clip(0.30 + 1.5 * v, 0, 1) * (1 + 0.34 * np.sin(YY * 2.4 + i * 1.9)) + 0.9 * (vn(XX, YY, 1.6, 30 + i) - 0.5)
            on = (v >= 0) & (v < 1.0) & (np.abs(XX - cx - 0.5 * np.sin(YY * 1.2 + i)) < w)
            T.put(on, 'ar_pine', whole(3.6 + 1.3 * np.clip((XX - cx) / (wide / 2), -1, 1) + 1.3 * (vn(XX, YY, 1.8, 50 + i) - 0.5), 2))
        else:
            name = 'ar_oak' if kind == 'o' else 'ar_hickory'
            u, v = (XX - cx) / (wide / 2 + 0.6), (YY - (base - tall * 0.52)) / (tall * 0.55)
            on = (u * u + v * v < 0.82 + 0.5 * (vn(XX, YY, 1.8, 70 + i) - 0.4)) & (YY <= base)
            T.put(on, name, whole(4.7 + 1.5 * u - 1.1 * v + 1.6 * (vn(XX, YY, 1.6, 90 + i) - 0.5), 2))
    T.put((YY > cam.h) & (YY <= cam.h + 1), 'ar_hay', whole(5.0 + 1.2 * (vn(XX, 0 * XX, 6.0, 12) - 0.5), 2))


# ---- people

SKIN = {'deep': (2.2, 3.4, 4.4), 'brown': (3.8, 5.0, 5.8), 'tan': (5.4, 6.6, 7.4), 'fair': (6.8, 8.0, 8.8), 'fairer': (6.4, 7.4, 8.2)}

# the child, facing right; k hair, K its light, s S T skin (shade, lit, brightest), e eye, m mouth, w teeth, j J L jacket, p P jeans, M mud, b B boots, g G hand
CHILD_HEAD = ['...kkkkk...',
              '..kKKkkkk..',
              '.kkKkkkkk..',
              '.kkkkkTTTT.',
              'kkkkSTTTTT.',
              'kkksSSeTTe.',
              '.kksSSTTTTn',
              '...sSvTTvT.',
              '....sSvvT..']
# the same, looking up at what is in the fingers
CHILD_LOOK = ['...kkkkk...',
              '..kKKkkkk..',
              '.kkKkkkkk..',
              'kkkkkTTTTT.',
              'kkkkSSeTTe.',
              'kkksSSTTTTn',
              '.kksSvTTvT.',
              '...sSSvvTT.',
              '....sSSS...']
CHILD_BODY = ['....lLLLl...',
              '..jJLLLJJJ..',
              '.jjJLLJJJJ..',
              '.jjJJLJJJj..',
              '.jjJJLJJJj..',
              '.jjJJLJJj...',
              '..jjJJJjj...',
              '..ppPPpPP...',
              '..ppP.pPP...',
              '..pMp.pMP...',
              '..bbB.bbB...',
              '..bbB.bbB...',
              '..bbBBbbBB..']
CHILD_DOWN = ['.........',
              '...kkkkk..',
              '..kKKkkkk.',
              '.kkKkkkkkk',
              'kkkkkkTTT.',
              'kkkkSTTTTT',
              'kkksSeTTeT',
              '.kksSSTTTTn',
              '...sSvSTTS',
              '....sSvvS.']
BONE = 4.25               # the child's upper arm, and the forearm to the middle of the hand: 8.5 px in every pose


def child_arm(shoulder, hand, turn, thumb):
    """The child's near arm as a part of a figure: two bones of one length with the elbow on the side `turn` (1 or -1), a hand two pixels wide and its thumb; points are (column, rows below the foot row)."""
    (ax, ay), (bx, by) = shoulder, hand
    far = np.hypot(bx - ax, by - ay)
    if far > 2 * BONE:
        raise ValueError(f'the hand at {hand} is {far:.1f} from the shoulder, the arm is {2 * BONE}')
    bend = np.sqrt(BONE ** 2 - far ** 2 / 4) / far * turn
    ex, ey = (ax + bx) / 2 - (by - ay) * bend, (ay + by) / 2 + (bx - ax) * bend
    on = set()
    for (x0, y0), (x1, y1) in (((ax, ay), (ex, ey)), ((ex, ey), (bx, by))):
        for t in np.linspace(0, 1, 40):
            x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
            on |= {(i, j) for i in range(20) for j in range(-22, 1) if np.hypot(i - x, j - y) <= 1.05}
    fist = {(int(bx + i), int(np.floor(by)) + j) for i in (0, 1) for j in (0, 1)}
    fist.add((int(bx) + thumb[0], int(np.floor(by)) + thumb[1]))
    on -= fist
    out = [['.'] * 20 for _ in range(23)]
    for i, j in on:
        out[j + 22][i] = 'L' if (i + 1, j) not in on | fist and (i, j - 1) not in on else 'j' if (i, j + 1) not in on | fist else 'J'
    for i, j in fist:
        out[j + 22][i] = 'G' if i > int(bx) else 'g'
    return [''.join(r) for r in out], 0, 22


CHILD_SQUAT = ['...lLLLl......',
               '..jJLLJJJ.....',
               '.jjJLJJJJ.....',
               '.jjJJJJJj.....',
               '.jjjJJPPPP....',
               '.ppjpPPPPPP...',
               '.pppp.bPMP....',
               '..bbB.bbB.....',
               '..bbBBbbBB....']
CHILD_STOOP = ['....lLLLl....',
               '..jJJLLJJJ...',
               '.jjJJLJJJJ...',
               '.jjJJJJJj....',
               '..jjJJJj.....',
               '..ppPPPP.....',
               '..ppPPPPP....',
               '..pMp.PMP....',
               '..bbB.bbB....',
               '..bbB.bbB....',
               '..bbBBbbBB...']

# the parent, facing left, kneeling on one knee
ADULT_UP = ['...kkkkk..',
            '..kkkkKKk.',
            '.TTTkkkKkk',
            '.TTTTSkkkk',
            '.eTTeSSkkk',
            'nTTTTSSskk',
            '.TvTTvSsk.',
            '.TTvvSSs..',
            '..TTSSs...']
ADULT_DOWN = ['....kkkkk..',
              '...kkkkKKk.',
              '..kkkkkkKkk',
              '..TTTTkkkkk',
              '..TTTTSkkkk',
              '..TeTTeSskk',
              '.nTTTTSSsk.',
              '..TvvvSSs..',
              '...TTSSs...']
ADULT_BODY = ['.......cLLLc.....',
              '.....jJJJJLLL....',
              '....jJJJJJJLLL...',
              '....jJJJJJJJLL...',
              '....jJJJJJJJLL...',
              '....jjJJJJJJLL...',
              '.....jJJJJJJL....',
              '.....jjJJJJJL....',
              '..PPPPPjjJJJLL...',
              '.PPPPPPPjjjjJJ...',
              '.PPPPPPppPPPPP...',
              '.pPPp...pPPPPPP..',
              '.pMP.....pPPPPPP.',
              '.bbB.....pPP.pPPP',
              '.bbB.....pPP..bBB',
              'bbbB.....pMMP..bB']
# both arms out to the sieve; one arm out, the other reaching down with the trowel, or tipping it over the sieve
ARMS_HOLD = ['.....jJJ',
             '...jJJJJ',
             '.gjJJJj.',
             '.GGj....']
ARMS_DIG = ['......jJJ',
            '.....JJJJ',
            '....jJJj.',
            '....jJJ..',
            '....jJ...',
            '...jJ....',
            '...gG....',
            '..hg.....',
            '.th......',
            'tt.......',
            't........']
ARMS_TIP = ['....JJJJJ',
            '.hgGJJJJj',
            'tt..jjjj.',
            't........']
# the sieve rests on a low wooden stand and slides on it when it is shaken; the far legs are darker and end higher
STAND = ['.yyyyyyyyyy'] + ['.x.y.....xy'] * 7 + ['.x.......x.'] * 2
SIEVE = ['..WWWWWWWWW',
         '.waaaaaaaaaW',
         'waaaaaaaaaW.',
         'WWWWWWWWWWx.',
         'xxxxxxxxxx..']


def ink(skin, hair, coat, legs, boots, coat_at=5.0, leg_at=4.2, boot_at=4.4):
    s = SKIN[skin]
    return dict(k=('ar_hair', hair), K=('ar_hair', hair + 1.6), s=('ar_skin', s[0]), S=('ar_skin', s[1]), T=('ar_skin', s[2]), n=('ar_skin', s[2] + 0.6), e=('ar_hair', 0.0),
                m=('ar_skin', max(0.6, s[0] - 1.6)), v=('ar_skin', s[0] + 0.2), w=('ar_white', 8.0), g=('ar_skin', s[1]), G=('ar_skin', s[2]),
                j=(coat, coat_at - 1.8), J=(coat, coat_at), L=(coat, coat_at + 1.4), c=(coat, coat_at - 1.0), l=(coat, coat_at - 1.0),
                p=(legs, leg_at - 1.6), P=(legs, leg_at), M=('ar_bark', 4.4), b=(boots, boot_at - 1.6), B=(boots, boot_at),
                t=('ar_white', 5.6), h=('ar_cloth_red', 4.4))


CHILD_INK = ink('brown', 1.4, 'ar_cloth_yellow', 'ar_denim', 'ar_cloth_red', 5.4)
ADULT_INK = ink('deep', 0.8, 'ar_cloth_plum', 'ar_cloth_navy', 'ar_cloth_teal', 5.0, 3.6, 4.0)
WOODEN = dict(w=('ar_wood', 6.4), W=('ar_wood', 8.0), x=('ar_wood', 5.0), y=('ar_wood', 2.6), a=('ar_gravel', 5.0))
EARTH = [(1, 2, 'cb'), (1, 5, 'bac'), (2, 1, 'abc'), (2, 5, 'b'), (1, 3, 'ab'), (2, 3, 'ba'), (2, 6, 'cab'), (1, 8, 'ab'), (1, 1, 'a'), (2, 9, 'c'), (1, 10, 'b'), (2, 4, 'a')]     # row, column, clods


# pose: (rows, columns right of the figure's left edge, top row above the foot)
CHILD = {'hold': [(CHILD_BODY, 0, 12), (CHILD_LOOK, 0, 21), child_arm((9, -10), (14.5, -12.5), 1, (-1, 0))],
         'mid': [(CHILD_BODY, 0, 12), (CHILD_HEAD, 0, 21), child_arm((9, -10), (14.5, -9.5), 1, (0, -1))],
         'rise': [(CHILD_BODY, 0, 12), (CHILD_HEAD, 0, 21), child_arm((9, -10), (12.5, -4.5), 1, (0, -1))],
         'pocket': [(CHILD_BODY, 0, 12), (CHILD_HEAD, 0, 21), child_arm((9, -10), (9.5, -5.5), -1, (0, -1))],
         'stand': [(CHILD_BODY, 0, 12), (CHILD_DOWN, 0, 21), child_arm((9, -10), (12.5, -3.5), 1, (0, -1))],
         'stoop': [(CHILD_STOOP, 0, 10), (CHILD_DOWN, 2, 19), child_arm((9, -8), (12.5, -4.5), 1, (0, -1))],
         'squat': [(CHILD_SQUAT, 0, 8), (CHILD_DOWN, 1, 17), child_arm((8, -7), (12.5, -2.5), 1, (0, -1))]}
ADULT = {'up': [(ADULT_BODY, 0, 15), (ADULT_UP, 4, 23), (ARMS_HOLD, -2, 13)],
         'down': [(ADULT_BODY, 0, 15), (ADULT_DOWN, 3, 23), (ARMS_HOLD, -2, 13)],
         'dig': [(ADULT_BODY, 0, 15), (ADULT_DOWN, 3, 23), (ARMS_DIG, -3, 13)],
         'tip': [(ADULT_BODY, 0, 15), (ADULT_DOWN, 3, 23), (ARMS_TIP, -3, 15)]}


def figure(T, parts, x, foot, inks):
    on = np.zeros((N, N), bool)
    for rows, dx, up in parts:
        on |= T.sprite(rows, x + dx, foot - up + len(rows) - 1, inks)
    return on

# ---- the other visitors, smaller with distance

SITTER = ['..www.......',       # leaning back on both hands, face to the sun
          '.wwwww......',
          '.hhTTT......',
          '.hSTeT......',
          '..STTT......',
          '..jJJL......',
          '.jJJJLL.PP..',
          '.jjJJJLPPPP.',
          'g.jJJPPP.PPb',
          'g.pppPP...bb']
SHAKER = ['..hhh..',
          '.hhTTT.',
          '.hSTTT.',
          '..STT..',
          '.jJJL..',
          '.jJJLLg',
          '.jJJL..',
          '..pPP..',
          '..p.P..',
          '..b.b..']
TRAY = ['WWWWW',
        'xfffx',
        'xxxxx']
# a visitor with a bucket: two steps, standing to tip it, bending to the spade
CARRY = [['..hh...',
          '.hhTT..',
          '.hSTT..',
          '.jJJL..',
          '.jJJJL.',
          '..jJL.g',
          '..pPP.q',
          '..p.PQQ',
          '.b..bqQ'],
         ['..hh...',
          '.hhTT..',
          '.hSTT..',
          '.jJJL..',
          '.jJJJL.',
          '..jJL.g',
          '..pPP.q',
          '...pPQQ',
          '..bb.qQ']]
TIPPING = ['..hh....',
           '.hhTT...',
           '.hSTT...',
           '.jJJLLgQ',
           '.jJJL.QQ',
           '..jJL.qq',
           '..pPP...',
           '..p.P...',
           '..b.b...']
DIGGING = ['........',
           '........',
           '...jJhh.',
           '..jJJLTT',
           '..jJJLTT',
           '..pP.jg.',
           '..pP..gQ',
           '..p.P.qQ',
           '..b.b.qQ']
PAIR = ['.hh...',
        '.hT...',
        'jJL.k.',
        'jJLgt.',
        '.pP.R.',
        '.pP.r.']
LONE = ['.hT.',
        'jJL.',
        'jJL.',
        '.pP.']


SITTER_LEFT = ['....www.....',     # looking round at the shout
               '..wwwww.....',
               '..TTThh.....',
               '..TeTSh.....',
               '..TTTS......']


def small(skin, hair, coat, legs, coat_at=5.0, hat=None):
    q = ink(skin, hair, coat, legs, 'ar_bark', coat_at, 4.0, 3.6)
    q['h'] = ('ar_hair', hair)
    if hat:
        q['w'] = hat
    q.update(q=('ar_paint_blue', 3.6), Q=('ar_paint_blue', 6.0), r=('ar_cloth_red', 3.6), R=('ar_cloth_red', 5.2), W=('ar_wood', 7.6), x=('ar_wood', 5.0), f=('ar_furrow', 2.4),
             t=('ar_skin', 6.6), k=('ar_hair', 2.6))
    return q


SITTER_INK = small('fairer', 9.4, 'ar_cloth_teal', 'ar_denim', 4.6, hat=('ar_cloth_plum', 6.0))
LONE_INK = small('brown', 1.0, 'ar_cloth_yellow', 'ar_denim', 5.0)
SHAKER_INK = small('deep', 0.6, 'ar_cloth_green', 'ar_denim', 5.6)
CARRY_INK = small('tan', 4.6, 'ar_cloth_red', 'ar_cloth_navy', 5.2)
PAIR_INK = small('tan', 1.0, 'ar_paint_blue', 'ar_cloth_navy', 5.4)
BUCKET = ['..iii...',
          '.i...i..',
          'i.....i.',
          'iRRRRRRR',
          'RdffFFdR',
          'rRRRRRRR',
          'rRRRLRR.',
          '.rRRLRR.',
          '.rRRRR..']
BUCKET_INK = dict(L=('ar_cloth_red', 6.6), i=('ar_white', 5.0), R=('ar_cloth_red', 5.2), r=('ar_cloth_red', 3.4), d=('ar_cloth_red', 2.2), f=('ar_furrow', 2.6), F=('ar_furrow', 5.0))


# ---- the plan of each version: columns and foot rows

PLAN = {
    True: dict(cam=(60.0, 18, 2.15), child=(6, 59), adult=(37, 59), sieve=(25, 48), bucket=(55, 62), sitter=(51, 33), tray=(9, 25), shaker=(3, 29), carry=(17, 29), pair=(39, 24), lone=(14, 21),
               sky=[(0, 3.8), (4, 5.6), (9, 8.0), (14, 9.0)], calm=0),
    False: dict(cam=(60.0, 31, 1.6), child=(5, 61), adult=(36, 61), sieve=(24, 50), bucket=(55, 63), sitter=(52, 41), tray=(9, 35), shaker=(3, 38), carry=(17, 39), pair=(41, 36), lone=None,
                sky=[(0, 3.0), (12, 3.6), (22, 4.8), (28, 7.0), (32, 8.0)], calm=29),
}


def cast(shade, cam, mask, foot):
    """Lay the shadow of a standing figure (its mask, its foot on row `foot`) along the ground: every pixel of it, taken as h metres up, falls CAST * h away."""
    ys, xs = np.nonzero(mask)
    for x, y in zip(xs, ys):
        for dx in (-0.25, 0.25):
            for dy in (-0.25, 0.25):
                x0, z0 = cam.place(x + dx, foot)
                h = max(0.0, (foot - y - dy) * z0 / cam.f)
                X, Z = x0 + CAST[0] * h, z0 + CAST[1] * h
                c, r = int(round(cam.col(X, Z))), int(round(cam.row(Z) - 0.5))
                if 0 <= c < N and 0 <= r < N:
                    shade[r, c] = True


# ---- the story, pose by pose (32 a loop, by `beat`)

def told(*runs):
    out = [name for name, k in runs for _ in range(k)]
    assert len(out) == BEATS, len(out)
    return out


STORY = told(('hold', 10), ('mid', 1), ('pocket', 3), ('stand', 6), ('stoop', 1), ('squat', 4), ('stoop', 1), ('rise', 1), ('hold', 5))
WORK = told(('up', 11), ('down', 9), ('dig', 2), ('tip', 2), ('dig', 2), ('tip', 2), ('up', 4))
SHAKE = told((0, 12), (1, 2), (0, 2), (1, 2), (0, 14))                                  # columns the sieve is pushed over
FULL = told((12, 13), (10, 1), (8, 1), (5, 1), (3, 1), (1, 1), (0, 4), (6, 4), (12, 6))   # clods of earth left in it
GLINT = {30: 1, 31: 2, 0: 2, 1: 2, 2: 1, 6: 1, 7: 2, 8: 2, 9: 1}                          # held up to the sun, the stone flashes twice
LYING = {16: 1, 17: 2, 18: 2, 19: 1, 20: 1, 21: 1, 22: 1}                                 # and once on the ground, before the child has it
# the visitor with the bucket: (drawing, columns from the hole, facing left)
WALK = [('dig', 0, False)] * 4 + [('walk', -i, True) for i in range(1, 11)] + [('tip', -10, True)] * 4 + [('walk', i - 10, False) for i in range(1, 11)] + [('dig', 0, False)] * 4


def cloud(cam, X, Z, p):
    """How deep each pixel lies in a cloud's shadow, 0..1: it comes in over the left edge after the loop starts, crosses the far half of the field and the wood, and is gone past the right one before the end."""
    q = (p - 3) / (BEATS - 6)
    if not 0 <= q <= 1:
        return np.zeros((N, N))
    z = np.minimum(Z, 60.0)
    x = (XX - 31.5) * z / cam.f
    d = np.hypot((XX + 34 - 132 * q) / 30.0, (cam.row(z) - cam.h - 2) / 11.0) + 0.35 * (vn(XX - 132 * q, z * 0.6, 9.0, 81) - 0.5) + 0 * x
    return np.round(ease((1.1 - d) / 0.55) * 5) / 5


_STILL = {}


def still(art):
    """What no pose changes: the sky and the wood, the ground's tones, the water's place."""
    if art not in _STILL:
        P = PLAN[art]
        cam = Camera(*P['cam'])
        T = Tones()
        T.put(YY < N, 'ar_day', whole(sky_steps(P['sky'], YY), 4))
        W = Tones()
        wood(W, cam, art)
        s, pool, X, Z = field(cam, 3, DIPS[art])
        _STILL[art] = (cam, T, W, s, pool, X, Z)
    return _STILL[art]


def flash(out, x, y, level):
    """The stone's flash: the stone itself white, and three short slanted rays of unlike length that never make a plus."""
    if level == 0:
        return
    rays = [((2, -2), 9.4), ((-2, -2), 8.4)] if level == 1 else [((2, -2), 10), ((3, -3), 9.4), ((-2, -2), 9.4), ((4, 0), 8.8)]
    for (dx, dy), st in rays:
        if 0 <= x + dx < N and 0 <= y + dy < N:
            out[y + dy, x + dx] = colours('ar_lamp', np.array(st))


def scene(art, p=0):
    P = PLAN[art]
    cam, S, W, s, pool, X, Z = still(art)
    on = YY > cam.h + 1
    k = cloud(cam, X, Z, p) * (YY >= P['calm'])
    up = np.zeros((N, N, 3))
    S.lay(up)
    W = W.copy()
    W.lift(W.step >= 0, -1.5 * k)
    W.lay(up)
    A, B, masks = Tones(), Tones(), []

    def add(T, rows, at, inks, foot=None, flip=False):
        masks.append((T.sprite(rows, at[0], at[1], inks, flip), at[1] if foot is None else foot))
    if P['lone']:
        add(A, LONE, P['lone'], LONE_INK)
    add(A, PAIR, P['pair'], PAIR_INK)
    add(A, SHAKER, P['shaker'], SHAKER_INK)
    jig = int(18 <= p < 28 and (p // 2) % 2)
    add(A, TRAY, (P['tray'][0] + jig, P['tray'][1]), SHAKER_INK, P['shaker'][1])
    what, dx, left = WALK[p]
    rows = {'dig': DIGGING, 'tip': TIPPING, 'walk': CARRY[(p // 2) % 2]}[what]
    add(A, rows, (P['carry'][0] + 10 + dx, P['carry'][1]), CARRY_INK, flip=left)
    x, foot = P['sitter']
    add(A, (SITTER_LEFT + SITTER[5:]) if p >= 29 or p < 9 else SITTER, (x, foot), SITTER_INK)
    A.lift(A.step >= 0, -1.2 * k)

    foot = P['child'][1]
    masks.append((figure(B, CHILD[STORY[p]], *P['child'], CHILD_INK), foot))
    sx, sy = P['sieve'][0] + SHAKE[p], P['sieve'][1]
    add(B, STAND, (P['sieve'][0], sy + len(STAND)), WOODEN, foot)
    add(B, SIEVE, (sx, sy), WOODEN, foot)
    mesh = (B.name == B.index('ar_gravel')) & ((XX + YY) % 2 == 0)
    B.step[mesh] = 4.4
    for j, i, clods in EARTH[:FULL[p]]:
        for n, c in enumerate(clods):
            if B.name[sy - 4 + j, sx + i + n] == B.index('ar_gravel'):
                B.dot(sx + i + n, sy - 4 + j, 'ar_bark', {'a': 2.0, 'b': 3.0, 'c': 4.4}[c])
    parts = [(r, d + (SHAKE[p] if r is ARMS_HOLD else 0), u) for r, d, u in ADULT[WORK[p]]]
    masks.append((figure(B, parts, *P['adult'], ADULT_INK), P['adult'][1]))
    add(B, BUCKET, P['bucket'], BUCKET_INK)

    dark = np.zeros((N, N), bool)
    for m, foot in masks:
        cast(dark, cam, m, foot)
    dark = tidy(dark) & on
    F = Tones()
    F.put(on, 'ar_furrow', whole(s - 1.7 * dark - 1.5 * k, 2))
    # the sieved earth: a low fresh heap under the sieve, and the hole the trowel works in
    hx, hy = P['sieve'][0] + 4.5, P['child'][1] + 0.5
    top = hy - 4.2 * np.sqrt(np.clip(1 - ((XX - hx) / 6.6) ** 2, 0, 1)) + 0.9 * (vn(XX, 0 * XX, 2.0, 5) - 0.5)
    heap = (YY > top) & (YY <= hy - 0.6 * ((XX - hx) / 6.6) ** 2) & (np.abs(XX - hx) < 6.4)
    F.put(heap, 'ar_bark', whole(4.4 + 0.18 * (XX - hx) - 0.42 * (YY - top - 1) + 1.5 * (vn(XX, YY, 1.6, 15) - 0.5), 2))
    pit = ((XX - hx - 7.5) / 3.2) ** 2 + ((YY - hy - 1.2) / 1.5) ** 2 < 1
    F.put(pit, 'ar_bark', whole(2.8 + 0.7 * (YY - hy - 1) - 0.15 * (XX - hx - 7.5), 2))
    out = up.copy()
    F.lay(out)
    # water in the furrows: the sky and the wood upside down in it, a dark wet edge round it
    pool = pool & on & ~heap & ~pit
    src = np.clip((2 * cam.h - YY + 1).astype(int), 0, N - 1)
    out[pool] = (up[src, XX.astype(int)] * 0.88 + np.array([20, 24, 36]) * 0.12)[pool]
    rim = on & ~pool & shifted(pool, 0, -1) & ~heap
    out[rim] = colours('ar_furrow', whole(s - 1.8 - 1.2 * k, 2))[rim]
    # earth running through the mesh
    if 12 <= p < 20:
        for i in range(1, 10):
            for j in range(3):
                y = sy + 1 + (j + 3 * p + 5 * i) % 12
                if y < hy - 2:
                    out[y, sx + i] = colours('ar_bark', np.array(3.4 if j else 4.4))
    A.lay(out)
    B.lay(out)
    x, y = P['child'][0] + 14, P['child'][1] - 14
    if STORY[p] == 'hold':
        out[y, x + 1] = colours('ar_white', np.array(10.0))
        out[y, x] = colours('ar_paint_blue', np.array(8.6))
        flash(out, x, y, GLINT.get(p, 0))
    elif STORY[p] == 'mid':
        out[P['child'][1] - 11, P['child'][0] + 15] = colours('ar_white', np.array(10.0))
    elif STORY[p] == 'rise':
        out[P['child'][1] - 6, P['child'][0] + 13] = colours('ar_white', np.array(10.0))
    if p in LYING and STORY[p] != 'pocket':
        x, y = P['child'][0] + 14, P['child'][1] - 2
        out[y, x] = colours('ar_white', np.array(9.0))
        flash(out, x, y, LYING[p] - 1 if LYING[p] == 1 else 1)
    return out


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(art, p), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'diggers')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('ar_day', i / 10))) for t in TEXT for i in range(29, 101)) >= 4.55
    skies = {'diamond field': [(y, pk.shade('ar_day', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
