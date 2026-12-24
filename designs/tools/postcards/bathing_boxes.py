"""bathing-boxes: a row of bright painted beach huts on the sand at Brighton near Melbourne, with a scruffy dog that digs, towels over two of the landings and a flat gold bay behind; Australia, held for 2029, on a 64x64 LED panel.

The picture. The row steps away from right to left: a violet box cut by the panel's edge on the face, then yellow, teal and cream stripes, blue level boards, coral. Beyond the last one lies the bay, gold under the horizon and green towards us, with a low hazy far shore. Scrub on the bank stands dark behind the gables.
Doors sit left and right by turns, no box has a window, and the shaded side of each box is the gap between two fronts, so that the row reads neither as teeth nor as faces.

The story, once a loop (48 frames at 200 ms, on a three-frame beat). The dog digs and sand flies out behind it; one clod in each kick lands on the striped towel, slides down and drops off. It pulls a red ball out of the hole, trots to the yellow box and sets it on the landing beside a lost thong and a toy spade,
then sits and admires the row. As soon as it turns to go, an arm comes out of the open door, takes the ball and throws it over the dog's back into the hole. The dog looks up, watches it fall, pounces and digs.

How the loop closes. The ball lies in the hole when the last pose ends, under the dog's paws, and it is the ball that the dog finds at the start. The thong and the spade never move, so the row on the landing is the same length each time. The streaks on the bay drift by one of their own repeats in 32 poses.

The camera. The boxes are laid out in metres and seen by one camera (`Eye`): eye 2.2 m above the sand, about 6 m from the fronts, turned about 40 degrees along the row. Every front is found by casting each pixel's line of sight onto the plane of the fronts, so boards, stripes, doors, landings and steps share one perspective.

Light. Low gold light from behind our left shoulder, over the water. The boxes face the bay, which lies west of them, so their fronts are lit when the sun is over the bay; early in the morning they would be in shade.

The face. Horizon on row 36, seven rows lower than in the art, gables from row 26, clock and date on plain blue with the light text pair. The art has clouds, a silver gull on the yellow box that turns its head after the ball, and larger boxes.

Facts, from written sources: timber boxes with weatherboards and corrugated iron roofs in one row at the back of the beach at Dendy Street, about 2.0 m wide, 2.4 m deep and 2.0 m to the eaves, roof at 35 degrees. The patterns, the colours and their order are invented, and the stumps and landings are made alike. In the picture the beach ends
just past the last box, so that the bay shows; the real row is far longer.

Scale. The yellow box is about 8.5 px a metre on the face and 10.5 in the art. The dog stands nearer: 15 px from nose to tail tip, about 1.2 m at 11 to 13 px a metre.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'bathing-boxes'
FRAMES, SPEED = 48, 200
META = {"title": "Bathing Boxes", "category": "creative",
        "description": "A row of bright painted beach huts at Brighton near Melbourne, towels on the steps and the bay flat and gold. A scruffy dog digs up a ball and puts it on a step with its other treasures; a hand at the door throws it back. "
                       "#australia #beach #pixelart"}
# the series' text pairs: light for the violet top of a sunrise or sunset, storm, dusk and night; dark for morning and late skies
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
    # ---- made things
    'au_timber': pk.make_ramp(['#1E1628', '#3E2C36', '#6A4A40', '#9A7054', '#CAA076', '#F0D4A6']),
    'au_iron': pk.make_ramp(['#1E2438', '#3E485A', '#6C7880', '#9CA4A0', '#CECAB6', '#F8EED2']),
    'au_paint_red': pk.make_ramp(['#340E2E', '#6E1A34', '#AC2E34', '#DC5040', '#F69470', '#FFD8B8']),
    'au_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
    'au_paint_blue': pk.make_ramp(['#121C4A', '#20407C', '#3A6CAE', '#6C9CC8', '#AACADC', '#ECF2E8']),
    'au_paint_rose': pk.make_ramp(['#42204C', '#82406A', '#C06882', '#E896A0', '#FAC4BC', '#FFEADC']),
    'au_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    # ---- living things
    # skin: deep brown 1-3, brown 4-5, tan 6-7, fair 8-9
    'au_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'au_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    # ---- new here
    'au_goldday': pk.make_ramp(['#2A5290', '#3E6A9E', '#7099B4', '#C6C6AE', '#F8D496', '#FFEFC4']),
    'au_goldbay': pk.make_ramp(['#1E5872', '#3E8290', '#7EAA9C', '#CFBE86', '#F6D48A', '#FFF2C8']),
    'au_goldsand': pk.make_ramp(['#3E2E50', '#765656', '#AC8058', '#D8AC6A', '#F2D094', '#FFF0C8']),
    'au_scrub': pk.make_ramp(['#1E2A3C', '#304646', '#4C6450', '#74865A', '#A8A86C', '#E2D69A']),
    'au_scruff': pk.make_ramp(['#1A1028', '#3A2230', '#633A34', '#955E3E', '#CE9660', '#FFF1D2']),
    'au_paint_coral': pk.make_ramp(['#4A1838', '#8E2E3E', '#D04A40', '#F07A54', '#FCAE84', '#FFE2C4']),
    'au_paint_teal': pk.make_ramp(['#123450', '#17607A', '#209A9A', '#52C2AE', '#A2E2C8', '#ECF8E2']),
    'au_paint_plum': pk.make_ramp(['#2A1846', '#51307A', '#7E52A2', '#AC82C0', '#D8B6DA', '#F8EAEC']),
})
FINE = ('au_goldday', 'au_goldbay')   # quarter steps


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


def tidy(mask):
    """A shadow's mask without lone pixels and pinholes: a pixel with fewer than two of its four neighbours set goes, one with three or four set comes in."""
    m = mask.copy()
    for _ in range(2):
        n = shifted(m, 1, 0).astype(int) + shifted(m, -1, 0) + shifted(m, 0, 1) + shifted(m, 0, -1)
        m = (m & (n >= 2)) | (~m & (n >= 3))
    return m



