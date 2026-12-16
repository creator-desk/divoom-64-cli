"""packed-lunch, "Packed Lunch": an open lunchbox with a note tucked inside, for the Back to School series on a 64x64 LED panel.

The picture. A plain tomato-red tin lunchbox stands open on a blue check cloth in late-summer noon light from the left, seen from above and in front, its lid up behind it. Inside: a sandwich cut corner to corner, its two
halves leaning on each other so that bread, lettuce, tomato and cheese show in layers; a red apple with a stalk and a leaf; two chocolate chip cookies; and a small folded note with a heart on it.

Scale. The box is 24 cm wide, 16 cm deep and 6.5 cm high; the sandwich is 11 cm along its cut, the apple 7.5 cm, a cookie 6 cm, the note 5 cm. At the near rim the face has 2.15 pixels to a centimetre and the art version 2.34.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The note slips up out of its place, opens like a card on a bigger heart inside, waits, folds and settles back. Meanwhile the apple rolls a little and
returns, a crumb drops off the far cookie and is gone behind the near one, and leaf shade drifts over the cloth.

The face. The smooth inside of the raised lid holds the clock and the date. Nothing at x 10-54 above row 28 changes.

Helpers: Camera (a small pinhole camera, centimetres to panel), tray (an outline with rounded corners), lay_fine (shapes on a grid six times finer, each pixel given whole to one material), box, half (half a sandwich),
apple, cookie, note, cloth."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'packed-lunch'
FRAMES, SPEED = 48, 200
META = {"title": "Packed Lunch", "category": "everyday",
        "description": "An open lunchbox in the noon sun: a sandwich cut corner to corner, an apple, cookies, and a folded note that opens on a heart. #backtoschool #lunch #pixelart"}
TEXT = ('#0C2A50', '#5E0A22')         # clock in ink blue, date in deep tomato

# shadow .. full light, 11 steps (0-10)
pk.register_ramps({
    # tomato-red painted tin
    'bs_lunch_tin': pk.make_ramp(['#4A0F2E', '#8E1C34', '#CC3230', '#F0553A', '#FF8A5E', '#FFD0A8']),
    # the box's inside: aqua enamel, violet blue in shade
    'bs_lunch_aqua': pk.make_ramp(['#34488A', '#4478AA', '#5CA6B6', '#7CCCC0', '#B4E8D0', '#ECFCE8']),
    # the cloth's white and blue
    'bs_lunch_linen': pk.make_ramp(['#4A5C9C', '#8296C8', '#B8C8E4', '#DEE6F0', '#F4F4F0', '#FFFEF8']),
    'bs_lunch_blue': pk.make_ramp(['#16265E', '#244888', '#3C70B8', '#629CDA', '#98C4EC', '#D4E8F8']),
    # soft crumb, and crust
    'bs_lunch_crumb': pk.make_ramp(['#8A5444', '#C08A5E', '#E4B880', '#F8DCA6', '#FFF0CC', '#FFFCEC']),
    'bs_lunch_crust': pk.make_ramp(['#4A2028', '#84402A', '#B8682E', '#DC9444', '#F4BE70', '#FFE2A8']),
    'bs_lunch_leaf': pk.make_ramp(['#0E3A3A', '#1A6440', '#36963C', '#6CC23C', '#AEE25C', '#E6F8A0']),
    'bs_lunch_tomato': pk.make_ramp(['#5E0E28', '#A01828', '#DC2C28', '#F8563C', '#FF9470', '#FFD0B0']),
    'bs_lunch_cheese': pk.make_ramp(['#9A4A20', '#D88420', '#FAB428', '#FFD24C', '#FFE888', '#FFF8CC']),
    # a crimson apple with a gold blush
    'bs_lunch_apple': pk.make_ramp(['#3E0A30', '#7C0E34', '#B81834', '#E23A38', '#F8784C', '#FFC084']),
    'bs_lunch_cookie': pk.make_ramp(['#4E2826', '#8A4E30', '#BC7A40', '#DEA25A', '#F4C684', '#FFE6B8']),
    'bs_lunch_chip': pk.make_ramp(['#1E0C1A', '#3C1A20', '#5E2E28', '#8A5040', '#B88468', '#E0B898']),
    'bs_lunch_paper': pk.make_ramp(['#5C6498', '#98A4CC', '#CCD6EC', '#EEF2F6', '#FFFDF6', '#FFFFFF']),
    'bs_lunch_maple': pk.make_ramp(['#5A1830', '#9E2E2A', '#DC5A24', '#F68C2C', '#FFC050', '#FFEAA0']),
    # the brass catch
    'bs_lunch_brass': pk.make_ramp(['#4A2440', '#8A4A34', '#C88430', '#F0B840', '#FFE07C', '#FFF8D0']),
})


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


YY, XX = np.mgrid[0:N, 0:N].astype(float)


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour, so that shade can be laid on afterwards along each material's own ramp and never turns grey. A step of -1: nothing."""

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

    def sprite(self, rows, x0, y0, legend):
        """A hand-drawn sprite of letters, its top left at (x0, y0); legend: {letter: (ramp, step)}."""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch in legend:
                    self.dot(x0 + i, y0 + j, *legend[ch])

    def lay(self, im):
        """Colour it over im, tones in half steps."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, np.round(self.step * 2) / 2)[on]


# ---- shapes on a finer grid

S = 6                                 # samples to a pixel, across and down
FY, FX = (np.mgrid[0:N * S, 0:N * S] + 0.5) / S


def poly(pts):
    """The samples inside a polygon of (column, row) corners, pixel (0, 0) covering 0..1."""
    on = np.zeros(FX.shape, bool)
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi > FY) != (yj > FY)) & (FX < (xj - xi) * (FY - yi) / (yj - yi) + xi)
        j = i
    return on


def lay_fine(T, masks, full=0.5):
    """Lay shapes given on the fine grid, [(mask, ramp, step), ...], later ones on top. Each pixel goes whole to the material that covers most of it, or stays as it was if together they cover less than `full`."""
    lab = np.zeros((N * S, N * S), int)
    for i, (on, _, _) in enumerate(masks):
        lab[on] = i + 1
    cells = lab.reshape(N, S, N, S).transpose(0, 2, 1, 3).reshape(N, N, S * S)
    share = np.stack([(cells == i + 1).sum(-1) for i in range(len(masks))])
    best, on = share.argmax(0), share.sum(0) >= full * S * S
    for i, (_, ramp, step) in enumerate(masks):
        T.put(on & (best == i), ramp, step)


# ---- the box, in centimetres: x to the right of its middle, y away from us, z up from the table

WIDE, DEEP, HIGH, LID = 24.0, 16.0, 6.5, 2.2


class Camera:
    """A small pinhole camera in front of the box, looking down at it. tilt: degrees below level; far: cm to the middle of the near rim; scale: pixels a centimetre there; row: the row that rim's middle falls on."""

    def __init__(self, tilt, far, scale, row):
        self.s, self.c = math.sin(math.radians(tilt)), math.cos(math.radians(tilt))
        self.far, self.scale, self.row = far, scale, row

    def at(self, x, y, z):
        """(column, row) of a point in the box's centimetres."""
        y, z = y + DEEP / 2, z - HIGH
        up, away = y * self.s + z * self.c, self.far + y * self.c - z * self.s
        f = self.scale * self.far / away
        return N / 2 + x * f, self.row - up * f

    def size(self, x, y, z):
        y, z = y + DEEP / 2, z - HIGH
        return self.scale * self.far / (self.far + y * self.c - z * self.s)

    def table(self):
        """Where each sample's ray meets the table: (x, y) in centimetres."""
        u, v = (FX - N / 2) / (self.scale * self.far), (self.row - FY) / (self.scale * self.far)
        dy, dz = self.c + v * self.s, -self.s + v * self.c                     # the ray's slope, for one cm ahead
        ey, ez = -self.far * self.c - DEEP / 2, self.far * self.s + HIGH
        t = np.where(dz < -1e-3, -ez / np.minimum(dz, -1e-3), 1e4)
        return u * t, ey + dy * t


