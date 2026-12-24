"""fresh-curds: somebody bites a warm curd, hears a squeak and looks for it everywhere, until something squeaks while nobody is chewing; Wisconsin, for Wednesday 24 January 2029, on a 64x64 LED panel.

The picture. A small cheese make room early on a winter morning. A long steel vat on legs runs off the panel at the left, full of warm curds, cream to butter, with a little whey at the front edge. A cheesemaker in a white apron, violet sleeves pushed up, draws a wooden rake through them. At the vat's near end a visitor in a raspberry hat and a yellow scarf holds a curd. Behind them a rose and gold sunrise stands in the window, the low sun lies on the vat's rims, and steam climbs before the glass.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses; even poses show one frame, odd poses two). The visitor bites (2): a squeak, two short curved lines (3-4). A look down at a lifted boot (5-7): nothing. A look at the cheesemaker, a second bite (10), the same squeak (11-12). The cheesemaker takes a curd (12-14), bites, and answers (15-16). They trade squeaks and nod in time (17-20). Both stop, mouths shut (21-22). Then something squeaks (23-24). The red ball at the vat's rim, there all along, is the bobble on a child's hat: up come two eyes, a face and two full cheeks (25-29).

How the loop closes. The child was standing on tiptoe, takes one more curd and sinks back (28-31) until only the bobble shows, as in frame 0; the cheesemaker takes the rake again (30); the visitor picks a new curd (30-31). Under the vat three pairs of boots can be counted from the first frame on.

The face. The vat's back rim lies on row 45 instead of 39 and the window is a low one between the two heads, so clock and date stand on the plain painted wall with the dark text pair; nothing changes at x 10-54 above row 28.

Facts, from written sources (University of Wisconsin-Madison, College of Agricultural and Life Sciences, "Why do fresh cheese curds squeak?"; dairy.org, "Why do cheese curds squeak?"; Wisconsin Historical Society, a photograph of curds stirred beside a tank with a rake). The squeak comes from an intact protein network held by calcium as it rubs on the teeth, and it fades within days.

Sizes. A head is 11 px for about 0.24 m, some 45 px to the metre at the back of the vat. Curds are 2 to 5 px, 3 to 9 cm: about twice too large in front, so that they can be seen as single pieces. The vat shows 63 px of a longer one, its body 7 px deep.

Where it departs from them. Heads are large for the bodies and the vat is shallow for them. Visitors in a real make room wear hairnets and coats; here a hat covers the hair. The cheesemaker works with bare forearms and no gloves. The steam is thicker than warm curds give off.

Helpers: `at_pose`, `thick`, `wall`, `window`, `pipe`, `floor`, `steam`, `vat` with `BITS` and `BED`, `head`, `limb` (a sleeve pushed up with `bare`), `body`, `squeak`, `curd`, `maker`, `guest`, `child`, `boots`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'fresh-curds'
FRAMES, SPEED = 48, 200
META = {"title": "Squeaky Curds", "category": "creative",
        "description": "Early morning in a Wisconsin cheese make room: warm curds in a long steel vat, steam in the window light. A visitor bites one and hears a squeak. Was that the boot? The cheesemaker? Then something squeaks and nobody is chewing. "
                       "#cheesecurds #wisconsin #pixelart"}
# the series' dark text pair, here on a pale green wall
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
    # ---- made for this design
    'wi_curdheap': pk.make_ramp(['#6E5250', '#B08C6C', '#DCBE8C', '#F0DCB0', '#FBF0D4', '#FFFDF0']),
    'wi_dawnglass': pk.make_ramp(['#3E4A84', '#7C7CB0', '#D494A6', '#F4B48C', '#FFDC92', '#FFF8DC']),
    'wi_maketile': pk.make_ramp(['#1C3844', '#42707A', '#7BA6A0', '#AACBBA', '#D8E8D0', '#F8FAEA']),
    'wi_quarrytile': pk.make_ramp(['#2A1420', '#5A2830', '#94483E', '#C07C64', '#E0B498', '#F8E8D4']),
    'wi_whey': pk.make_ramp(['#4C5A4C', '#86906A', '#B4B684', '#D6D4A4', '#F0EECC', '#FFFFF0']),
    # ---- from the opener of the series
    'wi_barnred': pk.make_ramp(['#2C0E24', '#641A2C', '#A82A30', '#D84C40', '#F28E74', '#FCD2BC']),
    'wi_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'wi_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'wi_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'wi_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'wi_cranberry': pk.make_ramp(['#1E0A1E', '#4A1230', '#821C3C', '#BE3448', '#E87A78', '#FCD0C4']),
    'wi_drift': pk.make_ramp(['#4A5C90', '#7288B4', '#A2B4D0', '#CED6E0', '#F0EAE0', '#FFF9EA']),
    'wi_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'wi_hillside': pk.make_ramp(['#1E2040', '#34355A', '#524E70', '#7A7086', '#AA9C9E', '#E0D2C2']),
    'wi_neonrose': pk.make_ramp(['#240A34', '#6A1458', '#C82478', '#FF5C98', '#FFA8BC', '#FFECE8']),
    'wi_paint_blue': pk.make_ramp(['#121C4A', '#20407C', '#3A6CAE', '#6C9CC8', '#AACADC', '#ECF2E8']),
    'wi_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'wi_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
    'wi_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'wi_varnish': pk.make_ramp(['#2E1626', '#6A3226', '#AE622C', '#DC9640', '#F6CC7C', '#FFF2CC']),
    'wi_vat': pk.make_ramp(['#141C2C', '#38485E', '#647A90', '#98AEBC', '#CAD8DC', '#F8FAF4']),
    'wi_whitestone': pk.make_ramp(['#5A6480', '#828A9C', '#ACAEB2', '#D0CCC2', '#EAE2D0', '#FCF6E6']),
})
# drawn in quarter steps
FINE = ('wi_curdheap', 'wi_dawnglass', 'wi_drift', 'wi_maketile', 'wi_vat',)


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


# ---- the plan of each version. b: the row the heads begin on; rim: the vat's back rim; front: its front rim; bot: its underside; foot: the soles behind it; win: the window's glass
PLAN = {True: dict(b=13, rim=39, front=50, bot=57, foot=62, win=(19, 3, 45, 27)),
        False: dict(b=28, rim=45, front=54, bot=59, foot=63, win=(19, 30, 45, 41))}


def at_pose(table, p):
    """The last entry at or before a pose."""
    return table[max(q for q in table if q <= p)]


def thick(a, b, ra, rb):
    """The pixels of a limb from a to b, half widths ra and rb."""
    (x0, y0), (x1, y1) = a, b
    dx, dy = x1 - x0, y1 - y0
    t = np.clip(((XX - x0) * dx + (YY - y0) * dy) / max(dx * dx + dy * dy, 1e-6), 0, 1)
    return np.hypot(XX - x0 - t * dx, YY - y0 - t * dy) <= ra + (rb - ra) * t


# ---- the room
def wall(T, art):
    """A painted wall in the shade beside a bright window: a little lighter toward the glass, darker toward the corners."""
    x0, y0, x1, y1 = PLAN[art]['win']
    d = np.hypot(np.maximum(np.maximum(x0 - XX, XX - x1), 0), np.maximum(np.maximum(y0 - YY, YY - y1), 0) * .8)
    side = np.clip((np.abs(XX - 32) - 22) / 10, 0, 1)
    T.put(YY >= 0, 'wi_maketile', (1.5 if art else 3.42 - 1.1 * side) + .8 * np.exp(-d / 7.0) + (.2 if art else .06) * (vn(XX, YY, 13.0, 3) - .5))


def window(T, art):
    """A winter sunrise over snowy fields. One upright bar, off the middle, and nothing across it."""
    x0, y0, x1, y1 = PLAN[art]['win']
    T.put(box(x0 - 2, y0 - 2, x1 + 2, y1 + 1), 'wi_whitestone', 5.2)
    T.put(box(x0 - 2, y0 - 2, x1 + 2, y0 - 2), 'wi_whitestone', 7.6)
    T.put(box(x0 - 1, y0 - 1, x1 + 1, y0 - 1), 'wi_whitestone', 3.6)
    T.put(box(x0 - 1, y0, x0 - 1, y1), 'wi_whitestone', 4.4)
    on = box(x0, y0, x1, y1)
    hor = y1 - (8 if art else 4)
    sun = np.hypot((XX - x0 - 7) * .8, (YY - hor) * 1.25)
    T.put(on, 'wi_dawnglass', np.clip(5.5 - (hor - YY) * (.29 if art else .42) + 3.0 * np.exp(-(sun / 5.5) ** 1.5), 1.2, 9.8))
    T.put(on & (sun < 2.1), 'wi_dawnglass', 10)
    ground = on & (YY >= hor)
    T.put(ground, 'wi_drift', 2.8 + .22 * (YY - hor) + 1.6 * np.exp(-((XX - x0 - 7) / 5.0) ** 2))
    crest = np.round(2.1 + 1.0 * np.sin((XX - x0) / 4.4 - 1.9) + .5 * np.sin((XX - x0) / 2.9)) if art else np.round(1.4 + .7 * np.sin((XX - x0) / 4.4 - 1.9))
    T.put(on & (YY <= hor) & (YY > hor - crest), 'wi_hillside', 5.0 + 1.0 * np.exp(-((XX - x0 - 7) / 5.0) ** 2))
    if art:                                                     # a drift across the field
        T.put(on & (YY > hor + 3.6 + 1.3 * np.sin((XX - x0) / 5.2)), 'wi_drift', 3.6 + .2 * (YY - hor - 4))
    bar = x0 + 17
    T.put(box(bar, y0, bar, y1), 'wi_whitestone', 4.6)
    T.put(box(x0 - 3, y1 + 1, x1 + 3, y1 + 1), 'wi_whitestone', 8.6)
    T.put(box(x0 - 3, y1 + 2, x1 + 3, y1 + 2), 'wi_whitestone', 3.0)


def pipe(T, art):
    """The milk pipe comes down the wall behind the visitor and ends out of sight behind the vat."""
    x = 61
    for i, s in enumerate((3.4, 7.4, 4.8)):
        T.put(box(x + i, 0, x + i, PLAN[art]['rim']), 'wi_vat', s)
    for y in ((6,) if art else (12,)):
        T.put(box(x - 1, y, x + 3, y + 1), 'wi_vat', 6.0)
        T.put(box(x - 1, y + 2, x + 3, y + 2), 'wi_vat', 2.6)


def floor(T, art):
    P = PLAN[art]
    on = YY > P['bot'] - 2
    T.put(on, 'wi_quarrytile', 2.8 + .5 * (YY - P['bot']) * (1 if art else .6))
    T.put(on & ((YY - P['bot']) % 3 == 0) & (vn(XX, YY, 5, 4) > .35), 'wi_quarrytile', 2.4)
    T.put(on & (YY == 63) & (vn(XX, YY, 4, 9) > .5), 'wi_quarrytile', 6.4)


# ---- steam: slow veils that rise from the curds before the window and the wall, behind the people
VEILS = [(24, 1.5, .62, 2.1), (38, 1.7, .62, 4.4), (18, 1.2, .4, 0.4)]


def steam(im, art, p):
    P = PLAN[art]
    top = 5 if art else 30
    up = P['rim'] - YY
    high = P['rim'] - top
    a = np.zeros((N, N))
    f = 2 * np.pi * p / BEATS
    for x, w, k, q in VEILS:
        mid = x + .05 * up + 2.8 * np.sin(up / 5.0 - f + q) * np.clip(up / 9.0, 0, 1)
        wide = w + .10 * np.maximum(up, 0)
        body = np.exp(-((XX - mid) / wide) ** 2) * (.72 + .28 * np.sin(up / 3.4 - 2 * f + 2 * q))
        a = np.maximum(a, k * body)
    a = a * np.clip((high - up) / (high * .7), 0, 1) * (up >= 0)
    a = np.round(a * 14) / 14
    im[:] = im * (1 - a[..., None]) + np.array([255, 246, 232.]) * a[..., None]


# ---- the vat. Curds: fingers and lumps drawn by hand at all angles, small at the back of the vat and larger in front; t lit back, m middle, d the shade under it
BITS = {0: [['.tt', 'mmd'], ['tt.', 'dmm'], ['tt', 'md'], ['.tm', 'md.']],
        1: [['.tt.', 'tmmd', '.dd.'], ['..tt', '.tmd', 'tmd.', 'dd..'], ['tt..', 'mmt.', '.dmm', '..dd'], ['.ttt.', 'mmmmd', '.ddd.'], ['.tt', 'tmm', 'mmd', 'dd.']],
        2: [['.ttt.', 'tmmmd', 'mmmmd', '.ddd.'], ['...tt', '.ttmm', 'tmmmd', 'mmdd.', 'dd...'], ['tt...', 'mmtt.', 'dmmmt', '.ddmm', '...dd'], ['.tttt.', 'tmmmmd', '.dddd.'], ['.tt.', 'tmmd', 'mmmd', 'mmd.', 'dd..'], ['.tt.', 'tmmd', '.dd.']]}


def _bed():
    """Where each curd lies, from the back to the front: column, row, the drawing, a lightness."""
    out = []
    for j, (y, size) in enumerate(((0, 0), (1.4, 0), (2.8, 1), (4.6, 1), (6.2, 2), (8.4, 2))):
        x, i, was = -3.0 + 2.6 * _hash(j, 3, 1), 0, -1
        while x < 62:
            k = int(_hash(i, j, 7) * len(BITS[size]) * .9999)
            k = (k + (k == was)) % len(BITS[size])
            was = k
            rows = BITS[size][k]
            out.append((int(round(x)), int(round(y + (.8 + .3 * size) * (_hash(i, j, 5) - .5))), rows, float((.15, .8, .4, 1.0, .0, .6, .3, .9, .5)[(i * 2 + j * 4) % 9])))
            x += len(rows[0]) - .3 + .9 * float(_hash(i, j, 11))
            i += 1
    return out


BED = _bed()


def vat(T, art, rake):
    """The long vat runs off the panel at the left; its near end is at the right. rake: the column of the rake's blade."""
    P = PLAN[art]
    r, f, b = P['rim'], P['front'], P['bot']
    inner = poly([(-2, r + 1), (57.5, r + 1), (61.5, f), (-2, f)])
    T.put(poly([(-2, r), (58.5, r), (63, f + 1), (-2, f + 1)]), 'wi_vat', 7.0)
    T.put(box(0, r, 58, r), 'wi_vat', 8.6)
    T.put(inner, 'wi_whey', 4.0 + .8 * (vn(XX, YY * 3, 5, 2) - .5))
    T.put(inner & (YY == r + 1), 'wi_vat', 3.6)
    last = f - r - 3.4
    T.put(inner & (YY > r + 1) & (YY < f - 2 - 1.3 * vn(XX, 0 * YY, 8, 21)), 'wi_curdheap', 2.2 + .5 * vn(XX, YY, 3, 6))
    for x, y, rows, h in BED:
        if y > last + .4 - 2.0 * vn(x, 0, 8, 21):
            continue
        if 1.5 < y < last - .5 and rake + 2 < x + 1.5 < rake + 5 + 1.6 * (30 - rake) and h < .85:
            continue                                            # the furrow the rake has just drawn: whey shows in it
        yy = int(round(r + 2 + max(0, y) - 1.0 * np.exp(-((x - rake - 9) / 5.0) ** 2) * (y > 1.5)))
        lit = 1.2 * np.exp(-((x - 27 - .5 * y) / 9.0) ** 2) - 1.6 + 1.7 * (h - .5)
        ink = dict(t=('wi_curdheap', 7.7 + lit), m=('wi_curdheap', 6.3 + lit), d=('wi_curdheap', 3.0 + .5 * lit))
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch != '.' and 0 <= x + i < N and yy + j < N and inner[yy + j, x + i]:
                    T.dot(x + i, yy + j, *ink[ch])
    T.put(inner & (YY == r + 1), 'wi_vat', 3.0)
    T.put(inner & (YY == f - 1) & (vn(XX, YY, 3.5, 12) > .62), 'wi_whey', 7.4)
    outside = ~poly([(-2, r + 1), (57.5, r + 1), (61.5, f), (-2, f)])
    edge = poly([(-2, r), (58.5, r), (63, f + 1), (-2, f + 1)]) & outside
    T.put(edge & (YY > r), 'wi_vat', 7.6)
    T.put(box(0, f, 62, f), 'wi_vat', 8.2)
    for x0, x1, y in ((21, 33, r), (24, 38, f)):                # the low sun on the rims
        T.put(box(x0, y, x1, y), 'wi_dawnglass', 7.6)
        T.put(box(x0 + 3, y, x1 - 4, y), 'wi_dawnglass', 8.8)
    T.put(box(0, f + 1, 63, f + 1), 'wi_vat', 5.0)
    side = box(0, f + 2, 62, b)
    y = (YY - f - 2) / max(1, b - f - 2)
    T.put(side, 'wi_vat', 2.3 + 1.6 * np.exp(-((y - .35) / .2) ** 2) + .5 * np.sin(XX / 5.0) * (y < .7))
    T.put(box(0, b, 62, b), 'wi_vat', 1.6)
    for x in (9, 32, 55):                                       # legs
        T.put(box(x, b + 1, x + 1, 63), 'wi_vat', 3.4)
        T.put(box(x, b + 1, x, 63), 'wi_vat', 5.4)
    c = 45                                                      # the drain cock with its blue lever
    T.put(box(c, b - 3, c + 3, b - 1), 'wi_vat', 6.6)
    T.put(box(c + 1, b, c + 2, b + 1), 'wi_vat', 5.4)
    T.put(box(c, b - 4, c + 5, b - 4), 'wi_paint_blue', 4.0)