def sky_steps(stops, rows):
    """The sky's step at each row, from (row, step) stops."""
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])


def pvn(x, y, period, seed=0):
    """Smooth value noise that repeats every `period` cells in x, so that what drifts by whole periods closes its loop."""
    x0, y0 = np.floor(x), np.floor(y)
    tx, ty = x - x0, y - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    a, b = _hash(x0 % period, y0, seed), _hash((x0 + 1) % period, y0, seed)
    c, d = _hash(x0 % period, y0 + 1, seed), _hash((x0 + 1) % period, y0 + 1, seed)
    return (a + (b - a) * tx) * (1 - ty) + (c + (d - c) * tx) * ty


def swell(p, up, full, down, end):
    """0 to 1 and back over poses, eased: rises from `up` to `full`, falls from `down` to `end`."""
    return float(ease((p - up) / (full - up)) * (1 - ease((p - down) / (end - down))))


# ---- the row of huts, laid out in metres and seen by one camera

class Eye:
    """A camera on the sand in front of the row. u: metres along the row to the right, v: metres up, w: metres out from the fronts towards us.
    It stands `far` metres from the fronts, `up` above the sand, turned `turn` radians to the left of square."""

    def __init__(self, f, mid, hor, far, up, turn):
        self.f, self.mid, self.hor, self.far, self.up = f, mid, hor, far, up
        self.c, self.s = np.cos(turn), np.sin(turn)

    def at(self, u, v, w=0.0):
        """The panel point (column, row) of a place."""
        z = (self.far - w) * self.c - u * self.s
        return self.mid + self.f * (u * self.c + (self.far - w) * self.s) / z, self.hor - self.f * (v - self.up) / z

    def plane(self, w=0.0):
        """For every pixel the u and v at which its line of sight meets the upright plane `w` in front of the row, and the pixels a metre there."""
        t = (XX + 0.5 - self.mid) / self.f
        u = (self.far - w) * (t * self.c - self.s) / (self.c + t * self.s)
        z = (self.far - w) * self.c - u * self.s
        return u, self.up - (YY + 0.5 - self.hor) * z / self.f, self.f / z

    def quad(self, *places):
        """The pixels inside the outline of some places (u, v, w)."""
        return poly([self.at(*p) for p in places])


WIDE, DEEP, FLOOR, EAVES, RIDGE = 2.0, 2.4, 0.5, 2.5, 3.2            # a hut in metres: two wide, a floor half a metre up, walls of two, a roof of 35 degrees
OUT = 0.6                                                           # how far the landing stands out
PITCH = 2.55                                                        # from one hut to the next


def boards(a, v, per=0.25):
    """The seams of upright boards: a mask on the front."""
    return np.floor((a + 0.02) / per) != np.floor((a + 0.02 - 0.145) / per)


