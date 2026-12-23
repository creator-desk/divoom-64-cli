"""little-rock-bridges: three bridges glow over the Arkansas River at night, one behind another, while cyclists ride the river trail and a paddle boat holds its place in the coloured water; Arkansas, on a 64x64 LED panel.

The picture. From a rise beside the river the view runs up the water toward a dark hill. The near bridge is an old railway bridge that now carries people and bicycles: bowed through trusses on
stone piers. Behind it stands the one with a lift span between two towers, and beyond that the road bridge, a long flat girder on many piers with small street lamps. Each is one colour at a time,
and the three are always near neighbours in the row teal, blue, violet, rose, amber. Their light lies in the river in long broken level dashes. In front go two cyclists with lamps, and a white
paddle boat with three lit decks and a red stern wheel.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The colour travels up the river: the near bridge changes first, the second follows, then the third, out to amber,
back to teal and home to violet. A cyclist rides off the right edge as one comes in at the left; a gull on a post lifts off as the first goes by and flies out over the river; the boat's wheel turns
and its wake lies across the coloured light.

The loop closes without a jump because the colours swing there and back once along one sine; the trail repeats every 80 columns and the riders cover exactly 80, so whoever leaves on the right comes
in again on the left; the boat gains three pixels on the current and falls back; another gull takes the empty post before the end; the dashes stay where they are and only brighten and dim, once each;
and the points of light on the near bridge stand 32 columns apart and move 32.

The face. Night sky holds the clock, nothing moves above row 28, and all three bridges, the boat and the riders lie below it.

The place. Three bridges at Little Rock are lit together at night: Main Street (a road bridge), Junction (a railway bridge of 1884 with a lift span of 1970, fixed some 11 m over the river and open to
walkers and cyclists since 2008) and the former Rock Island railway bridge of 1899 (bowed steel trusses of 122 m, a trail bridge since 2011). They are seen here from the downstream end, which gives that order. The
high ground is invented, chosen so that no bridge hides the next; the real ones are farther apart, and the motorway bridge between the first two and the near bridge's own lift span are left out.

Scale. One level pinhole camera per version, one vanishing point. Art: f 110, horizon on row 6, the eye 84 m over the river; the near bridge 280 m away (0.39 px a metre: a span of 122 m is 48 px, its
deck 16 m up, its trusses 20 m high), the lift bridge at 520 m, the road bridge at 1200 m, the boat at 205 m (0.54 px a metre: 45 m is 24 px, drawn 27 so that three decks read). The trail runs below the
eye, 15 m away (7.3 px a metre): a bicycle of 1.75 m is 13 px, a rider 14 rows, a gull 7 px. Face: f 80, horizon on row 27, the eye at 68 m; the bridges at 271, 571 and 1330 m."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'little-rock-bridges'
FRAMES, SPEED = 48, 200
META = {"title": "Little Rock Lights", "category": "creative",
        "description": "Night on the Arkansas River at Little Rock: three bridges glow in colours that travel from one to the next, cyclists ride the river trail with their lights on, "
                       "and a paddle boat's windows shake in the water. #arkansas #littlerock #pixelart"}
# the series' light text pair, for night
TEXT = ('#FFF6EA', '#FFD482')

# the series' ramps this picture uses, from hawksbill_crag.py
pk.register_ramps({
    'ar_night': pk.make_ramp(['#080C1E', '#101A36', '#1C2C52', '#34486E', '#667A98', '#C6CCD0']),
    'ar_pine': pk.make_ramp(['#0E1C2A', '#183440', '#2A5048', '#4A6E4A', '#829258', '#C6C286']),
    'ar_slate': pk.make_ramp(['#121826', '#263044', '#424E62', '#687280', '#9CA09E', '#D8D0BC']),
    'ar_river': pk.make_ramp(['#060A1A', '#0E1830', '#1A2C4A', '#344C6A', '#6C849A', '#C6D0D0']),
    'ar_foam': pk.make_ramp(['#3A5068', '#688496', '#9CB2B8', '#CCD6D0', '#EEEADA', '#FFFAEA']),
    'ar_wood': pk.make_ramp(['#1A1622', '#382C32', '#5E4A40', '#8C6E50', '#BE9C6E', '#ECD4A2']),
    'ar_iron': pk.make_ramp(['#0C0E18', '#1E222E', '#363C46', '#585E64', '#8C8A82', '#CEC2A4']),
    'ar_millred': pk.make_ramp(['#280E20', '#5C1828', '#982A2A', '#C84C36', '#EA8A60', '#FFCCA2']),
    'ar_white': pk.make_ramp(['#38425E', '#6A7896', '#9EA8BA', '#CED0CE', '#F0E8D6', '#FFFAEC']),
    'ar_lamp': pk.make_ramp(['#38202E', '#80442E', '#CC7C30', '#FAB648', '#FFDE8E', '#FFF8E0']),
    'ar_heron': pk.make_ramp(['#161C2C', '#303C50', '#526274', '#7E8E9A', '#B2BCBC', '#EAE6D6']),
    'ar_skin': pk.make_ramp(['#30162A', '#66342E', '#A05C3C', '#D69262', '#F6C29A', '#FFE8D2']),
    'ar_hair': pk.make_ramp(['#120E16', '#2C1E22', '#563628', '#885A38', '#C0905C', '#ECD8B0']),
    'ar_denim': pk.make_ramp(['#141C34', '#263654', '#42587C', '#6C84A0', '#A2B4C0', '#DEE4DE']),
    'ar_cloth_red': pk.make_ramp(['#34122E', '#701A32', '#AC2A32', '#DA4E3E', '#F6906E', '#FFD8BE']),
    'ar_cloth_yellow': pk.make_ramp(['#4C303A', '#926232', '#D49A30', '#F8C84C', '#FFE692', '#FFF8D6']),
    'ar_cloth_teal': pk.make_ramp(['#0E2A48', '#125870', '#1C8C92', '#4EC0B4', '#A2E2CE', '#EAF8EA']),
    'ar_cloth_plum': pk.make_ramp(['#22143E', '#482A66', '#76468C', '#A67CB6', '#D6B6D8', '#F6ECF0']),
})
FINE = ('ar_night', 'ar_river')   # quarter steps


# ---- the coloured light: one ramp for each quarter step along teal, blue, violet, rose, amber, all of one lightness, so that a change of colour is no change of brightness
def _oklch(light, chroma, hue):
    """An Oklch colour as a hex string, its chroma lowered until it fits the panel's colours."""
    while True:
        a, b = chroma * np.cos(np.radians(hue)), chroma * np.sin(np.radians(hue))
        q = np.array([light + 0.3963377 * a + 0.2158037 * b, light - 0.1055613 * a - 0.0638541 * b, light - 0.0894841 * a - 1.2914855 * b]) ** 3
        c = np.array([[4.0767416, -3.3077115, 0.2309699], [-1.2684380, 2.6097574, -0.3413193], [-0.0041960, -0.7034186, 1.7076147]]) @ q
        if (c > -0.002).all() and (c < 1.002).all():
            break
        chroma *= 0.96
    c = np.clip(c, 0, 1)
    return hexc([255 * float(v) for v in np.where(c <= 0.0031308, 12.92 * c, 1.055 * c ** (1 / 2.4) - 0.055)])