# ---- people. s skin, S its shade, l lit; h hair; e eye; n nose; m mouth; c its corner; d a shut eye; b brow
def skin(v):
    return dict(s=('wi_skin', v), l=('wi_skin', v + .7), S=('wi_skin', v - .8), n=('wi_skin', v + 1.0), m=('wi_skin', v - (2.2 if v > 5.5 else 1.8)), c=('wi_skin', v - .8), d=('wi_skin', v - 1.7), e=('wi_hair', 0))


MAKER = ['...kkkkk...',
         '..kKkkkkk..',
         '.kKkkkkkkk.',
         '.KKKKKKKKK.',
         '.hhhsssss..',
         '.hhssssbbl.',
         '.hhssssssl.',
         '.hhSssssel.',
         '.hSsssssssn',
         '..ssssssss.',
         '...sssssss.',
         '...ssssssl.',
         '....sssss..',
         '....SSs....']
GUEST = ['...rrrrr...',
         '..rrRrrRr..',
         '.rrRrrRrrr.',
         '.rrRrrRrrr.',
         '.ppppppppp.',
         '.hhhsssbb..',
         '.hhssssssl.',
         '.hhsssssel.',
         '.hhSssssssn',
         '..hsssssss.',
         '...sssssss.',
         '...ssssssl.',
         '....sssss..',
         '....SSs....']