# each hut: its paint and step, the pattern of its front, the second paint, the door's left edge and width in metres, the door's paint; near first
HUTS = [
    dict(ramp='au_paint_plum', step=4.8, look='plain', door=(1.10, 0.78), leaf=('au_paint_cream', 5.6), trim=('au_paint_cream', 6.4)),
    dict(ramp='au_paint_yellow', step=5.2, look='plain', door=(0.30, 0.78), leaf=None, trim=('au_paint_cream', 7.4)),
    dict(ramp='au_paint_teal', step=4.8, look='stripes', second=('au_paint_cream', 6.4), door=(1.06, 0.76), leaf=('au_paint_rose', 5.0), trim=('au_paint_teal', 2.6)),
    dict(ramp='au_paint_blue', step=4.8, look='boards', door=(0.34, 0.76), leaf=('au_paint_yellow', 5.4), trim=('au_paint_cream', 6.8)),
    dict(ramp='au_paint_coral', step=5.0, look='plain', door=(0.94, 0.76), leaf=('au_paint_plum', 3.6), trim=('au_paint_cream', 6.4)),
]


def hut(T, eye, u0, H):
    """One hut with its left front corner at u0: the shaded side towards us, the stumps, the front, the gable's boards, the door, the landing and the steps."""
    u, v, px = eye.plane()
    a = u - u0
    side = eye.quad((u0 + WIDE, FLOOR, 0), (u0 + WIDE, EAVES, 0), (u0 + WIDE, EAVES, -DEEP), (u0 + WIDE, FLOOR, -DEEP))
    T.put(side, H['ramp'], whole(H['step'] - 3.0, 2))
    T.put(eye.quad((u0 + WIDE + .16, EAVES - .02, .1), (u0 + WIDE, EAVES + .16, .1), (u0 + WIDE, EAVES + .16, -DEEP), (u0 + WIDE + .16, EAVES - .02, -DEEP)), 'au_iron', 2.0)
    under = (a >= 0.05) & (a < WIDE - 0.05) & (v < FLOOR) & (v > 0)
    T.put(under, 'au_timber', 1.4)
    for s in (0.08, 0.92, 1.76):
        T.put(under & (a >= s) & (a < s + 1.15 / px * 1.0 + 0.05), 'au_timber', 4.0)
    slope = EAVES + (RIDGE - EAVES) * (1 - np.abs(a - WIDE / 2) / (WIDE / 2))
    front = (a >= 0) & (a < WIDE) & (v >= FLOOR) & (v < slope)
    step = H['step'] + 0.5 * (v - 1.2) / 2.0
    T.put(front, H['ramp'], whole(step, 2))
    if H['look'] == 'stripes':
        T.put(front & (np.floor(a / 0.334 + 0.02) % 2 == 1), H['second'][0], H['second'][1])
    elif H['look'] == 'boards':
        T.lift(front & (np.floor((v - FLOOR) * 2.6) != np.floor((v - FLOOR) * 2.6 - 2.6 / px)), -0.9)
    else:
        T.lift(front & boards(a, v), -0.5)
    T.lift(front & (v > slope - 0.30), -1.4)                               # the roof's shade
    band = (a >= -0.16) & (a < WIDE + 0.16) & (v < slope + 0.14) & (v >= slope + 0.14 - 1.35 / px)
    T.put(band, H['trim'][0], np.where(a < WIDE / 2, H['trim'][1], H['trim'][1] - (1.2 if H['trim'][1] > 4 else 0.6)))
    d0, dw = H['door']
    door = (a >= d0) & (a < d0 + dw) & (v >= FLOOR) & (v < 2.32)
    frame = (a >= d0 - 1.05 / px) & (a < d0 + dw + 1.05 / px) & (v >= FLOOR) & (v < 2.32 + 1.05 / px)
    T.put(frame, *H['trim'])
    if H['leaf']:
        T.put(door, H['leaf'][0], H['leaf'][1])
        T.lift(door & (v > 2.32 - 1.0 / px), -1.0)
        T.lift(door & (np.abs(a - d0 - dw / 2) < 0.5 / px), -0.6)
    else:
        T.put(door, 'au_timber', 1.0)
        T.put(door & (a > d0 + 0.22) & (v < 2.1), 'au_timber', 2.2)          # the back wall inside and the floor
        T.put(door & (v < 0.75), 'au_timber', 3.0)
    # the landing on its posts, dark below, and one closed step in front of the door
    T.put(eye.quad((u0 + .04, FLOOR, OUT), (u0 + 1.96, FLOOR, OUT), (u0 + 1.96, .06, OUT), (u0 + .04, .06, OUT)), 'au_timber', 1.8)
    near = eye.f / ((eye.far - OUT) * eye.c - (u0 + 1) * eye.s) > 7.6      # the farther huts keep only their posts
    for s in (0.04, 1.80):
        T.put(eye.quad((u0 + s, FLOOR, OUT), (u0 + s + .15, FLOOR, OUT), (u0 + s + .15, -.02, OUT), (u0 + s, -.02, OUT)), 'au_timber', 4.0)
    T.put(eye.quad((u0 + .0, FLOOR + .06, OUT), (u0 + 2.0, FLOOR + .06, OUT), (u0 + 2.0, FLOOR + .06, 0), (u0 + .0, FLOOR + .06, 0)), 'au_timber', 8.0)
    T.put(eye.quad((u0 + .0, FLOOR + .06, OUT), (u0 + 2.0, FLOOR + .06, OUT), (u0 + 2.0, FLOOR - .09, OUT), (u0 + .0, FLOOR - .09, OUT)), 'au_timber', 5.2)
    if near:
        e0, e1 = u0 + d0 - .08, u0 + d0 + dw + .08
        T.put(eye.quad((e0, .28, OUT), (e1, .28, OUT), (e1, .28, OUT + .32), (e0, .28, OUT + .32)), 'au_timber', 8.6)
        riser = eye.quad((e0, .28, OUT + .32), (e1, .28, OUT + .32), (e1, .02, OUT + .32), (e0, .02, OUT + .32))
        T.put(riser, 'au_timber', 5.8)
        for k in (0.33, 0.66):                                             # the seams of its boards
            x, y = eye.at(e0 + (e1 - e0) * k, .20, OUT + .32)
            T.lift(box(int(x), int(y), int(x), int(y) + 3) & riser, -1.4)