def tray(half_x, y0, y1, r, far=1.6, n=7):
    """An outline with rounded corners, as (x, y) points; r: their radius on the near side, far: on the side of the hinge."""
    out = []
    for cx, cy, a, q in ((half_x - far, y1 - far, 0, far), (-half_x + far, y1 - far, 90, far), (-half_x + r, y0 + r, 180, r), (half_x - r, y0 + r, 270, r)):
        out += [(cx + q * math.cos(math.radians(a + 90 * i / n)), cy + q * math.sin(math.radians(a + 90 * i / n))) for i in range(n + 1)]
    return out


def cloth(T, cam, shade):
    """A blue check cloth: white, pale blue where one stripe runs, blue where two cross. shade: steps taken off at each pixel. The far checks are closer in tone."""
    x, y = cam.table()
    far = np.where(YY < 30, 0.8, 0.0)
    a, b = np.floor(x / 3.2 + 0.5) % 2 == 0, np.floor(y / 3.2 + 0.35) % 2 == 0
    lay_fine(T, [(~a & ~b, 'bs_lunch_linen', 5.2 - shade - far), (a ^ b, 'bs_lunch_blue', 5.0 - shade), (a & b, 'bs_lunch_blue', 3.8 - shade + far / 2)], 0)


def dapple(cam, p, art):
    """Steps of shade on the cloth: the box's own shadow, to the right and toward us, and the soft shade of leaves, swaying a little once a loop (still where the face must be)."""
    d, h = DEEP / 2, WIDE / 2
    own = poly([cam.at(x, y, 0) for x, y in ((-h + 1, -d - 1.3), (h + 2.0, -d - 1.3), (h + 4.0, -d + 1), (h + 5.0, d + 8), (h, d + 8), (h, -d + 1), (-h + 1, -d + 1))])
    s = 2.0 * (own.reshape(N, S, N, S).mean((1, 3)) >= 0.5)
    w = math.sin(2 * math.pi * p / BEATS)
    if not art:
        w = w * np.where((YY < 30) & (XX > 8) & (XX < 56), 0, 1)
    v = vn(XX + 2.2 * w, YY * 1.2 + 1.2 * w, 13.0, 12)
    return np.maximum(s, np.select([v > 0.56, v > 0.49], [1.5, 1.0], 0.0))