MINK = dict(skin(6.2), h=('wi_hair', 5.0), b=('wi_skin', 3.6), k=('wi_paint_blue', 7.4), K=('wi_paint_blue', 5.6))
GINK = dict(skin(3.9), h=('wi_hair', .6), b=('wi_skin', 1.9), r=('wi_cranberry', 6.6), R=('wi_cranberry', 5.4), p=('wi_neonrose', 7.0))


def head(T, rows, ink, x, y, eye='on', mood='flat', left=False):
    """A head in profile with its first row at y. Eye: on, down, wide, shut; mood: flat, glad, gape, chew, munch."""
    r = [list(q) for q in rows]
    i, j = 8, 7
    if eye == 'down':
        r[j][i], r[j + 1][i] = 'S', 'e'
    elif eye == 'shut':
        r[j][i] = r[j][i - 1] = 'd'
    elif eye == 'wide':                                         # two rows of eye, and the brow goes up, under the hat where there is no room
        r[j - 1][i] = 'e'
        r[5] = ['s' if q == 'b' else q for q in r[5]]
        if r[4][8] == 's':
            r[4][7] = r[4][8] = 'b'
    k = 10
    if mood == 'glad':
        r[k][9], r[k][8], r[k - 1][7] = 'm', 'm', 'c'
    elif mood == 'gape':
        r[k][9], r[k + 1][9], r[k][8] = 'd', 'd', 'c'
    elif mood == 'chew':
        r[k][9], r[k][6], r[k][7] = 'c', 'l', 'l'
    elif mood == 'munch':
        r[k][9], r[k + 1][9], r[k + 1][6], r[k + 1][7] = 's', 'c', 'l', 'l'
    else:
        r[k][9] = 'm'
    T.sprite([''.join(q) for q in r], x, y + len(r) - 1, ink, flip=left)