HUES, CHROMA = (192, 256, 303, 355, 431), (0.115, 0.165, 0.17, 0.17, 0.15)      # teal, blue, violet, rose, amber
GLOWS = 17


def glow_name(u):
    """The ramp at place u along the row of colours, 0 teal to 4 amber."""
    return 'ar_glow_' + 'abcdefghijklmnopq'[int(np.clip(round(u * 4), 0, GLOWS - 1))]


for _i in range(GLOWS):
    _h, _c = np.interp(_i / 4, range(5), HUES), np.interp(_i / 4, range(5), CHROMA)
    # 0-1 night water, 2-5 light in the water, 6-8 lit steel, 9-10 the lamps themselves
    pk.register_ramps({glow_name(_i / 4): [_oklch(li, _c * k * (0.9 if _h > 370 else 1.0), 264 if j == 0 else _h - max(0.0, _h - 330) * max(0.0, 0.55 - 0.11 * j)) for j, (li, k) in enumerate(
        ((0.235, 0.28), (0.29, 0.42), (0.35, 0.6), (0.42, 0.78), (0.49, 0.92), (0.56, 1.0), (0.63, 1.0), (0.70, 0.92), (0.77, 0.8), (0.85, 0.55), (0.93, 0.3)))]})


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


# ---- the view: one level camera high on the river bluff, looking up the river; every size in metres goes through it

