"""prairie-barn-owls: barn owls leave the loft of an old red barn that leans on the South Dakota prairie, for a 64x64 LED panel.

The picture. An old, empty barn stands alone on a low rise, left of the middle: red paint worn off to silver boards, a sagging gambrel roof with a few shingles gone, and the whole frame racked to the right. Low gold light comes from the left, so the
gable is bright, the long side dark, and the barn's shadow runs away over the grass. Behind it stands one far thunderhead, peach and rose toward the sun. Long June grass, a few coneflowers and wild roses fill the lower third.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). A barn owl comes up behind the loft's sill, looks round, drops out on opening wings, levels off and sails over the grass on long slow wingbeats, its shadow running below it, and off the panel on the right. The second does the same
behind it, a little lower. The loft is dark for a moment; then the first owl's face shows over the sill again. All the while the wind runs through the grass in bright bands, and a board that hangs by one nail swings a little. Frame 0 shows one owl out
over the grass and the other in the door.

The face. The barn is smaller and stands wholly below the date, the thunderhead keeps to the right side column, and the sky behind the text is plain. Nothing at x 10-54 above row 28 changes.

Helpers of its own: Barn (a racked gambrel barn from a few measures), thunderhead, grass and wave (combed grass and the wind in it), blades (near grass), shadow and owls.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'prairie-barn-owls'
FRAMES, SPEED = 48, 200
META = {"title": "Prairie Barn", "category": "nature",
        "description": "Evening on the South Dakota prairie: two barn owls drop from the loft of an old red barn that leans in the wind, and glide away low over the long "
                       "grass. #southdakota #barnowl #pixelart"}
TEXT = ('#1C1250', '#520A30')         # the series' day pair, dark on pale

# The series' ramps, as badlands_sunrise.py sets them, and three of this design's own: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # long evening sky: violet blue (0-2), mauve (3-4), rose (5-6), apricot (7-8), gold (9-10)
    'sd_evening': pk.make_ramp(['#6474CC', '#9A8EDA', '#D49CCE', '#FAAEA4', '#FFCA7C', '#FFEAA0']),
    # thunderheads and haze: violet blue (0-2), lilac (3-4), mauve rose (5-6), peach (7-8), cream (9-10)
    'sd_cloud': pk.make_ramp(['#5A62B0', '#8484CC', '#B4A2DA', '#E8BCD2', '#FFD8C0', '#FFF6E0']),
    # badlands rose beds: violet shade (0-2), plum rose (3-4), coral rose (5-6), coral pink (7-8), sunlit peach (9-10)
    'sd_rose': pk.make_ramp(['#3C2470', '#6C3A8C', '#AC4C88', '#E86C78', '#FF9C88', '#FFD4B0']),
    # June grass: violet blue (0-1), teal (2-3), green (4-5), fresh green (6-7), evening gold green (8-10)
    'sd_grass': pk.make_ramp(['#1C2C64', '#1A5C6C', '#2E905C', '#70BA50', '#BCDC62', '#FAF4A0']),
    # far prairie in haze: blue (0-2), blue green (3-4), sea green (5-6), soft green (7-8), pale gold (9-10)
    'sd_prairie': pk.make_ramp(['#44609C', '#4E86A4', '#66A890', '#9CC884', '#D2E28C', '#FFF2B8']),
    # sweet clover and other yellow flowers: teal green (0-1), leaf green (2-3), gold green (4), gold (5-6), yellow (7-8), pale (9-10)
    'sd_clover': pk.make_ramp(['#1E5C68', '#4C9C54', '#C2D040', '#FCCE30', '#FFE65C', '#FFFAC0']),
    # red barn paint: wine (0-2), barn red (3-4), clear red (5-6), coral (7-8), sunlit edge (9-10)
    'sd_barn': pk.make_ramp(['#420E42', '#841A48', '#C82C40', '#F05844', '#FF9C70', '#FFDEB4']),
    # cream paint and white plumage: blue shade (0-2), pale blue (3-4), lilac white (5-6), cream (7-8), white (9-10)
    'sd_white': pk.make_ramp(['#5468B4', '#8698D4', '#BAC4EC', '#E6E0F2', '#FFF0DE', '#FFFEF4']),
    # coats of bison, deer and prairie dog, brown hair: ink plum (0-1), dark brown (2-3), russet (4-5), tan (6-7), buff (8-9), cream (10)
    'sd_hide': pk.make_ramp(['#24143C', '#52284A', '#8C4A4A', '#C07C5C', '#E8B484', '#FFEACA']),    # boards that have lost their paint: plum shade (0-2), violet grey (3-4), silver lilac (5-6), warm silver (7-8), sunlit (9-10)
    'sd_loft_board': pk.make_ramp(['#2E1C4A', '#58487C', '#8C7EA6', '#BEB0BE', '#E8D4C4', '#FFF0D8']),
    # old shingles: ink plum (0-1), violet slate (2-4), mauve (5-6), rosy silver (7-8), sunlit (9-10)
    'sd_loft_shingle': pk.make_ramp(['#1E1440', '#3A2E66', '#5E5088', '#9078A0', '#CCA4AC', '#FFDCB8']),
    # a barn owl's back and wings: plum brown (0-1), brown (2-3), tawny gold (4-5), golden buff (6-7), pale buff (8-9), cream (10)
    'sd_loft_owl': pk.make_ramp(['#3A1C3C', '#7A4234', '#B8742E', '#E8A848', '#FFD48A', '#FFF4D0']),
})
FINE = ('sd_evening',)                # the ramp laid in quarter steps; the others in half steps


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


def curve(pts, x):
    """A smooth line through (x, row) points."""
    xs, ys = np.array([p[0] for p in pts], float), np.array([p[1] for p in pts], float)
    x = np.asarray(x, float)
    i = np.clip(np.searchsorted(xs, x, side='right') - 1, 0, len(xs) - 2)
    t = np.clip((x - xs[i]) / (xs[i + 1] - xs[i]), 0, 1)
    h = xs[i + 1] - xs[i]
    m = np.gradient(ys, xs)
    return ((2 * t ** 3 - 3 * t ** 2 + 1) * ys[i] + (t ** 3 - 2 * t ** 2 + t) * h * m[i]
            + (3 * t ** 2 - 2 * t ** 3) * ys[i + 1] + (t ** 3 - t ** 2) * h * m[i + 1])


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour, so that light (a shaft of sun, a lamp, a
    shadow) can be laid on afterwards along each material's own ramp and never turns grey. A step of -1: nothing."""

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

    def sprite(self, rows, x0, foot, legend, flip=False, light=0.0):
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}."""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in legend:
                    self.dot(x0 + i, foot - len(rows) + 1 + j, legend[ch][0], legend[ch][1] + light)

    def lay(self, im, lift=None, only=None):
        """Colour it over im. lift: steps added per pixel; only: the ramps that take the lift."""
        for i, name in enumerate(self.names):
            on = self.name == i
            s = self.step
            if lift is not None and (only is None or name in only):
                s = s + lift
            im[on] = colours(name, whole(s, 4 if name in FINE else 2))[on]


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


def sky(T, stops, glow=None, ramp='sd_evening'):
    """The sky: stops of (row, step of the ramp); glow: (column, row, reach, lift, how flat it lies) round a low sun or lamp."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