def lid(T, cam, lean):
    """The lid, standing up behind the box: a rounded red frame and its smooth aqua inside. lean: degrees it leans back."""
    lean = math.radians(lean)

    def up(pts, out):                                                           # (x, height up the lid) to the panel; out: cm toward us
        base = DEEP / 2 + 0.3
        return [cam.at(x, base + (DEEP - h) * math.sin(lean) - out * math.cos(lean), HIGH + 0.3 + (DEEP - h) * math.cos(lean) + out * math.sin(lean)) for x, h in pts]
    h = WIDE / 2
    outer, inner, deep = tray(h, 0, DEEP, 3.0), tray(h - 0.9, 0.9, DEEP - 0.9, 2.3, 1.0), tray(h - 1.1, 1.1, DEEP - 1.1, 2.1, 0.8)
    top = up(outer, LID)
    hi = min(q[1] for q in top)
    ring = poly(top) & ~poly(up(inner, LID))
    lay_fine(T, [(poly(up(outer, 0)), 'bs_lunch_tin', 3.4), (poly(top), 'bs_lunch_tin', 5.4), (ring & (FX < 12), 'bs_lunch_tin', 6.4), (ring & (FY < hi + 1.0), 'bs_lunch_tin', 7.6)])
    inn = poly(up(inner, LID))
    lay_fine(T, [(inn, 'bs_lunch_aqua', 3.4), (inn & poly(up(deep, 0)), 'bs_lunch_aqua', 4.6)])


