"""frisian-sails: a skûtsje heels hard round a buoy on a Frisian lake, everybody climbs to the high side, and she only comes upright when the smallest of the crew sits down too; the Netherlands series, for 25 April 2029, on a 64x64 LED panel.

The picture. A fresh afternoon on a slate-blue lake. A broad old cargo boat with a dark round-bowed hull, a white band, a rust-brown mainsail under a short curved gaff and a rust-brown jib leans away from us, so we look at her high side: the teardrop leeboard hangs there hauled up, and the crew sits along the rail. A helm in a navy cap has a hand on the long tiller, then come somebody in a yellow cap, a grandmother and a child. Two others of the race sail behind her, one nearer and one far off. Low behind lie reeds, a green shore and a village church with a small dark spire. An orange buoy goes by in front with a drake on it.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The buoy comes, the sheets come in and she heels to 32 degrees. The grown-ups are already up on the high rail and still she leans, because the smallest is left below with a hand on the edge. The child scrambles up and sits down, and at that moment she begins to rise. The child throws an arm up, sure of having done it alone, and a hand is laid on the child's back: the grandmother's, or on the face that of the one in the yellow cap. The drake has sat through it without a look. In truth she rises because the turn is done and the sheets are eased, which the boom shows by swinging out.

How the loop closes. We travel along with her, so the lake, the wake and the buoy go by and the boat stays. Between two buoys she runs almost level with the sails out and everybody slides back inboard; then the next buoy comes in at the right, with a duck of its own, and she leans again. Nothing is used up and nobody is left behind.

The face. The clock and the date stand on open sky above the mast, with the dark text pair, and nothing changes at columns 10-54 above row 28. A second layout, with the big sail as the field behind the digits, was tried and dropped: the clock hid mast and gaff and no boat was left to see. The boat is two thirds the size of the art version's, her rig is a sixth lower, the grandmother stays ashore, the buoy shows only the upper four of its six rows, and the drake draws its neck in, so that its head goes by on open water below the hull.

Facts, each from a page that was read. Dutch Wikipedia on the skûtsje: a Frisian cargo boat of 12 to 20 metres, 3.5 m wide on average and 4 at most, one mast, a gaff along the top of the mainsail, leeboards against drifting sideways, brown sails on the old ones. The race committee's handbook for 2026 (Sintrale Kommisje Skûtsjesilen): the mast at most 16.30 m from the deck, a curved gaff, the mainsail brown, the jib brown or off-white, the hull brown, green or cream with black under water, the leeboards of oak, and round buoys to sail about. Southern Wooden Boat Sailing: 16 to 20 metres long, 145 to 170 square metres of sail, a crew of 12 to 15. English Wikipedia on the leeboard: only the one on the low side works, and the other can be hauled up to cut the drag. Dutch Wikipedia on Langweer: a brick church of 1777 on a lake, its tower in three stages with a drawn-in spire and a swan for a weathervane, so there is no cross on this one either. Lomo: a round inflatable racing mark of 1.3 metres.

When. The championship races are in summer, late July and August (Dutch Wikipedia on skûtsjesilen). The committee's poster of 2022 says the boats are out on the Frisian waters early in the season and train every week. No page that was read names late April itself, so this is a training race in spring, not one of the eleven.

Sizes. Art version, 3 px to the metre: the hull is 17 m, 51 px if she lay square to us and about 41 px as she lies, and 3.8 m wide; the mast stands 15.8 m over the water, 47 px. Face, just under 2 px to the metre: a mast of 13.3 m, 25 px.

Where it departs from them. Heads are 7 px on the art version and 6 px on the face, about three times life, so four people fill a rail that seats a dozen. The boom hangs higher than a real one, to leave room for them. The buoy is about twice its size and the drake four times. The village church has no height in any page that was read; it is drawn as low as it stays readable. All of them wear life vests, each of another colour.

New here: the class `Ship`, a boat of points in metres that is turned and heeled for every pose and only then drawn, so that hull, sails, leeboard and crew lean as one body; `track`, `rail`, `cloth`, `sail_main`, `sail_jib`, `foam` and the four heads.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'frisian-sails'
FRAMES, SPEED = 48, 200
META = {"title": "Brown Sails", "category": "nature",
        "description": "Broad old cargo boats with rust-brown sails race over a lake in Friesland. At the buoy the big one leans over hard, everybody climbs to the high side, and still she leans. Then the smallest of the crew scrambles up, sits down, and the boat comes upright. The duck on the buoy has seen it all before. "
                       "#friesland #sailing #pixelart"}
# the series' text pair for this light
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
    # ---- new in this series
    'nl_canal': pk.make_ramp(['#050F16', '#0C2426', '#1C4640', '#40786A', '#92BAA6', '#E8F2DE']),
    'nl_quaybrick': pk.make_ramp(['#1A1220', '#38222C', '#64383A', '#9A5E50', '#CE9A7C', '#F4DEC2']),
    'nl_hardstone': pk.make_ramp(['#222A3E', '#465068', '#727E8E', '#A4AEB0', '#D6D8CC', '#FAF6E6']),
    'nl_tangerine': pk.make_ramp(['#4A1024', '#98300E', '#DA560A', '#FF8214', '#FFB65C', '#FFEAC8']),
    'nl_amber': pk.make_ramp(['#5A240E', '#AA5606', '#EE940A', '#FFC024', '#FFDE7E', '#FFF7D8']),
    'nl_vermilion': pk.make_ramp(['#460C2C', '#9A2432', '#E64A30', '#FF7A58', '#FFB69C', '#FFE8DC']),
    'nl_nightblue': pk.make_ramp(['#0A1028', '#162650', '#28467E', '#4C76AE', '#96B4D2', '#E6EEF0']),
    'nl_hullwhite': pk.make_ramp(['#3E4468', '#707898', '#A6ACB8', '#D8D6CC', '#F6F0DE', '#FFFDF2']),
    'nl_skinrose': pk.make_ramp(['#361A30', '#70403E', '#AC6C5E', '#DC9E8A', '#F8CDB8', '#FFF0E2']),
    'nl_skindeep': pk.make_ramp(['#1C0E22', '#42222E', '#6E3E38', '#A0654E', '#D29C7A', '#F8DABC']),
    'nl_bigsky': pk.make_ramp(['#1A3E86', '#3266B4', '#5890D0', '#8EBAE2', '#C6DCEA', '#F4F4EC']),
    'nl_bigcloud': pk.make_ramp(['#44587E', '#7286A6', '#A4B2C4', '#D2D8DA', '#F2F0E6', '#FFFEF6']),
    'nl_tulipyellow': pk.make_ramp(['#4A3A12', '#947214', '#E0B41A', '#FFDC38', '#FFEE92', '#FFFBE0']),
    'nl_tulippink': pk.make_ramp(['#34104A', '#7A2470', '#C44494', '#F07EB4', '#FCB8D2', '#FFECEE']),
    'nl_punshade': pk.make_ramp(['#0A2226', '#18443A', '#3A6E46', '#74A05C', '#BCD086', '#F4F6CC']),
    'nl_diketurf': pk.make_ramp(['#1A2E30', '#385242', '#667C50', '#9CA66E', '#D2CE9E', '#F6F0D6']),
    'nl_slatewater': pk.make_ramp(['#101C36', '#24405E', '#466C88', '#7C9CAE', '#BCCED2', '#F2F6EE']),
    'nl_rustsail': pk.make_ramp(['#2C1222', '#60281E', '#9A4A28', '#C87C48', '#E8B480', '#FCE8C6']),
    # ---- carried over through Mississippi's opener from earlier series, colours unchanged
    'nl_haywood': pk.make_ramp(['#241C2E', '#483A46', '#766260', '#A28C7C', '#CEB89A', '#F6E4C0']),
    'nl_varnish': pk.make_ramp(['#2E1626', '#6A3226', '#AE622C', '#DC9640', '#F6CC7C', '#FFF2CC']),
    'nl_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'nl_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'nl_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'nl_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'nl_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'nl_slate': pk.make_ramp(['#161C30', '#28344E', '#42526E', '#68788E', '#98A6B2', '#D4DCDC']),
    'nl_marshstraw': pk.make_ramp(['#382C34', '#685442', '#9C8252', '#C8AC70', '#E6D09C', '#FAF0D0']),
})
# drawn in quarter steps
FINE = ('nl_slate',)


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

# s: pixels to the metre on the near boat; tall: the height of her rig, a sixth less under the clock; at: where her middle floats; sky: (row, step); shore: the row where water begins
PLAN = {True: dict(s=3.0, tall=1.0, at=(32, 50.0), shore=35, sky=[(0, 3.8), (14, 4.6), (28, 5.6), (35, 6.2)], buoy=(47, 63)),
        False: dict(s=1.95, tall=.84, at=(32, 55.4), shore=44, sky=[(0, 4.3), (12, 4.5), (25, 4.8), (36, 5.4), (44, 6.0)], buoy=(53, 65))}
RISE = np.radians(11)                                                         # how far we look down on her


def at_pose(table, p):
    return table[max(q for q in table if q <= p)]


def along(a, b, r):
    """The pixels within r of the line from a to b."""
    ax, ay = a
    dx, dy = b[0] - ax, b[1] - ay
    t = np.clip(((XX + .5 - ax) * dx + (YY + .5 - ay) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
    return np.hypot(XX + .5 - ax - t * dx, YY + .5 - ay - t * dy) <= r


def elbow(a, b, bone, side=1):
    """The elbow of an arm of two equal bones between shoulder and hand; the build stops when the hand is out of reach."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    far = max(np.hypot(dx, dy), .1)
    assert far <= 2 * bone + .05, ('out of reach', a, b, round(float(far), 1))
    out = side * np.sqrt(max(bone ** 2 - far ** 2 / 4, 0)) / far
    return (a[0] + b[0]) / 2 - dy * out, (a[1] + b[1]) / 2 + dx * out