# ---- the sky's far cloud

def thunderhead(T, lobes, base, lit=8.8):
    """A far thunderhead: lobes of (column, row, radius across, radius up, steps darker), back ones first, few, large and unlike, each shaded as its own ball with its sunny side to the left, peach to rose to lilac; the foot ends level at row `base`."""
    for x, y, a, b, less in lobes:
        u, v = (XX - x) / a, (YY - y) / b
        n = vn(XX, YY, 3.0, 41) - 0.5
        on = (u * u + v * v <= 1.0 + 0.5 * n) & (YY <= base)
        ball = np.hypot(u + 0.55, 0.7 * v + 0.40) + 0.34 * (vn(XX, YY, 3.4, 43) - 0.5)
        tone = np.select([ball < 0.48, ball < 0.80, ball < 1.10, ball < 1.35], [lit, lit - 1.0, lit - 2.1, lit - 3.3], lit - 4.4)
        T.put(on, 'sd_cloud', whole(np.clip(tone - less, 3.0, 9.4), 2))


# ---- the barn

class Barn:
    """An old gambrel barn seen past its near corner: the gable in the sun, the long side and the roof in shade, the whole frame racked to the right. x, foot: the gable's left corner on the ground; wide, long: the gable's and the side's columns;
    eave, knee, peak: heights in rows; lean: columns the frame goes right for each row up; drop, rise: how many rows the ground line falls along the gable and climbs along the side; loft: (its middle across the gable, columns wide, sill height, rows high); door: (from, to across the gable, rows high); sag: rows the roof sinks in its middle; gone: patches of missing shingles."""
    KNEE = 0.13                       # how far in from each wall the roof breaks

    def __init__(self, x, foot, wide, long, eave, knee, peak, lean, drop, rise, loft, door, sag, gone):
        self.x, self.foot, self.wide, self.long, self.eave, self.knee, self.peak, self.lean = x, foot, wide, long, eave, knee, peak, lean
        self.drop, self.rise, self.loft, self.door, self.sag, self.gone = drop, rise, loft, door, sag, gone

    def at(self, u, v, h):
        """The panel's (column, row) of a spot u across the gable (0 to 1), v along the side (0 to 1), h rows up."""
        h = h * (1 - 0.05 * v)
        return self.x + u * self.wide + v * self.long + self.lean * h, self.foot + u * self.drop - v * self.rise - h

    def paint(self, T, loose=0):
        """loose: how many columns the foot of the hanging board has swung."""
        W, k = self.wide, self.lean
        # the side wall, in shade: boards of dull red and bare silver
        cx, cy = self.at(1, 0, 0)
        v = np.clip((XX - cx - k * (cy - YY)) / (self.long - k * self.rise), 0, 1)
        h = cy - v * self.rise - YY
        on = poly([self.at(1, 0, 0), self.at(1, 1, 0), self.at(1, 1, self.eave), self.at(1, 0, self.eave)])
        j = np.floor(v * self.long / 2)
        bare = _hash(j, 0 * j, 5) * 1.0 + 0.5 * (vn(j * 3, h, 4.0, 8) - 0.5) + 0.35 * (1 - h / self.eave) > 0.86
        T.put(on, 'sd_barn', whole(2.5 + 1.1 * (_hash(j, 0 * j, 3) - 0.5) - 0.8 * (h > self.eave - 1.6), 2))
        T.put(on & bare, 'sd_loft_board', whole(3.2 + 0.8 * (_hash(j, 0 * j, 4) - 0.5) - 0.8 * (h > self.eave - 1.6), 2))
        # the roof: the steep lower slope and the flatter upper one, their lines sagging between the gables
        s = np.clip((XX - self.at(0.5, 0, self.peak)[0]) / self.long, 0, 1)
        droop = self.sag * 4 * s * (1 - s)

        def line(u, h0, share):
            (xa, ya), (xb, yb) = self.at(u, -0.04, h0), self.at(u, 1.04, h0)
            return ya + (yb - ya) * (XX - xa) / (xb - xa) + share * droop
        eave, knee, ridge = line(1.04, self.eave - 0.8, 0.35), line(1 - self.KNEE, self.knee, 0.75), line(0.5, self.peak, 1.0)
        end = int(self.at(0.5, 1.04, self.peak)[0]) - 2
        ridge[:, end:] = ridge[:, end:end + 1]                   # the far gable's tip stays level, or it is a chimney
        low = poly([self.at(1.04, -0.04, self.eave - 0.8), self.at(1.04, 1.04, self.eave - 0.8), self.at(1 - self.KNEE, 1.04, self.knee - 3), self.at(1 - self.KNEE, 1.04, self.knee + 2), self.at(1 - self.KNEE, -0.04, self.knee + 2)])
        up = poly([self.at(1 - self.KNEE, -0.04, self.knee - 3), self.at(1 - self.KNEE, 1.04, self.knee - 3), self.at(0.5, 1.04, self.peak + 2), self.at(0.5, -0.04, self.peak + 2)])
        low &= (YY >= knee - 0.5) & (YY < eave + 0.5)
        up &= (YY >= ridge - 0.5) & (YY < knee + 0.5)
        t = (YY - knee) / np.maximum(1, eave - knee)
        course = np.floor((YY - knee) / 2)
        T.put(low, 'sd_loft_shingle', whole(2.9 - 0.7 * t + 0.9 * (_hash(np.floor((XX + course) / 3), course, 6) - 0.5), 2))
        course = np.floor((YY - ridge) / 2)
        T.put(up, 'sd_loft_shingle', whole(4.6 + 0.9 * (_hash(np.floor((XX + course) / 3), course, 7) - 0.5), 2))
        for x in range(int(self.at(0.5, 0, self.peak)[0]), int(round(self.at(0.5, 1.04, self.peak)[0]))):
            T.dot(x, round(ridge[0, x]), 'sd_loft_shingle', 7.4)
        T.put(low & (YY < knee + 0.5), 'sd_loft_shingle', 5.6)
        for x, y, rows in self.gone:
            for j_, row in enumerate(rows):
                for i_, ch in enumerate(row):
                    if ch != '.':
                        T.dot(x + i_, y + j_, *{'#': ('sd_loft_shingle', 0.6), 'r': ('sd_loft_board', 3.4), 'l': ('sd_loft_shingle', 7.0)}[ch])
        # the gable, in the low sun
        h = (self.foot - YY + self.drop / W * (XX - self.x)) / (1 + k * self.drop / W)
        u = (XX - self.x - k * h) / W
        K = self.KNEE
        roof = np.interp(u, [0, K, 0.5, 1 - K, 1], [self.eave, self.knee, self.peak, self.knee, self.eave])
        on = (u >= 0) & (u <= 1) & (h >= -0.5) & (h <= roof)
        j = np.floor(u * W / 2)
        tone = 5.9 - 1.0 * u + 1.1 * (_hash(j, 0 * j, 13) - 0.5) - 0.9 * (h > roof - 1.6) * (u > 0.12)
        T.put(on, 'sd_barn', whole(tone, 2))
        bare = _hash(j, 0 * j, 17) + 0.7 * (vn(j * 3.1, h, 5.0, 18) - 0.5) + 0.55 * (1 - h / self.eave) > 0.84
        T.put(on & bare, 'sd_loft_board', whole(7.0 - 1.0 * u + 1.2 * (_hash(j, 0 * j, 19) - 0.5), 2))
        a, b, high = self.door
        sill = on & (u >= a) & (u <= b) & (h <= high)
        T.put(sill, 'sd_loft_board', whole(5.0 + 1.0 * (np.floor(u * W / 2) % 2), 2))
        T.put(sill & (u > b - 2.0 / W), 'sd_barn', 0.4)
        # the loft's open door, black inside, with a bare sill
        mid, broad, low_, rows = self.loft
        c, r = self.at(mid, 0, low_)
        r = round(r)
        left = np.round(c - broad / 2 + k * (r - YY - 1))
        T.put((YY >= r - rows) & (YY < r) & (XX >= left) & (XX < left + broad), 'sd_barn', 0.2)
        T.put((YY == r) & (XX >= round(c - broad / 2) - 1) & (XX <= round(c - broad / 2) + broad), 'sd_loft_board', 8.2)
        self.perch = int(round(c - broad / 2)) + broad - 5, r - 1
        # the roof's edge, jutting past the wall at the eaves: gold toward the sun, cool on the far slope
        def along(pts, thick):
            on_ = np.zeros((N, N), bool)
            for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
                n = int(max(abs(xb - xa), abs(yb - ya)) * 4) + 1
                for q in range(n + 1):
                    c, r = xa + (xb - xa) * q / n, ya + (yb - ya) * q / n
                    for w in range(thick):
                        if 0 <= round(r) < N and 0 <= round(c) + w < N:
                            on_[int(round(r)), int(round(c)) + w] = True
            return on_
        T.put(along([self.at(1.10, 0, self.eave - 1.6), self.at(1 - K, 0, self.knee + 0.6), self.at(0.5, 0, self.peak + 0.8)], 1), 'sd_loft_shingle', 7.2)
        T.put(along([self.at(-0.07, 0, self.eave - 1.6), self.at(K, 0, self.knee + 0.6), self.at(0.5, 0, self.peak + 0.8)], 1), 'sd_barn', 9.0)
        # a side board that hangs by one nail, over the gap it has left
        x, y = self.at(1, 0.42, self.eave * 0.62)
        x, y = int(round(x)), int(round(y))
        n = int(self.eave * 0.5)
        for j_ in range(n):
            for i_ in range(2):
                T.dot(x + i_ - int(round(k * j_)), y + j_, 'sd_barn', 0.5)
        for j_ in range(n):
            for i_ in range(2):
                T.dot(x + i_ + 1 + int(round((0.16 * loose) * j_)), y + j_, 'sd_loft_board', 5.6 - 1.4 * i_)