# ---- the dog: a small shaggy terrier cross, dark brown with a cream beard, paws and tail tip and a teal neckerchief. Every pose is drawn facing left.

COAT = {'k': ('au_scruff', 0.0), 'd': ('au_scruff', 1.4), 'm': ('au_scruff', 2.8), 'l': ('au_scruff', 4.2), 'h': ('au_scruff', 6.4), 'w': ('au_scruff', 8.8), 'c': ('au_scruff', 10.0), 'n': ('au_scruff', 5.0),
        'b': ('au_paint_teal', 5.4), 'B': ('au_paint_teal', 3.4), 't': ('au_paint_rose', 5.6)}
DOG = {
    'dig0': ['............wc.',
             '........l..lm..',
             '........hlld...',
             '.....hhllmmmd..',
             '....hllmmmmmm..',
             '.hlhBmmmmmmmmd.',
             'lldlbmmmmmdmmd.',
             'wkddbmmmmd.dmd.',
             'cwddmmmd...dmm.',
             'kw.dmd.d....md.',
             '..wd..wd...dmd.',
             '..c..cc...wcc..'],
    'dig1': ['.............cc',
             '........l..lmm.',
             '........hlld...',
             '.....hhllmmmd..',
             '....hllmmmmmm..',
             '.hlhBmmmmmmmmd.',
             'lldlbmmmmmdmmd.',
             'wkddbmmmmd.dmd.',
             'cwddmmmd...dmm.',
             'kw.dmdmd....md.',
             '....dw.dd..dmd.',
             '...cc...cc.wcc.'],
    'tug': ['............cc.',
            '........l...m..',
            '........hhld...',
            '......hllmmmd..',
            '.h.hlhmmmmmmm..',
            'hnnldbmmmmmmmd.',
            'nknddbmmmmdmmd.',
            'wwmddmmmmd.dmd.',
            'cw.dmmmd...dmm.',
            'kw..mmmd....md.',
            '....wm.d...dmd.',
            '....cc.cc.wcc..'],
    'hold': ['..h.h..........',
             '.hllhh.......cc',
             '.nkndd......wm.',
             'wwnlddB.h..lm..',
             'kwwmddbhlllmd..',
             '.w.mdbbmmmmmm..',
             '....mbmmmmmmmd.',
             '....mmmmmddmmd.',
             '....mmmd...dmm.',
             '....md.d....md.',
             '....wd.dd..dmd.',
             '...cc..cc.wcc..'],
    'trot0': ['..h.h........cc',
              '.hllhh......wm.',
              '.nkndd.....lm..',
              'wwnlddB.h.lmd..',
              'kwwmddbhlllmmm.',
              '.w..dbbmmmmmmmd',
              '....mbmmmmmmmmd',
              '....mmmmmmddmmd',
              '...mmd.dd..ddmm',
              '..wm....dw..dmd',
              '.cc......cc..wd',
              '............cc.'],
    'trot1': ['..h.h.......cc.',
              '.hllhh......wm.',
              '.nkndd.....lm..',
              'wwnlddB.h.lmd..',
              'kwwmddbhlllmm..',
              '.w..dbbmmmmmmm.',
              '....mbmmmmmmmd.',
              '....mmmmmmdmmd.',
              '.....mmd.dddm..',
              '.....dmd...dmd.',
              '.....wdw..cc.w.',
              '.....cc......cc'],
    'put': ['..hhh..........',
            '.hllhhB........',
            '.nknddbh.....cc',
            'wwnlddbhl.h.wm.',
            'kwwmdbbmll.lm..',
            '.w..mbmmmmll...',
            '....mmmmmmmmm..',
            '...md.mmmmmmmd.',
            '..wd.d.mmmmmmd.',
            '..cc.wd..dmdmd.',
            '....cc....dmmd.',
            '...........dmd.',
            '..........dmd..',
            '..........wcc..'],
    'sit0': ['..h.h..........',
             '.hllhh.........',
             '.nkndd.........',
             'wwmmddB........',
             'kwwmddbh.......',
             '.t.mdbbml.l....',
             '....mbmmml.....',
             '....wmmmmml..c.',
             '....mmmmmmml.w.',
             '....mdmddmmd.m.',
             '....wd.dmmmddm.',
             '...cc.cccmmmm..'],
    'sit1': ['..h.h..........',
             '.hllhh.........',
             '.nkndd.........',
             'wwmmddB........',
             'kwwmddbh.......',
             '.t.mdbbml.l....',
             '....mbmmml.....',
             '....wmmmmml....',
             '....mmmmmmml..c',
             '....mdmddmmd.w.',
             '....wd.dmmmdmm.',
             '...cc.cccmmmm..'],
    'turn': ['..hhlhh...',
             '.hllhllh..',
             'ddnnwnndd.',
             'ddknwnkdd.',
             'ddnwkwndd.',
             '.dwwkwwd..',
             '..wwwww...',
             '..bbbbbm..',
             '.mmbbbmmm.',
             '.mmmbmmmmd',
             '.wmm.mmwdd',
             '.cc...cc.c'],
    'up': ['.k.............',
           '.ww.hh.........',
           '.wwnlhh......cc',
           '..nknddd....wm.',
           '...nlddB.h.lm..',
           '...mmdbbhlllmd.',
           '....mbbmmmmmm..',
           '....mbmmmmmmmd.',
           '....mmmmmddmmd.',
           '....md.d....md.',
           '....wd.dd..dmd.',
           '...cc..cc.wcc..'],
    'leap': ['...h.h.......cc',
             '..hllhh.....wm.',
             '..nknddB...lm..',
             '.wwnlddbhlllmm.',
             '.kwwmdbbmmmmmmd',
             '..wmmbmmmmmmmmd',
             '.wmmmmmmmmddmmd',
             'cmm.mmm......md',
             'cc.wm........dm',
             '...cc........wd',
             '..............c'],
}


