"""hot-dog-stand: at a stand on a snowy night the poppy-seed bun fills up with everything there is, then a red bottle comes out and everybody freezes; Illinois, on a 64x64 LED panel.

The picture. We stand at the counter under the stand's awning. Large and close on a sheet of paper lies the hot dog: poppy-seed bun, sausage, mustard, chopped onion, bright green relish, tomato wedges, a pickle spear, two small peppers. Behind the steel counter, to the right of the corner post, the server in the warm hatch; to the left of it a guest in a mustard knitted hat with a cream band and bobble and a lilac coat, and behind the guest the street: low houses under snow, a lamp, slow flakes on a deep blue sky.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The hot dog has everything on it and steams. Up from behind the counter comes a red bottle, turns over and hangs above it. The guest's mitten shoots across and covers the bun, and for six poses nobody moves but the snow. Then the server grins and the bottle goes back unopened. The server folds the paper up; the guest passes the wrapped one along the counter to a friend's teal mitten, and it slides out at the left. The next sheet comes in at the right with an empty bun, and on it go sausage and mustard, relish and onion, tomato, pickle and peppers, with a nod from the guest each time.

How the loop closes. Every topping is put on by a hand in view and stays; the full one leaves in view, the empty one comes in view and is full again in pose 31, two poses before the bottle. The bottle never gives a drop. Flakes fall 32 or 64 rows in a loop and lie where they lay; the steam climbs by whole repeats.

The face. The awning, plain in two close dark tones with snow along its top, lies behind the clock and date; nothing changes above row 28. The food is 0.8 of the art's size, the heads 9 and 11 rows instead of 13 and 17.

Facts, from Wikipedia ("Chicago-style hot dog"). A poppy-seed bun, yellow mustard, chopped white onion, bright green relish, a dill pickle spear, tomato slices or wedges, pickled sport peppers and celery salt; mostly steamed or simmered; many vendors refuse ketchup.

Sizes. The bun is 47 px long in the art and 37 on the face; at 0.16 m that is 290 and 230 px to the metre. The heads, 13 and 9 rows without a hat at 0.22 m, are 59 and 41 px to the metre: they stand five times as far from us as the food. Hands and mittens grow as they come forward, 5 px wide on the counter's far edge, 9 and 18 px over the bun (the friend's 11 and 12): a true hand would be 26 there, so that they hide less.

Where it departs from them. The celery salt is left out: at this size it is noise. The sausage is laid in with its mustard already on, and onion comes with the relish. The bottle, the jars and the stand carry no name, label, price or sign.

Made here: `dog` (a bun, its toppings one by one, and the paper folded over it), `sheet`, `stand`, `mitten`, `bottle`, `arm` with hands in three sizes; heads after the bakers of Pretzel Twist and the pair of Deep Dish, steam after Cheesesteak.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'hot-dog-stand'
FRAMES, SPEED = 48, 200
META = {"title": "Everything On It", "category": "creative",
        "description": "At a hot dog stand on a snowy night the poppy-seed bun fills up: tomato, pickle, peppers, bright green relish. Then a red bottle comes out and everybody freezes. "
                       "#hotdog #winter #pixelart"}
# the light text pair, for the dark awning behind the clock
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new for this design
    'il_sausage': pk.make_ramp(['#3A1420', '#6E2A26', '#A84E34', '#D07E52', '#EEB284', '#FFE2C0']),   # the sausage: brown red, warm lights
    'il_awning': pk.make_ramp(['#1C1026', '#38182E', '#5C2630', '#8A4034', '#C07850', '#F0C898']),   # the stand's awning: wine to rust, dark
    'il_hatch': pk.make_ramp(['#2A1630', '#5A2E30', '#94522E', '#CC8A44', '#F2C474', '#FFECC0']),   # the wall inside the stand in lamplight: plum brown to amber
    'il_counter': pk.make_ramp(['#242C44', '#46526A', '#6E7C8C', '#98A2A6', '#C4C6BC', '#F2ECD8']),   # the steel counter, warm light on blue grey
    'il_paper': pk.make_ramp(['#6A5C70', '#948694', '#B8AAA4', '#D8CAB4', '#F0E4C8', '#FFF8E6']),   # waxed paper in lamplight
    'il_pickle': pk.make_ramp(['#16280E', '#36501A', '#647C2A', '#96A848', '#C8D080', '#F0F0C0']),   # a pickle spear: olive skin, pale flesh
    'il_crumb': pk.make_ramp(['#5A3C38', '#946C50', '#C49A70', '#E4C496', '#F6E2BC', '#FFF8E4']),   # the bun's soft inside
    # ---- from the opener of Illinois, unchanged
    'il_tomato': pk.make_ramp(['#4A1018', '#8C2018', '#C83A1E', '#E8602C', '#F69660', '#FFD0A4']),
    'il_relish': pk.make_ramp(['#0C4A1C', '#1A7A24', '#3CA82C', '#74CC3C', '#B2E46C', '#E8F8B8']),
    'il_bluehour': pk.make_ramp(['#0E1C4E', '#1C3678', '#325E9E', '#6490B4', '#AEC0B8', '#F6DCA8']),
    'il_nightsnow': pk.make_ramp(['#101A3C', '#20305A', '#384E7C', '#5C76A0', '#92A6C2', '#D4DCE4']),
    'il_lampsnow': pk.make_ramp(['#2C2C58', '#5A4A70', '#9A6E6C', '#DA9C66', '#F8CE8A', '#FFF2CC']),
    'il_brickshade': pk.make_ramp(['#181630', '#342442', '#5A3850', '#865866', '#B48C8C', '#E4CCC0']),
    'il_shutter_black': pk.make_ramp(['#0A0C1A', '#1A1C2C', '#303442', '#545A66', '#8C9094', '#D0D0C8']),
    'il_timber': pk.make_ramp(['#1A1426', '#3A2A32', '#66483C', '#967050', '#C8A074', '#F0D6A8']),
    'il_tin': pk.make_ramp(['#1E283E', '#3E4C60', '#687884', '#98A4A8', '#CACCC2', '#F6F0DE']),
    'il_window': pk.make_ramp(['#3A1C38', '#74383A', '#BE6C36', '#EEA648', '#FFD47E', '#FFF4D2']),
    'il_lamp': pk.make_ramp(['#44243C', '#8C4838', '#D48436', '#F8BA54', '#FFE092', '#FFF9DE']),
    'il_paint_red': pk.make_ramp(['#340E2C', '#6E1A32', '#B02E34', '#DE523E', '#F6966E', '#FFDAB8']),
    'il_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
    'il_paint_blue': pk.make_ramp(['#121C4A', '#20407C', '#3A6CAE', '#6C9CC8', '#AACADC', '#ECF2E8']),
    'il_onion': pk.make_ramp(['#5A3A34', '#9C6C3C', '#D2A050', '#EEC878', '#FAE6AE', '#FFFAE2']),
    'il_roll': pk.make_ramp(['#4A2428', '#8A4C2C', '#C47E3C', '#E8AE60', '#FAD694', '#FFF2CC']),
    'il_greens': pk.make_ramp(['#0C2428', '#1A4A30', '#388040', '#74B050', '#BCD880', '#F0F8CC']),
    'il_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'il_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'il_wool': pk.make_ramp(['#2E2A3E', '#5A5058', '#8E7E74', '#BEAC94', '#E4D6BC', '#FCF6E4']),
    'il_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'il_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'il_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'il_cloth_rust': pk.make_ramp(['#30162E', '#6A2C32', '#A84E32', '#D67C48', '#F4B07C', '#FFE2BE']),
    'il_steam': pk.make_ramp(['#3A4866', '#66748E', '#98A0AE', '#C8C6C4', '#EAE2D4', '#FFFAEE']),
})
FINE = ('il_bluehour', 'il_nightsnow', 'il_lampsnow')   # quarter steps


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


def pvn(x, y, period, seed=0):
    """Smooth value noise that repeats every `period` cells in x, so that what drifts by whole periods closes its loop."""
    x0, y0 = np.floor(x), np.floor(y)
    tx, ty = x - x0, y - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    a, b = _hash(x0 % period, y0, seed), _hash((x0 + 1) % period, y0, seed)
    c, d = _hash(x0 % period, y0 + 1, seed), _hash((x0 + 1) % period, y0 + 1, seed)
    return (a + (b - a) * tx) * (1 - ty) + (c + (d - c) * tx) * ty


# ---- the plan of each version

# awning: its last row; post: the stand's corner post (columns); counter: its back edge; dog: middle column and the sausage's row; k: the food's size; server, guest: middle column and first row of the head
PLAN = {
    True: dict(awning=6, post=(33, 34), counter=36, dog=(32, 51), k=1.0, server=(49, 10), guest=(13, 8), lamp=(27, 13), street=(17, 30)),
    False: dict(awning=25, post=(31, 32), counter=44, dog=(32, 54), k=0.8, server=(47, 29), guest=(13, 28), lamp=(25, 30), street=(30, 41)),
}


def table(*runs):
    """A list of 32, one for each pose, from (first pose, value) runs."""
    out = []
    for i, (a, v) in enumerate(runs):
        out += [v] * ((runs[i + 1][0] if i + 1 < len(runs) else BEATS) - a)
    return out


# ---- the hot dog, seen from the side and a little from above. u: columns from its middle, v: rows from the sausage's own; both in the art's pixels

TOPPINGS = ('sausage', 'relish', 'tomato', 'pickle', 'pepper')               # in the order they are put on; the sausage comes with its mustard
SEEDS = [(-20, 4), (-15, 6), (-11, 4), (-2, 6), (2, 4), (5, 7), (14, 5), (19, 4), (-9, -5), (11, -5)]                # few and uneven
ONION = [(-20, -1), (-15, 1), (-9, -1), (-5, 1), (0, -2), (4, 1), (9, -1), (13, 1), (19, 0)]


def blob(u, v, a, b, ra, rb, tilt=0.0, power=2.0):
    """The points of a lens round (a, b), half axes ra and rb, turned by tilt (radians)."""
    c, s = np.cos(tilt), np.sin(tilt)
    x, y = (u - a) * c + (v - b) * s, -(u - a) * s + (v - b) * c
    return np.abs(x / ra) ** power + np.abs(y / rb) ** power <= 1.0


def dog(T, art, on, dx=0, dy=0, wrap=0):
    """The bun with what is `on` it ({topping: how much of it, 0 to 1}), moved by whole pixels; wrap: 0 lying open, 1 to 3 the paper folded up over it."""
    P = PLAN[art]
    k = P['k']
    cx, cy = P['dog'][0] + dx, P['dog'][1] + dy
    u, v = (XX - cx) / k, (YY - cy) / k
    L = 23.5
    e = np.clip(np.abs(u) / L, 0, 1)
    inside = np.abs(u) <= L
    far = inside & (v >= -6.4 + 5.0 * e ** 5) & (v <= 2.1)
    T.put(far, 'il_roll', whole(6.0 - 1.4 * e ** 4, 2))
    rim = far & ~shifted(far, 0, 1)
    T.lift(rim, 0.8)
    slit = inside & (e < 0.96) & (v >= -3.7 + 3.6 * e ** 5) & (v <= 2.1)
    T.put(slit, 'il_crumb', whole(5.2 - 1.0 * (v > -0.6) + 0.5 * (v < -2.6), 2))
    for a, b in SEEDS:
        if b < 0:
            T.dot(cx + a * k, cy + b * k, 'il_hair', 2.6)
    if 'sausage' in on:
        r = 3.1
        d = np.hypot(np.clip(np.abs(u) - (L + 0.4), 0, None), v + 0.6)
        s = d <= r
        T.put(s, 'il_sausage', whole(4.9 - 0.42 * (v + 0.6) - 0.5 * (np.abs(u) > L + 1.6), 2))
        T.put(s & (np.abs(v + 2.2) < 0.55 / k) & (np.abs(u) < L + 1), 'il_sausage', 6.6)
        m = np.abs(v + 0.8 - 1.5 * np.sin(u * 0.62)) < (1.15 if art else 1.3)
        T.put(m & (np.abs(u) < L - 1.5), 'il_paint_yellow', 6.0)
    if 'relish' in on:
        n = vn(u + 70, v * 1.3 + 50, 2.6, 31)
        done = u < -L + 2 * L * on['relish']
        g = (np.abs(u) < L - 2.5 + 1.5 * n) & (v > -0.6 - 1.6 * vn(u + 9, 0 * v, 4.0, 5)) & (v < 1.8 + 2.0 * vn(u + 40, 0 * v, 3.4, 8))
        T.put(g & done & (n > 0.18), 'il_relish', whole(4.9 + 3.0 * (n - 0.5) - 0.8 * (v > 1.6), 2))
        for a, b in ONION:
            if a > -L + 2 * L * on['relish']:
                continue
            q = (np.abs(XX - cx - round(a * k)) <= 0.5 + 0.5 * (a % 2)) & (YY == cy + round(b * k)) & (XX >= cx + round(a * k))
            T.put(q, 'il_onion', 8.4)
    if 'tomato' in on:
        for a, t, w in ((-14.5, -0.30, 5.4), (0.5, 0.16, 5.8), (14.0, -0.12, 5.2))[:int(round(3 * on['tomato']))]:
            c, z = np.cos(t), np.sin(t)
            x, y = (u - a) * c + (v + 2.4) * z, -(u - a) * z + (v + 2.4) * c
            o = (np.abs(x / w) ** 2.7 + np.abs(y / 4.6) ** 2.7 <= 1) & (y <= 0.8)
            i = (np.abs(x / (w - 1.2)) ** 2.7 + np.abs(y / 3.5) ** 2.7 <= 1) & (y <= 0.8)
            T.put(o, 'il_tomato', 4.0)
            T.put(i, 'il_tomato', 5.8)
            T.put(i & (np.abs(y + 1.2) < 1.1) & (np.abs(np.abs(x) - 2.4) < 1.05), 'il_tomato', whole(6.8 + 0.8 * (y < -1.2), 2))      # the seeds' two chambers
    near = inside & (v > 2.0 + 0.0 * e) & (v <= 9.6 - 6.0 * e ** 6)
    T.put(near & ~(T.isa('il_relish') & (v < 3.4)), 'il_roll', whole(5.6 - 0.32 * (v - 2) - 0.8 * e ** 6, 2))
    T.put(near & (v < 3.1) & ~T.isa('il_relish'), 'il_crumb', 7.0)
    T.lift(near & (np.abs(v - 4.3) < 0.6) & (np.abs(u + 4) < 13), 0.8)
    for a, b in SEEDS:
        if b > 0:
            T.dot(cx + a * k, cy + b * k, 'il_hair', 2.6)
    if 'pickle' in on:
        x = u + 3.0
        c = v - 2.4 - 0.05 * x
        p = (np.abs(x) < 15.0) & (np.abs(c) < 1.75 * np.sqrt(np.clip(1 - (np.abs(x) / 15.5) ** 6, 0, 1)))
        T.put(p, 'il_pickle', whole(np.where(c < -0.4, 7.0, np.where(c < 0.7, 5.4, 3.0)), 2))
        if art:
            T.lift(p & (np.abs(c) < 0.6) & (np.round(x) % 5 == 1), 1.4)
    if 'pepper' in on:
        for a, b, t in ((-7.0, -2.0, 0.42), (9.0, -1.6, -0.38))[:int(round(2 * on['pepper']))]:
            c, z = np.cos(t), np.sin(t)
            x, y = (u - a) * c + (v - b) * z, -(u - a) * z + (v - b) * c
            p = (np.abs(x) < 5.2) & (np.abs(y) < 1.7 - 0.13 * (x + 5.2) * 0.9)
            T.lift(shifted(p, 0, 1) & ~p, -0.8)
            T.put(p, 'il_greens', whole(5.0 + 1.6 * (y < -0.2), 2))
            T.put((x < -4.6) & (x > -7.0) & (np.abs(y) < 0.7), 'il_greens', 3.2)
    if wrap:
        top = (3.4, 0.0, -5.4)[wrap - 1]
        lip = top + 1.4 * np.clip((u - 10) / 10, 0, 1) + 0.6 * np.sin(u * 0.3)
        f = (u < L - (0 if wrap < 3 else 6) - 0.5 * (v - 2)) & (u >= -L - 3.0) & (v > lip) & (v <= 10.6 - 5.0 * np.clip(np.abs(u) / (L + 3), 0, 1) ** 6)
        T.put(f, 'il_paper', whole(5.5 - 0.15 * (v - lip) - 0.6 * (np.abs((u - 0.9 * v) % 17 - 8) < 0.8), 2))
        T.lift(f & ~shifted(f, 0, 1), 1.0)
        T.lift(f & (u < -L), -0.8)


def sheet(T, art, dx=0):
    """The sheet of paper the bun lies on, a little crumpled at its edge."""
    P = PLAN[art]
    k = P['k']
    cx, cy = P['dog'][0] + dx, P['dog'][1]
    u, v = (XX - cx) / k, (YY - cy) / k
    top, low = -8.0, 11.4
    half = 26.0 + 0.24 * (v - top)
    on = (v >= top + 0.8 * vn(u + 50, 0 * u, 7.0, 3)) & (v <= low) & (np.abs(u) <= half)
    T.put(on, 'il_paper', whole(5.2 - 0.5 * (vn(u + 90, 2 * v + 90, 8.0, 6) > 0.6) - 0.06 * np.abs(u - 4), 2))
    T.lift(on & ~shifted(on, 0, 1), 0.8)
    e = np.clip(np.abs(u) / 25.5, 0, 1)
    T.lift(on & (e < 1) & (v > 2) & (v <= 11.0 - 5.0 * e ** 6), -1.4)                    # the bun's shadow


# ---- the street

def street(T, art):
    """A snowy street at night, seen past the stand's corner."""
    P = PLAN[art]
    roof, foot = P['street']
    sill = P['counter']
    on = (XX < P['post'][0]) & (YY < sill)
    T.put(on, 'il_bluehour', whole(0.6 + 1.9 * np.clip((YY - P['awning']) / (foot - P['awning']), 0, 1), 4))
    for i, (a, up, b, lit) in enumerate(((0, 2, 5, ((1, 5),)), (6, -1, 15, ()), (16, -11 if art else -9, 23, ()), (24, -1, 32, ((29, 4),)))):
        top = roof - up
        T.put(on & box(a, top, b, foot), 'il_brickshade', whole(1.8 + 0.4 * (i % 2) + 0.4 * vn(XX / 3.0, YY / 1.5, 1.0, 9 + i), 2))
        T.put(on & box(a, top, b, top), 'il_nightsnow', 6.0)
        T.put(on & box(a + 1, top - 1, b - 1 - i % 2, top - 1), 'il_nightsnow', 5.0)
        T.lift(on & box(b, top + 1, b, foot), -0.8)
        for x, dy in lit:
            h = 4 if art else 3
            T.put(on & box(x, top + dy, x + 1, top + dy + h - 1), 'il_window', 5.4)
            T.put(on & box(x - 1, top + dy + h, x + 2, top + dy + h), 'il_nightsnow', 5.4)
    snow = on & (YY >= foot)
    lx, ly = P['lamp']
    glow = np.exp(-((XX - lx) / 7.0) ** 2 - ((YY - foot - 3) / 4.0) ** 2)
    T.put(snow, 'il_nightsnow', whole(4.6 + 0.9 * (vn(XX / 6.0, YY / 1.5, 1.0, 4) - 0.5), 4))
    T.put(snow & (YY < foot + 1), 'il_nightsnow', 6.0)
    T.put(snow & (glow > 0.45), 'il_lampsnow', whole(2.6 + 3.0 * glow, 4))
    d = np.hypot(XX - lx, YY - ly - 1)
    T.lift(on & T.isa('il_bluehour') & (d < 7), 2.0 * np.clip(1 - d / 7.0, 0, 1))
    T.put(box(lx, ly + 2, lx, foot + 1), 'il_shutter_black', 2.4)
    T.put(box(lx - 1, ly - 1, lx + 1, ly - 1), 'il_nightsnow', 7.0)
    T.put(box(lx - 1, ly, lx + 1, ly + 1), 'il_lamp', 7.6)