# ---- the long grass

def wave(p, x, y, top):
    """The steps the wind adds at a place and pose: a bright crest with a soft trough behind it, two of them a loop, running to the right."""
    d = y - top
    u = (x * 0.9 - d * 1.5 + 5 * np.sin(x / 11.0 + d / 7.0)) / 60.0 - p / (BEATS / 2)
    u = u - np.floor(u)
    return np.where(u < 0.42, 2.0 * np.sin(u / 0.42 * math.pi) ** 2, -0.9 * np.sin((u - 0.42) / 0.58 * math.pi) ** 2) * np.clip(d / 6, 0.3, 1)


def grass(T, P, p=0):
    """Long June grass below the rise's crest, combed over to the right by the wind: long leaning streaks, short and fine far off, on broad soft swells, with the barn's shadow across it."""
    top = np.round(curve(P['rise'], XX))
    d = YY - top
    far = np.clip(d / 15, 0, 1)
    size = 0.62 + 0.55 * far
    along, over_ = (XX - 0.75 * YY) / size, (YY + 0.46 * XX - 1.6 * np.sin(XX / 9.0)) / size
    streak = vn(along / 11.0, over_ / 1.3, 1.0, 12) - 0.5
    fine = vn(along / 4.0, over_ / 0.9, 1.0, 19) - 0.5
    swell = vn((XX - 0.6 * YY) / 17.0, (YY + 0.3 * XX) / 6.5, 1.0, 25) - 0.5
    near = np.clip((YY - 55 - 1.5 * np.sin(XX / 5.0)) / 4, 0, 1)
    s = 5.1 - 1.0 * far + (3.2 * streak + 0.4 * fine) * (1 - 0.8 * near) + 1.5 * swell * (1 - 0.6 * near) + 0.6 * (d < 1)
    s = s + near * (2.0 - s) * 0.8
    dark = poly(P['shade']) & (d >= 0)
    s = np.where(dark, s - 1.9, s) + wave(p, XX, YY, top) * np.where(dark, 0.6, 1.0)
    T.put(d >= 0, 'sd_grass', whole(np.clip(s, 1.2, 8.0), 1))


