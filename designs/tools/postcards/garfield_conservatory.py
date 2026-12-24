"""garfield-conservatory: a family just in from the snow under the great glass vault of a palm house, unwinding a child from a very long scarf; Garfield Park Conservatory, Chicago, on a 64x64 LED panel.

The picture. Inside, looking down the length of a broad vault shaped like a haystack: rings of old panes with pale thin bars, snow heaped blue on the lower ones, and the far end wall full of grey daylight. Palms stand in three depths: pale heads the mist has almost taken, fan palms and beds
of fern behind the path, and one tall feather palm close by, whose longest leaf reaches out over the path. On the path stand a father in glasses, rust hat and blue coat, a child in a violet snowsuit wrapped in a yellow scarf until only the eyes show, and a mother with her berry coat hung round her shoulders. In the art a dark pool lies in front.

The story, once a loop (48 frames at 200 ms, on a three-frame beat, 32 poses). He opens the scarf and lifts it off over the child's hat, loop after loop, and hangs the loops on his arm. The first warm air out of the wool fogs his glasses. The child steams and beams; the mother slips her coat off over her arm. A drop gathers at the tip of the palm
leaf and lands on the child's nose. The child looks up. While he wipes his glasses the child takes the loops back off his arm, one after another, over the hat and up to the eyes; the mother, who got a drop too, lifts her coat over her head as a roof. The next drop bounces off the hat.
He puts his glasses on, looks at his empty arm, looks at the child, who is wrapped exactly as before, and begins again.

How the loop closes. There are always three loops of scarf, counted in `loops`: on the child, in the air or on his arm. All three go over and all three come back in view. The coat goes from her shoulders to her arm, up as a roof, and down onto her shoulders. The glasses are fogged, taken off, rubbed on the jumper and put on again clear.
The mist drifts 32 columns in 32 poses, two whole repeats of its pattern of 16, so the last frame runs into the first.

The face. The far end wall is the ground of clock and date: pale glass whose bars are less than half a step darker, with the dark text pair. The family stands eight rows lower, on the panel's edge, and nothing changes at x 10-54 above row 28.

Facts, from written sources (the Wikipedia article on the conservatory, its own pages on the indoor gardens, and the SAH Archipedia entry as quoted by a search): Jens Jensen planned it with the greenhouse engineers Hitchings and Company in 1906-07; it opened in 1907 or 1908, by source. Its outline recalls the haystacks of the Midwest
and it was meant as landscape under glass. The palm house is its largest room, 65 feet high and 90 wide (19.8 by 27.4 m), with more than seventy palms and a reflecting pool. The room was rebuilt in the 1950s.

Where it departs from them. It is called Victorian now and then, but it is a few years younger and plain, so it is drawn with no ironwork, dome or finial. The vault is cast as 27 by 20 m, but its panes are larger than real ones and its end wall is one plain arch. The people are 18 px a metre, with heads about twice too large so that their faces can be read.
Glasses that have warmed up once would not fog again; here they do each time round. The path, the pool's rim and the family are invented.

Who touches what. The scarf lies on the shoulders and over the mouth and nose, and comes off upward in open loops; nobody pulls at it. Everyone is dressed in jumper and trousers or a snowsuit throughout.

New here for the series: the ramps il_glasshouse, il_palm, il_palmmid, il_palmfar, il_trunk, il_glasspath, il_glasspool, il_cloth_berry, il_cloth_blue, il_cloth_violet and il_cloth_rust; the helpers `vault`, `glass`, `frond`, `paddle`, `fan`, `fern`, `crown`, `trunk`, `mist`, `steam`, `head` with glasses, `worn`, `ring`, `hoop`, `hung`, `strand`, `cape`, `draped`, `spread`, `roof`, `drip`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'garfield-conservatory'
FRAMES, SPEED = 48, 200
META = {"title": "Palms under Glass", "category": "nature",
        "description": "Snow on the glass, palms underneath: in a Chicago conservatory a child is unwound from a very long scarf, until a drop from a palm leaf lands on its nose. "
                       "#conservatory #palms #winter #pixelart"}
# the series' dark text pair, for pale day skies and here for pale glass
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
    # ---- from Pennsylvania's opener, renamed
    'il_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'il_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'il_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'il_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'il_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'il_snow': pk.make_ramp(['#4A5F96', '#7E93BE', '#AEBFDA', '#D2DDE8', '#EEF0EE', '#FFFAF0']),
    # ---- new here
    # the vault: grey daylight through old panes, with the green of the room in its shade
    'il_glasshouse': pk.make_ramp(['#3C5460', '#6A878C', '#9CB2AE', '#C6D2BE', '#E2E6CC', '#F8F4E2']),
    # palms in three depths: near (deep blue green to leaf green), in the middle, and far off in the mist
    'il_palm': pk.make_ramp(['#0B2130', '#10423C', '#1F6B3E', '#529A3C', '#9CC655', '#E2EAA2']),
    'il_palmmid': pk.make_ramp(['#1C434A', '#2C6458', '#478660', '#76AA70', '#AACB90', '#DCE6BE']),
    'il_palmfar': pk.make_ramp(['#527E80', '#6C968C', '#88AC98', '#A2BFA8', '#BED2BA', '#DAE4D0']),
    'il_trunk': pk.make_ramp(['#241C2A', '#46363A', '#70594C', '#9C8266', '#C6AE88', '#EADCB8']),
    # the path of worn brick and sand, and the dark pool
    'il_glasspath': pk.make_ramp(['#362C3A', '#5E4A4A', '#8C7060', '#B8987A', '#DABE9A', '#F2E4C8']),
    'il_glasspool': pk.make_ramp(['#0C2632', '#17464A', '#2F6A66', '#639888', '#A2C6AA', '#E0EAD0']),
    # clothes: a berry coat, a deep blue coat, a violet snowsuit, a rust hat
    'il_cloth_berry': pk.make_ramp(['#3A1038', '#721A4C', '#AE2A5E', '#D9527C', '#F294A4', '#FFD6D2']),
    'il_cloth_blue': pk.make_ramp(['#10163E', '#1C2E68', '#2C4E98', '#5280BE', '#92B4D8', '#D8E6EC']),
    'il_cloth_violet': pk.make_ramp(['#241644', '#46307A', '#6E50AA', '#9A80CA', '#C6B2E0', '#ECE2F2']),
    'il_cloth_rust': pk.make_ramp(['#3A1830', '#743038', '#B4543A', '#DE8450', '#F6B688', '#FFE2C4']),
})
FINE = ('il_glasshouse', 'il_snow', 'il_palmfar', 'il_glasspool')          # quarter steps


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


def swell(p, up, full, down, end):
    """0 to 1 and back over poses, eased: rises from `up` to `full`, falls from `down` to `end`."""
    return float(ease((p - up) / (full - up)) * (1 - ease((p - down) / (end - down))))




# ---- the vault, in metres: about 27 wide and 20 high, its cross-section a haystack's. hor: the eye's row; foot: the row the family stands on; end: how far off the end wall is
VIEW = {True: dict(cx=35.0, ex=-1.4, hor=30.0, f=60.0, end=37.0, foot=55), False: dict(cx=33.5, ex=-0.8, hor=38.0, f=60.0, end=30.0, foot=63)}
EYE, WIDE, HIGH = 1.6, 13.5, 20.0


def inside(x, y):
    """Whether (x, y) metres lies under the glass."""
    return np.abs(x / WIDE) ** 2.3 + np.abs(np.maximum(y, 0) / HIGH) ** 2.0 < 1


def vault(art):
    """For every pixel: how far off the glass is, how high up on it, and how far round the arch (0 left foot, 1 right foot); the end wall's own x."""
    V = VIEW[art]
    dx, dy = (XX + 0.5 - V['cx']) / V['f'], (V['hor'] - YY - 0.5) / V['f']
    lo, hi = np.zeros((N, N)), np.full((N, N), V['end'])
    for _ in range(26):
        t = (lo + hi) / 2
        ok = inside(V['ex'] + dx * t, EYE + dy * t)
        lo, hi = np.where(ok, t, lo), np.where(ok, hi, t)
    x, y = V['ex'] + dx * lo, EYE + dy * lo
    return lo, x, y, np.arctan2(y / HIGH, -x / WIDE) / np.pi, lo > V['end'] - 0.01