def flakes(p, art):
    """Snow in the air: near flakes fall two rows a pose, far ones one, so that each is back in its place after 32 poses."""
    out = []
    for i in range(24):
        close = i % 5 == 0
        x, y = float(_hash(i, 1, 90)), 64 * float(_hash(i, 2, 90))
        r = (y + 2 * p) % 64 if close else (y + p) % 32 + 32 * (i % 2)
        c = (0, 1, 2, 3, 22, 23, 30, 31)[i % 8] if art else (0, 1, 2, 3, 4, 20, 21, 29)[i % 8]
        c += np.round(0.8 * np.sin(2 * np.pi * (p / 32.0 + x)))                       # none passes close to the guest's face or the lamp
        if (art or r >= 29) and PLAN[art]['awning'] + 1 < r < PLAN[art]['street'][1] and 0 <= c < PLAN[art]['post'][0]:
            out.append((int(c), int(r), close))
    return out


# ---- the stand

def stand(T, art):
    """The lit room behind the hatch, the corner post, the awning over everybody and the steel counter."""
    P = PLAN[art]
    a, c = P['awning'], P['counter']
    x0, x1 = P['post']
    room_ = (XX > x1) & (YY < c)
    sx = P['server'][0]
    glow = np.exp(-((XX - sx - 2) / 15.0) ** 2 - ((YY - a - 5) / 16.0) ** 2)
    T.put(room_, 'il_hatch', whole(2.2 + 2.2 * glow, 2))
    y = P['server'][1] + (8 if art else 4)                                      # a shelf with jars
    for lo, hi, jars in ((57, 63, ((58, 'il_pickle', 4.6), (61, 'il_relish', 4.6))),):
        T.put(box(lo + (1 if art else 0), y, hi, y), 'il_timber', 5.0)
        for j, n, s in jars:
            T.put(box(j, y - 4, j + 1, y - 1), n, s)
            T.put(box(j, y - 5, j + 1, y - 5), 'il_tin', 7.0)
    T.put(box(x0, a, x1, c), 'il_timber', whole(5.4 - 1.6 * (XX == x1), 2))
    st = np.floor((XX + 2) / 9.0) % 2
    part = (XX + 2) % 9
    T.put(YY <= a, 'il_awning', 2.0 + st if not art else 2.6 + 1.4 * st)
    low = np.where((part < 1) | (part > 7), 1, 0)                                # scallops, lit from below
    T.put((YY <= a) & (YY > a - 1 - low), 'il_awning', 4.4 + 1.0 * st)
    T.put((YY == a) & (low > 0), 'il_awning', 0.6)
    if not art:
        d = 1.2 + 1.9 * vn(XX, 0 * XX, 7.0, 12)
        T.put(YY < d, 'il_nightsnow', whole(5.4 - 1.0 * (YY >= d - 1), 2))
    T.put(YY >= c, 'il_counter', whole(4.0 + 0.6 * (vn(XX / 14.0, YY * 1.0, 1.0, 5) > 0.62), 2))
    T.put(YY == c, 'il_counter', 7.4)
    T.put(YY == c + 1, 'il_counter', 3.4)