def blades(T, clumps, p):
    """Clumps of long near grass laid by hand, far ones first: (column, foot row, rows tall, blades). Blades stand two to four columns apart and all bow to the right together, so that they never cross; dark at the foot, lit toward the tip, unlike in height. A gust bows
    their upper half a column further."""
    for c, (x, foot, tall, many) in enumerate(clumps):
        gust = int(float(wave(p, x, 60, 47)) > 1.0)
        at = 0.0
        for b in range(many):
            h = tall * (0.42 + 0.58 * float(_hash(float(b), float(c), 61)))
            tone = 8.0 - 1.9 * float(_hash(float(b), float(c), 63))
            n = int(round(h))
            for j in range(n + 1):
                u = j / tall
                T.dot(x + at + tall * (0.18 * u + 0.34 * u * u) + gust * (j > n * 0.55), foot - j, 'sd_grass', whole(4.0 + (tone - 4.0) * (j / max(1, n)), 1))
            at += 2 + round(1.6 * float(_hash(float(b), float(c), 65)))


# prairie flowers: a coneflower's drooping petals under a copper cone, a wild rose, and a yellow one
FLOWERS = {'cone': ['.kk', 'pkq', 'pqq', 'ps.', '.s.', '.s.', '..s'], 'rose': ['.pp.', 'pyqp', '.qq.', '.s..'], 'gold': ['gg.', 'gko', '.s.', '.s.']}
FLOWER_INK = dict(k=('sd_hide', 4.6), p=('sd_rose', 7.4), q=('sd_rose', 5.6), r=('sd_rose', 4.6), s=('sd_grass', 4.6), y=('sd_clover', 7.4), g=('sd_clover', 7.0), o=('sd_clover', 5.2))


