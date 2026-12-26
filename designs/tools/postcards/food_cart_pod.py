"""food-cart-pod: a ring of little food carts on a rainy evening, in the Oregon series.

The picture. A small courtyard seen from a little above, just after rain. Three little carts of unlike shape and colour curve round it with their lit hatches
facing in: a raspberry wooden caravan with a rounded roof and a stovepipe, a tiny butter-yellow hut on wheels under a pitched roof, and a small blue box with a
striped awning. In the middle stands one long picnic table with three people in rain jackets, two on the bench behind it and one at its end, and under it lies a dog. Strings of small warm bulbs hang in loose
curves from cart to cart. Behind are dark firs, two plain rooflines and a violet-blue dusk; the wet paving holds broken reflections of the hatches. There is no
name, number or lettering anywhere.

Something alive. The dog, the one who eats, and the steam from two carts.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: everybody is at the table and the dog lies with its chin on its paws. The
one at the table's end lifts a bite; a crumb drops; the dog raises its head, wags its tail, stretches out to eat the crumb, and lies down again. Meanwhile steam rises
and thins from the stovepipe and the box cart's vent, and one drop from the awning makes a ring in a puddle. The bulbs hold still.

The face. Plain dusk sky lies behind the clock and the date, and the carts stand lower and smaller. At x 10-54 above row 28 nothing changes.

How it is drawn. The carts are flat faces in metres (Yard), looked up by one ray per sample, and every pixel is given whole to the material that covers most of it.
A ray that meets the wet ground is turned back up, so each reflection stands where it should. People, dog, table and what is in the hatches are drawn by hand.
Every material has a ramp from violet night through its own colour to warm light, and lamplight is added as steps, so nothing turns grey.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'food-cart-pod'
FRAMES, SPEED = 48, 200
META = {"title": "Food Carts", "category": "creative",
        "description": "Little painted food carts glow round a picnic table on a damp Oregon evening, under strings of lights. Steam rises, and a dog under "
                       "the table waits for a crumb. #foodcarts #oregon #pixelart"}
# the series' dusk and night pair, light on dark: a glacier-mint clock and a peach date
TEXT_DARK = ('#D8F8E6', '#FFC4A4')
SKY_SAFE = 3.1                        # the highest step of or_dusk behind them

pk.register_ramps({
    # the series' own (gorge_wildflowers.py)
    'or_dusk': pk.make_ramp(['#0A1236', '#143060', '#2E5692', '#706EAE', '#C47A98', '#F49C68', '#FFD88C']),
    'or_fir': pk.make_ramp(['#0A1E38', '#0D3A48', '#185844', '#3E7C3E', '#92A63E', '#F4D468']),
    'or_mist': pk.make_ramp(['#44699E', '#6A8EC2', '#94ACD8', '#BEC4E4', '#EADCE0', '#FFF2DA']),
    'or_wood': pk.make_ramp(['#24183C', '#4C2C46', '#7C4C42', '#AA7A5C', '#D4AE88', '#FAE6BC']),
    'or_steel': pk.make_ramp(['#141C40', '#22406E', '#38708C', '#68A69E', '#B8D4B4', '#FFF0C0']),
    'or_lamp': pk.make_ramp(['#30183C', '#6C2C4A', '#B4503E', '#EE8E3A', '#FFCA5E', '#FFF4C4']),
    # this picture's own: violet night (0-2), the material's own colour (4-6), warm light on it (8-10)
    'or_pod_rasp': pk.make_ramp(['#28164A', '#5A1E5C', '#A02C58', '#D8505C', '#FF9068', '#FFDCA0']),
    'or_pod_butter': pk.make_ramp(['#33245A', '#7A5066', '#BC8850', '#EEBA48', '#FFDC78', '#FFF4C0']),
    'or_pod_blue': pk.make_ramp(['#131C52', '#1E3C84', '#2C6AB4', '#58A0CE', '#A8CCD0', '#FFF0CC']),
    'or_pod_cream': pk.make_ramp(['#2C2C60', '#5A5890', '#9890B4', '#D8C0B8', '#FFE6BC', '#FFF8E0']),
    'or_pod_wet': pk.make_ramp(['#14183E', '#2A2C5C', '#4E4678', '#8A5C76', '#CE8A62', '#FFCE84']),
    'or_pod_dark': pk.make_ramp(['#0E0E2A', '#1E1C44', '#342C58', '#54446A', '#8C6A68', '#D8A678']),
    'or_pod_dog': pk.make_ramp(['#140E24', '#2A1A30', '#4C2C34', '#7C4A3C', '#B88058', '#F4DCB4']),
    'or_pod_skin_a': pk.make_ramp(['#3A2448', '#744458', '#B4746A', '#E4A47C', '#FFCC98', '#FFECC4']),
    'or_pod_skin_b': pk.make_ramp(['#1C1030', '#3C1E38', '#643634', '#905438', '#C88450', '#F8C480']),
})
FINE = ('or_dusk',)                   # ramps laid in quarter steps; the others in half steps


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
    """A painting kept as ramp and step for each pixel instead of colour, so that light can be laid on afterwards along each
    material's own ramp and never turns grey. A step of -1: nothing."""

    def __init__(self):
        self.step = np.full((N, N), -1.0)
        self.name = np.full((N, N), -1)
        self.names = []

    def index(self, name):
        if name not in self.names:
            self.names.append(name)
        return self.names.index(name)

    def copy(self):
        T = Tones()
        T.step, T.name, T.names = self.step.copy(), self.name.copy(), list(self.names)
        return T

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

    def lay(self, im):
        """Colour it over im."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]


# ---- the yard in metres: x to the right, y away from us, z up

RAYS = 5                              # samples a pixel, each way


class Yard:
    """Flat faces looked up by rays. A face has an origin, two unit axes, and look(a, b): the code of its material there, or -1 outside it. A code is
    ramp index * 100 + step * 10, so that a pixel can be given whole to the code most of its samples hit."""

    def __init__(self, view):
        self.view, self.faces, self.names, self.hatches = view, [], [], []
        self.eye = np.array([view['x'], -view['back'], view['up']], float)
        a = view['tilt']
        self.fore, self.rise = np.array([0, math.cos(a), -math.sin(a)]), np.array([0, math.sin(a), math.cos(a)])
        self.zoom = view['scale'] * float(np.dot(-self.eye + np.array([view['x'], 0, 0]), self.fore))

    def code(self, name, step):
        if name not in self.names:
            self.names.append(name)
        return self.names.index(name) * 100 + np.round(np.clip(step, 0, 9.9) * 2) * 5

    def face(self, at, a, b, look):
        self.faces.append((np.array(at, float), np.array(a, float), np.array(b, float), look))

    def spot(self, x, y, z):
        """The column and row of a place."""
        d = np.array([x, y, z], float) - self.eye
        s = self.zoom / float(np.dot(d, self.fore))
        return self.view['col'] + s * d[0], self.view['row'] - s * float(np.dot(d, self.rise))

    def rays(self, col, row):
        a, b = (col - self.view['col']) / self.zoom, (self.view['row'] - row) / self.zoom
        return self.fore + a[..., None] * np.array([1.0, 0, 0]) + b[..., None] * self.rise

    def trace(self, eye, d):
        """The code of the nearest face along each ray, or -1."""
        best, code = np.full(d.shape[:-1], 1e9), np.full(d.shape[:-1], -1.0)
        for at, a, b, look in self.faces:
            n = np.cross(a, b)
            down = d @ n
            with np.errstate(divide='ignore', invalid='ignore'):
                t = ((at - eye) @ n) / down
            hit = np.isfinite(t) & (t > 1e-4) & (t < best)
            if not hit.any():
                continue
            t = np.where(hit, t, 0)
            p = eye + t[..., None] * d - at
            c = np.where(hit, look(p @ a, p @ b), -1)
            take = c >= 0
            best, code = np.where(take, t, best), np.where(take, c, code)
        return code


def most(codes):
    """The code most samples of each pixel share."""
    s = np.sort(codes, axis=-1)
    n = s.shape[-1]
    best, count = s[..., 0].copy(), np.zeros(s.shape[:-1])
    run = np.ones(s.shape[:-1])
    for i in range(1, n):
        run = np.where(s[..., i] == s[..., i - 1], run + 1, 1)
        better = run > count
        best, count = np.where(better, s[..., i], best), np.where(better, run, count)
    return best


def cart(Y, kind, x, y, turn, light=0.0):
    """One cart whose front stands round (x, y) on the ground, its hatch looking toward us turned by `turn` degrees (plus: to the right)."""
    t = math.radians(turn)
    along, out, up = np.array([math.cos(t), math.sin(t), 0]), np.array([math.sin(t), -math.cos(t), 0]), np.array([0, 0, 1.0])
    base = np.array([x, y, 0.0])
    C = CARTS[kind]
    half, deep, z0, z1 = C['half'], C['deep'], C['floor'], C['wall']
    hx, hz0, hz1 = C['hatch']
    body, code = C['paint'], Y.code
    top = C['top']                                            # the front's upper edge, by the distance from its middle

    def place(a, o, z):
        return base + along * a + out * o + up * z

    def glow(a, z):                                             # what the hatch's own light adds to the wall round it
        far = np.hypot(np.maximum(np.abs(a) - hx, 0), np.maximum(np.maximum(hz0 - z, z - hz1), 0))
        return 2.6 * np.exp(-far / 0.34)

    def front(a, z):
        s = C['step'] + glow(a, z) + light
        c = code(body, whole(s))
        for k in C.get('boards', ()):                         # upright boards
            c = np.where(np.abs(a - k) < 0.05, code(body, whole(s - 1.6)), c)
        c = np.where((z < z0 + 0.16), code('or_pod_dark', 2.5), c)
        c = np.where(z > top(a) - C['trim'][2], code(C['trim'][0], C['trim'][1] + light), c)
        c = np.where((np.abs(a) < hx + 0.1) & (z > hz0) & (z < hz1 + 0.1), code(C['trim'][0], C['trim'][1] + 1.6), c)
        room = (np.abs(a) < hx) & (z > hz0) & (z < hz1)
        c = np.where(room, code('or_lamp', whole(9.0 - 1.6 * (z > hz1 - 0.16) - 0.9 * (z < hz0 + 0.18))), c)
        return np.where((np.abs(a) < half) & (z > z0) & (z < top(a)), c, -1)
    Y.face(base, along, up, front)

    def side(o, z):                                             # the flank, turned away from the light
        c = code(body, C['step'] - 1.8 + light)
        c = np.where(z < z0 + 0.16, code('or_pod_dark', 1.5), c)
        return np.where((o < 0) & (o > -deep) & (z > z0) & (z < z1), c, -1)
    for s in (-1, 1):
        Y.face(place(s * half, 0, 0), out, up, side)
    # the counter, a pale board that juts out
    Y.face(place(0, 0, hz0), along, out, lambda a, o: np.where((np.abs(a) < hx + 0.16) & (o > 0) & (o < 0.30), code('or_pod_cream', 8.5), -1))
    Y.face(place(0, 0.30, hz0), along, up, lambda a, z: np.where((np.abs(a) < hx + 0.16) & (z < 0) & (z > -0.11), code('or_wood', 4.5), -1))
    # wheels under the front, and the dark under the floor
    for a0 in C['wheels']:
        Y.face(place(a0, 0.02, C['wheel']), along, up, lambda a, z, r=C['wheel']: np.where(
            np.hypot(a, z) < r, np.where(np.hypot(a, z) < 0.4 * r, code('or_pod_dark', 5.5), code('or_pod_dark', 0.5)), -1))
    Y.face(place(0, -0.5, 0), along, up, lambda a, z: np.where((np.abs(a) < half) & (z > 0.1) & (z < z0), code('or_pod_dark', 2.5), -1))
    # the roof
    over, lip = C['over']
    ramp, lit = C['roof']
    if kind == 'caravan':
        pts = [(half + over) * math.cos(math.pi * i / 14) for i in range(15)]
        rim = [z1 + 0.04 + C['high'] * math.sin(math.pi * i / 14) for i in range(15)]
        for i in range(14):
            p, q = place(pts[i], lip, rim[i]), place(pts[i + 1], lip, rim[i + 1])
            long = float(np.linalg.norm(q - p))
            s = lit + light + 1.4 * math.sin(math.pi * (i + 0.5) / 14) + (0.8 if i > 6 else -0.6) * C.get('sun', 1)
            Y.face(p, (q - p) / long, -out, lambda a, o, L=long, s=s: np.where((a > 0) & (a <= L) & (o > 0) & (o < deep + lip),
                   np.where(o < 0.14, code(ramp, whole(s + 1.6)), np.where((o % 0.8) < 0.1, code(ramp, whole(s - 1)), code(ramp, whole(s)))), -1))
    elif kind == 'hut':
        rise = top(0) - z1
        for s in (-1, 1):
            eave, ridge = place(s * (half + over), lip, z1 - over * rise / half), place(0, lip, z1 + rise + 0.04)
            long = float(np.linalg.norm(ridge - eave))
            Y.face(eave, (ridge - eave) / long, -out, lambda a, o, L=long, s=s: np.where((a > 0) & (a <= L) & (o > 0) & (o < deep + lip),
                   code(ramp, whole(lit + light + 0.8 * (s < 0) + 1.8 * (o < 0.12) - 0.8 * ((a % 0.36) < 0.1))), -1))
            # the thickness of its front edge
            run = (ridge - eave) / long
            Y.face(eave, run, np.cross(run, out) * (1 if s > 0 else -1), lambda a, z, L=long: np.where((a > 0) & (a <= L) & (np.abs(z) < 0.08), code(ramp, lit + 2.5 + light), -1))
    else:
        Y.face(place(0, 0, z1 + 0.02), along, out, lambda a, o: np.where((np.abs(a) < half + over) & (o < lip) & (o > -deep - 0.1),
               code(ramp, whole(lit + light + 1.2 * (o > lip - 0.16))), -1))
        Y.face(place(0, lip, z1 + 0.02), along, up, lambda a, z: np.where((np.abs(a) < half + over) & (z < 0) & (z > -0.13), code(ramp, lit + 2.0 + light), -1))
    # a striped awning over the hatch
    if 'awning' in C:
        wide, reach, fall, stripes = C['awning']
        head = hz1 + 0.16
        slope = np.array([0, 0, 0.0]) + out * reach - up * fall
        long = float(np.linalg.norm(slope))

        def cloth(a, o, dim=0.0):
            n = np.floor((a + wide) / (2 * wide / stripes)).astype(int) % 2
            s = 6.4 - 1.2 * o / long + light - dim
            return np.where(n == 0, code('or_rose', whole(s - 1.2)), code('or_pod_cream', whole(s + 1.2)))
        Y.face(place(0, 0, head), along, slope / long, lambda a, o: np.where((np.abs(a) < wide) & (o > 0) & (o < long), cloth(a, o), -1))
        Y.face(place(0, reach, head - fall), along, up, lambda a, z: np.where((np.abs(a) < wide) & (z < 0) & (z > -0.14), cloth(a, 0, 1.2), -1))
    if 'pipe' in C:
        pa, po, r, tall = C['pipe']
        foot = z1 + 0.3
        Y.face(place(pa, po, foot), np.array([1.0, 0, 0]), up, lambda a, z: np.where((np.abs(a) < r) & (z > 0) & (z < tall),
               code('or_steel', np.where(a > 0, 5.0, 2.5)), np.where((np.abs(a) < r) & (z >= tall) & (z < tall + 0.16), code('or_steel', 6.0), -1)))
        Y.vents = getattr(Y, 'vents', []) + [tuple(place(pa, po, foot + tall + 0.2))]
    Y.hatches.append((place(0, 0.1, (hz0 + hz1) / 2), out, hx))
    return place


pk.register_ramps({'or_rose': pk.make_ramp(['#3C0C44', '#80184C', '#C83460', '#EE6E8A', '#FEB4AE', '#FFEEDC'])})

CARTS = {
    'caravan': dict(half=1.12, deep=2.6, floor=0.42, wall=1.75, hatch=(0.74, 1.12, 1.92), paint='or_pod_rasp', step=4.0, trim=('or_pod_butter', 5.5, 0.0), high=1.0,
                    top=lambda a: 1.75 + 0.98 * np.sqrt(np.clip(1 - (a / 1.14) ** 2, 0, 1)), boards=(-0.94, 0.94), wheels=(-0.72, 0.72), wheel=0.34,
                    over=(0.10, 0.14), roof=('or_pod_cream', 3.6), pipe=(-0.15, -0.7, 0.13, 1.35)),
    'hut': dict(half=1.12, deep=1.6, floor=0.50, wall=1.90, hatch=(0.84, 1.14, 1.84), paint='or_pod_butter', step=4.6, trim=('or_steel', 5.0, 0.0),
                top=lambda a: 1.90 + 0.92 * (1 - np.abs(a) / 1.12), boards=(), wheels=(-0.70, 0.70), wheel=0.40, over=(0.20, 0.16), roof=('or_steel', 3.0)),
    'box': dict(half=1.20, deep=1.7, floor=0.42, wall=2.45, hatch=(0.84, 1.10, 1.80), paint='or_pod_blue', step=4.2, trim=('or_pod_cream', 5.5, 0.0),
                top=lambda a: 2.45 + 0 * a, boards=(), wheels=(-0.70, 0.74), wheel=0.34, over=(0.06, 0.08), roof=('or_pod_cream', 3.4),
                awning=(1.04, 0.62, 0.34, 7), pipe=(0.15, -0.9, 0.13, 0.55)),
}


# ---- plans of the art version and the face

COOK = ['.hhh..', '.hhuu.', '.huu..', 'RrrrR.']
BOWL = ['.ava.', 'wwwww', '.www.']
PLAN = {
    True: dict(
        view=dict(x=0.0, back=24.0, up=11.6, tilt=math.radians(25.8), scale=8.8, col=31.5, row=50.0),
        carts=[('hut', 0.1, 5.2, 0), ('caravan', -2.62, 2.5, 30), ('box', 2.95, 2.4, -32)], yard=7.2,
        sky=[(0, 2.2), (8, 3.4), (16, 4.8), (24, 5.8)], halo=1.2,
        roofs=[([(9, 30), (9, 19), (14, 14), (20, 19), (20, 30)], 2.5), ([(43, 30), (43, 20), (60, 20), (60, 30)], 2.5)],
        firs=[dict(line=[(0, 30), (64, 30)], tall=[(0, 26), (10, 20), (15, 14), (20, 9), (52, 9), (56, 11), (60, 20), (64, 25)], step=1.6, seed=4, gap=3.4)],
        strings=[((-3, 0), (32, 8), 3.0, 5), ((32, 8), (67, -1), 3.6, 5), ((12, 18), (32, 8), 2.6, 3), ((32, 8), (52, 17), 2.4, 3)],
        inside=[(COOK, 27, 24), (['MM.', 'mm.'], 33, 24), (['a', 'a', 'a'], 36, 24), (['.mM.', 'MMMM', 'mmmm', 'mmmm'], 5, 32), (['M.M.M', 'M.M.M', 'd.M.d', '..d..'], 10, 30), (['ava'], 12, 31), (['a.vv', 'a.vv'], 54, 33)], film=21, clear=(17, 50, 38, 56), puddles=[{58: (24, 35), 59: (18, 43), 60: (14, 46), 61: (17, 42), 62: (27, 48)}, {47: (54, 60), 48: (52, 63), 49: (51, 63), 50: (53, 63), 51: (57, 62)}],
        glints=[(21, 59), (30, 60), (40, 60)], steam=[(6, 12, -3.0, 14, 1.0), (61, 13, -2.0, 14, 0.9)], drip=(57, 33, 49), crumb=(41, 48, 55),
        table=(19, 42, 42, 45, 54), warm=[(37, 37, 7, 5.5, 6.0)], cap=20, turned=34, food=[(21, 44, BOWL), (35, 44, BOWL)], dog=(23, 55), seat=(43, 56), bench=(43, 50, 53), legs=[24, 27, 34, 37], behind=(22, 39), pale=(31, 52, 11, 4.2, 6.8)),
    False: dict(
        view=dict(x=0.0, back=24.0, up=9.0, tilt=math.radians(20.6), scale=6.6, col=31.5, row=55.0),
        carts=[('hut', 0.1, 5.9, 0), ('caravan', -3.45, 2.2, 30), ('box', 3.6, 2.1, -32)], yard=7.4,
        sky=[(0, 1.4), (12, 2.2), (25, 3.0), (34, 5.0), (44, 5.6)], halo=1.0,
        roofs=[([(11, 44), (11, 35), (15, 31), (20, 35), (20, 44)], 2.5), ([(42, 44), (42, 36), (54, 36), (54, 44)], 2.5)],
        firs=[dict(line=[(0, 44), (64, 44)], tall=[(0, 30), (8, 22), (14, 13), (50, 12), (56, 20), (64, 29)], step=1.6, seed=4, gap=3.2)],
        strings=[((-2, 25), (32, 27), 4.0, 5), ((32, 27), (66, 24), 4.5, 5)],
        inside=[(COOK[1:], 28, 36), (['MM', 'mm'], 33, 36), (['.M.', 'MMM', 'mmm'], 6, 42), (['M.M', 'd.M', '..d'], 10, 39), (['av'], 12, 41)], film=21, clear=(20, 48, 46, 62), puddles=[{56: (54, 60), 57: (52, 62), 58: (53, 63), 59: (56, 61)}, {60: (9, 18), 61: (6, 20), 62: (11, 24)}],
        glints=[(13, 60)], steam=[(6, 27, -2.0, 16, 0.75), (59, 28, 1.6, 16, 0.75)], drip=(56, 43, 57), crumb=(40, 56, 60),
        table=(22, 41, 52, 54, 60), warm=[(32, 50, 18, 6.5, 7.4)], cap=22, turned=35, food=[(24, 53, ['.a.', 'www']), (36, 53, ['.v.', 'www'])], dog=(27, 60), seat=(42, 61), bench=(42, 47, 59), legs=[22, 26, 36, 39], behind=(23, 40), pale=(32, 58.2, 9, 3.2, 7.8)),
}


def light_on(Y, x, y):
    """How much of the hatches' light falls on the ground at (x, y), 0..1."""
    e = np.zeros_like(x)
    for at, out, _ in Y.hatches:
        dx, dy = x - at[0], y - at[1]
        far = np.sqrt(dx ** 2 + dy ** 2 + at[2] ** 2)
        ahead = np.clip((dx * out[0] + dy * out[1]) / far, 0, 1)
        e = e + 2.6 * ahead * at[2] / far ** 2.1
    return np.clip(e, 0, 1.4)