# ---- the near boat, in metres: X to the bow, Y to the side that faces us, Z up from the water when she floats level
def ease(a, b, t):
    t = min(max(t, 0), 1)
    return a + (b - a) * (t + t * t * (3 - 2 * t)) / 2


def track(keys, p):
    """A value that runs smoothly round the loop through (pose, value) keys."""
    ks = sorted(keys)
    ks = [(ks[-1][0] - BEATS, ks[-1][1])] + ks + [(ks[0][0] + BEATS, ks[0][1])]
    for (a, u), (b, v) in zip(ks, ks[1:]):
        if a <= p <= b:
            return ease(u, v, (p - a) / max(1, b - a))


HEEL = [(0, 32), (5, 32), (16, 8), (22, 8), (31, 32)]                         # degrees she leans away from us
YAW = [(0, 40), (8, 37), (16, 38), (26, 41)]                                  # degrees her bow points away from us
SHEET = [(0, 15), (6, 14), (17, 38), (22, 40)]                                # degrees the boom stands out


class Ship:
    """The near boat in one pose: where every point of her stands on the panel."""

    def __init__(self, art, p):
        P = PLAN[art]
        self.s, self.tall, (self.x0, self.y0) = P['s'], P['tall'], P['at']
        self.heel, self.yaw, self.boom = (np.radians(track(k, p)) for k in (HEEL, YAW, SHEET))

    def world(self, X, Y, Z):
        X, Y, Z = (np.asarray(v, float) for v in (X, Y, Z))
        y = Y * np.cos(self.heel) - Z * np.sin(self.heel)
        z = Z * np.cos(self.heel) + Y * np.sin(self.heel)
        return X * np.cos(self.yaw) + y * np.sin(self.yaw), X * np.sin(self.yaw) - y * np.cos(self.yaw), z

    def at(self, X, Y, Z):
        x, d, z = self.world(X, Y, Z)
        return self.x0 + self.s * x, self.y0 - self.s * (z * np.cos(RISE) + d * np.sin(RISE))

    def line(self, pts):
        x, y = self.at(*np.array(pts, float).T)
        return list(zip(x, y))