# ---- the owls, drawn by hand

# at the loft door, facing us: c pale face and breast, e eye, n bill, a b crown and shoulders
OWL_INK = dict(c=('sd_white', 8.8), e=('sd_loft_owl', 0.0), n=('sd_loft_owl', 7.0), a=('sd_loft_owl', 5.4), b=('sd_loft_owl', 6.8), w=('sd_white', 7.8))
OWL = {'front': ['.bbb.', 'bcbcb', 'cecec', 'ccncc', 'acccb', 'bawab', 'bwwwb'],
       'side': ['.bbb.', 'bbcbc', 'bbece', 'bccnc', 'baccc', 'bbawa', 'bbwww']}
# in the air, seen from a little above and behind, going right with the head turned: a long level wingspan in tawny gold (a, b) with dark bars and tips (d) and a pale trailing edge (w), a small round head with a white face (c) and two eyes (e),
# a short square tail. The gold is deeper than at the door, so that it holds against the pale far prairie
FLY_INK = dict(OWL_INK, a=('sd_loft_owl', 4.0), b=('sd_loft_owl', 5.6), d=('sd_loft_owl', 2.2), c=('sd_white', 9.0), w=('sd_white', 7.4))
FLY = {  # each drawing: its rows, and the row of the shoulders; the middle of the body stands in column 8
    'half': (['........bb.......', '.......bccc......', '....ab.bece.ba...', '....babbccbbab...', '....dabbbbbbad...', '.....wabbbaw.....', '......wbbbw......', '.......dad.......'], 3),
    'open': (['.........bb......', '...d....bccc..d..', '..dab...bece.bad.', '..wbabbbbccbbabw.', '...wwbabbbbabww..', '.....wwbabbw.....', '.......bab.......', '......dad........'], 3),
    'up': (['d...............d', 'bd.............db', 'bab......bb...bab', '.bbab...bccc.babw', '.wbbabbbbece.bbw.', '..wwbabbbccbbaw..', '....wwbabbbww....', '......wbab.......', '......bab........', '......dad........'], 5),
    'glide': (['.........bb......', '........bccc.....', 'dab.....bece..bad', 'bbabbbabbccbabbab', '.wbbabbbbbbbabbw.', '..wwwwbabbbwwww..', '......wbab.......', '......bab........', '......dad........'], 3),
    'down': (['.........bb......', '........bccc.....', '........bece.....', '....bbabbccbabb..', '..babbabbbbbabbb.', '.babwwwbabbwwwbab', 'bdw....bab....wdb', '.......dad.......'], 3)}