def limb(T, a, b, c, sleeve, cuff, hand, wide=2.0, bare=None):
    """An arm from shoulder a over elbow b to wrist c: sleeve, cuff and hand, each (ramp, step). bare: the skin of a forearm whose sleeve is pushed up; the cuff then sits at the elbow."""
    a, b, c = (np.array(q, float) for q in (a, b, c))
    name, v = sleeve
    d = (c - b) / max(1e-6, np.hypot(*(c - b)))
    q = c + d * 1.9
    if bare:
        low = thick(b, c, wide * .75, wide * .6)
        T.put(low, *bare)
        T.lift(low & ~shifted(low, 0, 1), .7)
        T.lift(low & ~shifted(low, 0, -1), -.9)
        on = thick(a, b, wide, wide * .95)
    else:
        on = thick(a, b, wide, wide * .9) | thick(b, c, wide * .9, wide * .75)
    T.put(on, name, v)
    T.lift(on & ~shifted(on, 0, 1), .7)
    T.lift(on & ~shifted(on, 0, -1), -.9)
    e = b + d * wide * .9 if bare else c
    T.put(thick(e - d * .5, e, wide * .85, wide * .85), *cuff)
    on = thick(q - d * .5, q + d * .5, 1.4, 1.3)
    T.put(on, *hand)
    T.lift(on & ~shifted(on, 0, 1), .7)