HALF, BEAM = 8.5, 1.9                                                         # half her length, half her width
U = np.linspace(-1, 1, 61)


def rail(u, side=1):
    """The edge of the deck: round at both ends and rising to them."""
    u = np.asarray(u, float)
    w = BEAM * (1 - np.abs(u) ** 5) ** .5
    return HALF * u, side * w, 1.05 + .75 * np.abs(u) ** 2.4 + .25 * np.clip(u, 0, 1) ** 2


def sail_main(B, q, r):
    """A point of the mainsail: q from the mast (0) to the free edge (1), r from the foot (0) to the gaff (1)."""
    b = B.boom + r * np.radians(9)                                            # the head falls off a little
    foot, head = 9.9, 3.7
    long = foot + (head - foot) * r
    X0, Z0 = MAST[0] - .1, FOOT + 7.7 * r
    out = q * long
    up = r * q * 4.0 + (1 - r) * q * .5 + .7 * np.sin(np.pi * q) * r           # the gaff climbs outward, with a curve; the boom rises a little
    belly = 1.1 * np.sin(np.pi * np.clip(q, 0, 1) ** .8) * np.sin(np.pi * np.clip(.12 + .8 * r, 0, 1))
    return X0 - out * np.cos(b) - belly * np.sin(b), -out * np.sin(b) - belly * np.cos(b), (Z0 + up) * B.tall


FOOT = 3.3                                                                    # how high the boom hangs: raised, so that the crew has room under it
MAST = (2.9, 15.8)                                                            # its place and its height