PLAN = {
    True: dict(sky=[(0, 0.25), (10, 1.75), (20, 3.75), (30, 6.0), (38, 8.0), (44, 9.0)], glow=(-6, 40, 30, 1.6, 0.5), horizon=43,
               cloud=[(61, 7, 7, 5.5, 0), (66, 16, 12, 10, 1.1), (57, 18, 7.5, 7, 0.2), (64, 29, 13, 9, 1.6), (53, 29, 8, 6.5, 0.6), (47, 36, 7, 4.5, 1.0), (59, 37, 11, 6, 1.9)], base=40,
               rise=[(0, 47.5), (12, 46.5), (30, 47), (44, 48.5), (63, 50.5)], shade=[(22, 46), (43, 45), (64, 48), (64, 56), (46, 54), (34, 51)],
               barn=dict(x=4.5, foot=47.6, wide=19, long=18, eave=14, knee=22.5, peak=29, lean=0.38, drop=1.2, rise=1.6, loft=(0.50, 7, 15.4, 8), door=(0.16, 0.58, 8.5), sag=1.8,
                         gone=[(37, 24, ['.##', '##.']), (32, 22, ['##']), (41, 31, ['#r#', '.##'])]),
               blades=[(5, 49, 4, 2), (22, 50, 4, 2), (36, 50, 4, 2), (14, 60, 7, 3), (44, 61, 7, 3), (28, 61, 7, 2), (-5, 65, 13, 4), (7, 67, 14, 4), (21, 66, 13, 4), (35, 67, 14, 4), (47, 66, 13, 4), (58, 67, 12, 3)],
               flowers=[('cone', 5, 61), ('cone', 8, 63), ('rose', 21, 60), ('gold', 29, 63), ('cone', 36, 63), ('rose', 59, 62)],
               away=[(1, 1), (12, 8), (17, 11), (21, 12), (25, 12), (29, 12), (33, 12), (37, 12), (41, 11), (45, 10), (49, 9), (53, 8)],
               away2=[(1, 1), (12, 8), (17, 11), (21, 13), (25, 14), (29, 14), (33, 14), (37, 14), (41, 13), (45, 13), (49, 12), (53, 11)]),
    False: dict(sky=[(0, 1.75), (12, 2.75), (22, 4.5), (28, 6.0), (36, 8.0), (44, 9.0)], glow=(-6, 40, 26, 1.4, 0.45), horizon=45,
                cloud=[(63, 11, 6, 5.5, 0), (67, 20, 11, 9, 1.1), (60, 22, 6.5, 6.5, 0.2), (65, 32, 11, 8, 1.6), (56, 32, 7, 6, 0.6), (51, 38.5, 7, 4, 1.0), (62, 39, 10, 5, 1.9)], base=42,
                rise=[(0, 49.5), (12, 48.5), (28, 49), (42, 50), (63, 51.5)], shade=[(19, 48), (36, 47), (64, 49), (64, 57), (44, 55), (30, 52)],
                barn=dict(x=0.5, foot=49.6, wide=16, long=15, eave=11.4, knee=18.4, peak=23.6, lean=0.38, drop=1.0, rise=1.3, loft=(0.50, 7, 12.0, 7), door=(0.16, 0.58, 7.0), sag=1.4,
                          gone=[(28, 31, ['.##', '##.']), (33, 36, ['#r#', '.##'])]),
                blades=[(3, 51, 3, 2), (18, 52, 4, 2), (30, 52, 3, 2), (14, 61, 6, 3), (44, 62, 6, 3), (28, 62, 6, 2), (-5, 66, 12, 4), (7, 68, 13, 4), (21, 67, 12, 4), (35, 68, 13, 4), (47, 67, 12, 4), (58, 68, 11, 3)],
                flowers=[('cone', 5, 62), ('rose', 21, 61), ('gold', 29, 63), ('cone', 36, 63), ('rose', 59, 62)],
                away=[(1, 1), (10, 6), (15, 8), (19, 9), (23, 9), (27, 9), (31, 9), (35, 9), (39, 9), (43, 8), (47, 7), (51, 6), (55, 5)],
                away2=[(1, 1), (10, 6), (15, 8), (19, 10), (23, 11), (27, 11), (31, 11), (35, 11), (39, 11), (43, 10), (47, 10), (51, 9), (55, 8)]),
}