def dog(T, name, x0, foot, flip=False):
    """The dog in a pose, its left column on x0 and its feet on row `foot`, with its shadow on the sand behind and to the right."""
    rows = DOG[name]
    n = len(rows[0])
    air = 3 if name == 'leap' else 0
    lo, hi = (x0 + 1, x0 + n + 2) if name != 'turn' else (x0 + 1, x0 + n + 3)
    T.lift((np.abs(XX - (lo + hi) / 2) <= (hi - lo) / 2) & (YY == foot) & T.isa('au_goldsand'), -1.6)
    T.lift((np.abs(XX - (lo + hi) / 2 - 1.5) <= (hi - lo) / 2 - 1.5) & (YY == foot - 1) & T.isa('au_goldsand'), -1.6)
    T.sprite(rows, x0, foot - air, COAT, flip)
# ---- the place

PLAN = {
    False: dict(eye=(50.0, 32.0, 36.0, 6.0, 2.2, 0.68), first=-1.10, sky=[(0, 0.2), (14, 0.8), (25, 1.3), (30, 4.2), (36, 7.6)], shore=[(0, 48.5), (5, 47.0), (8, 45.0), (22, 43.0)],
                clouds=[(28, 5, 11, 4.0), (29, 2, 17, 6.4), (30, 6, 14, 8.0), (31, 0, 4, 7.4)], dig=(6, 60), put=(33, 57)),
    True: dict(eye=(62.0, 32.0, 29.0, 5.8, 2.2, 0.74), first=-1.10, sky=[(0, 0.8), (10, 2.4), (18, 4.0), (29, 7.8)], shore=[(0, 45), (4, 43.4), (6, 41), (20, 38)],
               clouds=[(9, 13, 20, 3.4), (10, 8, 25, 4.6), (11, 4, 29, 6.4), (12, 9, 22, 8.0), (13, 12, 17, 7.4), (5, 44, 52, 3.0), (6, 40, 58, 4.4), (7, 43, 63, 6.2), (8, 47, 55, 7.4), (17, 0, 7, 5.4), (18, 0, 13, 7.0), (19, 2, 8, 8.0)], dig=(6, 58), put=(38, 56)),
}