class View:
    """f px a metre at 1 m; the horizon on row `h`; the eye `eye` m above the river; the river's vanishing point on column `cx`."""

    def __init__(self, f, h, eye, cx):
        self.f, self.h, self.eye, self.cx = f, h, eye, cx

    def row(self, y, z):
        return self.h + self.f * (self.eye - y) / z

    def per(self, z):
        return self.f / z

    def col(self, x, z):
        return self.cx + self.f * x / z


PLAN = {
    True: dict(view=View(110, 6, 84, 31), sky=((0, 2.8), (12, 4.6)), near=280, mid=520, far=1200, x1=(8, 56), panels=8, chord=(0, 5, 7, 8, 8, 8, 7, 5, 0), lift=(29, 51), rise=1, tower=7, lattice=3,
               boat=(19, 51), path=58, foot=62, gull=(56, 53)),
    False: dict(view=View(80, 27, 68, 31), sky=((0, 1.8), (27, 4.4)), near=271, mid=571, far=1330, x1=(14, 50), panels=6, chord=(0, 4, 6, 6, 6, 4, 0), lift=(31, 48), rise=1, tower=4, lattice=2,
                boat=(22, 55), path=58, foot=62, gull=(56, 53)),
}
DECK, LIFT_DECK, ROAD = 16, 13, 14                       # deck heights over the water, m
BANKS = (-230, 150)                                      # the river's two banks, m from the axis


def tide(p, lag):
    """Where on the row of colours (0 teal .. 4 amber) a bridge stands at pose p: one slow swing there and back in a loop, `lag` poses after the near bridge."""
    return 2 + 2 * np.sin(2 * np.pi * (p - lag) / BEATS)


LAGS = (0, 8 / 3, 16 / 3)


def level(T, x0, x1, y, name, step):
    T.put(box(x0, y, x1, y), name, step)


def stroke(T, x0, y0, x1, y1, name, step):
    for x, y in pk.line(x0, y0, x1, y1):
        T.dot(x, y, name, step)


# ---- land, sky and town

STARS = ((3, 2, 7.6), (20, 1, 8.4), (27, 4, 7.0), (38, 2, 7.4), (47, 1, 8.6), (59, 3, 7.4), (61, 14, 7.0), (4, 13, 7.2), (8, 21, 7.6), (57, 21, 8.0))
# the town on the far left bank: (left column, width, rows above the horizon, lit windows (column, row up))
TOWN = ((0, 5, 3, ((2, 1),)), (5, 4, 5, ((6, 3), (8, 1))), (9, 3, 2, ()), (12, 4, 4, ((13, 2),)), (16, 3, 2, ((17, 1),)), (19, 2, 3, ()), (21, 4, 1, ()))


