"""lobster-supper: a big red lobster on a supper table by a harbour window at dusk, for the Nova Scotia series.

The picture. A long table under a cream and pale blue check cloth runs back to one wide window. Near us a whole cooked lobster lies on an oval platter, its two claws unlike, its tail curled; round it a basket of rolls, two cobs
of corn, a pot of melted butter over a small candle and half a slice of lemon. Plain paper lanterns hang from a string and glow. Beyond the pane lies the harbour, blue and rose, with two moored boats and lights along the far shore.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Steam curls off the corn, the candle breathes and the butter gleams. A hand comes in from the right with a piece of lobster, dips it in the butter and
goes out again. One lantern sways, and a boat's light crosses the harbour from one side of the window to the other.

How the loop closes: the hand and the far light both leave the picture, and everything else returns to its place.

The face. The window's dusk sky is the ground for the clock and date; the lanterns hang in the side columns. Nothing at x 10-54 above row 28 changes.

How it is made: the food is laid out as simple solids on a grid six times finer (Fine), and each pixel is then given whole to the thing that covers most of it, in whole ramp steps, so edges stay crisp at either size."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'lobster-supper'
FRAMES, SPEED = 48, 200
META = {"title": "Lobster Supper", "category": "creative",
        "description": "A big red lobster on a long supper table in Nova Scotia, with corn, hot rolls and melted butter, paper lanterns overhead and the harbour "
                       "at dusk through the window. #novascotia #lobster #pixelart"}
# the series' dusk and night pair, light on dark
TEXT_DARK = ('#F6ECFF', '#FFB8D4')
TEXT_DARK_MAX_LUMA = 0.085

pk.register_ramps({
    # the series' ramps (lupin_road.py)
    'ns_night': pk.make_ramp(['#0C1238', '#1A2264', '#303A90', '#5860B4', '#9484CC', '#E8A8C4']),
    'ns_sea_dusk': pk.make_ramp(['#0C1840', '#1C2E6C', '#364E98', '#6C74B8', '#B898C8', '#FFC8A8']),
    'ns_meadow': pk.make_ramp(['#1E2A5C', '#1A5A64', '#2A8C5C', '#68B854', '#B4DA68', '#F6F4A8']),
    'ns_red': pk.make_ramp(['#440E3E', '#8E1A40', '#D62A3A', '#F85844', '#FFA078', '#FFE2C0']),
    'ns_ochre': pk.make_ramp(['#6C2A40', '#B45A2C', '#E88E28', '#FFBC3C', '#FFDE80', '#FFF8D4']),
    'ns_blue': pk.make_ramp(['#141C60', '#1C4298', '#2874D0', '#58A8EC', '#A4D6FA', '#F2FAF4']),
    'ns_white': pk.make_ramp(['#5C76B8', '#8CA6D8', '#BCCEEC', '#E0E8F4', '#FCF2E6', '#FFFEF4']),
    'ns_wharf': pk.make_ramp(['#2C1844', '#5E3858', '#965E60', '#C69078', '#ECC69C', '#FFEECC']),
    'ns_roof': pk.make_ramp(['#10143C', '#242C64', '#444C90', '#747EB8', '#B0B0D4', '#FFDEC8']),
    'ns_lamp': pk.make_ramp(['#3C1850', '#8E3054', '#E05E38', '#FFA236', '#FFD66C', '#FFF8D2']),
    'ns_skin': pk.make_ramp(['#3A182E', '#6C3432', '#A45A3A', '#D88C60', '#FABE98', '#FFE8D4']),
    'ns_denim': pk.make_ramp(['#10163E', '#1C346C', '#34609E', '#6496CA', '#ACCEE8', '#FCF8EA']),
    # this design's own
    # cooked lobster: wine (0-2), deep red (3-4), red-orange (5-6), coral (7-8), shine (9-10)
    'ns_supper_shell': pk.make_ramp(['#500C34', '#9A1634', '#E22C28', '#FF5A30', '#FF9658', '#FFE4BC']),
    # cream cloth in lamplight: violet shade (0-2), lilac (3-4), rosy cream (5-6), cream (7-10)
    'ns_supper_cloth': pk.make_ramp(['#54447E', '#8672A8', '#B8A0C0', '#E0C8C8', '#F6E2C8', '#FFF6DE']),
    # the pale blue of its checks, in the same light
    'ns_supper_check': pk.make_ramp(['#464888', '#6C74B0', '#92A0CC', '#B0BEDC', '#CCD6E6', '#EEF2F0']),
    # walls, sill and floor: plum (0-2), rosewood (3-4), rose honey (5-6), honey (7-8), lit edge (9-10)
    'ns_supper_wood': pk.make_ramp(['#34184A', '#6C2E56', '#A8505A', '#DC8260', '#F8B878', '#FFE8B4']),
    # bread and wicker: plum brown (0-1), russet (2-4), gold crust (5-6), honey (7-8), floury top (9-10)
    'ns_supper_crust': pk.make_ramp(['#5C2444', '#A04A3C', '#D87E3C', '#F6AC54', '#FFD48A', '#FFF2CC']),
    # corn and butter: rust (0-1), deep gold (2-4), yellow (5-7), shine (8-10)
    'ns_supper_corn': pk.make_ramp(['#8A3A30', '#D0781C', '#F8AC18', '#FFD030', '#FFE870', '#FFFCD0']),
    # steam over the rosewood: plum (0-2), rose (3-5), silver (6-10)
    'ns_supper_mist': pk.make_ramp(['#4A2250', '#8A4460', '#BC7C88', '#DCB4BC', '#F2DEDE', '#FFF8F0']),
    # paper lanterns, lit from inside: edge (0-3), paper (4-7), heart (8-10)
    'ns_supper_coral': pk.make_ramp(['#6A1C4C', '#B83450', '#F0584C', '#FF8A5C', '#FFC47C', '#FFF4C4']),
    'ns_supper_teal': pk.make_ramp(['#143C68', '#1C7484', '#34B09C', '#78D8AC', '#C8F0B4', '#FFFBD0']),
    'ns_supper_gold': pk.make_ramp(['#7A2C44', '#C4602C', '#F49A28', '#FFC440', '#FFE27C', '#FFFAD4']),
    'ns_supper_lilac': pk.make_ramp(['#3C2478', '#6C40B0', '#9C6CDC', '#C898EC', '#F0C8EC', '#FFF4E0']),
})
FINE = ('ns_night',)                  # laid in quarter steps; the others in half steps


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
    """Round tones to whole steps, so that shapes stay crisp."""
    return np.round(step * per) / per


YY, XX = np.mgrid[0:N, 0:N].astype(float)


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour, so that light can be laid on afterwards along each material's own ramp and never turns grey. A step of -1: nothing."""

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

    def sprite(self, rows, x0, foot, legend, flip=False, light=0.0, on=None):
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}; on: where it may show."""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                x, y = x0 + i, foot - len(rows) + 1 + j
                if ch in legend and (on is None or (0 <= x < N and 0 <= y < N and on[y, x])):
                    self.dot(x, y, legend[ch][0], legend[ch][1] + light)

    def lift(self, on, by, only=None):
        """Raise or lower the steps inside `on`, for the ramps in `only`."""
        for i, n in enumerate(self.names):
            if only is None or n in only:
                m = (self.name == i) & (self.step >= 0) & on
                self.step[m] = np.clip(self.step + by, 0, 10)[m]

    def lay(self, im):
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]


def over(A, B, on=None):
    """Lay the painting B over A, where `on` is true."""
    on = (B.step >= 0) if on is None else (B.step >= 0) & on
    A.step[on] = B.step[on]
    for i, n in enumerate(B.names):
        A.name[on & (B.name == i)] = A.index(n)


# ---- solids on a finer grid

S = 6                                 # samples to a pixel, each way
FY, FX = (np.mgrid[0:N * S, 0:N * S].astype(float) + 0.5) / S - 0.5
LIGHT = (0.45, -0.89)                 # toward the lanterns: above, a little to the right


class Fine:
    """Things painted one over another on a grid S times finer than the panel. down() gives each pixel whole to the material that covers most of it, at that material's mean step there."""

    def __init__(self, at=(0.0, 0.0), size=1.0, flat=1.0):
        self.mat = np.full((N * S, N * S), -1)
        self.tone = np.zeros((N * S, N * S))
        self.names = []
        self.at, self.size, self.flat = at, size, flat
        self.x, self.y = (FX - at[0]) / size, (FY - at[1]) / (size * flat)      # its own measures

    def lay(self, on, name, tone):
        if name not in self.names:
            self.names.append(name)
        self.mat[on] = self.names.index(name)
        self.tone[on] = np.broadcast_to(tone, on.shape)[on]

    def seam(self, on, name, tone):
        """A dark line, only where something of the same thing already lies."""
        self.lay(on & (self.mat >= 0), name, tone)

    def oval(self, cx, cy, rx, ry, turn=0.0):
        """(how far out, 0 the middle and 1 the edge; the two directions from the middle) of an ellipse."""
        c, s = math.cos(turn), math.sin(turn)
        u, v = self.x - cx, self.y - cy
        a, b = (u * c + v * s) / rx, (-u * s + v * c) / ry
        return np.hypot(a, b), u, v

    def rod(self, pts):
        """(how far out, how far along 0..1, the way out) of a bent rod through (x, y, radius) points."""
        best = np.full(self.x.shape, 1e9)
        along, ox, oy = np.zeros_like(best), np.zeros_like(best), np.zeros_like(best)
        n = len(pts) - 1
        for i, ((x0, y0, r0), (x1, y1, r1)) in enumerate(zip(pts, pts[1:])):
            dx, dy = x1 - x0, y1 - y0
            t = np.clip(((self.x - x0) * dx + (self.y - y0) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
            r = r0 + (r1 - r0) * t
            px, py = self.x - x0 - t * dx, self.y - y0 - t * dy
            d = np.hypot(px, py) / r
            m = d < best
            best[m], along[m], ox[m], oy[m] = d[m], ((i + t) / n)[m], (px / r)[m], (py / r)[m]
        return best, along, ox, oy

    def down(self, T, least=0.5, on=None):
        """Give the pixels to the painting T."""
        k = len(self.names)
        cells = lambda a: a.reshape(N, S, N, S).sum((1, 3))                     # noqa: E731
        share = np.stack([cells((self.mat == i).astype(float)) for i in range(k)])
        mean = np.stack([cells(np.where(self.mat == i, self.tone, 0.0)) for i in range(k)]) / np.maximum(share, 1)
        full = share.sum(0) / (S * S) >= least
        if on is not None:
            full &= on
        top = share.argmax(0)
        for i, n in enumerate(self.names):
            T.put(full & (top == i), n, whole(mean[i], 2))
        return full


def lit(ox, oy, base, reach):
    """A rounded thing's tone: base, up to `reach` steps more on the side toward the lanterns and as much less away from them, in whole steps."""
    return whole(base + reach * (ox * LIGHT[0] + oy * LIGHT[1]))


# ---- the lobster

SHELL = 'ns_supper_shell'


def claw(F, palm, tips, fat, light=0.0):
    """A claw: a round palm and two fingers that part at the tip. palm: (x, y, rx, ry, turn); tips: for each finger its points with radii, the fixed one first."""
    x, y, rx, ry, turn = palm
    for pts in tips:
        d, _, ox, oy = F.rod(pts)
        F.lay(d <= 1, SHELL, lit(ox, oy, 5.6 + light, 1.4))
    d, u, v = F.oval(x, y, rx, ry, turn)
    F.lay(d <= 1, SHELL, lit(u / rx, v / ry, 5.8 + light, 2.4))
    sx, sy = x + rx * 0.15, y - ry * 0.42
    d, _, _ = F.oval(sx, sy, fat, fat * 0.45, turn)
    F.lay(d <= 1, SHELL, 8.5)


# the tail's fan, spread toward us: four blades with dark gaps between, pale at their tips
FAN = ['......rrrrr...',
       '..mmmdrrrrdmm.',
       '.lmmdmmrrrdmml',
       'lmmdmmmdmmmdml',
       'lld.mmmd.mmmdl',
       '...lmmd..dmml.',
       '...lll....lll.']


def lobster(T, at, size, flat=1.0):
    """A whole cooked lobster, head and claws to the left, seen from above at a slant; 36 by 25 of its own measures. at: its top left corner."""
    F = Fine(at, size, flat)
    thin = 0.46 / size
    # legs: thin ones, bent at the knee
    for pts in (((19.5, 8.6), (21.4, 5), (20, 2)), ((22, 9.4), (25, 6), (24.8, 3)),
                ((16, 14), (16.4, 17.4), (13.6, 20)), ((19, 15), (20, 18.6), (17.6, 21.6)), ((22, 15.6), (23.8, 19), (22, 22.4))):
        d, t, _, _ = F.rod([(x, y, thin * (1.15 if i < 2 else 0.95)) for i, (x, y) in enumerate(pts)])
        F.lay(d <= 1, SHELL, np.where(t < 0.5, 4.0, 5.0))
    # the jointed tail: each ring laid over the one behind it
    rings = [(33.6, 18.2, 3.2, 1.35), (33.2, 15.2, 3.8, 0.85), (30.6, 13, 4.2, 0.5), (27.4, 12, 4.6, 0.22)]
    for x, y, r, turn in rings:
        d, u, v = F.oval(x, y, 2.5, r, turn)
        F.seam(d <= 1.42, SHELL, 1.5)
        side = (-u * math.sin(turn) + v * math.cos(turn)) / r
        F.lay(d <= 1, SHELL, whole(6.2 - 1.9 * side + 0.9 * (u * math.cos(turn) / 2.5 > 0.35)))
    # arms and claws: the far one slim, the near one heavy
    for pts in (((15.5, 8, 1.3), (12.6, 5.4, 1.3), (9.6, 4.6, 1.4)), ((14.8, 13.4, 1.5), (12.6, 17, 1.5), (9.8, 18.4, 1.6))):
        d, _, ox, oy = F.rod(pts)
        F.lay(d <= 1, SHELL, lit(ox, oy, 4.6, 1.2))
    claw(F, (7.2, 4.0, 3.9, 2.7, 0.15), (((6, 5.4, 1.7), (2, 6.0, 1.5), (-2.6, 4.6, 0.9)), ((6, 2.4, 1.7), (2.8, 0.2, 1.5), (-1.4, 0.0, 0.9))), 1.3)
    claw(F, (7.6, 18.6, 4.6, 3.7, -0.12), (((5, 20.4, 2.5), (0.6, 20.4, 1.9), (-2.6, 17.8, 0.8)), ((5.6, 16.2, 2.0), (1.6, 14.6, 1.6), (-1.6, 14.4, 0.8))), 1.7, 0.3)
    # the back shield, pointed at the nose
    d, t, ox, oy = F.rod([(11.2, 9.4, 0.7), (14, 10, 2.7), (18.4, 11, 4.3), (23.6, 11.8, 4.5)])
    F.seam(d <= 1.16, SHELL, 2.0)
    F.lay(d <= 1, SHELL, lit(ox, oy, 5.8, 2.3))
    d, _, _, _ = F.rod([(17.4, 12.8, 0.45), (19.2, 11, 0.5), (19.4, 8.2, 0.4)])          # the groove across it
    F.lay(d <= 1, SHELL, 3.5)
    d, _, _ = F.oval(22.4, 9.2, 2.0, 0.75, 0.15)
    F.lay(d <= 1, SHELL, 9.0)
    # long feelers, over everything
    for pts in (((12.4, 9.4), (8.8, 10.2), (4, 10.8), (-1, 9.6)), ((12.6, 8.4), (13.4, 4), (17, 0.4), (23, -1.2), (30, -0.2), (36, 2.6))):
        d, _, _, _ = F.rod([(x, y, thin * 1.25) for x, y in pts])
        F.lay(d <= 1, SHELL, 4.0)
    fx, fy = round(at[0] + 33.2 * size), round(at[1] + 18.2 * size * flat)
    T.sprite(FAN, fx - 9, fy + 7, dict(l=(SHELL, 8.5), m=(SHELL, 7.0), r=(SHELL, 5.5), d=(SHELL, 1.5)))
    F.down(T, least=0.44)
    ex, ey = at[0] + 13.4 * size, at[1] + 8.6 * size * flat
    T.dot(ex, ey, 'ns_roof', 0.0)


def platter(T, x, y, rx, ry):
    """An oval platter: a pale rim with a thin blue line inside it, the well a step darker, its thick near edge and its shadow on the cloth."""
    shade = ((XX - x + 1.5) / (rx + 1.5)) ** 2 + ((YY - y - 2.2) / (ry + 1.2)) ** 2 <= 1
    T.lift(shade, -2.5, CLOTH)
    F = Fine()
    d, _, _ = F.oval(x, y + 1.0, rx, ry)
    F.lay(d <= 1, 'ns_white', 3.0)
    d, u, v = F.oval(x, y, rx, ry)
    F.lay(d <= 1, 'ns_white', 8.5)
    d, _, _ = F.oval(x, y + 0.2, rx - 2.2, ry - 1.7)
    F.lay(d <= 1, 'ns_blue', 6.5)
    d, u, v = F.oval(x, y + 0.5, rx - 3.2, ry - 2.5)
    F.lay(d <= 1, 'ns_white', np.where(v < -0.45 * ry, 5.0, 6.5))
    F.down(T)


# ---- the rest of the supper

def rolls(T, x, y):
    """A wicker basket of round rolls; x, y: the middle of its foot."""
    T.lift(((XX - x + 1) / 9) ** 2 + ((YY - y) / 2.6) ** 2 <= 1, -2.5, CLOTH)
    F = Fine((x, y))
    d, _, _ = F.oval(0, -4.8, 7.6, 2.2)
    F.lay(d <= 1, 'ns_supper_crust', 1.0)
    for cx, cy, r in ((-2.8, -7.4, 2.8), (2.8, -7.8, 2.8), (-4.6, -5.4, 2.5), (4.9, -5.6, 2.5), (0.2, -5.4, 2.9)):
        d, u, v = F.oval(cx, cy, r, r * 0.86)
        F.seam(d <= 1.3, 'ns_supper_crust', 2.0)
        F.lay(d <= 1, 'ns_supper_crust', lit(u / r, v / r, 6.6, 2.4))
    F.down(T)
    for j, half in enumerate((7, 7, 6, 6, 5)):                # the weave: 2 px strands, each row half a strand along, under a pale rolled rim
        for q in range(-half, half + 1):
            s = 8.5 if j == 0 else 1.5 if j == 4 else (7.0 if (q + 2 * j + 40) % 4 < 2 else 3.5)
            T.dot(x + q, y - 4 + j, 'ns_supper_crust', s - 1.0 * (q < -half + 2) * (j > 0))


def corn(T, x, y, size=1.0):
    """Two cobs of corn side by side on a small green dish, with bright kernels in rows; x, y: the dish's middle."""
    T.lift(((XX - x + 1) / (10 * size)) ** 2 + ((YY - y - 1.4) / 4.0) ** 2 <= 1, -2.5, CLOTH)
    F = Fine((x, y), size)
    d, _, _ = F.oval(0, 0.9, 9.4, 3.5)
    F.lay(d <= 1, 'ns_blue', 2.5)
    d, _, _ = F.oval(0, 0, 9.4, 3.5)
    F.lay(d <= 1, 'ns_blue', 5.5)
    for cx, cy, tone in ((1.0, -3.4, 5.0), (-0.8, 0.8, 6.6)):
        pts = [(cx - 7.0, cy + 1.2, 1.5), (cx - 4, cy + 0.7, 2.2), (cx + 2.5, cy - 0.4, 2.2), (cx + 7.2, cy - 1.2, 0.8)]
        d, t, ox, oy = F.rod(pts)
        F.seam(d <= 1.4, 'ns_supper_corn', 0.5)
        F.lay(d <= 1, 'ns_supper_corn', tone + whole(-1.6 * oy))
    F.down(T)
    i = T.index('ns_supper_corn')
    for yy in range(N):                                       # gaps between kernels, each row half a kernel along
        for xx in range(N):
            if T.name[yy, xx] == i and T.step[yy, xx] >= 4 and (xx + (yy % 2)) % 2 == 0:
                T.step[yy, xx] -= 1.5
    return T


def lemon(T, x, y, flip=False):
    """Half a slice of lemon, its round rind up."""
    T.sprite(['...qqqqq...', '.qqsssssqq.', '.qsrrrrrsq.', 'qsrsrrrsrsq', 'qsrrsrsrrsq', 'qsrrrsrrrsq'], x, y, dict(q=('ns_supper_corn', 4.5), r=('ns_supper_corn', 6.5), s=('ns_supper_corn', 9.5)), flip=flip)


def butter(T, x, y, p):
    """Melted butter in a small white pot on a blue clay warmer with a candle inside; x, y: the middle of its foot. The flame leans and swells a little, the gleam on the butter slides."""
    w = 2 * math.pi * p / BEATS
    warm = 1.1 + 0.4 * math.sin(3 * w) + 0.25 * math.sin(5 * w + 1)
    d = np.hypot((XX - x) / 8.5, (YY - y) / 4.5)
    T.lift(np.ones((N, N), bool), whole(np.clip(warm * 1.6 * (1 - d), 0, 3), 2), CLOTH)
    T.lift(((XX - x + 1) / 6) ** 2 + ((YY - y - 0.6) / 1.8) ** 2 <= 1, -2.0, CLOTH)
    for j in range(6):                                        # a little blue clay warmer, open in front, with a candle inside
        half = 4 if j < 4 else 5
        for q in range(-half, half + 1):
            T.dot(x + q, y - 5 + j, 'ns_blue', 2.0 if q < -2 else 4.5 if q < 3 else 5.5)
    for j in range(3):
        for q in range(-3, 3):
            T.dot(x + q, y - 1 - j, 'ns_lamp', 1.0)
    hot = 8.0 + 0.8 * math.sin(3 * w)
    T.dot(x, y - 1, 'ns_white', 6.0)
    T.dot(x - 1, y - 1, 'ns_white', 8.0)
    T.dot(x - 1, y - 2, 'ns_lamp', hot)
    T.dot(x - 1, y - 3, 'ns_lamp', hot - 2.5)
    T.dot(x, y - 2, 'ns_lamp', 5.0 + math.sin(2 * w + 0.5))
    F = Fine((x, y - 5))
    body = (np.abs(F.x) <= 6.2 - 0.32 * np.clip(F.y + 5, 0, 9) ** 1.25) & (F.y <= 0.4) & (F.y >= -5)
    F.lay(body, 'ns_white', whole(6.6 + 0.36 * F.x))
    d, _, _ = F.oval(0, -5, 6.4, 2.6)
    F.lay(d <= 1, 'ns_white', 9.0)
    d, u, v = F.oval(0, -4.8, 5.2, 1.8)
    F.lay(d <= 1, 'ns_supper_corn', np.where(v < -0.7, 4.0, 6.0))
    F.down(T)
    g = int(round(1.4 * math.sin(w)))
    for q, s in ((-2, 8.5), (-1, 9.5), (0, 8.5)):
        T.dot(x + q + g, y - 9, 'ns_supper_corn', s)
    T.dot(x - 6, y - 8, 'ns_white', 7.0)


# the hand, reaching in from the right with its fingers hanging down, a piece of lobster held under their tips (the last four rows); its sleeve runs off to the right
HAND = ['....pppppp..tttttt',
        '..pprrrrrrrttttttt',
        '.prrrrrrrrrsttttttt',
        'prrnrrnrrqqsstttttt',
        'rrqnrqnrqqosssttttt',
        'rq.nrq.rqo..sssssss',
        'mmwwx..o......uuuuu',
        'mmwwx',
        'mmwwx',
        '.mmx']
HAND_INKS = dict(p=('ns_skin', 8.5), r=('ns_skin', 7.5), q=('ns_skin', 6.5), o=('ns_skin', 5.0), n=('ns_skin', 4.0), w=('ns_white', 9.0), x=('ns_supper_shell', 8.0), m=(SHELL, 5.5),
                 t=('ns_supper_teal', 4.0), s=('ns_supper_teal', 2.5), u=('ns_supper_teal', 1.0))
# the hand by pose: columns and rows from the place where it dips
REACH = {8: (12, -5), 9: (8, -5), 10: (4, -4), 11: (1, -3), 12: (0, -1), 13: (0, 0), 14: (0, 0), 15: (0, 0), 16: (0, -2), 17: (0, -3), 18: (1, -4), 19: (4, -5), 20: (8, -5), 21: (12, -6)}


def hand(T, x, y, p):
    """The hand at pose p; y: the row the piece reaches when it dips, two rows under the butter, where it is hidden."""
    if p in REACH:
        dx, dy = REACH[p]
        rows = [r.ljust(40, r[-1] if r[-1] in 'tsu' else '.') for r in HAND]
        T.sprite(rows, x + dx, y + dy, HAND_INKS, on=(YY <= y - 2) | (XX > x + 8))


def steam(T, x, foot, top, p):
    """A thin curl of steam off the corn: soft lumps that climb along one wandering line and fade, laid as lighter steps of whatever lies behind."""
    thick = np.zeros((N, N))
    n, span = 5, foot - top
    for j in range(n):
        u = ((j + p / BEATS * 3) / n) % 1.0
        y = foot - u * span
        cx = x + 1.9 * math.sin(u * 6.5 + 0.6) + 1.0 * u
        r = 0.9 + 0.8 * u
        thick += math.sin(math.pi * u) ** 0.8 * np.exp(-((XX - cx) / r) ** 2 - ((YY - y) / (r * 1.5)) ** 2)
    up = whole(np.clip(4.2 * thick, 0, 3.5), 2) * (YY >= top)
    wood = (T.name == T.index('ns_supper_wood')) & (up > 0.4)
    sea = T.name == T.index('ns_sea_dusk')                    # over the bright water it stays lilac
    T.lift(up > 0.4, np.where(sea, np.clip(8.0 - T.step, 0, up), up), ('ns_night', 'ns_sea_dusk', 'ns_blue', 'ns_white', 'ns_roof') + CLOTH)
    T.put(wood, 'ns_supper_mist', T.step * 0.6 + up)


# ---- lanterns

def lantern(T, x, y, rx, ry, ramp, swing=0.0, cord=0, line=-1):
    """A plain round paper lantern, glowing: its middle at (x, y), thin level ribs, a dark cap and foot; cord: rows of cord above it, as far as the string's row `line`. swing: columns it hangs to the side."""
    top = y - ry
    off = int(round(swing))
    for j in range(cord + 1):
        if top - 1 - j > line:
            T.dot(x + off * (j < (cord + 1) // 2 or cord < 2), top - 1 - j, 'ns_roof', 1.0)
    for yy in range(int(math.floor(y - ry)), int(math.ceil(y + ry)) + 1):
        v = (yy - y) / (ry + 0.35)
        if abs(v) > 1 or yy in (int(math.floor(top)), int(math.ceil(y + ry))):
            continue
        half = rx * (1 - abs(v) ** 2.6) ** 0.5
        for q in range(-int(half + 0.5), int(half + 0.5) + 1):
            if abs(q) > half + 0.3:
                continue
            d = math.hypot(q / (rx + 0.2), (v - 0.1) * 0.9)
            s = 9.2 - 5.2 * d ** 1.7 - (0.7 if (yy - int(top)) % 2 else 0)
            T.dot(x + off + q, yy, ramp, whole(s))
    for yy, s in ((int(math.floor(top)) - 0, 1.0), (int(math.ceil(y + ry)), 1.0)):
        for q in (-1, 0, 1):
            T.dot(x + off + q, yy, 'ns_roof', s + (q == 1) * 1.5)


def halo(T, x, y, r, up, only):
    """A lantern's light on what lies behind it, in flat steps."""
    d = np.hypot(XX - x, YY - y) / r
    T.lift(d < 1, whole(up * np.clip(1 - d, 0, 1) ** 1.2, 2), only)


# ---- the harbour

# a plain inshore fishing boat of our own, heading right, moored: the opener's drawing. w rail, r hull, d hull in shade, c cabin, g its glass (lamplit), o roof
BOAT = ['.........ooooo...', '.........cgggc...', '.........ccccc..w', 'w........cccccwwr', 'rwwwwwwwwwwwwwrrd', 'rrrrrrrrrrrrrrrd.', '.ddddddddddddddd.']
SMALL = ['...ooo....', '...cgc...w', 'w..cccwwwr', 'rwwwwwrrrd', '.dddddddd.']


def moored(T, rows, x, y, hull, flip, on, lamp=7.5):
    """A moored boat at dusk, its lowest row on row y, a dark line where it sits and its lamp and paint broken in the water."""
    inks = dict(w=('ns_white', 4.6), r=(hull, 4.0), d=(hull, 1.5), c=('ns_white', 2.6), g=('ns_lamp', lamp), o=('ns_roof', 2.0))
    T.sprite(rows, x, y, inks, flip=flip, on=on)
    w = len(rows[0])
    for i in range(1, w - 1):
        if 0 <= x + i < N and on[y + 1, x + i]:
            T.dot(x + i, y + 1, 'ns_sea_dusk', 0.6)
    for q, n, name, s in ((2, 4, hull, 2.5), (w // 2 + 1, 3, 'ns_lamp', 5.0)):
        for i in range(n):
            xx = x + (w - 1 - q - i if flip else q + i)
            if 0 <= xx < N and on[min(N - 1, y + 2), xx]:
                T.dot(xx, y + 2, name, s)


CLOTH = ('ns_supper_cloth', 'ns_supper_check')
WARM = ('ns_supper_wood',)
PLAN = {
    True: dict(
        pane=(6, 4, 57, 26), sky=[(0, 2.0), (8, 4.0), (13, 6.0), (17, 8.0), (20, 9.5)], sea=19, water=[(19, 9.0), (21, 7.5), (22, 6.0), (24, 4.5), (26, 3.5)],
        shore=[(0, 16.6), (9, 15.6), (18, 16.8), (28, 17.8), (38, 17), (47, 15.4), (56, 14.6), (64, 15)], lights=[(11, 17), (28, 18), (52, 17)],
        boats=[(BOAT, 32, 24, 'ns_blue', False), (SMALL, 13, 23, 'ns_red', True)], far=19,
        table=(31, 12.5, 50.5, 19), wall=30,
        rows=2.2, platter=(25.5, 50, 23.5, 11.5), lobster=((8.8, 39.2), 0.92, 0.92), rolls=(18, 36), corn=(52, 38, 0.95), butter=(54, 62), hand=(50, 55), lemons=[(0, 62, False)],
        steam=(51, 34, 15),
        string=[(-2, 1), (14, 5), (31, 7), (48, 5), (66, 0)],
        lanterns=[(6, 8, 4, 4, 'ns_supper_gold', 1), (21, 12, 5, 5, 'ns_supper_coral', 1), (38, 11, 4, 4, 'ns_supper_teal', 1), (55, 10, 5, 5, 'ns_supper_lilac', 2)], sways=1),
    False: dict(
        pane=(7, -1, 56, 32), sky=[(0, 1.5), (12, 2.75), (21, 4.0), (24, 4.75), (27, 9.0)], sea=27, water=[(27, 9.0), (28, 6.0), (29, 6.0), (31, 4.5)],
        shore=[(0, 25), (10, 25.2), (20, 26), (30, 26.4), (42, 25.6), (54, 24.8), (64, 24.6)], lights=[(18, 26), (51, 26)],
        boats=[(BOAT, 33, 31, 'ns_blue', False), (SMALL, 21, 30, 'ns_red', True)], far=29,
        table=(36, 12.5, 50.5, 25), wall=35,
        rows=2.2, platter=(25.5, 52, 23, 10.4), lobster=((9.2, 42), 0.89, 0.84), rolls=(12, 39), corn=(53, 42, 0.9), butter=(54, 63), hand=(50, 56), lemons=[(0, 63, False)],
        steam=(52, 38, 28),
        string=[(-2, 2), (14, 2.4), (31, 3), (48, 2.4), (66, 1)],
        lanterns=[(5, 24, 3, 3, 'ns_supper_teal', 18), (4, 10, 4, 4, 'ns_supper_coral', 3), (59, 12, 4, 5, 'ns_supper_gold', 5)], sways=0),
}


def cloth(T, P):
    """The table, narrowing to the window: checks of cream and pale blue laid out on its plane, quiet, and bare rosewood floor either side."""
    far, a, b, eye = P['table']
    mid, half = (a + b) / 2, (b - a) / 2
    deep = np.maximum(0.5, FY - eye)
    k = deep / (far - eye)
    X, Z = (FX - mid) / (k * half), 62.0 / deep                # -1..1 across the table; the distance from us
    on = (FY >= far - 0.5) & (np.abs(X) <= 1)
    band = lambda v: (np.floor(v) % 2 == 0).astype(float)      # noqa: E731
    wide = 11.0                                                # checks across the table, an odd number so the middle one is cream
    both = band(X * wide / 2 + 0.5 + 100) + band(62.0 / deep * P['rows'])
    cells = lambda m: m.reshape(N, S, N, S).mean((1, 3))       # noqa: E731
    share = cells(on.astype(float))
    full, blue = share >= 0.5, cells(np.where(on, both, 0.0)) / np.maximum(0.01, share)
    T.put(YY >= P['wall'], 'ns_supper_wood', 2.0)
    light = 8.4 - 1.2 * np.clip(np.hypot((XX - 34) / 40, (YY - 46) / 24), 0, 1.4) ** 2
    T.put(full, 'ns_supper_cloth', whole(light, 2))
    T.put(full & (blue >= 0.55) & (blue < 1.45), 'ns_supper_check', whole(light + 0.6, 2))
    T.put(full & (blue >= 1.45), 'ns_supper_check', whole(light - 1.2, 2))


_STILL = {}


def room(art):
    """What never moves: (the harbour's sky and water, the boats, the wall and window frame, the table and its food but for the butter, the mask of the pane)."""
    if art in _STILL:
        return _STILL[art]
    P = PLAN[art]
    x0, y0, x1, y1 = P['pane']
    pane = (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)
    A, B, W = Tones(), Tones(), Tones()
    A.put(pane, 'ns_night', whole(np.interp(YY, *zip(*P['sky'])), 4))
    top = np.round(np.interp(XX, *zip(*P['shore'])))
    A.put(pane & (YY >= top) & (YY < P['sea']), 'ns_night', 3.5)
    s = np.interp(YY, *zip(*P['water']))
    A.put(pane & (YY >= P['sea']), 'ns_sea_dusk', whole(s + 1.2 * (vn(XX / 5, YY * 3, 1.0, 5) > 0.62) * (YY > P['sea']), 1))
    for x, y in P['lights']:
        A.dot(x, y, 'ns_lamp', 8.0)
        A.dot(x + 1, P['sea'] + 1, 'ns_lamp', 6.5)
    for rows, x, y, hull, flip in P['boats']:
        moored(B, rows, x, y, hull, flip, pane)
    # the wall of upright boards, the frame and the sill
    W.put(~pane & (YY < P['wall']), 'ns_supper_wood', whole(3.4 - 0.9 * ((XX + (XX > 31)) % 4 == 0), 2))
    frame = (XX >= x0 - 2) & (XX <= x1 + 2) & (YY >= y0 - 2) & (YY <= y1 + 1) & ~pane
    W.put(frame, 'ns_supper_wood', np.where((XX == x1 + 1) | (YY == y0 - 2), 5.0, 6.5))
    sill = (XX >= x0 - 4) & (XX <= x1 + 4) & (YY >= y1 + 1) & (YY <= y1 + 2)
    W.put(sill, 'ns_supper_wood', np.where(YY == y1 + 1, 8.5, 4.5))
    cloth(W, P)
    for x, y, rx, ry, ramp, cord in P['lanterns']:
        halo(W, x, y, rx * 2.8, 3.0, WARM)
    rolls(W, *P['rolls'])
    corn(W, *P['corn'])
    platter(W, *P['platter'])
    L = Tones()
    lobster(L, *P['lobster'])
    drop = np.roll(np.roll(L.step >= 0, 1, 0), -1, 1)         # its shadow on the platter
    W.lift(drop, -2.0, ('ns_white',))
    over(W, L)
    for q in P['lemons']:
        lemon(W, *q)
    xs, ys = zip(*P['string'])
    for x in range(N):
        W.dot(x, float(np.interp(x, xs, ys)), 'ns_roof', 1.0 if pane[int(round(float(np.interp(x, xs, ys)))), x] else 0.0)
    _STILL[art] = A, B, W
    return _STILL[art]


def frame_at(p, art):
    P = PLAN[art]
    A, B, W = room(art)
    T = Tones()
    over(T, A)
    # a boat's light, crossing from one side of the window to the other behind the moored boats
    x0, _, x1, _ = P['pane']
    x = x0 - 3 + 2 * p
    for q, y, name, s in ((0, -1, 'ns_lamp', 9.5), (-4, 0, 'ns_roof', 1.0), (-3, 0, 'ns_roof', 1.0), (-2, 0, 'ns_roof', 1.0), (-1, 0, 'ns_roof', 1.0), (0, 0, 'ns_roof', 1.0), (0, 1, 'ns_lamp', 7.0), (1, 2, 'ns_lamp', 5.5)):
        if x0 <= x + q <= x1:
            T.dot(x + q, P['far'] + y, name, s)
    over(T, B)
    over(T, W)
    for i, (x, y, rx, ry, ramp, cord) in enumerate(P['lanterns']):
        lantern(T, x, y, rx, ry, ramp, 1.3 * math.sin(2 * math.pi * p / BEATS) if i == P['sways'] else 0.0, cord, round(float(np.interp(x, *zip(*P['string'])))))
    steam(T, *P['steam'], p)
    butter(T, *P['butter'], p)
    hand(T, *P['hand'], p)
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'supper')


if __name__ == '__main__':
    skies = {'harbour dusk': [(y, pk.shade('ns_night', s)) for y, s in PLAN[False]['sky'][:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_DARK, skies=skies)
    pk.finish(problems, code)