def glass(T, art):
    z, x, y, s, wall = vault(art)
    ring, strip = np.floor(z / 4.0), np.floor(s * 22 + 0.5)
    bay, tier = np.floor((x + 1.0) / 3.4), np.floor(y / 5.2 + 0.0035 * x * x)
    ring, strip = np.where(wall, 40, ring), np.where(wall, bay, strip)
    # light: brightest high on the end wall, greyer overhead and at the sides
    v = np.where(wall, np.interp(y, [0, 5, 13, 20], [5.4, 5.0, 4.2, 3.6]), np.interp(z, [3, 10, 30], [2.3, 2.7, 3.1]))
    v = v + 0.42 * (_hash(strip * 3.0, np.where(wall, tier, ring), 4) - 0.5)
    e = lambda q: (q != shifted_f(q, 1, 0)), lambda q: (q != shifted_f(q, 0, 1))      # noqa: E731
    rib = (e[0](ring) | e[1](ring)) & (z < 27)
    bar = np.where(wall, e[0](bay), (e[0](strip) | e[1](strip)) & (z > 5))
    rim = wall & ~(shifted(wall, 1, 0) & shifted(wall, -1, 0) & shifted(wall, 0, 1))
    faint = _hash(strip, np.floor(np.where(wall, y / 2.4, z / 3.0)), 9) < 0.72         # bars fade out in the mist here and there
    v = v + 0.5 * (~wall & (_hash(ring, strip, 13) < 0.3))                              # breath on some of the panes
    v = v - 0.42 * (bar & faint) - 0.75 * rib
    v = np.where(rim, 2.8, v)
    T.put(np.ones((N, N), bool), 'il_glasshouse', whole(v, 4))
    # snow lies on the lower panes, heaped on each bar, thinning upward; daylight comes through it blue
    top = 9.0 + 5.0 * (_hash(ring, strip, 7) - 0.5) + 2.5 * (vn(z * 1.7, s * 14, 2.0, 5) - 0.5) - 0.04 * z
    side = ~wall & (y < top)
    T.put(side, 'il_snow', whole(np.clip(6.4 - 0.2 * y, 4.2, 6.4) - 2.4 * (rib | bar) + 1.0 * (y > top - 0.9), 4))


def shifted_f(q, dx, dy):
    """An array of numbers moved by whole pixels, its edge repeated."""
    out = q.copy()
    if dx:
        out[:, dx:] = q[:, :-dx]
    if dy:
        out[dy:, :] = q[:-dy, :]
    return out


# ---- leaves
def dab(T, x, y, name, v, keep=None):
    x, y = int(round(x)), int(round(y))
    if 0 <= x < N and 0 <= y < N and (keep is None or keep[y, x]):
        T.step[y, x], T.name[y, x] = min(10, max(0, v)), T.index(name)