# ---- the two. h, H hair; s, l, S skin, lit and shaded; e eye; b brow; n nose; m mouth; d a shut lid; c, C, a hat and band; o its bobble
FRONT = {True: ['...hhhhhh...',
                '..hhHHHhhh..',
                '.hhhHhhhhhh.',
                '.hhhhhhhhhh.',
                '.hsssllsssh.',
                '.hsssllsssh.',
                'SssesllsessS',
                'SsssslnssssS',
                '.ssssssssss.',
                '.ssssllssss.',
                '.ssssssssss.',
                '..ssssssss..',
                '...ssssss...'],
         False: ['..hhhhh..',
                 '.hhHHhhh.',
                 '.hhhhhhh.',
                 '.SsslssS.',
                 'SsesnsesS',
                 'SsssssssS',
                 '.sssssss.',
                 '.sssssss.',
                 '..sssss..']}
SIDE = {True: ['.....ooo.....',
               '....ooooO....',
               '.....oOO.....',
               '...cCcCcC....',
               '..CcCcCcCcC..',
               '.cCcCcCcCcC..',
               '.aAaAaAaAaA..',
               '.aAaAaAaAaA..',
               '.hhhssssll...',
               '.hhhssssll...',
               '..hhsssesl...',
               '..hSssssslln.',
               '..hsssssssl..',
               '...sssssssl..',
               '...sssssssl..',
               '...ssssssss..',
               '....sssssl...'],
        False: ['...oo...',
                '...oO...',
                '..CcCc..',
                '.cCcCcC.',
                '.cCcCcC.',
                '.aAaAaA.',
                '.hhsssl.',
                '.hhsses.',
                '.hhssssn',
                '..hsssl.',
                '...ssss.']}