def cloth(T, B, f, tone, seams=0, n=240):
    """A sail: every pixel takes the tone of the piece of cloth that hangs there; the seams follow its curve."""
    q, r = np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 1, n))
    x, y = B.at(*f(B, q, r))

    def ring(a):
        return np.concatenate([a[0], a[1:, -1], a[-1, -2::-1], a[-2:0:-1, 0]])[::6]
    on = poly(list(zip(ring(x), ring(y))))
    ix, iy = np.floor(x).astype(int), np.floor(y).astype(int)
    k = (ix >= 0) & (ix < N) & (iy >= 0) & (iy < N)
    V = []
    for a in (q, r):
        v = np.full((N, N), np.nan)
        v[iy[k], ix[k]] = a[k]
        for _ in range(2):
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                m = np.isnan(v)
                v[m] = np.roll(v, (dy, dx), (0, 1))[m]
        V.append(np.where(np.isnan(v), .5, v))
    q, r = V
    t = tone(q, r)
    if seams:
        g = np.floor(q * seams)
        t = np.where((g != np.roll(g, 1, 1)) & (g < seams), t - .5, t)
    T.put(on, 'nl_rustsail', t)
    T.put(on & ~shifted(on, 1, 0), 'nl_rustsail', 6.4)                        # the free edge, lit
    return on


def sail_jib(B, q, r):
    """A point of the jib: q from the stay (0) to the free edge (1), r from the foot to the head."""
    b = B.boom * .8 + np.radians(4)
    tack, top = np.array([HALF + .9, 0, 2.5]), np.array([MAST[0] + .2, 0, 13.6])
    a = tack[:, None, None] + (top - tack)[:, None, None] * r
    long = 6.0 * (1 - r) + .1
    belly = .8 * np.sin(np.pi * q) * np.sin(np.pi * r) ** .7
    return a[0] - q * long * np.cos(b) - belly * np.sin(b), a[1] - q * long * np.sin(b) - belly * np.cos(b), (a[2] - 2.5) * B.tall + 2.5 + 1.0 * q * (1 - r)


def tone_main(q, r):
    t = 4.9 + .9 * np.exp(-((q - .62 - .1 * r) / .2) ** 2) - .8 * np.exp(-((q - .02) / .16) ** 2)
    t = t - 1.1 * np.clip(1 - r / .22, 0, 1)
    return t


def tone_jib(q, r):
    t = 5.4 + .5 * np.sin(np.pi * q) - .9 * np.clip(1 - r / .2, 0, 1)
    return t


# ---- the crew. h hair, H its light, s skin, n nose, m mouth, e eye, o cap or hood, O its light, d brim
def ink(skin, hair, ramp='nl_skin', locks='nl_hair', **more):
    return dict(h=(locks, hair), H=(locks, hair + 1.3), s=(ramp, skin), n=(ramp, skin + .7), m=(ramp, skin - .9), e=('nl_hair', 0), **more)


HEADS = {True: dict(helm=['.oooo..',
                          'oOOOoo.',
                          'oooooo.',
                          'hhsses.',
                          '.hssssn',
                          '..smms.',
                          '..ssss.'],
                    mate=['.oooo..',
                          'oOOOoo.',
                          'oooooo.',
                          'hhsses.',
                          '.hssssn',
                          '..smms.',
                          '..ssss.'],
                    gran=['..hhh..',
                          '.hHHhh.',
                          'hhhhss.',
                          'hhsses.',
                          'hhssssn',
                          'h.smms.',
                          '..ssss.'],
                    kid=['.hhhh..',
                         'hhHHhh.',
                         'hhhsss.',
                         'hhsses.',
                         '.sssssn',
                         '..smms.',
                         '..sss..']),
         False: dict(helm=['.ooo..',
                           'oOOoo.',
                           'hsses.',
                           '.ssssn',
                           '.smms.',
                           '..ss..'],
                     mate=['.ooo..',
                           'oOOoo.',
                           'hsses.',
                           '.ssssn',
                           '.smms.',
                           '..ss..'],
                     gran=['.hhh..',
                           'hHHhs.',
                           'hsses.',
                           'hssssn',
                           '.smms.',
                           '..ss..'],
                     kid=['.hhh..',
                          'hHHhh.',
                          'hsses.',
                          '.ssssn',
                          '.smms.',
                          '..ss..'])}
WHO = dict(helm=dict(X=-5.4, skin=('nl_skinrose', 6.4), coat=('nl_cloth_teal', 5.0), vest=('nl_nightblue', 2.6), ink=dict(hair=2.6, o=('nl_nightblue', 3.0), O=('nl_nightblue', 4.4))),
           mate=dict(X=-1.8, skin=('nl_skindeep', 4.8), coat=('nl_hullwhite', 7.0), vest=('nl_cloth_green', 4.0), ink=dict(hair=.3, o=('nl_amber', 5.6), O=('nl_amber', 6.8))),
           gran=dict(X=1.7, skin=('nl_skinrose', 6.8), coat=('nl_denim', 6.0), vest=('nl_vermilion', 4.4), ink=dict(hair=8.0)),
           kid=dict(X=5.8, skin=('nl_skin', 6.6), coat=('nl_tulippink', 6.0), vest=('nl_tulipyellow', 5.4), ink=dict(hair=2.0)))