def lay_out(art):
    """The camera and the left front corner of every hut."""
    P = PLAN[art]
    return Eye(*P['eye']), [P['first'] - PITCH * i for i in range(len(HUTS))]


def spot(art, i, a, w=0.35, v=None):
    """The panel pixel of a place on hut i's landing: `a` metres from its left edge, `w` out from the wall."""
    eye, us = lay_out(art)
    x, y = eye.at(us[i] + a, FLOOR + 0.06 if v is None else v, w)
    return int(np.floor(x)), int(np.floor(y))


def towel(T, art, i, a, wide, drop, stripes):
    """A towel over the edge of hut i's landing: it lies on the boards and hangs down in front."""
    eye, us = lay_out(art)
    x0, y0 = spot(art, i, a, OUT)
    for x in range(x0, x0 + wide):
        for y in range(y0 - 1, y0 + drop - (x == x0 + wide - 1)):
            name, step = stripes[(x - x0) % len(stripes)]
            T.dot(x, y, name, step + (0.8 if y < y0 else -0.5 * ((y - y0) > drop - 3)))


def still(art):
    P = PLAN[art]
    eye, us = lay_out(art)
    h = P['eye'][2]
    T = Tones()
    T.put(YY < h, 'au_goldday', whole(sky_steps(P['sky'], YY), 4))
    far = curve([(0, 1.4), (6, 2.2), (14, 1.6), (30, 2.4), (64, 2.0)], XX)
    T.put((YY >= h - np.round(far)) & (YY < h), 'au_goldday', np.where(YY < h - 1, 4.8, 4.0))
    T.put(YY >= h, 'au_goldbay', 6.0)
    sand = YY + 0.5 > curve(P['shore'], XX + 0.5)
    T.put(sand, 'au_goldsand', whole(5.4 - 0.035 * (YY - h - 8) + 1.3 * (vn(XX / 7, YY / 1.7, 1.0, 7) - 0.5), 2))
    x1 = eye.at(us[-1] - 0.3, 0, 0)[0]
    top = h - curve([(x1, 0), (x1 + 2, 3), (x1 + 7, 6), (40, 9), (64, 13)], XX) - 2.4 * (vn(XX / 3.0, 0 * XX, 1.0, 5) - 0.5)
    T.put((YY > top) & (XX > x1 + 1) & (YY < h + 10), 'au_scrub', whole(2.6 + 2.4 * (vn(XX / 2.2, YY / 1.7, 1.0, 9) - 0.4), 2))
    for i in range(len(HUTS))[::-1]:
        hut(T, eye, us[i], HUTS[i])
    towel(T, art, 2, 0.35, 5 if art else 4, 6 if art else 5, [('au_paint_rose', 5.2), ('au_cloth_white', 6.0), ('au_paint_rose', 5.2), ('au_cloth_white', 6.0)])
    towel(T, art, 3, 1.2, 3, 3 + art, [('au_paint_plum', 6.0), ('au_paint_plum', 5.0)])
    # the finds that stay: a lost thong and a child's spade
    x, y = spot(art, 1, 1.5)
    for d in range(3):
        T.dot(x + d, y, 'au_paint_teal', 4.6)
    T.dot(x + 1, y - 1, 'au_paint_teal', 2.0)
    x, y = spot(art, 1, 1.9, 0.05)
    for d in range(4):
        T.dot(x, y - d, 'au_paint_blue', 3.4 if d else 5.0)
    # the hole and the heap behind it
    x, y = P['dig']
    rag = 0.7 * (vn(XX / 1.7, YY / 1.3, 1.0, 3) - 0.5)
    T.lift((((XX - x - 1.5) / 6.4) ** 2 + ((YY - y - 1.4) / 1.7) ** 2 + rag < 1), 1.3)                       # its near lip, thrown up in the light
    T.put(((XX - x - 2.6) / 4.6) ** 2 + ((YY - y + 0.4) / 1.9) ** 2 + rag < 1, 'au_goldsand', whole(2.6 + 0.8 * (YY - y + 1), 2))
    T.lift(((XX - x - 19) / 5.5) ** 2 + ((YY - y - 0.6) / 1.4) ** 2 < 1, 1.2)
    T.lift((np.abs(XX - x - 20) < 5) & (YY == y + 1), -2.0)
    for y0, xa, xb, step in P['clouds']:
        T.put(box(xa, y0, xb, y0) & T.isa('au_goldday'), 'au_goldday', step)
    return T