# the story by pose, counted from the moment the first owl stands in the door; FIRST turns the loop so that frame 0 shows one owl out over the grass and the other in the door
FIRST = 10
WINGS = ['half', 'open', 'glide', 'up', 'glide', 'down', 'glide', 'glide', 'up', 'up', 'glide', 'glide', 'glide']
UNDER = 13                            # rows from an owl's shoulders down to its shadow on the grass
OFF, OFF2, NEXT, BACK = 4, 14, 8, 28          # when the first and the second owl leave, when the second steps into the door, when the first is back in it


def shadow(T, x, y):
    """The small soft shadow of a flying owl on the grass: its middle at column x, row y."""
    d = np.hypot((XX - x) / 5.0, (YY - y) / 1.5)
    on = (d < 1) & (T.name == T.index('sd_grass'))
    T.step[on] = np.maximum(T.step[on] - np.where(d < 0.7, 1.8, 0.9)[on], 0.6)


def owls(T, P, B, p):
    """Both owls at pose p."""
    q = (p + FIRST) % BEATS
    x, y = B.perch[0] + 2, B.perch[1] - 3
    for start, path in ((OFF, P['away']), (OFF2, P['away2'])):
        i = q - start
        if 0 <= i < len(path) and x + path[i][0] < N + 5:
            cx, cy = x + path[i][0], y + path[i][1]
            rows, at = FLY[WINGS[i]]
            if i > 1:
                shadow(T, cx + 1, cy + UNDER)
            T.sprite(rows, cx - 8, cy + len(rows) - 1 - at, FLY_INK)
    if q < OFF or NEXT <= q < OFF2 or q >= BACK:
        rows = OWL['side' if q in (2, 3, 11, 12, 13) else 'front']
        if q in (NEXT, BACK):                                    # it comes up behind the sill: only its head shows
            rows = rows[:4]
        T.sprite(rows, x - 2, B.perch[1], OWL_INK)