def ground(T, plan, art):
    v = plan['view']
    rows = [r for r, _ in plan['sky']]
    T.put(YY < v.h + 1, 'ar_night', np.interp(YY, rows, [s for _, s in plan['sky']]))
    for x, y, s in STARS:
        if y < v.h - 3 and (art or not (10 <= x <= 54)):
            T.dot(x, y, 'ar_night', s)
    # the river: paler toward the horizon, where it holds the sky's last light
    d = (YY - v.h) / (N - v.h)
    T.put(YY > v.h, 'ar_river', 4.6 - 1.7 * np.sqrt(np.clip(d, 0, 1)))
    # wooded banks, straight in plan, so both run to the one vanishing point; the river bends away before it gets there
    z = v.f * v.eye / np.maximum(YY - v.h, 0.3)
    left, right = v.col(BANKS[0], z), v.col(BANKS[1], z)
    wob = 1.6 * (vn(XX, YY * 2.0, 5.0, 4) - 0.5)
    land = (YY > v.h) & ((XX < left + wob) | (XX > right + wob) | (YY < v.h + v.f * v.eye / 2300))
    T.put(land, 'ar_pine', whole(1.0 + 1.4 * vn(XX, YY * 1.6, 3.0, 8), 2))
    # a long dark hill on the right, a low town on the left
    top = v.h - np.interp(XX, (22, 30, 38, 45, 50, 56, 63), (0, 1, 2.2, 4.2, 4.6, 3.2, 2.2)) * (1.0 if art else 0.8)
    T.put((YY >= np.round(top)) & (YY <= v.h) & (XX > 22), 'ar_night', 1.4)
    for x, w, tall, lit in TOWN:
        tall = tall if art else min(2, tall)
        T.put(box(x, v.h - tall + 1, x + w - 1, v.h), 'ar_night', 2.0 if (x // 3) % 2 else 1.2)
        for lx, up in lit:
            if up < tall:
                T.dot(lx, v.h - up, 'ar_lamp', 5.2)
    for x, y in (((1, 20), (5, 17), (8, 15), (58, 21), (50, 15)) if art else ((2, 40), (7, 36))):       # lamps along the shores
        T.dot(x, y, 'ar_lamp', 5.0)
    return land


# ---- the bridges

def near_bridge(T, plan, glow, p):
    """The old railway bridge that now carries people and bicycles: bowed through trusses, posts evenly spaced, one diagonal a panel falling toward the middle of its span, on stone piers."""
    v, (x0, x1), n, chord = plan['view'], plan['x1'], plan['panels'], plan['chord']
    z = plan['near']
    deck, foot = int(round(v.row(DECK, z))), int(round(v.row(0, z)))
    span, w = x1 - x0, (x1 - x0) // n
    for s in (-1, 0, 1):
        a = x0 + s * span
        for i in range(n):
            left, right = a + i * w, a + (i + 1) * w
            if chord[i] and chord[i + 1]:
                hi, lo, d = (left, right, 1) if i < n / 2 else (right, left, -1)
                stroke(T, hi + d, deck - chord[i if i < n / 2 else i + 1] + 2, lo - 2 * d, deck - 1, glow, 3.8)     # clear of both posts, so that no joint is a cross
        for i in range(1, n):
            T.put(box(a + i * w, deck - chord[i], a + i * w, deck - 1), glow, 5.6)
        for i in range(n):
            stroke(T, a + i * w, deck - chord[i], a + (i + 1) * w, deck - chord[i + 1], glow, 8.0)
    level(T, 0, 63, deck, glow, 8.6)
    level(T, 0, 63, deck + 1, glow, 5.0)
    for s in (0, 1):
        c = x0 + s * span
        T.put(box(c - 1, deck + 2, c + 1, foot), 'ar_slate', 3.4)
        T.put(box(c - 1, deck + 2, c - 1, foot), 'ar_slate', 4.6)
        T.put(box(c - 1, deck + 2, c + 1, deck + 2), glow, 5.0)
        T.put(box(c - 2, foot, c + 2, foot), 'ar_slate', 2.4)
    for x in (3 + p, 8 + p, 35 + p, 40 + p):                   # riders far out on it, a point of light each
        T.dot(x % N, deck - 1, 'ar_lamp', 8.6)
    return deck, foot


def lift_bridge(T, plan, glow):
    """The bridge with a lift span between two towers, the span fixed a little above its neighbours."""
    v, (a, b), z = plan['view'], plan['lift'], plan['mid']
    deck, foot = int(round(v.row(LIFT_DECK, z))), int(round(v.row(0, z)))
    tall, tw = plan['lattice'], plan['tower']
    xr = int(v.col(BANKS[1], z))
    level(T, 0, xr, deck, glow, 6.6)
    for x in (a, b + 1):
        T.put(box(x, deck + 1, x, foot), 'ar_slate', 3.0)
    for x in range(a - 12, -1, -12):
        T.put(box(x, deck + 1, x, foot), 'ar_slate', 3.0)
    T.put(box(a, deck - tw, a + 1, deck - 1), glow, 7.0)
    T.put(box(b, deck - tw, b + 1, deck - 1), glow, 7.0)
    T.put(box(a + 1, deck - tw, a + 1, deck), glow, 5.4)
    T.put(box(b, deck - tw, b, deck), glow, 5.4)
    d = deck - plan['rise']
    T.put(box(a + 2, deck, b - 1, deck), 'ar_river', 3.6)
    level(T, a + 2, b - 1, d, glow, 7.6)
    level(T, a + 3, b - 2, d - tall, glow, 7.6)
    for i in range(b - a - 2):                       # a zigzag web, mirrored about the middle
        k = int(min(i, b - a - 3 - i))
        for j in range(1, tall):
            if (k + j) % (2 * tall - 1) == tall - 1:
                T.dot(a + 2 + i, d - j, glow, 5.0)
    return deck, foot


def road_bridge(T, plan, glow):
    """The road bridge: a long flat girder washed with light from end to end, many piers, small street lamps."""
    v, z = plan['view'], plan['far']
    deck, foot = int(round(v.row(ROAD, z))), int(round(v.row(0, z)))
    x0, x1 = int(np.ceil(v.col(BANKS[0], z))), int(v.col(BANKS[1], z))
    step = 7 if plan['panels'] == 8 else 5
    for x in range(x0 + 3, x1, step):
        T.put(box(x, deck + 1, x, foot), 'ar_slate', 3.0)
    level(T, x0, x1, deck, glow, 7.0)
    for x in range(x0 + 3 + step // 2, x1, step):
        T.dot(x, deck - 1, 'ar_lamp', 5.6)
    return deck, foot


# ---- light in the water

def shimmer(plan, p):
    """The river's surface at pose p: long level dashes, longer in the foreground, which stay where they are and brighten and dim once a loop, each at its own time."""
    v = plan['view']
    long = 2.0 + 0.16 * (YY - v.h)
    n = vn(XX / long, YY * 1.0, 1.0, 21)
    ph = vn(XX / (long * 1.6) + 9.0, YY * 1.0, 1.0, 33)
    return np.clip((n - 0.34) * 3.2, 0, 1) * (0.80 + 0.20 * np.sin(2 * np.pi * (p / BEATS + 2 * ph)))


def lights_in_water(T, plan, land, glows, p, foots):
    """Each bridge's own light below it: a point h metres over the river is seen in it as if h metres under, drawn out by the ripples."""
    v, (x0, x1), n = plan['view'], plan['x1'], plan['panels']
    dash = shimmer(plan, p)
    best, who = np.zeros((N, N)), np.zeros((N, N), int)
    per = v.per(plan['near'])
    span = x1 - x0
    pos = ((XX - x0) % span) / span * n
    bow = np.interp(pos, range(n + 1), plan['chord']) / per
    a, b = plan['lift']
    up = np.where((np.abs(XX - a - 0.5) <= 1) | (np.abs(XX - b - 0.5) <= 1), plan['tower'], np.where((XX > a) & (XX < b), plan['lattice'] + 1, 0)) / v.per(plan['mid'])
    for i, (z, deck, high, foot, much) in enumerate(((plan['near'], DECK, bow, foots[0], 1.0), (plan['mid'], LIFT_DECK, up, foots[1], 0.9), (plan['far'], ROAD, 0.0 * XX, foots[2], 0.8))):
        under = (YY - v.h) / v.per(z) - v.eye                    # metres of reflected height at this row
        lo, hi = deck - 2.0, deck + high
        off = np.where(under < lo, (lo - under) / 9.0, np.where(under > hi, (under - hi) / (22.0 if i == 0 else 14.0), 0))
        glow = much * np.exp(-off ** 2) * (YY > foot)
        on = glow > best
        best[on], who[on] = glow[on], i
    # what the truss stands in front of stays dim, so that its lines read
    deck = foots[0] - int(round(DECK * per))
    best = np.where((who > 0) & (YY > deck - np.interp(pos, range(n + 1), plan['chord'])) & (YY < deck), 0.45 * best, best)
    amount = 6.6 * best * dash
    for i, g in enumerate(glows):
        T.put((who == i) & (amount > 1.2) & ~land & (YY > v.h), g, np.maximum(1, whole(amount)))


# ---- the paddle boat

BOAT = {
    True: ['...........c................',
           '...........c.k..............',
           '.....WWWWW.c.k..............',
           '.....wGGGw.c.k..............',
           '....WWWWWWWWWWWWWWWWWW......',
           '....wGGGGwGGGGGGGwwwww......',
           '...WWWWWWWWWWWWWWWWWWW......',
           '...wGGGGGGGwGGGGGGGGGw......',
           '..WWWWWWWWWWWWWWWWWWWW......',
           '..wwGGGGwGGGGGGGGwGGGw......',
           'WWWwwwwwwwwwwwwwwwwwwwwwwWW.',
           '.hhhhhhhhhhhhhhhhhhhhhhh....'],
    False: ['........c...........',
            '...WWWW.c.k.........',
            '...wGGw.c.k.........',
            '...WWWWWWWWWWWW.....',
            '...wGGGwGGGGwww.....',
            '..WWWWWWWWWWWWW.....',
            '..wGGGGGGGwGGGw.....',
            '..WWWWWWWWWWWWW.....',
            'WWwGGGwGGGGGGwwwwW..',
            '.hhhhhhhhhhhhhhhhh..']}
BOAT_INK = dict(c=('ar_slate', 7.0), k=('ar_slate', 5.0), W=('ar_white', 7.4), w=('ar_white', 3.0), G=('ar_lamp', 6.2), h=('ar_millred', 2.6))
WHEEL = {True: (24.5, 6.5, 4.3), False: (17.0, 5.5, 3.3)}       # its middle, from the boat's left column and top row, and its radius


def hold_station(p):
    """The boat hangs on its engine against the current: it gains three pixels and falls back, once a loop."""
    return int(round(1.5 - 1.5 * np.cos(2 * np.pi * p / BEATS)))


def paddle_boat(T, plan, art, p):
    x, foot = plan['boat']
    x -= hold_station(p)
    rows = BOAT[art]
    top = foot - len(rows) + 1
    wx, wy, r = WHEEL[art]
    wx, wy = x + wx, top + wy
    d = np.hypot(XX - wx, YY - wy)
    disc = (d <= r) & (YY <= foot)
    board = (YY.astype(int) - p) % 4                             # broad level boards rising round the wheel, a row a pose, inside a steady rim
    T.put(disc, 'ar_millred', np.where(d > r - 1.05, 4.8, np.choose(board, (6.4, 4.6, 2.2, 2.2))))
    # its light in the river: warm windows and white decks in shaking level pieces
    rnd = shimmer(plan, p)
    tall = len(rows)
    for j in range(1, min(tall + 1, N - foot)):
        y = foot + j
        src = rows[tall - 1 - min(tall - 1, j)]
        sway = int(round(1.4 * np.sin(2 * np.pi * (p / BEATS * 2 + j / 4.3)))) if j > 1 else 0
        for i, ch in enumerate(src):
            xx = x + i + sway
            if ch == 'W' and 0 <= xx < N and rnd[y, xx] > 0.10:
                T.dot(xx, y, 'ar_white', 3.4 - 0.12 * j)
            if ch == 'G' and 0 <= xx < N:
                if rnd[y, xx] > 0.10 or j < 2:
                    T.dot(xx, y, 'ar_lamp', 4.8 - 0.16 * j)
    T.sprite(rows, x, foot, BOAT_INK)
    # the wake: the wheel throws pale water astern, which breaks the coloured light
    for j, (dx, ln) in enumerate(((0, 4), (2, 5), (-1, 5), (4, 4))):
        a = int(wx - 2 + dx + ((p // 2 + 2 * j) % 4))
        level(T, a, a + ln - 1, foot + 1 + j, 'ar_foam', 4.4 - 0.6 * j)


# ---- the riders on the river trail, in side view, riding right: helmet, plain coat, an ordinary bicycle with a lamp at each end
# h helmet, H its lit edge, a hair, s ear, n skin, N nose, C the cheek and chin, e eye; j coat, J its lit side, d sleeve, f hand; p near leg, q far leg, k and K shoes; t saddle, m bars, b frame;
# w tyre, W its lit top, u what shows through the wheel, o hub, x a glint on the rim; L front lamp, l rear lamp
_BASE = ['......hhhH....',
         '.....hhhhhH...',
         '.....aasnen...',
         '.....aannnN...',
         '....jjaCCC....',
         '...jjJJJd.....',
         '...jJJJ.dd....',
         '..tttb....fLL.',
         '.l...bbbbbm...',
         '.WWW.b..bWWW..',
         'w...wb.bw...w.',
         'w...w.bbw...w.',
         'w...w.b.w...w.',
         '.www.....www..']
_HUBS = ((2, 11), (10, 11))
_RIM = [(2, 0), (1, 2), (-1, 2), (-2, 0), (-1, -2), (1, -2)]
# one leg at each quarter turn of the crank, 0 the pedal forward: (thigh and shin, foot)
_LEG = {0: ([(4, 7), (5, 7), (6, 7), (7, 8), (8, 9), (8, 10)], [(8, 11), (9, 11)]),
        1: ([(4, 7), (5, 7), (6, 8), (7, 9), (7, 10), (6, 11)], [(6, 12), (7, 12)]),
        2: ([(4, 7), (5, 7), (5, 8), (6, 9), (5, 10)], [(4, 11), (5, 11)]),
        3: ([(4, 7), (5, 7), (6, 7), (7, 7), (8, 8), (7, 9)], [(6, 10), (7, 10)])}


def rider_rows(p):
    """A rider at pose p: the crank turns a quarter every second pose, the far leg half a turn behind the near one; a glint runs round each rim."""
    g = [list(r) for r in _BASE]
    crank = (p // 2) % 4
    for cx, cy in _HUBS:
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                g[cy + dy][cx + dx] = 'u'
        g[cy][cx] = 'o'
        dx, dy = _RIM[(p // 2) % 6]
        g[cy + dy][cx + dx] = 'x'
    for leg, a, b in ((_LEG[(crank + 2) % 4], 'q', 'K'), (_LEG[crank], 'p', 'k')):
        for x, y in leg[0]:
            g[y][x] = a
        for x, y in leg[1]:
            g[y][x] = b
    return [''.join(r) for r in g]


def ink(skin, hair, helmet, coat, legs, frame):
    """One rider's own colours: (ramp, step) each, the lit side a step or two up the same ramp."""
    s = lambda q, up: (q[0], min(10, max(0, q[1] + up)))
    return dict(h=helmet, H=s(helmet, 1.6), a=hair, s=s(skin, -0.6), n=s(skin, 0.6), N=s(skin, 1.2), C=skin, e=('ar_hair', 0.0), j=s(coat, -1.2), J=coat, d=s(coat, -2.0), f=skin,
                p=legs, q=s(legs, -2.6), k=('ar_slate', 7.2), K=('ar_slate', 5.0), t=('ar_iron', 1.0), m=('ar_slate', 6.6), b=frame, w=('ar_iron', 1.8), W=('ar_iron', 3.4),
                u=('ar_slate', 4.4), o=('ar_slate', 7.0), x=('ar_slate', 6.0), L=('ar_lamp', 9.4), l=('ar_cloth_red', 5.4))


RIDERS = (
    (3, ink(('ar_skin', 2.8), ('ar_hair', 0.8), ('ar_cloth_teal', 5.6), ('ar_cloth_yellow', 5.0), ('ar_denim', 5.8), ('ar_cloth_red', 3.4))),
    (43, ink(('ar_skin', 7.2), ('ar_hair', 4.0), ('ar_cloth_plum', 6.4), ('ar_cloth_red', 5.6), ('ar_denim', 5.4), ('ar_cloth_teal', 2.8))),
)
LAP = 80                                                 # the riders' columns a loop: 2 or 3 px a pose, the two of them by turns


def rider_x(at, p):
    return (at + (5 * p + (at < 40)) // 2 + 15) % LAP - 15


# ---- the near bank: the trail, its posts, a gull

GULL = {'sit': ['.hhh....', 'yheh....', '..hhggg.', '..hhhggk', '...hhh..', '...l....'],
        'up': ['.......kk', '.....ggg.', '.hhgggg..', 'yhhhhhht.'],
        'down': ['.hh.....', 'yhhhhhht', '..hggg..', '....ggk.', '.....kk.']}
GULL_INK = dict(e=('ar_hair', 0.0), h=('ar_white', 8.0), y=('ar_lamp', 5.4), g=('ar_heron', 7.4), k=('ar_heron', 1.6), l=('ar_lamp', 4.6), t=('ar_white', 6.6))


def gull(T, plan, p):
    """It sits on its post, lifts off as a rider comes by and flies out over the river and off to the left; another comes in from the right and takes the same post before the loop ends."""
    gx, gy = plan['gull']
    if p in (0, 30, 31):
        T.sprite(GULL['sit'], gx, gy, GULL_INK)
    elif 1 <= p <= 16:
        T.sprite(GULL['up' if p % 4 in (1, 2) else 'down'], gx + 4 - round(4.4 * p), gy - 4 - round(10 * ease((p + 1) / 7)), GULL_INK)
    elif 27 <= p <= 29:
        t = 30 - p
        T.sprite(GULL['down' if t == 2 else 'up'], gx - 1 + 3 * t, gy - 1 - 3 * t, GULL_INK)


def bank(T, plan, p):
    top, foot = plan['path'], plan['foot']
    lift = np.zeros((N, N))
    for at, _ in RIDERS:                                  # each front lamp lays a small warm patch on the trail
        x = rider_x(at, p)
        d = np.hypot((XX - x - 18) / 6.0, (YY - foot + 1) / 1.8)
        lift = np.maximum(lift, 2.4 * np.clip(1.2 - d, 0, 1))
    T.put(YY >= top, 'ar_slate', 4.0 - 0.12 * (YY - top))
    T.lift((YY > top) & (YY <= foot), 0.9 * lift)
    T.put(YY == top, 'ar_slate', 5.4)
    if foot + 1 < N:
        T.put(YY > foot + 1, 'ar_pine', 1.6 + 1.6 * (vn(XX, YY, 2.0, 5) > 0.5))
    for x in range(plan['gull'][0] - 48, 64, 17):
        T.put(box(x - 1, plan['gull'][1] + 1, x, top + 1), 'ar_wood', 4.0)
        T.put(box(x, plan['gull'][1] + 1, x, top + 1), 'ar_wood', 2.6)


def scene(art, p=0):
    plan = PLAN[art]
    T = Tones()
    land = ground(T, plan, art)
    glows = [glow_name(tide(p, lag)) for lag in LAGS]
    v = plan['view']
    foots = [int(round(v.row(0, plan[k]))) for k in ('near', 'mid', 'far')]
    lights_in_water(T, plan, land, glows, p, foots)
    road_bridge(T, plan, glows[2])
    lift_bridge(T, plan, glows[1])
    near_bridge(T, plan, glows[0], p)
    paddle_boat(T, plan, art, p)
    bank(T, plan, p)
    gull(T, plan, p)
    for at, look in RIDERS:
        T.sprite(rider_rows(p), rider_x(at, p), plan['foot'], look)
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


# the colours that must survive the panel's 240-colour fit: the sky's steps, the town and hill, the far trees
KEEP = tuple(pk.shade('ar_night', q / 4) for q in range(4, 20)) + tuple(pk.shade('ar_pine', q / 2) for q in range(2, 6))


def frame_at(p, art):
    return scene(art, p)


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'river')


if __name__ == '__main__':
    skies = {'river night': [(y, pk.shade('ar_night', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=KEEP)
    pk.finish(problems, code)