def body(T, pts, name, v):
    on = poly(pts)
    T.put(on, name, whole(v - .7 * (on & (~shifted(on, -1, 0) | ~shifted(on, 1, 0))) + .7 * (on & ~shifted(on, 0, 1)), 2))
    return on


def squeak(T, x, y, way, big=True):
    """A squeak: two short curved lines that spread from (x, y), to the right (way 1) or to the left (-1)."""
    ink = ('wi_paint_blue', 1.6)
    for dx, dy in ((0, -2), (1, -1), (1, 0), (0, 1)) + (((3, -3), (4, -2), (4, -1), (4, 0), (4, 1), (3, 2)) if big else ()):
        T.dot(x + way * dx, y + dy, *ink)


def curd(T, x, y, n=3):
    """A curd in the hand, n columns long: whole, bitten, or a last crumb."""
    T.sprite({3: ['ttt', 'mmd'], 2: ['tt', 'md']}[n], x, y + 1, dict(t=('wi_curdheap', 8.2), m=('wi_curdheap', 6.6), d=('wi_curdheap', 4.4)))


# ---- the tale by pose. The guest: what the hand does, eye, mood
G_AT = {0: ('hold', 'down', 'flat'), 2: ('mouth', 'down', 'gape'), 3: ('half', 'wide', 'chew'), 4: ('half', 'wide', 'munch'), 5: ('half', 'down', 'flat'), 8: ('half', 'on', 'flat'),
        10: ('mouth', 'on', 'gape'), 11: ('open', 'wide', 'chew'), 12: ('open', 'wide', 'munch'), 13: ('open', 'on', 'flat'), 16: ('open', 'on', 'glad'), 17: ('open', 'shut', 'chew'), 18: ('open', 'on', 'munch'),
        19: ('open', 'shut', 'chew'), 20: ('open', 'on', 'munch'), 21: ('open', 'on', 'glad'), 23: ('open', 'wide', 'flat'), 25: ('rest', 'down', 'flat'), 26: ('rest', 'down', 'glad'), 30: ('pick', 'down', 'glad'), 31: ('lift', 'down', 'flat')}