_STILL = {}


def still(art):
    """What never moves: sky, cloud and the far prairie."""
    if art not in _STILL:
        P, T = PLAN[art], Tones()
        sky(T, P['sky'], P['glow'], 'sd_evening')
        thunderhead(T, P['cloud'], P['base'])
        hz = P['horizon']
        T.put(YY >= hz, 'sd_prairie', whole(8.0 - 0.35 * (YY - hz) + 1.0 * (vn(XX / 3, YY, 2.0, 3) - 0.5), 2))
        _STILL[art] = T
    return _STILL[art]


def scene(art, p=0):
    P, S = PLAN[art], still(art)
    T = Tones()
    T.step, T.name, T.names = S.step.copy(), S.name.copy(), list(S.names)
    B = Barn(**P['barn'])
    B.paint(T, int(round(float(wave(p, B.x + 24, 60, 47)))))
    grass(T, P, p)
    blades(T, P['blades'], p)
    for kind, x, foot in P['flowers']:
        rows = FLOWERS[kind]
        bent = int(float(wave(p, x, 62, 47)) > 1.0)
        for j, row in enumerate(rows):
            T.sprite([row], x + (bent if j < len(rows) - 2 else 0), foot - len(rows) + 1 + j, FLOWER_INK)
    owls(T, P, B, p)
    return T


def frame_at(p, art):
    im = np.zeros((N, N, 3))
    scene(art, p).lay(im)
    return im


def film(art):
    poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
    return np.stack([poses[beat(k)] for k in range(FRAMES)])


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'loft')


if __name__ == '__main__':
    skies = {'evening': [(y, pk.shade('sd_evening', s)) for y, s in PLAN[False]['sky'][:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