def box_back(T, cam):
    """The box's far parts: its rim, its inside walls and its floor."""
    h, d = WIDE / 2, DEEP / 2
    rim = [cam.at(x, y, HIGH) for x, y in tray(h, -d, d, 3.0)]
    hole = [cam.at(x, y, HIGH) for x, y in tray(h - 0.9, -d + 0.9, d - 0.9, 2.3)]
    floor = [cam.at(x, y, 0.3) for x, y in tray(h - 1.2, -d + 1.2, d - 1.2, 2.0)]
    inn = poly(hole)
    back = cam.at(0, d, HIGH)[1]
    lay_fine(T, [(poly(rim), 'bs_lunch_tin', 6.6), (poly(rim) & (FY < back + 1), 'bs_lunch_tin', 7.8), (inn, 'bs_lunch_aqua', 5.0), (inn & (FX < 15 - 0.45 * (FY - back)), 'bs_lunch_aqua', 3.2), (inn & poly(floor), 'bs_lunch_aqua', 4.0)])


def box_front(T, cam):
    """The near rim and the front wall with its catch, in front of everything inside."""
    h, d = WIDE / 2, DEEP / 2
    outer, inner = tray(h, -d, d, 3.0), tray(h - 0.9, -d + 0.9, d - 0.9, 2.3)
    brim = [cam.at(x, y, HIGH) for x, y in outer]
    near = sorted(cam.at(x, y, HIGH) for x, y in outer if y < -d + 3.1)
    base = sorted(cam.at(x, y, 0) for x, y in tray(h - 0.5, -d + 0.5, d, 2.8) if y < -d + 3.4)
    wall = poly(near + base[::-1])
    ys = np.interp(FX[0], [q[0] for q in near], [q[1] for q in near])
    low = np.interp(FX[0], [q[0] for q in base], [q[1] for q in base])
    rim = poly(brim) & ~poly([cam.at(x, y, HIGH) for x, y in inner]) & (FY > cam.at(0, -d + 3.4, HIGH)[1])
    u = (FX - N / 2) / (cam.scale * h)
    lay_fine(T, [(wall, 'bs_lunch_tin', 4.4), (wall & (u < -0.84), 'bs_lunch_tin', 5.4), (wall & (u > -0.76) & (u < -0.66) & (FY > ys + 2) & (FY < low - 3), 'bs_lunch_tin', 6.6),
                 (wall & (u > 0.50), 'bs_lunch_tin', 3.6), (wall & (u > 0.84), 'bs_lunch_tin', 2.6), (wall & (FY > low - 1.2), 'bs_lunch_tin', 2.0), (wall & (FY < ys + 1.0), 'bs_lunch_tin', 2.6),
                 (rim, 'bs_lunch_tin', 5.8), (rim & (u < 0.5) & (FY > ys - 1.1), 'bs_lunch_tin', 7.4)])
    y = int(round(cam.at(0, -d, HIGH)[1]))
    T.sprite(['mmmmmm', 'mLLLLm', 'mllllm', 'dlllld', '.dddd.'], N // 2 - 3, y,
             dict(m=('bs_lunch_brass', 7.2), L=('bs_lunch_brass', 8.6), l=('bs_lunch_brass', 6.0), d=('bs_lunch_brass', 2.6)))


# ---- the food