M_AT = {0: ('rake', 'down', 'flat'), 3: ('rake', 'on', 'flat'), 5: ('rake', 'on', 'glad'), 12: ('pick', 'down', 'glad'), 13: ('lift', 'on', 'glad'), 14: ('mouth', 'on', 'gape'), 15: ('rest', 'on', 'chew'), 16: ('rest', 'on', 'munch'),
        17: ('rest', 'on', 'munch'), 18: ('rest', 'shut', 'chew'), 19: ('rest', 'on', 'munch'), 20: ('rest', 'shut', 'chew'), 21: ('rest', 'on', 'glad'), 23: ('rest', 'wide', 'flat'), 25: ('rest', 'down', 'flat'), 26: ('rest', 'down', 'glad'), 30: ('rake', 'down', 'glad')}
RAKE = {0: 0, 1: 1, 3: 2, 5: 3, 6: 3, 7: 2, 9: 1, 11: 0, 30: 0}          # how far the rake has been pulled to the left
SQUEAKS = {3: 'g', 4: 'G', 11: 'g', 12: 'G', 15: 'm', 16: 'M', 17: 'G', 18: 'M', 19: 'G', 20: 'M', 23: 'c', 24: 'C', 27: 'C', 28: 'c'}
CHILD = {0: 0, 25: 1, 26: 2, 28: 3, 30: 1, 31: 0}          # only the bobble; the eyes over the rim; the face; a hand after a curd
VIOLET, VCUFF, BARE = ('wi_cloth_plum', 5.4), ('wi_cloth_plum', 7.0), ('wi_skin', 6.0)
COAT, CCUFF = ('wi_paint_blue', 3.0), ('wi_paint_yellow', 5.8)


def rake_at(p):
    return 30 - at_pose(RAKE, p)