# ---- drawn by hand

def far_firs(T, line, tall, step, seed, gap=3.2, ramp='or_fir'):
    """A rank of firs along a ground line (column, row): one dark mass of overlapping narrow crowns, unlike in height and spacing, each with a 1 px tip."""
    rnd = np.random.RandomState(seed)
    x, end = line[0][0] - 1.0, line[-1][0]
    while x <= end:
        h = float(np.interp(x, *zip(*tall))) * rnd.uniform(0.72, 1.12)
        foot = float(np.interp(x, *zip(*line)))
        d = YY - round(foot - h)
        half = 0.35 + 0.24 * d + 0.9 * (_hash(XX > x, YY // 2, seed + round(x)) - 0.4)
        on = (d >= 0) & (YY <= foot) & (np.abs(XX - round(x)) <= np.where(d < 2, 0, half))
        s = step + 0.9 * (d < 2) + 0.9 * (XX > round(x)) - 0.05 * d + 0.8 * (_hash(XX, YY // 2, seed) - 0.5)
        T.put(on, ramp, whole(np.clip(s, 0.4, 5)))
        x += gap * rnd.uniform(0.6, 1.4)


# the people, lit by the hatches round them: s skin, e eyes, h hair, g knit cap and G its band, b r y rain jackets with B R Y their shade, j trousers, k boots
INK = dict(l=('or_pod_skin_a', 2.6), p=('or_pod_cream', 6.6), e=('or_pod_dark', 0.6), g=('or_steel', 6.0), G=('or_steel', 3.6), h=('or_pod_dark', 1.4), H=('or_wood', 3.6), b=('or_pod_blue', 5.6), B=('or_pod_blue', 3.0),
           r=('or_pod_rasp', 6.0), R=('or_pod_rasp', 3.6), y=('or_pod_butter', 7.0), Y=('or_pod_butter', 4.6), j=('or_pod_blue', 2.4), J=('or_pod_blue', 1.2), k=('or_pod_dark', 1.0),
           s=('or_pod_skin_a', 6.6), S=('or_pod_skin_a', 4.6), u=('or_pod_skin_b', 6.2), U=('or_pod_skin_b', 4.4), w=('or_pod_cream', 8.6), o=('or_wood', 6.0))
# the one in the knit cap looks down at the food; the other turns to the cap's wearer
# the one in the knit cap looks down at the food with lowered lids (l); the other turns to the cap's wearer
CAP = {True: ['..pp...', '.gggg..', 'gggggg.', 'gggggg.', 'GGGGGG.', '.sssssS', '.slsslS', '..ssSS.', '.bbBbb.', 'bbbBbbB', 'bbbBbbB'],
       False: ['.pp...', 'gggg..', 'ggggg.', 'GGGGG.', '.ssssS', '.slslS', '..sSS.', 'bbBbbB', 'bbBbbB']}
TURNED = {True: ['..hhhh.', '.uhhhhh', '.eueuhh', 'uuuuuhh', '..uUU..', '.rRrrr.', 'rrRrrrR', 'rrRrrrR'],
          False: ['.hhhh.', 'hhhhhh', 'uuuhhh', 'eueuhh', '.uuUh.', 'rRrrrR', 'rRrrrR']}
# the one at the table's end, from the side, facing left: her arm in three poses
SEATED = {True: ['..HHHH.', '.HHHHHH', '.sssHHH', '.sesHHH', '.ssssHH', '..sSyY.', '..yyyyY', '..yyyyY', '..yyyyY', '..yyyYY', '.jjjjYY', 'jjjjjj.', 'jJ.....', 'jJ.....', 'kk.....'],
          False: ['.HHH.', '.sHHH', '.ssHH', '..yyY', '.yyyY', '..yyY', 'jjjjY', 'jJ...', 'kk...']}
ARM = {True: {'rest': [(0, 8, 'Y'), (1, 8, 'Y'), (2, 8, 'Y'), (-1, 8, 's'), (3, 7, 'Y')],
              'mid': [(2, 8, 'Y'), (1, 7, 'Y'), (0, 7, 'Y'), (-1, 6, 's'), (3, 7, 'Y'), (-2, 5, 'o'), (-1, 5, 'w')],
              'bite': [(2, 8, 'Y'), (1, 8, 'Y'), (0, 7, 'Y'), (0, 6, 's'), (3, 7, 'Y'), (-1, 5, 'o'), (0, 5, 'w')]},
       False: {'rest': [(0, 5, 'Y'), (1, 5, 'Y'), (-1, 5, 's')], 'mid': [(1, 5, 'Y'), (0, 4, 'Y'), (-1, 3, 's'), (-2, 2, 'o')], 'bite': [(1, 5, 'Y'), (0, 4, 'Y'), (0, 3, 's'), (-1, 2, 'o')]}}
# the dog, facing right: k black coat, K its lit edge, t tan face, e eye, w white muzzle, chest and paws, n nose
DOG_INK = dict(k=('or_pod_dog', 0.8), K=('or_pod_dog', 3.4), t=('or_pod_dog', 7.4), T=('or_pod_dog', 5.4), e=('or_pod_dog', 0.2), w=('or_pod_cream', 9.4), n=('or_pod_dog', 0.2), N=('or_pod_dog', 0.2), p=('or_pod_cream', 5.5), W=('or_pod_cream', 7.4))
DOG = {True: {'lie': ['.........kkkk...', '........kkkttt..', '.KKKKKk.kkktett.', 'KkkkkkkkkkkttwwwN', 'kkkkkkkkkkkktwwww', 'kkkkkkkkww.ppppp.', 'kkkkkk.wwwppppppp'],
              'up': ['.........kkkk...', '........kkkttt..', '........kkktett.', '........kkkttwwwN', '.KKKKK..kkkkWwww.', 'KkkkkkkkkkkWWW...', 'kkkkkkkkkkWWW....', 'kkkkkkkkkkpWW....',
                     'kkkkkk.kkkpwww...'],
              'eat': ['.KKKKK............', 'Kkkkkkkk..kkkk....', 'kkkkkkkkkkkkttt...', 'kkkkkkkkkkkktett..', 'kkkkkkkkkwwkttwwwN', 'kkkkkk.wwwwwwtwwww']},
       False: {'lie': ['.......kkk..', '.KKKK.kkTeT.', 'KkkkkkkkTwwn', 'kkkkkkkkkTww', 'kkkk.wwppppp'],
               'up': ['.......kkk..', '......kkTeT.', '......kkTwwn', '.KKKK.kkww..', 'Kkkkkkkkww..', 'kkkk.kwwwww.'],
               'eat': ['.KKKK.......', 'Kkkkkk.kkk..', 'kkkkkkkkTeT.', 'kkkk.wwwTwwn']}}
TAIL = {True: {'down': [(-1, 0, 'k'), (-2, 0, 'k'), (-3, 0, 'W')], 'level': [(-1, -1, 'k'), (-2, -2, 'k'), (-3, -2, 'W')], 'high': [(-1, -2, 'k'), (-2, -3, 'k'), (-2, -4, 'W')]},
        False: {'down': [(-1, 0, 'k'), (-2, 0, 'W')], 'level': [(-1, -1, 'k'), (-2, -1, 'W')], 'high': [(-1, -1, 'k'), (-1, -2, 'W')]}}


# the legs of the two behind the table, from the left: the ramp and step of the trousers, then of the shoe. Each leg has its own tone
TROUSERS = [(('or_pod_blue', 3.0), ('or_steel', 6.0)), (('or_pod_blue', 2.0), ('or_steel', 5.0)),
            (('or_steel', 3.0), ('or_pod_dark', 1.0)), (('or_steel', 4.5), ('or_pod_dark', 2.5))]


def table(T, P, art):
    """The long table: pale wet boards seen from above, a dark edge, and splayed legs that never cross. Behind them the far bench and, over
    its edge, the legs of the two who sit on it: a knee in the light, a shin, a shoe on the ground."""
    x0, x1, top, edge, foot = P['table']
    for y in range(top, edge):
        far = edge - 1 - y
        T.put((YY == y) & (XX >= x0 + far) & (XX <= x1 - far), 'or_wood', 7.0 - 0.8 * (far % 2))
    T.put((YY == edge) & (XX >= x0) & (XX <= x1), 'or_wood', 4.0)
    T.put((YY == edge + 2) & (XX >= P['behind'][0]) & (XX <= P['behind'][1]), 'or_wood', 3.6)      # the far bench, in the table's shade
    knee, sole = edge + (2 if art else 1), edge + (5 if art else 4)
    for x, ((cloth, step), shoe) in zip(P['legs'], TROUSERS):
        for y in range(edge + 1, sole + 1):
            for i in (0, 1):
                T.dot(x + i, y, *(shoe if y == sole else (cloth, step + (y <= knee))))
    for x, dx in ((x0 + 3, -2), (x1 - 3, 2)):
        for y in range(edge + 1, foot + 1):
            t = (y - edge - 1) / (foot - edge - 1)
            for i in range(2 if art else 1):
                T.dot(x + dx * t + i, y, 'or_wood', 3.0 if i == 0 else 2.0)


def strings(P):
    """The lights overhead: [(wire points, bulbs)], each a slack curve between two hand-set ends."""
    out = []
    for (x0, y0), (x1, y1), sag, n in P['strings']:
        wire, bulbs = [], []
        for i in range(12 * (n + 1) + 1):
            t = i / (12 * (n + 1))
            q = int(round(x0 + (x1 - x0) * t)), int(round(y0 + (y1 - y0) * t + 4 * sag * t * (1 - t)))
            if not wire or q != wire[-1]:
                if len(wire) > 1 and max(abs(q[0] - wire[-2][0]), abs(q[1] - wire[-2][1])) == 1:
                    wire.pop()                                # no corners in a line one pixel wide
                wire.append(q)
            if i % 12 == 0 and 0 < i < 12 * (n + 1):
                bulbs.append(q)
        out.append((wire, bulbs))
    return out


_STILL = {}


def still(art):
    if art in _STILL:
        return _STILL[art]
    P = PLAN[art]
    Y = Yard(P['view'])
    for c in P['carts']:
        cart(Y, *c)
    T = Tones()
    near = np.full((N, N), 99.0)
    lines = strings(P)
    for _, bulbs in lines:
        for x, y in bulbs:
            near = np.minimum(near, np.hypot(XX - x, YY - y - 0.5))
    T.put(YY < N, 'or_dusk', whole(np.interp(YY, *zip(*P['sky'])) + P['halo'] * np.exp(-(near / 2.8) ** 2), 4))
    for pts, step in P['roofs']:
        on = poly(pts)
        T.put(on, 'or_pod_dark', step)
        T.put(on & ~np.roll(on, 1, 0), 'or_pod_dark', step + 1.5)
    for q in P['firs']:
        far_firs(T, **q)
    sub = (np.arange(RAYS) + 0.5) / RAYS - 0.5
    col = XX[..., None, None] + sub[None, None, None, :]
    row = YY[..., None, None] + sub[None, None, :, None]
    col, row = (np.broadcast_to(a, (N, N, RAYS, RAYS)).reshape(N, N, -1) for a in (col, row))
    d = Y.rays(col, row)
    seen = Y.trace(Y.eye, d)
    down = d[..., 2] < -1e-6
    t = np.where(down, -Y.eye[2] / np.where(down, d[..., 2], -1), 0)
    g = Y.eye + t[..., None] * d
    ground = down & (g[..., 1] < P['yard'])
    seen = np.where((seen < 0) & ground, 9000, seen)
    code = most(seen)
    mid = RAYS * RAYS // 2
    gx, gy = g[..., mid, 0], g[..., mid, 1]
    wet = code == 9000
    e = light_on(Y, gx, gy)
    s = 1.8 + 6.6 * np.clip(e, 0, 1.15) ** 0.8 + 0.5 * (vn(XX * 0.4, YY, 2.0, 4) - 0.5)
    x, y, rx, ry, glow = P['pale']                                  # the hut's light comes through under the table, behind the dog
    s = np.maximum(s, glow - 4.0 * np.clip(np.hypot((XX - x) / rx, (YY - y) / ry) - 0.75, 0, 2))
    for a, b, ra, rb, glow in P['warm']:                      # lamplit paving behind the heads
        s = np.maximum(s, glow - 4.0 * np.clip(np.hypot((XX - a) / ra, (YY - b) / rb) - 0.75, 0, 2))
    T.put(wet, 'or_pod_wet', whole(np.clip(s, 0, 9.2), 1))
    # what the wet ground gives back: each cart's own colour, dark and soft, then its light in broken level dashes
    up = d * np.array([1, 1, -1.0])
    back = most(np.where(seen == 9000, Y.trace(g + np.array([0, 0, 1e-3]), up), -1))
    film = vn(XX * 0.22, YY, 1.05, P['film'])
    x0, x1, r0, r1 = P['clear']                               # plain paving round the table
    free = wet & (back >= 0) & ~((XX >= x0) & (XX <= x1) & (YY >= r0) & (YY <= r1))
    tone = np.full((N, N), -1.0)
    for c in np.unique(back[free]):
        name, v = Y.names[int(c // 100)], (c % 100) / 10
        at = free & (back == c)
        at = at & (np.roll(at, 1, 1) | np.roll(at, -1, 1))
        if name in ('or_lamp', 'or_pod_cream') and v > 5:
            on = at & (film > 0.42) & (YY % 2 == np.floor(XX / 7 + YY / 5) % 2)
            on &= np.roll(on, 1, 1) | np.roll(on, -1, 1)          # no lone sparks
            T.put(on, 'or_lamp', 6.6 if name == 'or_lamp' else 7.4)
        elif name in ('or_pod_rasp', 'or_pod_blue', 'or_pod_butter', 'or_rose') and v > 3.2:
            on = at & (film > 0.36) & (YY % 2 != np.floor(XX / 7 + YY / 5) % 2)
            on &= np.roll(on, 1, 1) | np.roll(on, -1, 1)
            T.put(on, 'or_pod_rasp' if name == 'or_rose' else name, whole(1.0 + 0.34 * v, 1))
    for q in P['puddles']:
        on = puddle(q) & wet
        T.put(on, 'or_dusk', whole(3.2 + 1.3 * (YY - min(q)) / (max(q) - min(q) + 1), 4))
        T.put(on & ~np.roll(on, -1, 0) & (vn(XX, YY, 3.0, 7) > 0.42), 'or_dusk', 6.0)
        T.put(~on & np.roll(on, -1, 0) & wet & (vn(XX, YY, 3.0, 8) > 0.45), 'or_pod_wet', 2.0)
    for x, y in P['glints']:
        T.dot(x, y, 'or_lamp', 9.0)
        T.dot(x, y + 1, 'or_lamp', 6.8)
    for c in np.unique(code):
        if 0 <= c < 9000:
            T.put(code == c, Y.names[int(c // 100)], (c % 100) / 10)
    for rows, x, foot in P['inside']:
        T.sprite(rows, x, foot, dict(INK, a=('or_rose', 5.0), v=('or_fir', 5.6), d=('or_lamp', 4.0), m=('or_steel', 3.0), M=('or_steel', 5.5)))
    _STILL[art] = T, Y, wet, lines
    return _STILL[art]


def puddle(q):
    """A puddle laid by hand: {row: (first column, last column)}."""
    on = np.zeros((N, N), bool)
    for y, (a, b) in q.items():
        on |= (YY == y) & (XX >= a) & (XX <= b)
    return on


def poly(pts):
    """The pixels whose middles lie inside a polygon of (x, row) corners."""
    on = np.zeros((N, N), bool)
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi > YY) != (yj > YY)) & (XX < (xj - xi) * (YY - yi) / (yj - yi) + xi)
        j = i
    return on


def act(p):
    """Who does what at pose p: the eater's arm, the dog's pose, its tail."""
    arm = 'mid' if p in (5, 6, 12, 13) else 'bite' if 7 <= p <= 11 else 'rest'
    dog = 'up' if p in (12, 13, 14, 15, 18, 19, 20, 21) else 'eat' if p in (16, 17) else 'lie'
    tail = 'down' if not 13 <= p <= 21 else 'high' if (p - 13) // 2 % 2 == 0 else 'level'
    return arm, dog, tail


def steam(P, p, art):
    """The steam off two carts at pose p, its thickness 0..1 in tenths: from each vent (column, row, drift, rows it climbs, size) eight soft puffs a loop
    rise one into the next, spread and thin to nothing."""
    amount = np.zeros((N, N))
    for v, (x0, y0, drift, climb, size) in enumerate(P['steam']):
        for i in range(8):
            t = ((p - 4 * i - 2 * v) % BEATS) / 21
            if t >= 1:
                continue
            x, y = x0 + drift * t ** 1.4 + 1.1 * math.sin(5 * t + math.pi * (i % 4) / 2) * t, y0 - climb * t
            rad = size * (1.5 + (2.2 + 0.7 * (i % 2)) * t)
            wob = 1 + 0.9 * (vn(XX - x + 30, YY - y + 30, 2.6, 5 + i) - 0.5)
            far = np.hypot((XX - x) / (1.05 * rad * wob), (YY - y) / (1.2 * rad * wob))
            amount = np.maximum(amount, np.clip(1.5 * (1 - far), 0, 1) * min(1, 8 * t) * (1 - t) ** 0.6)
    if not art:
        amount = amount * ((XX < 9) | (XX > 55) | (YY > 28))
    return whole(np.clip(0.95 * amount, 0, 0.84), 10)


# the ring by hand, always open, so that it is never a letter or a plus
RINGS = [['aa'], ['.aaa.', 'a...a', '.aa..'], ['..aaaa.', '.a....a', 'a......', '.a....a', '...aaa.'], ['...aaaa..', '.aa....a.', 'a.......a', '.a.......', '...aaaa..'],
         ['...aaa...', '.a......a', '.........', 'a......a.', '...aaa...']]


def water_drop(P, p):
    """One drop off the awning and its ring: [(x, row, step of or_mist)]. The ring is two open arcs of a flattened circle that widens and fades."""
    x, top, pool = P['drip']
    if 23 <= p <= 25:
        y = top + (pool - top) * ((p - 22) / 3) ** 2 * 0.9
        return [(x, round(y) - 1, 6.0), (x, round(y), 9.0)]
    if 26 <= p <= 30:
        rows = RINGS[p - 26]
        return [(x - len(rows[0]) // 2 + i, pool - len(rows) // 2 + j, 7.0 - 0.8 * (p - 26)) for j, row in enumerate(rows) for i, ch in enumerate(row) if ch == 'a']
    return []


def frame_at(p, art):
    P = PLAN[art]
    S, Y, wet, lines = still(art)
    T = S.copy()
    arm, dog, tail = act(p)
    x, foot = P['dog']
    x0, x1, top, edge, _ = P['table']
    for rows, at in ((CAP[art], P['cap']), (TURNED[art], P['turned'])):
        T.sprite(rows, at, top if art else top - 1, INK)
    # the far legs of the table stand behind the dog
    table(T, P, art)
    for x2, y2, rows in P['food']:
        T.sprite(rows, x2, y2, dict(INK, o=('or_wood', 6.0), v=('or_fir', 6.0), a=('or_lamp', 6.0)))
    for dx, dy, ch in TAIL[art][tail]:
        T.dot(x + dx, foot + dy, *DOG_INK[ch])
    if 11 <= p <= 15:                                         # the crumb
        cx, cy, floor = P['crumb']
        T.dot(cx, min(floor, cy + (floor - cy) * ((p - 10) / 3) ** 2), 'or_pod_cream', 9.4)
    T.sprite(DOG[art][dog], x, foot, DOG_INK)
    # the end bench, and the one who sits on it
    sx, sfoot = P['seat']
    rows = SEATED[art]
    bx0, bx1, by = P['bench']
    T.put((YY == by) & (XX >= bx0) & (XX <= bx1), 'or_wood', 6.5)
    T.put((YY == by + 1) & (XX >= bx0) & (XX <= bx1), 'or_wood', 3.0)
    for bx in (bx1 - 1,) + ((bx0 + 2,) if art else ()):
        T.put((XX == bx) & (YY > by + 1) & (YY <= sfoot), 'or_wood', 2.5)
    T.sprite(rows, sx, sfoot, INK)
    for dx, dy, ch in ARM[art][arm]:
        T.dot(sx + dx, sfoot - len(rows) + 1 + dy, *INK[ch])
    im = np.zeros((N, N, 3))
    T.lay(im)
    a = steam(P, p, art)[..., None]
    im = im * (1 - a) + colours('or_mist', 4.6 + 3.4 * a[..., 0]) * a
    for a, b, st in water_drop(P, p):
        if 0 <= a < N and 0 <= b < N:
            im[b, a] = colours('or_mist', np.array(st))
    for wire, bulbs in lines:
        for a, b in wire:
            if 0 <= a < N and 0 <= b < N:
                im[b, a] = colours('or_pod_dark', np.array(1.2))
        for a, b in bulbs:
            for j, st in ((0, 7.2), (1, 9.4)):
                if 0 <= a < N and 0 <= b + j < N:
                    im[b + j, a] = colours('or_lamp', np.array(st))
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'evening')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('or_dusk', i / 10))) for t in TEXT_DARK for i in range(round(SKY_SAFE * 10) + 1)) >= 4.6
    skies = {'dusk': [(y, pk.shade('or_dusk', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_DARK, skies=skies)
    pk.finish(problems, code)