def half(T, x, y, along, up, back, lift=0.0):
    """Half a sandwich, its cut face toward us. (x, y): the lower left corner of the cut; along: the cut's length as (columns, rows); up: its thickness; back: from the cut's middle to the corner behind. All in pixels."""
    ax, ay = along
    ux, uy = up
    det = ax * uy - ay * ux
    px, py = FX - x, FY - y
    u, v = (px * uy - py * ux) / det, (ax * py - ay * px) / det                # along the cut 0..1, up through the layers 0..1
    on = (u > 0) & (u < 1)
    ln = math.hypot(ax, ay)
    top = [(x + ux, y + uy), (x + ux + ax, y + uy + ay), (x + ux + ax / 2 + back[0], y + uy + ay / 2 + back[1])]
    e1, e2 = top[0], top[1]
    ap = top[2]

    def edge(p, q):                                                             # distance from the line through p and q
        return np.abs((q[0] - p[0]) * (FY - p[1]) - (q[1] - p[1]) * (FX - p[0])) / math.hypot(q[0] - p[0], q[1] - p[1])
    slab = poly(top)
    rise = -uy
    px1 = 1.0 / rise                                                            # one pixel's share of the thickness
    frill = 0.5 * np.sin(u * ln * 1.15 + 0.6) * px1
    over = (u * ln > -0.9) & (u * ln < ln + 0.9)
    parts = [(slab, 'bs_lunch_crust', 4.2 + lift), (slab & (edge(e1, ap) > 1.1) & (edge(e2, ap) > 1.1), 'bs_lunch_crumb', 5.6 + lift),
             (on & (v > 0) & (v <= 0.29), 'bs_lunch_crumb', 7.4 + lift), (on & (v > 0) & (v <= px1), 'bs_lunch_crust', 4.6 + lift),
             (on & (v > 0.27) & (v <= 0.42), 'bs_lunch_cheese', 6.0 + lift),
             (on & (v > 0.40) & (v <= 0.56), 'bs_lunch_tomato', 4.6 + lift),
             (over & (v > 0.52 + frill) & (v <= 0.74), 'bs_lunch_leaf', 5.6 + lift), (over & (v > 0.66) & (v <= 0.74), 'bs_lunch_leaf', 3.6 + lift),
             (on & (v > 0.73) & (v <= 1.0), 'bs_lunch_crumb', 8.4 + lift)]
    lay_fine(T, parts)


def apple(T, x, y, r, roll=0.0):
    """A red apple seen from above and in front, its middle at (x, y), radius r in pixels; roll: how far its top has turned to the right, in pixels."""
    u, v = (FX - x) / r, (FY - y) / r
    d = np.hypot(u * (1 + 0.10 * np.clip(v, 0, 1)), v * 1.06)
    on = d < 1 - 0.05 * np.exp(-((u - 0.04) / 0.28) ** 2) * (v < 0) - 0.05 * np.exp(-(u / 0.2) ** 2) * (v > 0)
    q = roll / r
    light = 0.62 * -u + 0.60 * -v + 0.62 * np.sqrt(np.clip(1 - u ** 2 - v ** 2, 0, 1))
    gx, gy = u - q - 0.02, v + 0.50
    blush = np.hypot(gx / 0.62, gy / 0.42) + 0.5 * (vn(np.arctan2(gy, gx) * 5 + 20, 0 * u, 1.0, 4) - 0.5) < 1
    parts = [(on, 'bs_lunch_apple', 2.2), (on & (light > 0.10), 'bs_lunch_apple', 3.6), (on & (light > 0.48), 'bs_lunch_apple', 4.8), (on & (light > 0.86), 'bs_lunch_apple', 5.8),
             (on & blush & (light > 0.2), 'bs_lunch_apple', 7.2), (on & (np.hypot(gx / 0.27, gy / 0.14) < 1), 'bs_lunch_apple', 1.4),
             (on & (np.hypot((u + 0.50 + 0.6 * (v + 0.16)) / 0.11, (v + 0.16) / 0.26) < 1), 'bs_lunch_apple', 9.0)]
    lay_fine(T, parts)
    sx, sy = int(round(x + roll - 0.2)), int(round(y - 0.50 * r))               # the stalk, and one leaf beside it
    lean = int(round(roll / 2))
    for i in range(5):
        T.dot(sx + (i > 2) + (lean if i > 1 else 0), sy - i, 'bs_lunch_chip', 4.6 if i == 4 else 2.6)
    T.sprite(LEAF, sx + 1 + lean, sy - 4, dict(g=('bs_lunch_leaf', 4.0), G=('bs_lunch_leaf', 6.0), d=('bs_lunch_leaf', 2.2)))