def maker(T, art, p, part):
    P = PLAN[art]
    b, r = P['b'], P['rim']
    at, eye, mood = at_pose(M_AT, p)
    if part == 'body':
        body(T, [(0, b + 16.5), (4, b + 13.6), (11, b + 13.6), (15, b + 16.5), (16.5, r + 1), (-1, r + 1)], *VIOLET)
        T.put(poly([(5.5, b + 15), (13, b + 15), (15.2, b + 18), (15.8, r + 1), (3.2, r + 1), (4, b + 18)]), 'wi_cloth_white', 7.0)
        T.put(poly([(5.5, b + 15), (6.6, b + 15), (4.6, r + 1), (3.2, r + 1), (4, b + 18)]), 'wi_cloth_white', 5.0)
        T.put(box(6, b + 14, 6, b + 15) | box(11, b + 14, 11, b + 15), 'wi_cloth_white', 7.0)
        head(T, MAKER, MINK, 3, b + (p in (16, 18, 20)), eye, mood)
        return
    x = rake_at(p)
    y = r + 5
    top = (10.5 - .4 * at_pose(RAKE, p), b + 17.6)
    T.put(thick(top, (x, y), .75, .75), 'wi_varnish', 6.4)
    line = thick(top, (x, y), .75, .75)
    T.lift(line & ~shifted(line, 0, -1), -2.0)
    T.put(box(x - 3, y - 1, x + 3, y), 'wi_varnish', 4.4)
    T.put(box(x - 3, y - 1, x + 3, y - 1), 'wi_varnish', 7.4)
    for i in (-3, -1, 1, 3):
        T.dot(x + i, y + 1, 'wi_varnish', 3.0)
    dx, dy = x - top[0], y - top[1]
    one, two = (top[0] + .1 * dx, top[1] + .1 * dy), (top[0] + .5 * dx, top[1] + .5 * dy)
    hand = ('wi_skin', 6.4)
    limb(T, (3.4, b + 17), (6, b + 21 if art else b + 19.6), (one[0] - 2.4, one[1] + .6), VIOLET, VCUFF, hand, bare=BARE)
    if at == 'rake':
        limb(T, (13.4, b + 17), (15, b + 18.6), (two[0] - 1.8, two[1] - .6), VIOLET, VCUFF, hand, wide=1.8, bare=BARE)
    elif at == 'pick':
        limb(T, (13.4, b + 17), (17.4, b + 18.6), (22, r + .5), VIOLET, VCUFF, hand, wide=1.8, bare=BARE)
    elif at == 'rest':
        limb(T, (13.4, b + 17), (17, r - 3), (20, r - 1.2), VIOLET, VCUFF, hand, wide=1.8, bare=BARE)
    elif at == 'lift':
        curd(T, 20, b + 13)
        limb(T, (13.4, b + 17), (18, b + 18.4), (20.6, b + 16.2), VIOLET, VCUFF, hand, wide=1.8, bare=BARE)
    elif at == 'mouth':
        curd(T, 13, b + 10)
        limb(T, (13.4, b + 17), (18.6, b + 16.6), (17.0, b + 12.6), VIOLET, VCUFF, hand, wide=1.8, bare=BARE)


def guest(T, art, p, part):
    P = PLAN[art]
    b, r = P['b'], P['rim']
    at, eye, mood = at_pose(G_AT, p)
    if part == 'body':
        body(T, [(61, b + 16.5), (57, b + 13.8), (50, b + 13.8), (46.5, b + 16.5), (45.5, r + 1), (61, r + 1)], 'wi_paint_blue', 2.4)
        dip = 5 <= p < 8                                        # bent over to look at the boot
        head(T, GUEST, GINK, 48 - dip, b + (dip or p in (17, 19)), eye, mood, left=True)          # in the duet each one nods on their own squeak
        T.put(poly([(49.5, b + 13), (58, b + 13), (59, b + 15.6), (49, b + 16)]), 'wi_paint_yellow', 5.6)
        T.put(poly([(49.5, b + 15), (59, b + 14.7), (59, b + 15.7), (49, b + 16)]), 'wi_paint_yellow', 4.2)
        T.put(box(55, b + 16, 57, r), 'wi_paint_yellow', 5.0)
        T.put(box(57, b + 16, 57, r), 'wi_paint_yellow', 3.8)
        return
    sh, hand = (50.5, b + 18), ('wi_skin', 4.3)
    if at == 'hold':
        curd(T, 41, b + 11)
        limb(T, sh, (47, b + (20 if art else 19)), (43.6, b + 15), COAT, CCUFF, hand)
    elif at == 'mouth':
        curd(T, 46 if p < 5 else 47, b + 10, 3 if p < 5 else 2)
        limb(T, sh, (45, b + 18), (45.6, b + 14.4), COAT, CCUFF, hand)
    elif at == 'half':
        curd(T, 41, b + 15, 2)
        limb(T, sh, (47, b + 21), (43.6, b + 19), COAT, CCUFF, hand)
    elif at == 'open':
        limb(T, sh, (47, b + 21), (43.6, b + 19), COAT, CCUFF, hand)
    elif at == 'rest':
        limb(T, sh, (49.6, r - 2), (47.6, r + .2), COAT, CCUFF, hand)
    elif at == 'pick':
        limb(T, sh, (47, r - 1), (43.6, r + 1.6), COAT, CCUFF, hand)
    elif at == 'lift':
        curd(T, 41, b + 15)
        limb(T, sh, (47, b + 21), (43.6, b + 19), COAT, CCUFF, hand)