# ---- the story, pose by pose: the dog's drawing, its left column as a share of the way from the hole to the step, and whether it faces right
STORY = {}
for _p in range(BEATS):
    STORY[_p] = ('dig%d' % (_p % 2), 0.0, False)
STORY.update({6: ('tug', 0.0, False), 7: ('hold', 0.0, False), 8: ('hold', 0.0, False), 9: ('turn', 0.08, False), 10: ('trot0', 0.2, True), 11: ('trot1', 0.4, True), 12: ('trot0', 0.6, True), 13: ('trot1', 0.8, True), 14: ('trot0', 0.95, True),
              15: ('put', 1.0, True), 16: ('hold', 0.93, True), 17: ('sit0', 0.92, True), 18: ('sit1', 0.92, True), 19: ('sit0', 0.92, True), 20: ('turn', 0.92, False),
              21: ('trot0', 0.8, False), 22: ('trot1', 0.6, False), 23: ('trot0', 0.4, False), 24: ('trot1', 0.33, False), 25: ('up', 0.3, False), 26: ('up', 0.3, False), 27: ('hold', 0.3, False), 28: ('leap', 0.14, False), 29: ('tug', 0.0, False)})
MOUTH = {'hold': (0, 5), 'trot0': (0, 5), 'trot1': (0, 5), 'put': (0, 5), 'turn': (3, 6)}          # the ball's top left pixel in a drawing that faces left


BALL_AT = 1.12                                                      # where the ball is set down, metres along the landing
FLY = {23: 0.0, 24: 0.31, 25: 0.52, 26: 0.84, 27: 1.0, 28: 1.0, 29: 1.0, 6: 1.0}                                         # how far the thrown ball has come, from the hand to the hole; pose 6: found again


def ball(T, x, y):
    for dx, dy, s in ((0, 0, 7.4), (1, 0, 5.4), (0, 1, 4.6), (1, 1, 3.2)):
        T.dot(x + dx, y + dy, 'au_paint_red', s)


KICK = {1: [(15, -3), (16, -4), (16, -3), (17, -5), (18, -4), (15, -6)], 2: [(19, -7), (20, -8), (20, -6), (22, -8), (22, -6), (24, -7), (17, -10)], 3: [(25, -6), (26, -8), (27, -5), (29, -6), (30, -3), (25, -3), (19, -12)]}


def grains(T, art, p):
    """The sand it throws out behind: every kick is a clump that opens into a fan, three poses in the air; one clod goes high and lands on the striped towel."""
    x, y = PLAN[art]['dig']
    for age in (3, 2, 1):
        k = (p - age + 1) % BEATS
        if not STORY[k][0].startswith('dig'):
            continue
        for i, (dx, dy) in enumerate(KICK[age]):
            jx, jy = (int(3 * _hash(i, k % 4, 5 + age)) - 1, int(3 * _hash(i, k % 4, 9 + age)) - 1) if i < len(KICK[age]) - 1 else (0, 0)
            gx, gy = x + dx + jx * (age > 1), y + dy + jy
            T.dot(gx, gy, 'au_goldsand', 8.4 if i % 3 else 7.0)
            if i % 3 == 1 and age < 3:
                T.dot(gx + 1, gy, 'au_goldsand', 8.0)
                T.dot(gx + 1, gy + 1, 'au_goldsand', 3.4)


def bay(T, art, p):
    """The flat bay: gold under the horizon, green towards us, with level streaks that drift by one of their own repeats in a loop."""
    h = PLAN[art]['eye'][2]
    on = T.isa('au_goldbay')
    d = YY - h
    n = pvn(XX / 5.0 + 6.0 * p / BEATS, d / 1.1, 6, 4)
    T.put(on, 'au_goldbay', whole(7.6 - 0.42 * d + 2.6 * (n - 0.5) * np.minimum(1, d / 3.0 + 0.2), 2))


# the arm that comes out of the open door, for each pose: the shoulder, the elbow and the hand, from the door's right edge and the row of the landing
ARM = {20: ((0, -7), (0, -7), (0, -5)), 21: ((0, -8), (0, -6), None), 22: ((0, -6), (-1, -5), (-2, -8)), 23: ((0, -7), (-4, -8), (-8, -10)), 24: ((0, -7), (-4, -6), (-8, -7)), 25: ((0, -6), (-2, -6), (-5, -5)), 26: ((0, -6), (0, -6), (-1, -6))}