TUCK = {0: -2, 2: -1, 4: 0, 27: -1, 28: -2}                                    # below the rail the child keeps inboard of its own hand
BONE = {True: 4.1, False: 3.3}
ARMS = {}                                                                     # the length of every arm drawn, from shoulder to hand

# how much of a figure stands over the rail (rows of the body), by pose
SITS = dict(helm={0: 5}, mate={0: 5, 17: 4, 18: 3, 25: 5}, gran={0: 5, 18: 4, 19: 3, 26: 5},
            kid={0: -3, 1: -1, 2: 1, 3: 3, 4: 5, 20: 4, 21: 3, 27: 1, 28: -2, 30: -3})
DOES = dict(helm={0: 'steer'}, mate={0: 'rail', 6: 'pat', 13: 'rail'}, gran={0: 'rail', 6: 'pat', 13: 'rail'}, kid={0: 'cling', 4: 'sit', 6: 'cheer', 14: 'sit', 20: 'rail', 28: 'cling'})


def arm(T, who, a, c, side, cloth, skin, dim=0.0, art=True, wide=0.0):
    """An arm of two bones of one length: a sleeve to the wrist and a hand of its own shape, wider than the wrist."""
    e = elbow(a, c, BONE[art], side)
    ARMS.setdefault(who, set()).add(round(float(np.hypot(e[0] - a[0], e[1] - a[1]) + np.hypot(c[0] - e[0], c[1] - e[1])), 1))
    upper = along(a, e, (.85 if art else .7) + wide)
    near = max(np.hypot(c[0] - e[0], c[1] - e[1]), .1)
    wrist = (c[0] - .8 * (c[0] - e[0]) / near, c[1] - .8 * (c[1] - e[1]) / near)
    fore = along(e, wrist, (.75 if art else .6) + wide)
    T.put(fore, cloth[0], cloth[1] - .4 - dim)
    T.put(upper, cloth[0], cloth[1] - dim)
    fist(T, c, skin, dim)
    return e


def fist(T, c, skin, dim=0.0):
    x, y = int(np.floor(c[0])), int(np.floor(c[1]))
    T.put(box(x, y, x + 1, y + 1), skin[0], skin[1] + .5 - dim)


def torso(T, x, y, foot, coat, vest, half, edge):
    """Shoulders and chest in a life vest, from row y down to the rail (edge); x: the middle column."""
    on = box(x - half, y, x + half, foot) & ~((YY == y) & (np.abs(XX - x) == half)) & (YY <= edge)
    T.put(on, coat[0], coat[1])
    v = on & (YY > y)
    T.put(v, vest[0], vest[1])
    T.put(v & (XX == x - half), vest[0], vest[1] - .8)