LEAF = ['..GGG.', '.GGggg', 'dggdd.']


def cookie(T, x, y, a, b, chips, light=0.0):
    """A round cookie leaning back, its middle at (x, y), a and b its half width and half height in pixels, with a thin dark line round it; chips: hand-placed (column, row, shape) from its middle."""
    def disc(da, db, dx=0.0, dy=0.0):
        return np.hypot((FX - x - dx) / (a + da), (FY - y - dy) / (b + db)) < 1
    s = -(FX - x) / a * 0.6 - (FY - y) / b * 0.7
    e = disc(0, 0)
    lay_fine(T, [(disc(1, 1), 'bs_lunch_cookie', 1.4), (e, 'bs_lunch_cookie', 4.0 + light), (e & (s > -0.30), 'bs_lunch_cookie', 5.4 + light), (e & (s > 0.50), 'bs_lunch_cookie', 7.0 + light)], 0.6)
    for i, j, kind in chips:
        T.sprite(CHIPS[kind], int(math.floor(x + i)), int(math.floor(y + j)), dict(C=('bs_lunch_chip', 4.0), c=('bs_lunch_chip', 1.6)))


CHIPS = {'big': ['.Cc', 'ccc', '.c.'], 'mid': ['Cc', 'cc'], 'tall': ['C', 'c'], 'wide': ['Cc'], 'bent': ['Cc', '.c']}


# hearts: h red, H its light, d its shade
SMALL = ['Hh.hh', 'hhhhh', '.hhd.', '..d..']
BIG = ['.Hh.hh.', 'Hhhhhhd', 'hhhhhhd', '.hhhhd.', '..hhd..', '...d...']
HEART = dict(h=('bs_lunch_tomato', 4.0), H=('bs_lunch_tomato', 6.4), d=('bs_lunch_tomato', 2.6))