def door_edge(art):
    """The last dark column of the open door and the row of its sill."""
    return spot(art, 1, HUTS[1]['door'][0] + HUTS[1]['door'][1] - 0.06, 0.0)[0], spot(art, 1, 0.9, 0.0)[1]


def arm(T, art, p):
    """The owner's arm, always from behind the door's right edge: a cream sleeve, a brown forearm two pixels thick and a hand. In pose 21 it closes on the ball."""
    if p not in ARM:
        return
    x0, y0 = door_edge(art)
    shoulder, elbow, hand = ARM[p]
    if hand is None:
        rest = spot(art, 1, BALL_AT)
        hand = rest[0] - x0 + 1, rest[1] - y0 - 3
    for (xa, ya), (xb, yb), ramp, step in ((shoulder, elbow, 'au_cloth_white', 6.4), (elbow, hand, 'au_skin', 4.8)):
        m = max(abs(xb - xa), abs(yb - ya), 1)
        for i in range(1 if ramp == 'au_skin' and m > 1 else 0, m + 1):
            x, y = x0 + round(xa + (xb - xa) * i / m), y0 + round(ya + (yb - ya) * i / m)
            for dx, dy in ((0, 0), (-1, 0), (0, 1), (-1, 1)):
                T.dot(x + dx, y + dy, ramp, step - 1.4 * dy)
    if p in (23, 24):                                                      # an open hand after the throw
        T.dot(x0 + hand[0] - 1, y0 + hand[1] - 1, 'au_skin', 5.4)


def dusting(T, art, p):
    """Sand that lands on the striped towel slides down it and drops off."""
    x, y = spot(art, 2, 0.35, OUT)
    for i, (dx, q) in enumerate(((1, 31), (3, 1), (0, 3), (2, 5))):
        age = (p - q) % BEATS
        if age < 6:
            T.dot(x + dx, y - 1 + age, 'au_goldsand', 6.6)
            if age < 4:
                T.dot(x + dx + (1 if dx < 3 else -1), y - 1 + age, 'au_goldsand', 5.6)


GULL = {'look': ['.www..', 'rwkw..', '..www.', '..wggg', '..wwgk', '...r..'], 'back': ['.www..', '.wkwr.', '..www.', '..wggg', '..wwgk', '...r..']}


def gull(T, art, p):
    """In the art a silver gull stands on the ridge and turns its head after the ball."""
    if art:
        eye, us = lay_out(art)
        x, y = eye.at(us[1] + 1, RIDGE + 0.14)
        T.sprite(GULL['back' if 11 <= p < 24 else 'look'], int(x) - 2, int(y) - 1, {'w': ('au_cloth_white', 8.0), 'g': ('au_iron', 6.0), 'k': ('au_iron', 0.6), 'r': ('au_paint_red', 5.0)})


_STILL = {}


def scene(p, art):
    P = PLAN[art]
    if art not in _STILL:
        _STILL[art] = still(art)
    T = _STILL[art].copy()
    bay(T, art, p)
    dusting(T, art, p)
    gull(T, art, p)
    name, share, right = STORY[p]
    (x0, y0), (x1, y1) = P['dig'], P['put']
    x, foot = int(round(x0 + (x1 - x0) * share)), int(round(y0 + (y1 - y0) * share))
    rest = spot(art, 1, BALL_AT)
    if 16 <= p <= 21:
        ball(T, rest[0], rest[1] - 1)
    dog(T, name, x + (3 if name == 'turn' else 0), foot, right)
    if 7 <= p <= 15:
        dx, dy = MOUTH[name]
        n = len(DOG[name][0])
        ball(T, x + (3 if name == 'turn' else 0) + (n - 2 - dx if right else dx), foot - len(DOG[name]) + 1 + dy)
    arm(T, art, p)
    if p == 22:
        xa, ya = door_edge(art)
        ball(T, xa - 3, ya - 10)
    if p in FLY:
        f = FLY[p]
        xa, ya = door_edge(art)
        xa, ya = xa - 11, ya - 12
        ball(T, int(round(xa + (x0 + 2 - xa) * f)), int(round(ya + (y0 - 1 - ya) * f - 28 * f * (1 - f))))
    grains(T, art, p)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'sand')


if __name__ == '__main__':
    skies = {'goldday': [(y, pk.shade('au_goldday', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