def crew(T, B, art, p, front):
    """Everybody along the high rail, from the tiller to the bow. front: what lies over the hull (hands on the rail, legs)."""
    half = 3 if art else 2
    ex, ey = B.at(*rail(U))
    edge = np.interp(XX, ex, ey)
    for who in ('helm', 'mate', 'gran', 'kid'):
        if who == 'gran' and not art:
            continue
        W = WHO[who]
        X = W['X'] if art else dict(helm=-4.2, mate=.4, kid=4.9)[who]
        rx, ry = (float(v) for v in B.at(*rail(X / HALF)))
        x, foot = int(round(rx)) - (1 if art else 0), int(round(ry))
        if who == 'kid':
            x += at_pose(TUCK, p)
        rows = at_pose(SITS[who], p)
        if not art:
            rows = min(rows, 4)
        y, does = foot - rows, at_pose(DOES[who], p)
        coat, skin = W['coat'], W['skin']
        if who == 'mate' and art and does == 'pat':                           # gran sits between them there
            does = 'rail'
        near = ((-1.2, 1.4), (2.6, rows - 1.4), 1)
        low = at_pose(DOES['kid'], p) == 'cling'
        lean = 2.2 if who == 'gran' and low else 4.6                          # her hand makes room for the child's head
        behind = who == 'mate' and not art and low                            # under the clock the hand goes behind that head
        S = dict(rail=((-1.2, 1.4), (min(lean, 7.6 - rows), rows - 1.4), 1), steer=((-1.4, 1.4), (2.8, 2.6), 1), sit=near, cheer=near, cling=near, pat=((1.0, 1.6), (5.4, 1.2), 1))[does]
        if not art and who == 'mate' and does == 'rail':                      # the sleeve along the back, so that the vest stays one patch
            S = ((-2.4, 1.6), S[1], 1)
        k = 1 if art else .8
        a, c = ((x + u * k + .5, y + v * k + .1) for u, v in S[:2])
        if not front:
            if does == 'cheer':                                               # the far arm, out and up, clear of the face
                far = ((2.6, 1.2), (7.4, -4.6)) if art else ((2.2, .8), (5.9, -4.3))
                arm(T, who, *((x + u + .5, y + v) for u, v in far), 1, coat, skin, .4, art)
            if rows > 2 and does not in ('cling', 'cheer'):           # the far hand, on the rail too
                arm(T, who, (x + 1.6 * k + .5, y + 1.6), (x + 4.4 * k + .5, foot - 1.2), 1, coat, skin, 1.2, art)
            if rows > 0:
                torso(T, x, y, foot + 1, coat, W['vest'], half, edge)
            R = HEADS[art][who]
            T.sprite(R, x - 3 if art else x - 2, y - 1, ink(W['skin'][1], ramp=W['skin'][0], **W['ink']))
            if behind:
                arm(T, who, a, c, S[2], (coat[0], coat[1] + .8), skin, 0, art)
            if does == 'steer':
                hx, hy = (float(v) for v in B.at(-HALF - .4, 0, 2.8))
                T.put(along((hx, hy + .3), (c[0] + 1.6, c[1] + .4), .55), 'nl_haywood', 8.4)
                arm(T, who, a, c, S[2], (coat[0], coat[1] + .8), skin, 0, art)
        elif rows > 0 and does in ('rail', 'sit', 'pat', 'cheer') and not behind:
            arm(T, who, a, c, S[2], (coat[0], coat[1] + .8), skin, 0, art)
        elif does == 'cling':
            tip = min(x + (6 if art else 5), int(ex.max() - (0 if art else .3)))
            for u in (tip - 1, tip) if art else (tip,):                                                  # fingers over the rail, clear of the face
                T.put((XX == u) & (YY == int(round(edge[0, u])) - 1), skin[0], skin[1] + .5)


# ---- the near boat
def near_boat(T, art, p):
    B = Ship(art, p)

    def line(pts, r, name, step):
        L = B.line(pts)
        for a, b in zip(L, L[1:]):
            T.put(along(a, b, r), name, step)
    far = list(zip(*B.at(*rail(U, -1))))
    near = list(zip(*B.at(*rail(U))))
    line([(HALF - .2, 0, 1.9), (HALF + 1.0, 0, 2.2)], .5, 'nl_hardstone', 3.0)
    cloth(T, B, sail_main, tone_main, 4 if art else 0)
    line([tuple(float(v) for v in sail_main(B, q, 1.0)) for q in np.linspace(-.02, 1.04, 6)], .62 if art else .5, 'nl_varnish', 6.0)
    line([tuple(float(v) - (.2 if i == 2 else 0) for i, v in enumerate(sail_main(B, q, 0.0))) for q in (0, .5, 1.03)], .62 if art else .5, 'nl_varnish', 6.4)
    line([(MAST[0], 0, 1), (MAST[0], 0, MAST[1] * B.tall)], .62 if art else .5, 'nl_varnish', 6.4)
    cloth(T, B, sail_jib, tone_jib)
    T.put(poly(near + far[::-1]), 'nl_haywood', 5.0)
    wet = B.at(-HALF - .5, 0, 0)[1] + (1 if art else -1.4)
    T.put(poly(B.line([(-HALF + .1, 0, 2.7), (-HALF - .7, 0, 2.7), (-HALF - 1.7, 0, .5), (-HALF - 1.7, 0, -.8), (-HALF + .1, 0, -.8)])) & (YY < wet), 'nl_haywood', 3.4)
    line([(-HALF + .1, 0, 2.8), (-HALF - .8, 0, 2.8)], .5, 'nl_haywood', 7.6)
    crew(T, B, art, p, False)
    # the side that faces us, down to the water or to the turn of the bilge
    X, Y, Z = rail(U)
    lx, ly, lz = X * .95, Y * .72, np.full_like(X, -.55)
    top, low = B.world(X, Y, Z)[2], B.world(lx, ly, lz)[2]
    k = np.where(low < 0, top / np.maximum(top - low, 1e-6), 1.0)
    bx, by = B.at(X + (lx - X) * k, Y + (ly - Y) * k, Z + (lz - Z) * k)
    side = poly(near + list(zip(bx, by))[::-1])
    T.put(side, 'nl_canal', 2.6)
    T.put(side & (YY > np.interp(XX, bx, by) - 1.6), 'nl_canal', 1.2)
    for a, b in zip(near, near[1:]):
        T.put(along(a, b, .55), 'nl_haywood', 7.6)
    band = list(zip(*B.at(X, Y, Z - .55)))
    if not art:                                                               # rail and band touch at this size
        T.put(side & (YY + .5 < np.interp(XX + .5, *zip(*band))), 'nl_hullwhite', 7.0)
        for a, b in zip(near, near[1:]):
            T.put(along(a, b, .55), 'nl_haywood', 7.6)
    for a, b in zip(band, band[1:]):
        T.put(along(a, b, .5) & side, 'nl_hullwhite', 7.0)
    # the leeboard on the high side, hauled up
    board = poly(B.line([(2.0, 2.0, 1.0), (1.2, 2.05, 1.1), (-.6, 2.1, .95), (-2.2, 2.1, .6), (-2.8, 2.1, .1), (-2.7, 2.1, -.5), (-2.0, 2.1, -.85), (-.8, 2.1, -.6), (1.0, 2.05, .2), (2.0, 2.0, .6)]))
    T.put(board, 'nl_varnish', 3.4)
    T.put(board & ~shifted(board, 0, 1), 'nl_varnish', 5.4)
    crew(T, B, art, p, True)
    foam(T, B, art, p, bx, by, k)