MOUTH = {(True, 'front'): {'flat': [(5, 10), (6, 10)], 'glad': [(5, 10), (6, 10), (4, 9), (7, 9)], 'grin': [(4, 10), (5, 10), (6, 10), (7, 10), (3, 9), (8, 9)], 'oops': [(5, 10), (6, 10), (5, 11), (6, 11)]},
         (False, 'front'): {'flat': [(4, 7)], 'glad': [(4, 7), (3, 6), (5, 6)], 'grin': [(3, 7), (4, 7), (5, 7), (2, 6), (6, 6)], 'oops': [(4, 7), (4, 6)]},
         (True, 'side'): {'flat': [(10, 14)], 'glad': [(10, 14), (9, 13)], 'oops': [(10, 14), (10, 13)]},
         (False, 'side'): {'flat': [(6, 10)], 'glad': [(6, 10), (5, 9)], 'oops': [(6, 10)]}}


def skin(v):
    return dict(s=('il_skin', v), l=('il_skin', v + 0.4), S=('il_skin', v - 0.8), n=('il_skin', v + 1.2), m=('il_skin', v - 1.6), q=('il_skin', v - 1.0), d=('il_skin', v - 1.8), e=('il_hair', 0.0))


INK = {'server': dict(skin(6.2), h=('il_hair', 1.4), H=('il_hair', 2.8)),
       'guest': dict(skin(3.4), h=('il_hair', 1.0), c=('il_paint_yellow', 4.4), C=('il_paint_yellow', 3.2), a=('il_wool', 7.6), A=('il_wool', 6.4), o=('il_wool', 7.6), O=('il_wool', 6.0))}