def note(T, x, y, w, h, opened):
    """A folded note standing in the box like a card, its fold on the left. (x, y): its top left; w, h: its size in pixels; opened: 0 shut, to 4 with the front page swung over to the left."""
    paper = 'bs_lunch_paper'
    for j in range(h):                                                          # the page inside, or the one behind when shut
        for i in range(w):
            T.dot(x + i, y + j, paper, 8.0 if i else 4.4)
        T.dot(x + w, y + j + 1, paper, 3.0)
    for i in range(1, w):                                                       # the crease where it was folded a second time
        T.dot(x + i, y + 11, paper, 6.4)
    if opened == 0:
        for i in range(w):
            T.dot(x + i + 1, y - 1, paper, 5.0)
        T.sprite(SMALL, x + (w - 4) // 2, y + 4, HEART)
        return
    if opened > 1:
        T.sprite(BIG, x + w - 8, y + 3, HEART)
    wide = {1: w - 2, 2: w - 5, 3: 2, 4: -6}[opened]                            # the front page, swinging
    out = {1: 1, 2: 1, 3: 2, 4: 2}[opened]
    for i in range(abs(wide)):
        far = out * (i + 1) / abs(wide)
        c = x + i if wide > 0 else x - 1 - i
        a, b = y - int(round(far)), y + h + int(round(far))
        for r in range(a, b):
            T.dot(c, r, paper, 9.0 if wide > 0 and i == wide - 1 else 6.4 if wide > 0 else 5.2 if i == -wide - 1 or r - a == 11 else 6.6)
    if wide > 0:                                                                # its shadow on the page inside
        for j in range(h):
            T.dot(x + wide, y + j, paper, 5.0)
    if opened == 1:
        T.sprite(SMALL, x + 2, y + 4, HEART)


# a fallen maple leaf: o orange, O its light, r its red, v the rib
MAPLE = [
    '...O....',
    'O.Oo..o.',
    'OOOvoor.',
    '.Oovorrr',
    'OOovoor.',
    '.oovrr..',
    '...v....',
    '....v...',
]
MAPLE_INK = dict(O=('bs_lunch_maple', 7.0), o=('bs_lunch_maple', 5.4), r=('bs_lunch_maple', 3.8), v=('bs_lunch_maple', 2.2))

PLAN = {
    False: dict(cam=Camera(40, 75, 2.15, 50.0), lean=6, thick=4.1, back=(11.6, 42.4, -2), front=(9.4, 48.8, 2), apple=(46.2, 36.9), crumb=(48, 36), cookies=((42.5, 43), (49, 46.5)), note=(29, 37, 10, 14), leaf=(1, 56)),
    True: dict(cam=Camera(58, 110, 2.34, 53.0), lean=0, thick=4.4, back=(12, 37, -2), front=(9, 49, 2), apple=(47, 31), crumb=(50, 36), cookies=((43.5, 40.5), (48.5, 46.5)), note=(28, 34, 11, 18), leaf=(55, 56)),
}


def story(p):
    """The pose p of the story: (rows the note has risen, how far it is open, how far the apple has rolled, the crumb's age or None)."""
    up = int(np.interp(p, [3, 9, 22, 28], [0, 6, 6, 0]))
    opened = int(np.interp(p, [9, 13, 18, 22], [0, 4, 4, 0]))
    roll = {13: 1, 14: 2, 15: 2, 16: 2, 17: 1}.get(p, 0)
    return up, opened, roll, p - 25 if 25 <= p <= 29 else None


def scene(art, p=0):
    P = PLAN[art]
    cam, s = P['cam'], P['cam'].scale
    up, opened, roll, crumb = story(p)
    T = Tones()
    cloth(T, cam, dapple(cam, p, art))
    lid(T, cam, P['lean'])
    box_back(T, cam)
    apple(T, *P['apple'], 3.75 * s, roll)
    (x1, y1), (x2, y2) = P['cookies']
    r = 3.0 * s
    cookie(T, x1, y1, r * 0.95, r * 0.95, [(-1, -6, 'wide'), (-3, -2, 'mid'), (3, -5, 'tall')], -0.3)
    if crumb is not None:
        T.dot(P['crumb'][0], P['crumb'][1] + crumb, 'bs_lunch_cookie', 7.0)
    cookie(T, x2, y2, r, r * 0.95, [(1, -5, 'mid'), (-5, -2, 'big'), (4, -1, 'tall'), (0, 1, 'bent'), (-4, 4, 'wide')], 0.2)
    half(T, *P['back'][:2], (11 * s, P['back'][2]), (0, -P['thick'] * s), (2, -3.7 * s), -0.4)
    half(T, *P['front'][:2], (11 * s, P['front'][2]), (0, -P['thick'] * s), (-1, -3.7 * s), 0.2)
    x, y, w, h = P['note']
    note(T, x, y - up, w, h + 6, opened)
    box_front(T, cam)
    T.sprite(MAPLE, *P['leaf'], MAPLE_INK)
    return T


def picture(art, k):
    im = np.zeros((N, N, 3))
    scene(art, beat(k)).lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(picture(art, next(k for k in range(FRAMES) if beat(k) == p)), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'lunch')


if __name__ == '__main__':
    inside = pk.shade('bs_lunch_aqua', 5.0)
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies={'lid': [(0, inside), (63, inside)]})
    pk.finish(problems, code)