# ---- white water. W bright, w soft
SPRAY = {'low': ['.wWWw'],
         'mid': ['....w', '.w.W.', '.WWWw', 'WWWWWw'],
         'high': ['...w...', '.w..W.w', '..WW.w.', '.WWWWW.', 'wWWWWWWw'],
         'burst': ['.....w.', '.w.W...', '...WW.w', '.WWWWW.', 'wWWWWWWw']}
SPRAYS = {0: 'high', 2: 'burst', 4: 'high', 6: 'mid', 9: 'low', 26: 'mid', 29: 'burst', 31: 'high'}


def foam(T, B, art, p, bx, by, k):
    """The bow wave, the water that runs along her side, and the wake she leaves."""
    lg = dict(W=('nl_hullwhite', 8.6), w=('nl_hullwhite', 5.6))
    x, y = float(bx[-4]), float(by[-4])
    rows = SPRAY[at_pose(SPRAYS, p)]
    T.sprite(rows, int(x) - (0 if art else 1), int(y) + 1, lg)
    hard = np.degrees(B.heel) > 15
    edge = np.interp(XX, bx, by, left=99, right=99)
    n = vn((XX + 3 * p) % 96 / 3.2, YY, 1.0, 33)
    T.put((YY >= edge) & (YY < edge + 1.2) & (n > (.35 if hard else .55)), 'nl_hullwhite', 6.0 if hard else 4.4)
    sx, sy = float(bx[0]), float(by[0])
    d = sx - XX
    n = vn((XX + 3 * p) % 96 / 4.2, YY * 1.9, 1.0, 35)
    wake = (d > -2) & (YY > sy - 1 - d * .04) & (YY < sy + 2.5 + d * .12) & (n > .64 + .01 * np.maximum(d, 0))
    T.put(wake, 'nl_hullwhite', np.where(n > .8, 6.0, 4.0))


# ---- the buoy and the one who sits on it. g green head, y bill, w collar, b breast, G grey body, d dark tail, e eye
BUOY = ['..oooo..',
        '.oOOooo.',
        'oOOooooo',
        'oOoooood',
        'oooooood',
        '.oooodd.']
DRAKE = ['....gg..',
         '...gegyy',
         '....gg..',
         'd..www..',
         'dGGGGbb.',
         '.GGGGbb.']


TUCKED = ['....gg..',
          'dGGgegyy',
          '.GGGwbb.']                                                        # the same drake with its neck drawn in, for the face


def buoy(T, art, p):
    x0, foot = PLAN[art]['buoy']
    q = (p + 16) % BEATS - 16
    x = x0 - 3 * q
    up = 1 if art and 6 <= p <= 8 else 0                                       # under the clock it stays low, clear of the crew
    T.sprite(BUOY, x, foot - up, dict(o=('nl_tangerine', 4.6), O=('nl_tangerine', 6.4), d=('nl_tangerine', 3.2)))
    T.sprite(DRAKE if art else TUCKED, x, foot - up - 6, dict(g=('nl_punshade', 3.6 if art else 4.6), e=('nl_hair', 0), y=('nl_tulipyellow', 5.6), w=('nl_hullwhite', 8.6), b=('nl_varnish', 2.6), G=('nl_hullwhite', 5.0), d=('nl_hair', 1.0)))