CLOTH = dict(server=('il_paint_blue', 5.6), guest=('il_cloth_plum', 6.4))


def head(T, art, who, x, y, mood='flat', eyes='open'):
    """One head: x its middle, y its top row; the server looks at us, the guest to the right."""
    kind = 'front' if who == 'server' else 'side'
    rows = [list(r) for r in (FRONT if who == 'server' else SIDE)[art]]
    if eyes == 'shut':
        rows = [['d' if c == 'e' else c for c in r] for r in rows]
    if eyes in ('left', 'low'):
        j = next(j for j, r in enumerate(rows) if 'e' in r)
        at = [i for i, c in enumerate(rows[j]) if c == 'e']
        for i in at:
            rows[j][i] = 'S' if eyes == 'low' else 's'
        for n, i in enumerate(at):
            if eyes == 'low':
                rows[j + 1][i] = 'e'
            else:                                                                 # on the small head the outer eye keeps its place, or it is lost in the hair
                rows[j][i - (1 if art or n else 0)] = 'e'
        if not art and eyes == 'left' and who == 'server':
            rows[j][3], rows[j][4] = 'n', 's'
    for q, (i, j) in enumerate(MOUTH[art, kind][mood]):                          # a smile's corners are paler than its middle
        rows[j][i] = 'q' if mood in ('glad', 'grin') and j < MOUTH[art, kind][mood][0][1] else 'm'
    w = len(rows[0])
    T.sprite([''.join(r) for r in rows], x - w // 2, y + len(rows) - 1, INK[who])


def torso(T, art, who, x, n, foot):
    """Shoulders from the row of the neck down to the counter."""
    w = (9 if art else 7) if who == 'server' else (8 if art else 6)
    name, v = CLOTH[who]
    T.put(box(x - 2, n - 1, x + 1, n), 'il_skin', INK[who]['S'][1])
    on = poly([(x - 3, n), (x + 3, n), (x + w - 1, n + 2), (x + w + 1, n + 5), (x + w + 1, foot), (x - w, foot), (x - w, n + 5), (x - w + 2, n + 2)])
    T.put(on, name, v)
    T.lift(on & ~shifted(on, 0, 1), 0.8)
    T.lift(on & (XX > x + w - 2 if who == 'server' else XX < x - w + 3), -0.8)
    if who == 'server':
        a = w - 4
        T.put(box(x - a, n + 4, x + a, foot - 1), 'il_cloth_rust', 4.6)
        T.put(box(x - a, n + 4, x + a, n + 4), 'il_cloth_rust', 5.6)
        for r in range(n + 1, n + 4):
            T.dot(x - a, r, 'il_cloth_rust', 5.0)
            T.dot(x + a, r, 'il_cloth_rust', 5.0)
    else:
        T.put(on & (YY <= n + 1) & (XX > x - 5), 'il_wool', whole(7.0 - 1.2 * (YY > n), 2))
        for r in range(n + 6, foot, 5):
            T.lift(on & (YY == r), -0.8)


def thick(a, b, ra, rb):
    """The pixels of a limb from a to b, half widths ra and rb."""
    (x0, y0), (x1, y1) = a, b
    dx, dy = x1 - x0, y1 - y0
    t = np.clip(((XX - x0) * dx + (YY - y0) * dy) / max(dx * dx + dy * dy, 1e-6), 0, 1)
    return np.hypot(XX - x0 - t * dx, YY - y0 - t * dy) <= ra + (rb - ra) * t


HAND = {3: ['..llll...',
            '.llssssl.',
            'llssssssl',
            'lssssssss',
            'sSslSslSs',
            'sSslSslSs',
            '.S.ss.sS.'],
        2: ['.lll..',
            'llsssl',
            'lsssss',
            'sSsSsS',
            '.s.sS.'],
        1: ['.lll.', 'lssss', 'sSsSs']}


BONE = {True: dict(server=12.0, guest=9.0), False: dict(server=9.0, guest=6.5)}               # half an arm, shoulder to elbow and elbow to the middle of the hand, the same in every pose


def elbow(a, b, bone, side):
    """The elbow between shoulder a and hand b, always on the outer side (side -1 for the arm on the left as we see it, 1 for the one on the right); the build stops when the hand is out of reach."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    far = np.hypot(dx, dy)
    assert far <= 2 * bone, ('out of reach', a, b, round(float(far), 1))
    out = side * np.sqrt(bone ** 2 - far ** 2 / 4) / far
    return (a[0] + b[0]) / 2 + dy * out, (a[1] + b[1]) / 2 - dx * out


def arm(T, art, who, side, x, y, size, lean=0, el=None):
    """A sleeve from the shoulder over the elbow to a hand whose middle is (x, y); the nearer to us, the larger. el: the elbow, from the shoulder, where it is not the one elbow() finds."""
    P = PLAN[art]
    cx, n = P[who][0] - lean, P[who][1] + lean + len((FRONT if who == 'server' else SIDE)[art])
    name, v = CLOTH[who]
    sh = (cx + side * (7 if art else 5.5), n + (4 if art else 3))
    rows = HAND[size]
    r = (0, 1.5, 2.1, 2.9)[size]
    given = el
    el = (sh[0] + el[0], sh[1] + el[1]) if el else elbow(sh, (x, y), BONE[art][who], side)
    k = (len(rows) / 2.0 - 0.5) / np.hypot(el[0] - x, el[1] - y)
    to = (x + (el[0] - x) * k, y + (el[1] - y) * k)
    mid = ((r + 2.2) / 2 + 0.2) * (0.88 if given else 1)
    out = np.hypot(XX - sh[0], YY - sh[1]) > 3
    for sl in (thick(sh, el, 2.4 if art else 1.8, mid), thick(el, to, mid, r)):
        T.put(sl, name, v)
        T.lift(sl & out & ~shifted(sl, 0, 1), 0.8)
        T.lift(sl & out & ~shifted(sl, 0, -1) & shifted(sl, 0, 1), -0.7)
    if given:
        T.lift(sl & ~shifted(sl, -1, 0) & (YY < el[1]), -1.4)                     # the fold between the forearm and the upper arm behind it
    T.sprite(rows, int(round(x - (len(rows[0]) - 1) / 2)), int(round(y + (len(rows) - 1) / 2)), INK[who], flip=side < 0)


MITT = {3: ['......gggggg......',
            '...gggghhhhhgg....',
            '.gghhhhhhhhhhhg...',
            'ghhhhhhhhhhhhhhg..',
            'hhhhhhhhhhhhhhhhg.',
            'hhhhhhhhhhhhhhhhhG',
            'hhhhGGGGhhhhhhhhG.',
            'GhhhhhhgGhhhhhGG..',
            '.GhhhhhhgGGGGG....',
            '...GGhhhG.........'],
        2: ['..ggggg...',
            'gghhhhhg..',
            'hhhhhhhhg.',
            'hhhhhhhhG.',
            'GhhgghhG..',
            '..hhhG....',
            '...G......'],
        4: ['....ggggg....',
            '..gghhhhhgg..',
            'gghhhhhhhhhg.',
            'hhhhhhhhhhhhg',
            'hhhhhhhhhhhhG',
            'hhGGGhhhhhhG.',
            'GhhhhgGhhGG..',
            '..GhhhG......'],
        5: ['.....ggg....',                                                         # the friend's: a round front, the thumb apart
            '....ghhhg...',
            '...ghhhG....',
            'ggghhhG.ggg.',
            'hhhhhhgghhhg',
            'hhhhhhhhhhhh',
            'hhhhhhhhhhhh',
            'hhhhhhhhhhhG',
            'hhhhhhhhhhhG',
            'GhhhhhhhhhG.',
            '.GGGGGGGGG..'],
        6: ['....ggg....',
            '...ghhG....',
            'ggghhG.ggg.',
            'hhhhhhghhhg',
            'hhhhhhhhhhh',
            'hhhhhhhhhhh',
            'hhhhhhhhhhG',
            '.GGGGGGGGG.'],
        1: ['.ggg.', 'ghhhg', 'hhhhG', '.hhG.']}


def mitten(T, art, x, y, size, name, v, sleeve, start, bone=0):
    """A mitten with its middle at (x, y), a cream cuff and the sleeve behind it, bent at the elbow when the length of its bones is given."""
    rows = MITT[size]
    w, h = len(rows[0]), len(rows)
    r = (0, 1.8, 2.8, 4.0, 3.2, 3.4, 2.6)[size]
    wrist = (x - w / 2 + (2.5 if size > 1 else 0.5), y - (h / 2 - 1.0 if size > 1 else 1.5) )
    if size > 4:                                                                  # the friend's arm lies level, along the counter
        wrist = (x - w / 2 - 0.5, y + 1.5)
    out = np.hypot(XX - start[0], YY - start[1]) > 4                              # no edge where the sleeve leaves the coat
    el = elbow(start, (x, y), bone, -1) if bone else start
    for sl in (thick(start, el, 2.6 if art else 2.0, 2.4 if art else 1.9), thick(el, wrist, (2.4 if art else 1.9) if bone else 2.6 if art else 2.0, r))[0 if bone else 1:]:
        T.put(sl, *sleeve)
        T.lift(sl & out & ~shifted(sl, 0, 1), 0.8)
        T.lift(sl & (YY > start[1] + 1) & shifted(sl, 0, 1) & ~(shifted(sl, 0, -1) & shifted(sl, 1, 0) & shifted(sl, -1, 0)), -0.9)
    start = el
    dx, dy = wrist[0] - start[0], wrist[1] - start[1]
    g = max(1.0, np.hypot(dx, dy))
    cuff = thick((wrist[0] - 1.2 * dx / g, wrist[1] - 1.2 * dy / g), (wrist[0] + 1.2 * dx / g, wrist[1] + 1.2 * dy / g), r - 0.2, r - 0.2) & (sl | shifted(sl, 1, 0))
    T.put(cuff, 'il_wool', 7.4)
    T.lift(cuff & ~shifted(cuff, 0, -1), -1.2)
    T.sprite(rows, int(round(x - (w - 1) / 2)), int(round(y + (h - 1) / 2)), dict(g=(name, v + 0.9), h=(name, v), G=(name, v - 1.0)))


BOTTLE = {True: ['..rrrrr.', '.rlrrrrd', 'rllrrrrd', 'rllrrrrd', 'rllrrrrd', 'rllrrrrd', 'rllrrrrd', 'rllrrrrd', '.rlrrrd.', '..rrrd..', '...ww...', '...ww...', '...ww...', '...w....'],
          False: ['.rrrr.', 'rlrrrd', 'rlrrrd', 'rlrrrd', 'rlrrrd', '.rrrd.', '..ww..', '..ww..', '..w...']}


def bottle(T, art, x, y, up=False, behind=99):
    """The red bottle, plain, its nozzle down (or up, on its way): its middle column and its last row."""
    rows = BOTTLE[art][::-1] if up else BOTTLE[art]
    rows = rows[:max(0, len(rows) - max(0, y - behind + 1))]                     # what is behind the counter stays hidden
    T.sprite(rows, x - len(rows[0]) // 2, min(y, behind - 1), dict(r=('il_paint_red', 5.0), l=('il_paint_red', 6.8), d=('il_paint_red', 3.6), w=('il_wool', 7.0)))


def pour(T, art, p, c):
    """The red bottle, that comes up from behind the counter and hangs over the bun, and the arm that holds it, with its elbow behind the food."""
    d, up = BOTTLES[p]
    x, y = at(art, *POUR)
    if up:
        bottle(T, art, int(round(x)), c - 1 + d, True, c)
    else:
        bottle(T, art, int(round(x)), int(round(y)) + d)
    arm(T, art, 'server', -1, x + (4 if art else 3), GRIP_Y[art].get(p, 29 if art else 42), 2 if art else 1, LEAN[p], GRIP[art])      # round its far side, so that its red front shows


# ---- the tale
ON = table((0, (1, 1, 1, 1, 1)), (19, ()), (22, (1,)), (24, (1, 0.5)), (25, (1, 1)), (26, (1, 1, 0.67)), (27, (1, 1, 1)), (28, (1, 1, 1, 1)), (30, (1, 1, 1, 1, 0.5)), (31, (1, 1, 1, 1, 1)))      # how much of each of TOPPINGS lies on the bun
WRAP = table((0, 0), (13, 1), (14, 2), (15, 3), (19, 0))
GONE = {16: -1, 17: -13, 18: -30, 19: -50}                                         # columns the wrapped one has been drawn off
NEW = {True: {19: 48, 20: 20}, False: {19: 46, 20: 15}}                                                             # columns the next bun still has to come
# the server's two hands, at the art's places: (column, row, size); None: at rest together on the counter. LEFT is on the left as we see it, and with the bottle pour() draws it
LEFT = table((0, None), (12, (30, 49, 2)), (13, (29, 49, 3)), (14, (28, 49, 3)), (15, (26, 46, 3)), (16, (32, 47, 2)), (17, (42, 43, 2)), (18, None),
             (22, (27, 45, 3)), (23, (42, 44, 2)), (24, (26, 44, 3)), (25, (42, 44, 3)), (26, None), (28, (29, 47, 3)), (29, (42, 44, 2)), (30, None))
RIGHT = table((0, None), (12, (50, 45, 2)), (13, (47, 51, 3)), (14, (46, 51, 3)), (15, (46, 46, 3)), (16, (47, 46, 2)), (17, (50, 42, 2)), (18, None),
              (19, (53, 45, 2)), (20, (52, 45, 3)), (21, (52, 43, 2)), (22, (46, 46, 3)), (23, None), (26, (38, 42, 3)), (27, (50, 43, 3)), (28, None), (30, (37, 41, 3)), (31, (47, 43, 3)))
LEFT_FACE = {12: (26.5, 53.5), 13: (26.5, 54.5), 14: (26.5, 53), 15: (27, 52), 16: (28, 51), 22: (27, 51)}     # where the face's smaller figure reaches farther, so that the upper arm slopes
GRIP = {True: (-4.6, 11.08), False: (-4, 8.05)}                                # the elbow of the arm with the bottle, from the shoulder: out and down, over the counter's edge
GRIP_Y = {True: {2: 29, 3: 28, 10: 28, 11: 30}, False: {2: 41, 3: 40.5, 10: 41, 11: 42.5}}   # and the height of its hand
LEAN = table((0, 0), (10, 1), (12, 2), (15, 1), (16, 0))                     # how far the server bends over the counter to fold the paper: columns to the left and rows down
STEP = table((0, 0), (4, 1), (5, 2), (6, 3), (11, 2), (12, 1), (13, 0))                             # and the guest leans in to cover the bun
POUR = (35, 42)                                                                    # where the red bottle's tip hangs
BOTTLES = {2: (0, True), 3: (-2, False), 10: (-3, True), 11: (3, True)} | {q: (0, False) for q in range(4, 10)}      # rows from its place, and whether it still stands upright
MITTS = table((0, None), (5, (20, 43, 2)), (6, (29, 44, 3)), (11, (20, 43, 2)), (12, None), (15, (22, 43, 2)), (16, (17, 43, 2)), (17, None))
FRIEND = {14: 6, 15: 14, 16: 13, 17: 0}                                           # the column of the friend's mitten, coming from beside the stand
STEAM = table((0, 1.0), (13, 0.5), (14, 0.0), (22, 0.5), (23, 1.0))
NOD = (23, 25, 27, 29, 31)
SERVER = table((0, ('glad', 'left')), (2, ('flat', 'low')), (4, ('flat', 'low')), (6, ('oops', 'left')), (10, ('grin', 'left')), (13, ('flat', 'low')), (16, ('glad', 'left')), (18, ('flat', 'low')), (31, ('glad', 'left')))
GUEST = table((0, 'glad'), (3, 'flat'), (4, 'oops'), (11, 'glad'), (22, 'flat'), (23, 'glad'), (24, 'flat'), (25, 'glad'), (26, 'flat'), (27, 'glad'), (28, 'flat'), (29, 'glad'), (30, 'flat'), (31, 'glad'))


def at(art, x, y):
    """A place near the food, from the art's pixels to the face's smaller counter."""
    return (x, y) if art else (32 + (x - 32) * 0.8, 54 + (y - 51) * 0.8)


def steam(im, p, x, foot, high, half, seed_, much, keep, top):
    """A soft curl of steam over (x, foot) that climbs by whole periods, so that it closes with the loop; it stays off the pixels in `keep`."""
    up = foot - YY
    n = pvn((YY + 12 * p / BEATS) / 4.0, (XX - x + 0.4 * up) / 2.4 + 20, 3, seed_)
    mid = x + 1.3 * np.sin(up / 2.6 + 2 * np.pi * p / BEATS + seed_)
    a = np.exp(-((XX - mid) / (half + 0.10 * np.clip(up, 0, 20))) ** 2) * (0.25 + 1.1 * n) * np.clip((up + 1) / 1.5, 0, 1) * np.clip((high - up) / (high * 0.6), 0, 1)
    a = np.round(np.clip(a * much, 0, 0.7) * 8) / 8
    a[(up < 0) | (YY < top) | keep] = 0
    im += (colours('il_steam', 6.5 + 0 * XX) - im) * a[..., None]


def scene(p, art):
    p %= BEATS
    P = PLAN[art]
    T = Tones()
    street(T, art)
    for x, y, close in flakes(p, art):
        T.dot(x, y, 'il_nightsnow', 9.0 if close else 7.0)
    stand(T, art)
    c = P['counter']
    sx, sy = P['server'][0] - LEAN[p], P['server'][1] + LEAN[p]
    gx, gy = P['guest'][0] + STEP[p], P['guest'][1]
    H, G = len(FRONT[art]), len(SIDE[art])
    torso(T, art, 'server', sx, sy + H, c)
    torso(T, art, 'guest', gx, gy + G, c)
    head(T, art, 'server', sx, sy, *SERVER[p])
    head(T, art, 'guest', gx, gy + (p in NOD), GUEST[p])
    cx, cy = P['dog']
    if p in NEW[art] or not 16 <= p <= 18:
        sheet(T, art, NEW[art].get(p, 0))
        if p in BOTTLES:
            pour(T, art, p, c)
        dog(T, art, dict(zip(TOPPINGS, ON[p])), NEW[art].get(p, 0), 0, WRAP[p] if p < 16 else 0)
    if p in GONE:
        dog(T, art, dict.fromkeys(TOPPINGS, 1), GONE[p], 0, 3)
    if p in FRIEND:
        x, y = at(art, FRIEND[p], 52)
        mitten(T, art, x, y, 5 if art else 6, 'il_cloth_teal', 5.0, ('il_cloth_yellow', 4.0), (-26, y + 2))
    for side, plan in ((-1, LEFT), (1, RIGHT)):
        if side < 0 and p in BOTTLES:
            continue
        if plan[p]:
            x, y = at(art, *plan[p][:2])
            if side < 0 and not art:
                x, y = LEFT_FACE.get(p, (x, y))
            arm(T, art, 'server', side, x, y, plan[p][2] - (0 if art else 1), LEAN[p])
        else:
            arm(T, art, 'server', side, sx + ((-5, 0) if art else (-3, 2))[side > 0], c + (6 if art else 3), 1, LEAN[p])
    M = MITTS[p]
    coat = CLOTH['guest']
    st = (gx + (4 if art else 3), gy + G + (4 if art else 2))
    if M:
        mitten(T, art, *at(art, *M[:2]), M[2] if art or M[2] < 3 else 4, 'il_cloth_plum', 4.6, coat, st, BONE[art]['guest'])
    else:
        mitten(T, art, gx + (10 if art else 11), c + 2, 1, 'il_cloth_plum', 4.6, coat, st, BONE[art]['guest'])
    im = np.zeros((N, N, 3))
    T.lay(im)
    k = P['k']
    busy = T.isa('il_cloth_plum', 'il_cloth_teal', 'il_paint_blue', 'il_paint_red', 'il_skin', 'il_wool', 'il_cloth_rust')
    for i, (x, h, w) in enumerate(((-9, 13, 1.7), (12, 10, 1.4))):
        if STEAM[p]:
            steam(im, p, cx + x * k, cy - 6 * k, h * (1 if art else 0.9), w, 3 + 4 * i, 0.8 * STEAM[p], busy, 0 if art else 29)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'hot dog')


if __name__ == '__main__':
    skies = {'awning': [(y, pk.shade('il_awning', 2.9)) for y in range(0, 26, 5)]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