# the child between them, from the front. o bobble, g hat, w its band
KID = ['....ooo....',
       '...oOooo...',
       '...ooooo...',
       '....qqq....',
       '..ggggggg..',
       '.gGggggggg.',
       '.gGggggggg.',
       '.wwwwwwwww.',
       '.hsssssssh.',
       '.hsssssssh.',
       '.hsesssesh.',
       '.ssssnssss.',
       '.csssssssc.',
       '..sssmmss..',
       '...sssss...']
KINK = dict(skin(5.0), h=('wi_hair', 1.0), o=('wi_barnred', 5.6), O=('wi_barnred', 7.4), q=('wi_barnred', 3.6), g=('wi_cloth_teal', 5.0), G=('wi_cloth_teal', 6.8), w=('wi_paint_cream', 7.0), n=('wi_skin', 4.2))
SHOWN = {0: 3, 1: 11, 2: 15, 3: 15}


def child(T, art, p, part):
    P = PLAN[art]
    r = P['rim']
    s = at_pose(CHILD, p)
    x = 29
    if part == 'body':
        rows = [list(q) for q in KID[:SHOWN[s]]]
        if s >= 2:
            if p % 2:                                           # both cheeks full
                rows[13] = list('..ssmmsss..')
                rows[12] = list('lsssssssssl')
            else:
                rows[12] = list('.lsssssssl.')
        T.sprite([''.join(q) for q in rows], x, r - 1, KINK)
        return
    if s in (2, 3):
        T.put(box(x - 2, r - 1, x, r), 'wi_skin', 5.2)
        if s == 2:
            T.put(box(x + 10, r - 1, x + 12, r), 'wi_skin', 5.2)
        else:                                                   # an arm over the rim, after one more curd
            limb(T, (x + 10, r - 1.6), (x + 11.4, r - 1), (x + 12, r + 1.4), ('wi_cloth_teal', 4.6), ('wi_cloth_teal', 7.4), ('wi_skin', 5.2), wide=1.4)


# ---- under the vat: three pairs of boots, for whoever looks
def boots(T, art, p):
    y = PLAN[art]['foot']
    def boot(x, ink, way, up=0, high=5):
        name, v = ink
        T.put(box(x, y - high - up, x + 2, y - 1 - up), name, v)
        T.put(box(x - (way < 0) * 2, y - 1 - up, x + 2 + (way > 0) * 2, y - 1 - up), name, v)
        T.put(box(x - (way < 0) * 2, y - up, x + 2 + (way > 0) * 2, y - up), name, max(0, v - 2))
    for x in (3, 12):
        boot(x, ('wi_cloth_white', 6.0), 1)
    boot(32 + 4, ('wi_barnred', 5.0), 1)
    boot(27, ('wi_barnred', 5.0), -1)
    lift = 6 <= p < 8
    boot(59, ('wi_cloth_green', 3.6), -1)
    boot(49 + 2 * lift, ('wi_cloth_green', 3.6), -1, up=2 * lift)


def squeaks(T, art, p):
    b, r = PLAN[art]['b'], PLAN[art]['rim']
    k = SQUEAKS.get(p)
    if not k:
        return
    if k in 'gG':
        squeak(T, 46, b + 9, -1, k == 'G')
    elif k in 'mM':
        squeak(T, 15, b + 9, 1, k == 'M')
    else:
        up = at_pose(CHILD, p) >= 2
        squeak(T, 27, r - (6 if up else 3), -1, k == 'C')


def scene(p, art):
    p %= BEATS
    im = np.zeros((N, N, 3))
    T = Tones()
    wall(T, art)
    window(T, art)
    pipe(T, art)
    T.lay(im)
    steam(im, art, p)
    T = Tones()
    floor(T, art)
    boots(T, art, p)
    maker(T, art, p, 'body')
    guest(T, art, p, 'body')
    child(T, art, p, 'body')
    vat(T, art, rake_at(p))
    child(T, art, p, 'hands')
    maker(T, art, p, 'arm')
    guest(T, art, p, 'arm')
    squeaks(T, art, p)
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the make room')


if __name__ == '__main__':
    skies = {'pale green wall': [(y, pk.shade('wi_maketile', s)) for y, s in ((4, 3.4), (12, 3.4), (24, 3.8))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