# ---- the others in the race, small. r mainsail, s its shade, j jib, m mast, g gaff, w band, h hull
MID = ['...m....',
       '...m....',
       '.g.m....',
       '.rgmj...',
       '.rrrj...',
       '.rrrjj..',
       'rrrsjj..',
       'rrrsjjj.',
       'rrrrsjj.',
       'rrrrsjjj',
       'wwwwwwww',
       'hhhhhhhh',
       '.hhhhhh.']
SMALL = ['..gm..',
         '.rrj..',
         '.rrjj.',
         'rrrjj.',
         'rrrjjj',
         '.hhhhh']


def others(T, art, p):
    w = PLAN[art]['shore']
    lg = dict(r=('nl_rustsail', 4.8), s=('nl_rustsail', 3.8), j=('nl_rustsail', 5.6), m=('nl_varnish', 5.4), g=('nl_varnish', 6.4), w=('nl_hullwhite', 6.0), h=('nl_canal', 2.0))
    sway = at_pose({0: 0, 6: 1, 18: 0}, p)
    T.sprite(MID, (0 if art else 2) + sway, w + (6 if art else 4), lg)
    T.sprite(SMALL, (58 if art else 52) - at_pose({0: 0, 10: 1, 24: 0}, p), w + (3 if art else 1), lg)


REEDS = ((1, 2), (2, 3), (3, 2), (2, 2), (4, 3), (2, 2), (3, 3), (5, 2), (2, 3), (3, 2), (6, 2))      # columns to the next stalk, and its height


def land(T, art):
    w = PLAN[art]['shore']
    T.put(box(0, w - 2, 63, w - 1), 'nl_diketurf', 3.6)
    T.put((YY == w - 3) & (vn(XX / 5, YY, 1.0, 5) > .45), 'nl_punshade', 3.0)
    T.put((YY == w - 1) & (vn(XX / 7, 0 * XX, 1.0, 9) > .35), 'nl_marshstraw', 3.4)
    x = 0
    for gap, tall in REEDS * 2:                                               # reeds at the water's edge
        x += gap
        T.put(box(x, w - tall, x, w - 1), 'nl_marshstraw', 5.0)
    x = 59
    T.sprite(['..d..', '..d..', '..d..', '.ddd.', '.bbb.', '.bBb.', '.bbbrrr.', '.bbbrrrr', '.bbbllll'], x - 3, w - 2, dict(l=('nl_quaybrick', 5.4), d=('nl_slate', 3.0), b=('nl_quaybrick', 5.4), B=('nl_quaybrick', 3.0), r=('nl_quaybrick', 4.0)))


PUFFS = {True: [(48, 12, 7, 3), (55, 11, 7, 4), (62, 13, 8, 3)], False: [(2, 34, 8, 3), (10, 36, 6, 2), (56, 32, 8, 3), (63, 30, 6, 4)]}


def clouds(T, art):
    """A few white clouds with flat feet."""
    for x, y, a, b in PUFFS[art]:
        on = (((XX - x) / a) ** 2 + ((YY - y) / (b * 1.6)) ** 2 < 1) & (YY <= y)
        T.put(on, 'nl_bigcloud', 4.4)
        T.put(on & shifted(on, 0, 1) & (YY < y), 'nl_bigcloud', 5.2)
        T.put(on & ~shifted(on, 0, 1), 'nl_bigcloud', 6.6)


def lake(T, art, p):
    w = PLAN[art]['shore']
    d = YY - w
    T.put(YY >= w, 'nl_slatewater', np.where(d < 3, 4.4, np.where(d < 9, 3.9, 3.3)))
    speed = np.where(d < 4, 0, np.where(d < 11, 1, np.where(d < 18, 2, 3)))
    x = (XX + speed * p) % (32 * np.maximum(speed, 2))
    n = vn(x / 6.0, YY * 1.7, 1.0, 21)
    T.put((YY >= w + 2) & (n > .68), 'nl_slatewater', np.where(d < 9, 5.0, 4.6))
    T.put((YY >= w + 2) & (n < .3), 'nl_slatewater', 2.8)


def scene(p, art):
    p %= BEATS
    T = Tones()
    P = PLAN[art]
    T.put(YY < P['shore'], 'nl_bigsky', sky_steps(P['sky'], YY))
    clouds(T, art)
    land(T, art)
    lake(T, art, p)
    others(T, art, p)
    near_boat(T, art, p)
    buoy(T, art, p)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'brown sails')


if __name__ == '__main__':
    skies = {'fresh afternoon': [(y, pk.shade('nl_bigsky', s)) for y, s in PLAN[False]['sky'] if y < 28]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