def frond(T, x, y, ang, long, droop, leaf, name, v, seed=0, keep=None, gap=0.12, up=0.3, dense=False):
    """One feather leaf: an arched rib from (x, y) at an angle (0 right, 90 up), sagging toward its tip, with leaflets hanging from it, longest in the middle, a few missing."""
    a = np.radians(ang)
    way = 1 if np.cos(a) >= 0 else -1
    pts, last = [], None
    for t in np.linspace(0, 1, int(long * 4)):             # one point for every pixel of the rib
        q = (int(round(x + long * np.cos(a) * t)), int(round(y - long * np.sin(a) * t + droop * t * t)))
        if q != last:
            pts.append((q[0], q[1], t))
            last = q
    for i, (u, w, t) in enumerate(pts):
        if t < 0.14:
            continue
        h = float(_hash(i, seed, 3))
        size = leaf * np.sin(np.pi * min(1.0, 0.2 + 0.8 * t)) ** 0.6 * (0.7 + 0.6 * h)
        pair = (i // 2) % 2
        if h > gap:
            for k in range(1, int(round(size)) + 1):
                q = k / max(size, 1)
                dab(T, u + way * int(0.55 * k + 0.3), w + k, name, v - (0.2 if pair else 1.4) - 1.0 * q, keep)
        if i % 2 and h < 0.8 and up:
            for k in range(1, int(round(size * up)) + 1):
                dab(T, u + way * k, w - k, name, v + 0.4, keep)
    for u, w, t in pts:
        dab(T, u, w, name, v + 1.9 - 1.2 * t, keep)


def trunk(T, x0, y0, x1, y1, r0, r1, name, v, bend=0.0):
    """A trunk from its foot to its crown, bent a little, ringed with old leaf scars, lit from the left."""
    y0i, y1i = int(round(y0)), int(round(y1))
    for r in range(y1i, min(N, y0i + 1)):
        t = (y0 - r) / max(1e-6, y0 - y1)
        c, h = x0 + (x1 - x0) * t + bend * np.sin(np.pi * t), r0 + (r1 - r0) * t
        for q in range(int(round(c - h)), int(round(c + h)) + 1):
            dab(T, q, r, name, v + 1.0 * (q <= c - h + 0.8) - 1.0 * (q >= c + h - 0.8) - 0.7 * ((r * 2 + q) % 7 == 0))


def paddle(T, x, y, ang, long, broad, droop, name, v, seed=0):
    """One broad banana leaf: a pale middle rib, two halves of unlike light, torn at the edge."""
    a = np.radians(ang)
    for t in np.linspace(0, 1, int(long * 2.4)):
        u, w = x + long * np.cos(a) * t, y - long * np.sin(a) * t + droop * t * t
        tx, ty = long * np.cos(a), -long * np.sin(a) + 2 * droop * t
        d = np.hypot(tx, ty)
        nx, ny = -ty / d, tx / d
        half = broad * np.sin(np.pi * np.clip(0.08 + 0.9 * t, 0, 1)) ** 0.6 if t > 0.14 else 0
        tear = _hash(np.floor(t * long / 2.3), seed, 6) < 0.22
        for k in np.arange(0, half + 0.3, 0.5):
            for sg in (-1, 1):
                if tear and k > half * 0.45:
                    continue
                high = sg * ny < 0
                dab(T, u + sg * nx * k, w + sg * ny * k, name, v + (0.7 if high else -0.9) - 0.5 * (int(t * long / 1.6) % 2))
    for t in np.linspace(0, 1, int(long * 2)):
        dab(T, x + long * np.cos(a) * t, y - long * np.sin(a) * t + droop * t * t, name, v + 2.0)


def fan(T, x, y, ang, r, name, v, seed=0):
    """One fan leaf: a pleated half round of narrow blades on a stalk, their tips apart and nodding."""
    for i, b in enumerate(np.linspace(-78, 78, 11)):
        a = np.radians(ang + b)
        rr = r * (1.0 - 0.25 * abs(b) / 78) * (0.86 + 0.28 * _hash(i, seed, 2))
        for t in np.linspace(0.05, 1, int(rr * 2)):
            dab(T, x + rr * np.cos(a) * t, y - rr * np.sin(a) * t + 0.22 * r * t ** 3, name, v + (0.8 if i % 2 else -0.7) - 0.9 * t * (np.sin(a) < 0.2))


def fern(T, x, foot, n, long, name, v, seed=0):
    """A clump of low fern: short arched leaves from one crown, no two alike."""
    for i in range(n):
        h, g = float(_hash(i, seed, 11)), float(_hash(i, seed, 12))
        ang = 168 - 156 * (i + 0.3 + 0.4 * h) / n
        frond(T, x + (i - n / 2) * 0.4, foot, ang, long * (0.72 + 0.5 * g), long * (0.45 + 0.3 * h), 1.6 + long * 0.08, name, v - 0.9 * (i % 2), seed + i, None, 0.1, 0.8)


# the crowns: (angle, length, droop) of each leaf, back leaves first
CROWN_A = [(150, 15, 9), (66, 12, 6), (112, 12, 5), (20, 14, 15), (178, 13, 7), (46, 16, 9), (132, 16, 10)]
CROWN_B = [(74, 14, 8), (128, 15, 10), (28, 13, 12), (160, 12, 13), (100, 16, 9), (52, 15, 12), (188, 9, 9)]


def crown(T, x, y, leaves, size, leaf, name, v, seed):
    for i, (a, w, d) in enumerate(leaves):
        frond(T, x, y, a, w * size, d * size, leaf, name, v - 1.3 + 1.5 * i / len(leaves), seed + i)


def pvn(x, y, sx, sy, px, seed=0):
    """Smooth noise in 0..1 that repeats after px cells of width sx across, for whatever drifts and must come round again."""
    fx, fy = np.asarray(x, float) / sx, np.asarray(y, float) / sy
    x0, y0 = np.floor(fx), np.floor(fy)
    tx, ty = ease(fx - x0), ease(fy - y0)
    a, b = _hash(x0 % px, y0, seed), _hash((x0 + 1) % px, y0, seed)
    c, d = _hash(x0 % px, y0 + 1, seed), _hash((x0 + 1) % px, y0 + 1, seed)
    return (a + (b - a) * tx) * (1 - ty) + (c + (d - c) * tx) * ty


def mist(art, p):
    """How thick the warm mist lies at each pixel, 0 to 1, in level drifts that move a column a pose: 32 columns a loop, two whole repeats of its four cells."""
    a, b, c, d = (16, 24, 38, 48) if art else (28, 34, 46, 54)
    band = np.interp(YY, [a, b, c, d], [0, 1, 1, 0])
    n = pvn(XX - p, YY, 8.0, 5.0, 4, 61) * 0.65 + pvn(XX - p, YY, 4.0, 3.0, 8, 62) * 0.35
    return band * np.round(np.clip((n - 0.42) * 2.2, 0, 1) * 5) / 5


def far(T, art):
    """The far planting against the end wall: soft heads and leaves the mist has almost taken."""
    base = 29 if art else 36
    edge = base + 1.5 + 4.0 * (0.5 - vn(XX, 0 * XX, 9.0, 21)) + 2.2 * (0.5 - vn(XX, 0 * XX, 3.2, 22))
    T.put(YY >= edge, 'il_palmfar', whole(np.clip(4.3 - 0.32 * (YY - edge) + 1.0 * (vn(XX, YY, 2.6, 23) - 0.5), 2.2, 6), 2))
    for x, y, foot, k, sd in (((29, 20, 31, 0.36, 1), (40, 24, 31, 0.28, 7)) if art else ((28, 34, 40, 0.24, 1), (40, 31, 40, 0.30, 7))):
        trunk(T, x - 1, foot, x, y, 0.2, 0.2, 'il_palmfar', 2.6)
        crown(T, x, y, CROWN_A if sd != 7 else CROWN_B, k, 2, 'il_palmfar', 4.0, sd)


def middle(T, art):
    """The planting on both sides: a tall feather palm at the left, fan palms and a banana at the right."""
    if art:
        for x, y, a, r, sd in ((54, 24, 140, 8, 1), (62, 16, 100, 9, 2)):
            for t in np.linspace(0, 1, 40):
                dab(T, 61 + (x - 61) * t, 47 + (y - 47) * t, 'il_palmmid', 2.6)
            fan(T, x, y, a, r, 'il_palmmid', 5.0, sd)
        paddle(T, 62, 47, 118, 21, 3.0, 5, 'il_palm', 5.0, 3)
        paddle(T, 63, 50, 93, 29, 2.6, 2, 'il_palmmid', 4.6, 5)
        trunk(T, 4, 52, 9, 12, 1.5, 1.0, 'il_trunk', 4.0, 1.4)
        crown(T, 9, 11, CROWN_A, 1.15, 3.4, 'il_palm', 5.2, 40)
        dab(T, 3, 11, 'il_palm', 2.0)                       # a lone gap here is a fairy light
        frond(T, 9, 11, 14, 25, 17, 3.4, 'il_palm', 5.6, 77)
    else:
        for x, y, a, r, sd in ((57, 36, 140, 6, 1), (62, 28, 100, 8, 2)):
            for t in np.linspace(0, 1, 40):
                dab(T, 62 + (x - 62) * t, 55 + (y - 55) * t, 'il_palmmid', 2.6)
            fan(T, x, y, a, r, 'il_palmmid', 5.0, sd)
        paddle(T, 63, 56, 108, 17, 2.6, 4, 'il_palm', 5.0, 3)
        trunk(T, 2, 58, 4, 24, 1.4, 0.9, 'il_trunk', 4.0, 0.8)
        crown(T, 4, 23, [(150, 9, 6), (100, 9, 4), (62, 8, 9), (32, 13, 11), (172, 8, 10), (4, 11, 13)], 1.0, 3.6, 'il_palm', 5.2, 40)
        frond(T, 4, 23, 6, 30, 11, 2.4, 'il_palm', 5.6, 77, up=0)


def ground(T, art):
    """Beds of low green, the brick path the family stands on, and in the art the pool in front."""
    f = VIEW[art]['foot']
    bed = f - 9 if art else f - 9
    edge = bed - 4.5 + 5.0 * (0.5 - vn(XX, 0 * XX, 7.0, 31)) + 2.0 * (0.5 - vn(XX, 0 * XX, 2.4, 32)) - 3.0 * np.abs((XX - 33) / 32) ** 2
    T.put(YY >= edge, 'il_palmmid', whole(np.clip(3.8 - 0.22 * (YY - edge) + 2.0 * (vn(XX, YY, 2.0, 33) - 0.5), 1.4, 5), 2))
    path = YY >= f - 4 + 0.8 * vn(XX, 0 * XX, 4.0, 36)
    v = 4.5 + 0.9 * (vn(XX, YY * 2.4, 6.0, 41) - 0.5) - 0.5 * ((YY - f) % 3 == 1) * (vn(XX, YY * 3.0, 3.0, 42) > 0.45)
    T.put(path, 'il_glasspath', whole(v, 2))
    for x, r, n, w, sd in (((27, bed - 1, 5, 6, 70), (42, bed - 2, 5, 7, 74)) if art else ((26, bed - 1, 5, 6, 70), (42, bed - 2, 5, 7, 74))):
        fern(T, x, r + 2, n, w, 'il_palmmid', 4.6, sd)
    T.put(path, 'il_glasspath', whole(v, 2))
    if art:                                               # a low stone rim and the pool, its water holding the green and a little of the glass
        T.put(YY == f + 3, 'il_glasspath', 6.4)
        T.put(YY == f + 4, 'il_glasspath', 3.0)
        w = 2.6 + 1.4 * (vn(XX, YY * 3.4, 7.0, 51) - 0.5) + 0.25 * (YY - f - 5)
        w = w + 2.6 * (np.abs(XX - 33 - 3 * (vn(XX, YY * 5, 5.0, 52) - 0.5)) < 11) * (vn(XX * 0.5, YY * 4.0, 2.5, 53) > 0.45)
        T.put(YY > f + 4, 'il_glasspool', whole(w, 4))


def near(T, art):
    """Ferns close to the viewer at both lower corners."""
    f = VIEW[art]['foot']
    if art:
        fern(T, 3, 62, 7, 11, 'il_palm', 5.2, 50)
        fern(T, 63, 61, 6, 9, 'il_palm', 5.0, 60)
    else:
        fern(T, 1, 63, 6, 9, 'il_palm', 5.2, 50)
        fern(T, 64, 62, 5, 7, 'il_palm', 5.0, 60)
    return f


# ---- the family. c, C, a a hat; h hair; s, l, S skin, lit and shaded; e eye; d a lowered lid; n the one pixel of nose; m mouth; g the glasses' rim; f, F their panes
FRONT = ['..cccC...',
         '.cccccCC.',
         '.aaaaaaa.',
         '.ssslsss.',
         'SsesnsesS',
         'SsssssssS',
         '.sssssss.',
         '.sssssss.',
         '..SssSS..']
UPWARD = ['.cccccCC.',
          '.aaaaaaa.',
          '.ssslsss.',
          'SsesnsesS',
          'SsssssssS',
          '.sssssss.',
          '.sssssss.',
          '.sssssss.',
          '..SssSS..']
SIDE = ['..cccC...',
        '.cccccCC.',
        '.aaaaaaa.',
        '.hhssssl.',
        '.hSssesl.',
        '..hssssln',
        '..hssssl.',
        '...sssss.',
        '...Ssss..']
MOUTH = {'front': {'flat': [(4, 6)], 'glad': [(3, 6), (4, 6), (5, 6), (2, 5, 'M'), (6, 5, 'M')], 'oh': [(4, 6)], 'worry': [(4, 6), (3, 6)]},
         'side': {'flat': [(7, 7), (6, 7)], 'glad': [(7, 7), (6, 6)], 'oh': [(7, 7)], 'worry': [(7, 7), (6, 8)]}}


def skin(v):
    return dict(s=('il_skin', v), l=('il_skin', v + 0.7), S=('il_skin', v - 0.9), n=('il_skin', v + 1.2), m=('il_skin', v - 2.0), M=('il_skin', v - 0.5), d=('il_skin', v - 2.6), e=('il_hair', 0.0))


INK = {'dad': dict(skin(7.4), c=('il_cloth_rust', 4.6), C=('il_cloth_rust', 3.8), a=('il_cloth_rust', 5.8), h=('il_hair', 4.6), g=('il_denim', 4.8), t=('il_hair', 6.0), r=('il_denim', 5.8), f=('il_snow', 6.2), F=('il_snow', 7.4)),
       'child': dict(skin(5.0), m=('il_skin', 3.5), c=('il_cloth_blue', 6.6), C=('il_cloth_blue', 5.8), a=('il_cloth_blue', 7.8), h=('il_hair', 3.0)),
       'mum': dict(skin(3.2), c=('il_hair', 1.6), C=('il_hair', 1.0), a=('il_hair', 1.8), h=('il_hair', 1.8))}
INK['mum'].update(d=('il_skin', 0.8), m=('il_skin', 2.0), M=('il_skin', 2.5), n=('il_skin', 4.5), l=('il_skin', 4.0), S=('il_skin', 2.5))


def head(T, who, x, y, turn=0, mood='flat', eyes='open', pane=None):
    """One head: x its middle, y the row of its hat's top. turn: -1 to the left, 0 to us, 1 to the right, 2 up at the leaves. pane: None, 'clear' or 'fog', how the glasses stand."""
    side = turn in (-1, 1)
    rows = [list(r) for r in (SIDE if side else UPWARD if turn == 2 else FRONT)]
    j = next(j for j, r in enumerate(rows) if 'e' in r)
    if eyes == 'low':
        rows[j] = ['s' if ch == 'e' else ch for ch in rows[j]]
        for i in ((5,) if side else (2, 6)):
            rows[j][i] = 'd'
    if eyes == 'shut':
        rows[j] = ['d' if ch == 'e' else ch for ch in rows[j]]
    if eyes in ('left', 'right') and not side:
        d = 1 if eyes == 'right' else -1
        rows[j] = list('Ssssn' + 'sssS')
        for i in (2, 6):
            rows[j][i + d] = 'e'
    for i, k, *ch in MOUTH['side' if side else 'front'][mood]:
        rows[k - (1 if turn == 2 else 0)][i] = ch[0] if ch else 'm'
    if pane == 'fog' and not side:                        # two fogged panes in a rim, a lit corner in each
        for a in (1, 5):
            for i in range(a, a + 3):
                rows[j - 1][i] = 'g'
                rows[j][i] = 'F' if i == a else 'f'
                rows[j + 1][i] = 'f'
        rows[j][4] = 'g'
    elif pane and not side:                               # clear: half-moon rims under the eyes, nothing over them
        for i in (1, 2, 3, 5, 6, 7):
            rows[j + 1][i] = 'r'
        rows[j][4] = 'r'
    elif pane:                                            # from the side: a thin arm back to the ear, the pane before the eye, the bridge at the nose
        rows[j][3] = rows[j][4] = 't'
        rows[j][7] = 'g'
        rows[j][6] = 'f'
        if pane == 'fog':
            rows[j][5], rows[j][6] = 'f', 'F'
            rows[j + 1][5], rows[j + 1][6] = 'f', 'f'
    if who == 'child':                                    # a flat crown, so that the bobble does not make it a cone
        rows[0] = list('..ccccC..' if turn != 2 else '.cccccCC.')
    if side and who == 'child':                           # no hair on the eye's row or over it: a second eye, or a dog's ear
        rows = [['S' if ch == 'h' and k < 5 else ch for ch in r] for k, r in enumerate(rows)]
    if who == 'mum':                                      # no hat: her hair is as round as the head
        rows[0], rows[1] = list('.cccccc..' if side else '..ccccc..'), list('.cccccCC.' if turn != 2 else '.aaaaaaa.')
        if side:
            rows[3][1:4] = 'cch'
            rows[4][1:3] = 'ch'
    rows = [''.join(r) for r in rows]
    x0 = x - 4
    T.sprite(rows, x0, y + 8, INK[who], flip=turn < 0)
    if who == 'child':                                    # a pale bobble
        b = y - 2 + (1 if turn == 2 else 0)
        for i, k in ((3, 1), (4, 1), (5, 1), (3, 0), (4, 0), (5, 0)):
            T.dot(x0 + i, b + k, 'il_cloth_white', 5.6 - 1.0 * k - 0.6 * (i == 5))
    if who == 'mum':                                      # her hair up in a round knot, high on the crown; from the side it sits a little behind the top
        for i in (0, 1, 2):
            for j in (-2, -1):
                q = i + (2 if side else 3)
                T.dot(x0 + (8 - q if turn < 0 else q), y + j, 'il_hair', 1.6 + 1.1 * (j == -2 and i < 2))


BODY = {'dad': ['...bjjjb...',
                '.Bbbjjjbbq.',
                'BbbbjJjbbbq',
                'BbbbjJjbbbq',
                'BbbbjJjbbbq',
                'BbbbjJjbbbq',
                'BbbbjJjbbbq',
                'BbbbjJjbbbq',
                'BbbbjJjbbbq',
                'BbbbjJjbbbq',
                'BbbbjJjbbbq',
                'BbbbjJjbbbq',
                'BbbqddDbbbq',
                'Bbb.dDD.bbq',
                '..ddd.DDD..',
                '..ddd.DDD..',
                '..ddd.DDD..',
                '..ddd.DDD..',
                '..ddd.DDD..',
                '..kkk.kkk..',
                '..kkkkkkkk.'],
        'mum': ['...jjjjj...',
                '..jjjjjjJ..',
                '.jjjjjjjjJ.',
                '.jjjjjjjjJ.',
                '.jjjjjjjjJ.',
                '.jjjjjjjJJ.',
                '..jjjjjjJ..',
                '..jjjjjjJ..',
                '..jjjjjjJ..',
                '..JJJJJJJ..',
                '..dddddDD..',
                '..ddddDDD..',
                '..ddd.DDD..',
                '..ddd.DDD..',
                '..ddd.DDD..',
                '..ddd.DDD..',
                '..ddd.DDD..',
                '..ddd.DDD..',
                '..kkk.kkk..',
                '..kkkkkkkk.'],
        'child': ['...bbbbb...',
                  '..Bbbbbbq..',
                  '.Bbbbbbbbq.',
                  '.Bbbbzbbbq.',
                  '.Bbbbzbbbq.',
                  '.Bbbbzbbbq.',
                  '..BbbbbbqB.',
                  '..bbbbbbq..',
                  '..bbb.bqq..',
                  '..bbb.bqq..',
                  '..kkk.kkk..',
                  '..kkkkkkkk.']}
WEAR = {'dad': dict(b=('il_cloth_blue', 3.2), B=('il_cloth_blue', 4.4), q=('il_cloth_blue', 2.2), j=('il_cloth_white', 4.6), J=('il_cloth_white', 3.8), d=('il_trunk', 3.4), D=('il_trunk', 2.6), k=('il_trunk', 1.0)),
        'mum': dict(j=('il_cloth_white', 5.4), J=('il_cloth_white', 4.2), d=('il_denim', 5.0), D=('il_denim', 4.0), k=('il_trunk', 1.0)),
        'child': dict(b=('il_cloth_violet', 4.6), B=('il_cloth_violet', 5.8), q=('il_cloth_violet', 3.4), z=('il_cloth_violet', 6.6), k=('il_cloth_rust', 3.2))}
HIGH_UP = dict(dad=30, mum=29, child=20)                  # rows from the foot to the hat's top row


def thick(a, b, ra, rb):
    """The pixels of a limb from a to b, half widths ra and rb."""
    (x0, y0), (x1, y1) = a, b
    dx, dy = x1 - x0, y1 - y0
    t = np.clip(((XX - x0) * dx + (YY - y0) * dy) / max(dx * dx + dy * dy, 1e-6), 0, 1)
    return np.hypot(XX - x0 - t * dx, YY - y0 - t * dy) <= ra + (rb - ra) * t


ARM = dict(dad=('il_cloth_blue', 3.9, 1.6, 15.0, 7.4), mum=('il_cloth_white', 5.0, 1.4, 14.0, 3.2), child=('il_cloth_violet', 5.0, 1.5, 9.0, None))


def arm(T, who, sh, to, bend, hand=True, slack=1.0):
    """One arm in its sleeve from the shoulder `sh` to the hand at `to`; bend: which side the elbow stands out to (-1 left, 1 right). The child wears mittens."""
    name, v, r, long, sk = ARM[who]
    a, b = np.array(sh, float), np.array(to, float)
    gap = float(np.hypot(*(b - a)))
    out = np.sqrt(max(0.0, long * long - gap * gap)) / 2.3 * slack
    el = (a + b) / 2 + np.array((bend * 0.75, 0.66)) * out
    on = thick(tuple(a), tuple(el), r, r) | thick(tuple(el), tuple(b), r, r - 0.2)
    T.put(on, name, v)
    T.lift(on & ~shifted(on, 0, 1), 1.0)
    T.lift(on & ~shifted(on, 0, -1), -1.1)
    if hand:
        x, y = int(round(b[0])), int(round(b[1]))
        for i, j in ((0, 0), (1, 0), (0, 1), (1, 1)):
            if sk is None:
                T.dot(x + i, y + j, 'il_cloth_rust', 5.4 - 0.9 * (i + j))
            else:
                T.dot(x + i, y + j, 'il_skin', sk + 0.9 - 0.7 * (i + j))


# ---- the scarf: three loops and an end, always as many in all. Marigold with coral bars
def wool(T, x, y, along, v):
    """One pixel of it; along: how far down its length, which places the violet bars."""
    if int(np.floor(along)) % 7 < 2:
        T.dot(x, y, 'il_cloth_violet', v - 1.6)
    else:
        T.dot(x, y, 'il_cloth_yellow', v)


def worn(T, x, y, n):
    """n loops lying on the child: the first on the shoulders, the second up to the lips, the third over the nose. x: the middle, y: the hat's top row."""
    for i in range(n):
        w, r = ((6, 9), (6, 7), (5, 5))[i]
        for k in range(2):
            for q in range(-w + (1 - k), w + 1 - (1 - k)):
                wool(T, x + q, y + r + k, q + (7, 10, 6)[i], (7.2 if k == 0 else 4.4) - 0.9 * (q >= w - 1))
    if n:                                                 # the loose end, down the front
        for k in range(6):
            for q in range(3):
                wool(T, x + 1 + q, y + 11 + k, k + 3, 6.6 - 0.8 * q)
        for q in (0, 2):
            T.dot(x + 1 + q, y + 17, 'il_cloth_yellow', 5.0)


def ring(T, x, y, w, h, front, turn=0.0):
    """A loop held open in the air, an ellipse w by h: its far half behind whatever it goes round, its near half in front and two pixels deep."""
    seen = set()
    for a in np.linspace(0, np.pi, 90):
        u, d = w * np.cos(a), h * np.sin(a)
        q, r_ = int(round(x + u)), int(round(y + (d if front else -d) + turn * u))
        if q in seen:
            continue
        seen.add(q)
        for k in range(2 if front or abs(u) > w - 1 else 1):
            wool(T, q, r_ + k, q - x + 9 + (0 if front else 3), (6.8 - 2.0 * k) if front else 4.0)


FOLDS = ((0, 10), (3, 12), (-3, 9))                       # where each loop hangs on the arm, and how far down


def hung(T, x, y, n):
    """n loops over the forearm at row y; x: the middle of the first."""
    for u, h in FOLDS[:n]:
        for k in range(h):
            for q in (-1, 0, 1):
                if k == h - 1 and q:
                    continue
                wool(T, x + u + q, y - 1 + k, k + u / 3 + 1, 6.9 - 1.1 * (q + 1) - (0.6 if k > h - 3 else 0))


def strand(T, a, b, sag):
    """The scarf's run between two places, hanging in a curve."""
    for t in np.linspace(0, 1, 40):
        u = a[0] + (b[0] - a[0]) * t
        w = a[1] + (b[1] - a[1]) * t + sag * 4 * t * (1 - t)
        wool(T, u, w, t * 14, 6.6)
        wool(T, u, w + 1, t * 14, 4.4)


# ---- the berry coat
def cape(T, x, y, drop):
    """The coat hung round her shoulders like a cape, arms free; drop: rows it has slid down."""
    a = y + 9 + drop
    for r in range(a, y + 25 + drop // 2):
        w = 5 if r == a else 6 if r < a + 3 else 7
        op = 1 if r < a + 2 else 2 if r < a + 9 else 3
        for q in range(-w, w + 1):
            if abs(q) > op:
                v = 4.3 + (1.0 if q == -w else 0) - (1.3 if q >= w - 1 else 0) - (0.8 if abs(q) == op + 1 else 0)
                T.dot(x + q, r, 'il_cloth_berry', v + (0.9 if r == a else 0))


def spread(T, x, y):
    """The coat on its way up, held out by both shoulders in front of her."""
    for q in range(-8, 9):
        for k in range(5 if abs(q) < 7 else 4):
            T.dot(x + q, y + k, 'il_cloth_berry', 5.6 - 0.5 * k - (0.5 if q > 4 else 0) - 0.7 * (q % 5 == 0))


def draped(T, x, y):
    """The coat over her forearm, folded once: x its middle, y the arm's row."""
    for r in range(12):
        w = 3 if r < 9 else 2
        for q in range(-w, w + 1):
            T.dot(x + q, y - 1 + r, 'il_cloth_berry', 5.4 - 0.45 * (q + w) + (0.8 if r == 0 else 0) - (1.2 if q == 1 else 0))


def roof(T, x, y):
    """The coat held up over her head as a roof, the daylight from the glass full on it."""
    for q in range(-9, 10):
        r = int(round(0.035 * q * q))
        for k in range(4 if abs(q) < 8 else 3):
            T.dot(x + q, y + r + k, 'il_cloth_berry', (7.2, 6.8, 5.4, 4.4)[k] - (0.4 if q > 5 else 0))


# ---- the story: 32 poses. The columns of the three, and the drip's leaf tip
AT = dict(dad=17, child=34, mum=51)
TIP = {True: (34, 22), False: (34, 31)}
# where the loops are: how many the child wears, and the one in the air: (stage, going) with stage 'on' round the hat, 'over' in between
LOOPS = {0: (3, None), 1: (2, 'on'), 2: (2, 'over'), 3: (1, 'on'), 4: (1, 'over'), 5: (0, 'on'), 6: (0, 'over'),
         17: (0, 'over'), 18: (0, 'on'), 19: (1, 'over'), 20: (1, 'on'), 21: (2, 'over'), 22: (2, 'on')}


def loops(p):
    """(loops the child wears, the loop in the air or None, loops on his arm). Three in all, at every pose."""
    if p in LOOPS:
        n, air = LOOPS[p]
    else:
        n, air = (0, None) if 7 <= p <= 16 else (3, None)
    return n, air, 3 - n - (1 if air else 0)


def dad(T, art, p, foot):
    x, y = AT['dad'], foot - HIGH_UP['dad']
    n, air, k = loops(p)
    cx, cy = AT['child'], foot - HIGH_UP['child']
    T.sprite(BODY['dad'], x - 5, foot, WEAR['dad'])
    T.put(box(x - 1, y + 9, x + 1, y + 9), 'il_skin', 6.2)
    look = dict(turn=1, pane='clear')
    hand = (x + 6, y + 21)
    if p <= 9 or p >= 27:
        look['pane'] = 'fog' if 5 <= p <= 9 else 'clear'
        if p in (7, 8):
            look['mood'] = 'glad'
        if p >= 27:
            look['mood'] = 'oh' if p < 30 else 'flat'
    elif p <= 17:
        look = dict(turn=0, pane='fog', mood='worry' if p > 10 else 'flat')
    elif p <= 23:
        look = dict(turn=0, eyes='shut')
    elif p == 24:
        look = dict(turn=0, pane='clear')
    else:
        look = dict(turn=0, pane='clear', eyes='low', mood='oh')
    if air and p < 8:
        hand = (cx - 8, cy + 1) if air == 'on' else (cx - 10, cy - 2)
    elif p == 0 or p == 31:
        hand = (cx - 7, cy + 7)
    elif p == 30:
        hand = (x + 9, y + 17)
    elif p == 7:
        hand = (x + 9, y + 18)
    elif p == 17:
        hand = (x + 5, y + 5)
    elif 18 <= p <= 23:
        hand = (x + 2, y + 12 + (p % 2))
    elif p == 24:
        hand = (x + 5, y + 5)
    head(T, 'dad', x, y, **look)
    arm(T, 'dad', (x - 4, y + 11), (x + 2, y + 16), -1)
    hung(T, x + 1, y + 16, k)
    return hand


def specs(T, x, y):
    """His glasses in the hand, being rubbed on the jumper."""
    for i, (a, b) in enumerate(((-3, 0), (-2, 0), (-1, 0), (0, 0), (-3, 1), (-1, 1), (-2, 1))):
        T.dot(x + a, y + b, 'il_snow' if (a, b) == (-2, 1) else 'il_denim', 7 if (a, b) == (-2, 1) else 2.0)


def child(T, art, p, foot):
    x, y = AT['child'], foot - HIGH_UP['child']
    n, air, _ = loops(p)
    T.sprite(BODY['child'], x - 5, foot, WEAR['child'])
    look = dict(turn=0)
    L, R = (x - 7, y + 15), (x + 6, y + 15)
    if 5 <= p <= 11:
        look = dict(turn=0, mood='glad')
    if p in (12, 13):
        look = dict(turn=0, mood='glad', eyes='left' if p == 12 else 'open')
    if p == 14:
        look = dict(turn=0, eyes='shut', mood='flat')
    if p in (15, 16):
        look = dict(turn=2, mood='oh' if p == 15 else 'glad')
    if 17 <= p <= 21:
        look = dict(turn=-1 if p % 2 else 0, mood='glad')
    if 8 <= p <= 11:
        L, R = (x - 8, y + 12), (x + 7, y + 12)
    if 24 <= p <= 27:
        look = dict(turn=0, eyes='left' if p < 26 else 'open')
    if air and p > 15:
        L, R = ((x - 8, y + 1), (x + 7, y + 1)) if air == 'on' else ((x - 8, y + 10), (x + 6, y + 13))
    head(T, 'child', x, y, **look)
    worn(T, x, y, n)
    return L, R


def mum(T, art, p, foot):
    x, y = AT['mum'], foot - HIGH_UP['mum']
    look = dict(turn=-1, mood='glad')
    if 10 <= p <= 12:
        look = dict(turn=0, mood='glad')
    if 16 <= p <= 19:
        look = dict(turn=2, mood='oh')
    if p in (8, 9):
        look = dict(turn=0, eyes='low', mood='glad')
    if p >= 26:
        look = dict(turn=-1 if p > 27 else 0, mood='glad')
    how = 'cape' if p <= 7 or p >= 27 else 'slip' if p == 8 or p == 26 else 'arm' if p <= 17 else 'spread' if p <= 19 else 'roof'
    T.sprite(BODY['mum'], x - 5, foot, WEAR['mum'])
    T.put(box(x - 1, y + 9, x + 1, y + 9), 'il_skin', 2.4)
    if how == 'cape':
        cape(T, x, y, 0)
        head(T, 'mum', x, y, **look)
    elif how == 'slip':
        head(T, 'mum', x, y, **look)
        cape(T, x, y, 4)
    elif how == 'arm':
        head(T, 'mum', x, y, **look)
        arm(T, 'mum', (x - 4, y + 11), (x - 6, y + 21), -1)
        arm(T, 'mum', (x + 4, y + 11), (x + 1, y + 17), 1, False)
        draped(T, x + 2, y + 17)
    elif how == 'spread':
        head(T, 'mum', x, y, **look)
        spread(T, x, y + 10)
        arm(T, 'mum', (x - 4, y + 11), (x - 6, y + 10), -1, slack=0.4)
        arm(T, 'mum', (x + 4, y + 11), (x + 6, y + 10), 1, slack=0.4)
    else:
        arm(T, 'mum', (x - 4, y + 11), (x - 8, y + 1), -1)
        arm(T, 'mum', (x + 4, y + 11), (x + 7, y + 1), 1)
        head(T, 'mum', x, y, **look)
        roof(T, x, y - 6)


def hoop(T, x, y, h):
    """A loop on its way between the two, hanging open from the hand that holds it: y its top row, h its depth."""
    for k in range(h):
        w = 1 if k in (0, h - 1) else 2 if k in (1, h - 2) else 3
        for q in range(-w, w + 1):
            if abs(q) >= w - 1 or k in (0, h - 1):
                wool(T, x + q, y + k, k + 3 + 2 * (q > 0), 6.8 - 0.7 * (q > 0) - 1.4 * (k == h - 1))


def family(T, art, p):
    foot = VIEW[art]['foot']
    for who, w in (('dad', 6), ('child', 6), ('mum', 7)):      # where they stand the path is a little darker
        T.lift((np.abs(XX - AT[who] - 1) <= w) & ((YY == foot) | (YY == foot + 1)), -1.2)
    n, air, k = loops(p)
    x, cx, cy, dy = AT['dad'], AT['child'], foot - HIGH_UP['child'], foot - HIGH_UP['dad']
    hand = dad(T, art, p, foot)
    mum(T, art, p, foot)
    if air == 'on':
        ring(T, cx, cy + 1, 7, 3, False)
    L, R = child(T, art, p, foot)
    if n and (k or air == 'over'):                        # the run from what is still round the child to what hangs on the arm
        strand(T, (cx - 5, cy + (9 if n == 1 else 7)), (x + 4, dy + 16), 2.5)
    if air == 'on':
        ring(T, cx, cy + 1, 7, 2, True)
    arm(T, 'dad', (x + 4, dy + 11), hand, 1, slack=0.25 if air == 'over' and p < 8 else 0.4 if p in (7, 30) else 0.7 if p in (17, 24) else 1.0)
    if air == 'over':
        hoop(T, cx - 9, cy - 1 if p < 8 else cy + 8, 9 if p < 8 else 8)
    if 18 <= p <= 23:
        specs(T, hand[0], hand[1])
    arm(T, 'child', (cx - 4, cy + 11), L, -1)
    arm(T, 'child', (cx + 4, cy + 11), R, 1)


def bead(T, x, r, big=True):
    """A drop of water: blue above, a white glint below."""
    if big:
        T.dot(x, r - 1, 'il_cloth_blue', 5.2)
    T.dot(x, r, 'il_snow', 9.4)


def drip(T, art, p):
    """Three drops: one gathers at the leaf's tip and lands on the child's nose, one off the glass finds her hair, and the last bounces off a hat with nothing left to wet but wool."""
    x, y = TIP[art]
    top = VIEW[art]['foot'] - HIGH_UP['child']
    nose, hat = top + 5, top - 2
    for p0, end in ((9, nose), (20, hat)):
        q = p - p0
        if q in (0, 1):
            bead(T, x, y + 1 + q, q == 1)
        if q in (2, 3):
            bead(T, x, int(round(y + 2 + (end - y - 2) * (0.35 if q == 2 else 0.75))))
        if q == 4:
            for i, j in ((-3, -1), (3, -1), (-2, -2), (2, -3)) if end == hat else ((0, 0), (-3, -4), (3, -5)):
                T.dot(x + i, end + j, 'il_snow', 9.2)
    mx, my = AT['mum'] + 1, VIEW[art]['foot'] - HIGH_UP['mum'] - 3
    if p in (14, 15):
        bead(T, mx, my - (2 if p == 14 else 0))
    if p == 16:
        T.dot(mx - 3, my + 1, 'il_snow', 9.0)
        T.dot(mx + 3, my, 'il_snow', 9.0)


def steam(art, p):
    """The child steams: the first warmth out of the scarf goes to his glasses, then it curls up from hat and shoulders and thins out."""
    top = VIEW[art]['foot'] - HIGH_UP['child']
    a = np.zeros((N, N))
    if 4 <= p <= 6:
        t = (p - 3) / 3
        x, y = AT['child'] - 4 - 7 * t, top + 3 - 8 * t
        a = np.clip(1.25 - np.hypot((XX - x) / 4.2, (YY - y) / 3.0) - 0.5 * vn(XX, YY, 2.0, 70 + p), 0, 1) * 0.75
    much = swell(p, 6, 8, 12, 15)
    if much > 0:
        for u, tall, sd in ((-6, 9, 1), (1, 11, 2), (7, 8, 3)):

            r = np.where(np.abs(u) > 3, top + 8 - YY, top - 2 - YY)
            c = AT['child'] + u + 1.6 * np.sin(r * 0.55 + sd * 2 - p * 0.8)
            v = np.clip(1.3 - np.abs(XX - c) / (0.9 + 0.13 * np.clip(r, 0, 20)), 0, 1) * np.clip((tall - r) / tall, 0, 1) * (r >= 0)
            a = np.maximum(a, 0.8 * much * v)
    a = np.round(a * 8) / 8
    return a if art else a * (YY >= 29)


def scene(p, art):
    im = np.zeros((N, N, 3))
    T = Tones()
    glass(T, art)
    far(T, art)
    middle(T, art)
    ground(T, art)
    air = T.copy()
    family(T, art, p)
    drip(T, art, p)
    behind = (air.step == T.step) & (air.name == T.name)
    near(T, art)
    behind &= ~T.isa('il_palm', 'il_glasspool')
    T.lay(im)
    a = np.maximum(0.30 * mist(art, p), steam(art, p)) * behind
    im += (np.array(rgb('#DDE8D2'), float) - im) * a[..., None]
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'family')


if __name__ == '__main__':
    skies = {'glass': [(y, pk.shade('il_glasshouse', s)) for y, s in ((0, 4.3), (14, 5.0), (26, 5.8))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
