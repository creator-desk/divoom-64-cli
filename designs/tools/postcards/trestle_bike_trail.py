"""trestle-bike-trail: cyclists cross a long old railway trestle, stepped up to a hump in the middle, over a still blue lake near Coeur d'Alene, an osprey with a fish, wooded hills; for the
Idaho series on a 64x64 LED panel.

The picture. A clear September day on the lake channel at Chatcolet, at the south end of Lake Coeur d'Alene, seen from a low bank. Across the panel runs the old railway trestle that now carries the
bike trail: a long low bridge of weathered timber bents, each a heavy post braced to the next by one diagonal, the diagonals running in a zigzag so that every pair meets only at a post's top or
foot, never in an X. In the middle it climbs in steps (a gentle grade, then a steeper one) to a level hump, a pale steel girder span on one round concrete pier, high enough for boats to pass
under; the climb is the same on both sides. A grey mesh rail runs along both edges of the deck, level on the hump and on the low trestle and sloping with each ramp. Behind it the lake is still and
deep blue, and dark hills of fir and pine rise from the far shore, with clumps of birch turning gold along the shore and a paler ridge beyond. The water mirrors the hills, the sky and the trestle in broad
bands with a few breaks.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Three cyclists ride slowly across from left to right, one after another, in plain modern clothes: they climb the steps,
roll over the hump and coast down the other side, each one in its own way (one sits up straight, one leans to the bars, one rides with a pack on the back), their reflections riding under them.
They loop as a conveyor: each covers the whole visible deck once a loop and comes back in at the left edge after leaving at the right. Once a loop an osprey with a fish crosses the sky from right to
left, slow over the open air.

The face. The same view from a little further down the bank: the sky's quiet top holds the clock and date, the hump's deck is low enough that the riders' heads stay below row 28, and the osprey
crosses low over the water in front of the trestle.

Scale (a person is 1.7 m). Everything on the trestle shares one scale, 5.5 px a metre in the art and 4.4 on the face. A rider on a bike stands 1.8 m to the top of the head (10 rows
in the art, 8 on the face), a wheel is 0.7 m (4 px, 3 px), the wheelbase 1.1 m (hub to hub 6 px, 4 px). The low deck is 2.5 m over the water (14 rows, 11 rows), the hump 0.9 m higher (5 rows
in two steps, 4 rows), the rail 1.1 m (6 rows, 5 rows); the bents stand 1.8 m apart (10 px, 8 px), closer than the real trestle's 4.5 m, so that its bents and braces read at this size. The
hump is far shorter and steeper than the real one, and the steel span is drawn as a girder under the deck rather than the real through-truss around it. The osprey (1.6 m across the wings) flies
nearer to us than the trestle, at about 10 px a metre.

Helpers from the opener (sawtooth_stanley_dawn.py on idaho-a): beat, _hash, vn, ease, colours, whole, curve, Tones, poly, uncross, inks, sky, the series' ramps. Its own: the hills, the shore, the
trestle (deck, rails, bents and braces, the steel span and its pier), the lake's mirror, the riders and the osprey."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'trestle-bike-trail'
FRAMES, SPEED = 48, 200
META = {"title": "Trestle Ride", "category": "nature",
        "description": "Cyclists ride slowly over an old railway trestle that steps up to a hump above a still blue lake near Coeur d'Alene, Idaho, while an osprey carries a fish past the wooded hills. "
                       "#idaho #cycling #pixelart"}
# the series' dark pair, for pale skies (from the opener)
TEXT = ('#0A1E4C', '#4E1248')

# the series' ramps (from the opener, sawtooth_stanley_dawn.py), those this picture uses: shadow .. full light, 11 steps (0-10)
pk.register_ramps({
    # high clear day: deep blue (0-1), blue (2-3), azure (4-5), pale blue (6-7), pearl (8-9), warm haze (10)
    'id_day': pk.make_ramp(['#123C96', '#1E5CBC', '#3E84D6', '#7CB0E8', '#BEDAF0', '#F4F0E0']),
    # lodgepole and fir: ink (0-1), blue green (2-3), pine (4-5), green (6-7), pale needles (8-9), sunlit (10)
    'id_lodgepole': pk.make_ramp(['#081626', '#102C3A', '#1C4646', '#366656', '#76987A', '#C4D8A6']),
    # dry meadow grass and straw: teal shade (0-1), olive (2-3), khaki (4-5), straw (6-7), pale straw (8-9), pale (10)
    'id_grass': pk.make_ramp(['#283A34', '#4E6440', '#8A9050', '#C4B464', '#E8D898', '#FFF6D4']),
    # aspen gold and green: shade (0-1), green (2-3), lime (4-5), gold (6-7), lemon (8-9), pale (10)
    'id_aspen': pk.make_ramp(['#2E3A28', '#4E6A30', '#8CA034', '#D8B830', '#FFDC5A', '#FFF4BC']),
    # river and lake blue: deep (0-1), blue (2-3), lake blue (4-5), sky blue (6-7), silver (8-9), shine (10)
    'id_river': pk.make_ramp(['#0A1C48', '#183A76', '#2A60A0', '#5A8EC6', '#A2C4E2', '#EAF2F8']),
    # logs, weathered wood, posts and rails: ink (0-1), dark brown (2-3), brown (4-5), honey (6-7), pale wood (8-9), sunlit (10)
    'id_log': pk.make_ramp(['#1C1424', '#3E2C34', '#6A4A40', '#9A7054', '#C8A07C', '#F0D6B4']),
    # fieldstone, concrete, walls: ink (0-1), slate (2-3), grey (4-5), warm grey (6-7), pale (8-9), sunlit (10)
    'id_stone': pk.make_ramp(['#1E1E30', '#3E3E52', '#666478', '#928C98', '#C2BAB8', '#EEE6DC']),
    # steel, tyres, black paint: ink (0-1), blue black (2-3), slate (4-5), blue grey (6-7), sheen (8-9), pale (10)
    'id_steel': pk.make_ramp(['#0A0C20', '#1A2040', '#343E66', '#5C6C94', '#9CAACC', '#E4ECF6']),
    # white paint: blue violet (0-1), lilac blue (2-3), pearl (4-5), cream (6-7), warm white (8-9), white (10)
    'id_white': pk.make_ramp(['#4C66B0', '#8AA0D6', '#C6CEE8', '#F2EAE0', '#FFF6E4', '#FFFFFA']),
    # red paint: plum (0-1), deep red (2-3), red (4-5), bright red (6-7), coral (8-9), pale (10)
    'id_red': pk.make_ramp(['#3E0C38', '#7E1036', '#C01C30', '#F04030', '#FF8A66', '#FFDCC4']),
    # hair, bark, dark coats: ink (0-1), dark brown (2-3), chestnut (4-5), russet (6-7), tan (8-9), pale (10)
    'id_fur': pk.make_ramp(['#1A1020', '#3E2230', '#6E3A30', '#A45E3C', '#D89A64', '#FFE6C4']),
    # wool, grey and white coats: slate (0-1), grey violet (2-3), grey (4-5), silver (6-7), pale (8-9), cream (10)
    'id_wool': pk.make_ramp(['#2C2C48', '#545470', '#86849A', '#B4B0BC', '#DEDAD8', '#FFFCF4']),
    # denim and blue cloth: navy (0-1), denim (2-3), blue (4-5), sky (6-7), pale (8-9), white (10)
    'id_denim': pk.make_ramp(['#101C56', '#20448A', '#3A70BE', '#6EA4E0', '#AED2F2', '#F0F6F8']),
    # aqua cloth: navy teal (0-1), teal (2-3), aqua (4-5), pale aqua (6-7), mint (8-9), shine (10)
    'id_teal': pk.make_ramp(['#10305C', '#126C86', '#20A4A2', '#5ED2C0', '#AEEEDA', '#F2FEF0']),
    # yellow cloth, helmets: plum brown (0-1), amber (2-3), yellow (4-5), sun (6-7), butter (8-9), pale (10)
    'id_yellow': pk.make_ramp(['#66304A', '#B46A38', '#EEA632', '#FFD446', '#FFEC92', '#FFFCDC']),
    # orange cloth: wine (0-1), red (2-3), orange (4-5), apricot (6-7), pale apricot (8-9), pale (10)
    'id_orange': pk.make_ramp(['#4A1640', '#9E2E3E', '#EA5C30', '#FF923E', '#FFC484', '#FFEED2']),
    # plum and lilac cloth: ink violet (0-1), plum (2-3), violet (4-5), lilac (6-7), pale (8-9), white (10)
    'id_plum': pk.make_ramp(['#24145A', '#522C86', '#8650B4', '#B88AD4', '#E2C2EC', '#FAF0F8']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'id_skin': pk.make_ramp(['#34162E', '#6A3436', '#A45E3E', '#DC9666', '#FAC49E', '#FFEAD6']),
})
# this picture's own
pk.register_ramps({
    # far ridges in the day's haze: blue shade (0-2), blue grey (3-4), haze (5-6), pale haze (7-8), pale (9-10)
    'id_trestle_haze': pk.make_ramp(['#1E3A5C', '#3A5C7C', '#5C809C', '#86A4BC', '#B4C8DA', '#E2ECF2']),
    # the still lake's mirror, every reflection laid on it by its brightness: ink blue (0-1), deep blue (2-3), lake blue (4-5), clear blue (6-7), sky silver (8-9), shine (10)
    'id_trestle_lake': pk.make_ramp(['#0C1A44', '#16326E', '#22508E', '#3A72AE', '#78A4D0', '#C8DCEE']),
})
# the lowest step of each ramp, and every step above it, on which both text colours hold 4.5:1 (checked below)
SAFE = {'id_day': 4.9}
FINE = ('id_day', 'id_trestle_haze', 'id_trestle_lake')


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

    def sprite(self, rows, x0, foot, legend, flip=False, light=0.0):
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}."""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in legend:
                    self.dot(x0 + i, foot - len(rows) + 1 + j, legend[ch][0], legend[ch][1] + light)

    def copy(self):
        T = Tones()
        T.step, T.name, T.names = self.step.copy(), self.name.copy(), list(self.names)
        return T

    def lay(self, im):
        """Colour it over im."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]


def poly(pts, jog=0):
    """The pixels whose middles lie inside a polygon of (x, row) corners; jog: columns each pixel is moved by first (an array), which roughens the edges."""
    on, at = np.zeros((N, N), bool), XX + jog
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi > YY) != (yj > YY)) & (at < (xj - xi) * (YY - yi) / (yj - yi) + xi)
        j = i
    return on


def uncross(T, lum=12, rounds=4):
    """Break every small plus of five pixels that stands out from its four corners: its left arm takes the tone of the corner above it. Run it on still parts only."""
    for _ in range(rounds):
        im = np.zeros((N, N, 3))
        T.lay(im)
        g = im @ np.array([0.299, 0.587, 0.114])
        c = np.stack([g[1:-1, 1:-1], g[:-2, 1:-1], g[2:, 1:-1], g[1:-1, :-2], g[1:-1, 2:]])
        d = np.stack([g[:-2, :-2], g[:-2, 2:], g[2:, :-2], g[2:, 2:]])
        whole_ = (T.step[1:-1, 1:-1] >= 0) & (T.step[:-2, :-2] >= 0) & (T.step[1:-1, :-2] >= 0)
        hits = list(zip(*np.where(whole_ & ((c.min(0) > d.max(0) + lum) | (c.max(0) < d.min(0) - lum)))))
        if not hits:
            return
        for y, x in hits:
            T.step[y + 1, x], T.name[y + 1, x] = T.step[y, x], T.name[y, x]


def inks(ramp, light=0.0, **more):
    """The legend of a sprite drawn in one ramp: j .. s its steps 0 .. 9; more: other letters, each (ramp, step)."""
    return dict({ch: (ramp, i + light) for i, ch in enumerate('jklmnopqrs')}, **more)


def sky(T, stops, ramp='id_day'):
    """The sky from stops of (row, step of the ramp), laid in quarter steps."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


# ---- the hills

def ridge(T, pts, foot, step, ramp='id_trestle_haze', seed=1):
    """A far ridge in the day's haze: a soft skyline through (column, row) points down to the row `foot`, lit a little along its crest, with a few faint darker folds of forest."""
    top = curve(pts, XX) + 0.8 * (vn(XX, 0 * XX, 3.0, seed) - 0.5)
    on = (YY >= np.round(top)) & (YY <= foot)
    fold = vn(XX * 0.7, YY * 1.6, 3.0, seed + 2)
    s = step + 0.6 * (YY <= np.round(top) + 1) - 0.8 * (fold > 0.62)
    T.put(on, ramp, whole(s, 4))
    return on


def forest(T, pts, foot, seed=3, light=0.0, grass=(), size=(3.0, 6.0)):
    """The wooded hill behind the lake, fir and pine in the sun: a skyline through (column, row) points standing up in single pointed tops, then a closed forest in broad soft masses (large
    smooth noise: lit crowns on the upper left of each mass, shaded hollows between, darker toward the foot). Open slopes of dry tan grass, (column, row, half width, half height), lie high
    up, soft-edged, with two single firs standing in each."""
    rng = np.random.default_rng(seed)
    sk = curve(pts, XX[0]) + 0.6 * (vn(XX[0], 0 * XX[0], 2.5, seed) - 0.5)
    line = np.repeat(sk[None, :], N, 0)
    tips = []
    x = 0.5 + rng.random() * 2
    while x < N:
        tips.append((x, size[0] + rng.random() * 1.6))
        x += 2.2 + rng.random() * 2.6
    for tx, h in tips:
        hw = np.abs(XX - tx)
        line = np.minimum(line, np.where(hw <= 1.6, sk[int(min(N - 1, tx))] - h * (1 - hw / 1.9), 99))
    on = (YY >= np.round(line)) & (YY <= foot)
    q = np.clip((YY - sk[None, :]) / max(1.0, foot - sk.min()), 0, 1)
    big = vn(XX * 0.9, YY * 1.3, 3.2, seed + 1)
    lit = vn(XX + 1.1, YY + 1.0, 3.2, seed + 1)
    fine = vn(XX * 1.8, YY * 1.2, 1.2, seed + 2)
    s = 3.2 - 1.6 * q + 1.0 * (lit < big - 0.05) - 0.8 * (big > 0.64) + 0.5 * (fine > 0.7) - 0.4 * (fine < 0.25) + light
    s = np.where(YY <= np.round(line) + 1, np.maximum(s, 3.6 + light), s)          # the tops along the skyline catch the sun
    T.put(on, 'id_lodgepole', whole(s, 2))
    open_ = np.zeros((N, N), bool)
    for gx, gy, a, b in grass:
        d = ((XX - gx) / a) ** 2 + ((YY - gy) / b) ** 2 + 0.7 * (vn(XX, YY, 2.2, seed + 5) - 0.5)
        open_ |= on & (d < 1) & (YY >= sk[None, :] + 2)
    g = vn(XX * 1.4, YY * 2.4, 2.0, seed + 6)
    T.put(open_, 'id_grass', whole(6.4 + 0.6 * (g > 0.62) - 0.8 * (g < 0.3) + light - 1.0 * q, 2))
    for gx, gy, a, b in grass:                                               # a few firs standing in the open
        for k in range(2):
            fx, fy = gx + (rng.random() - 0.5) * 1.2 * a, gy + (rng.random() - 0.4) * b
            for r in range(3):
                T.put((np.abs(XX - fx) <= 0.2 + 0.45 * r) & (YY == int(fy) + r), 'id_lodgepole', 2.4 + light)
    return on


def birch(T, x, foot, a, b, seed=4):
    """A clump of birch or cottonwood on the far shore turning gold: a rounded crown (half width a, height b) standing on the shore at column x, lit gold on its upper left, olive in its shade."""
    d = ((XX - x) / a) ** 2 + ((YY - foot + b) / b) ** 2 + 0.5 * (vn(XX, YY, 1.2, seed + int(x)) - 0.5)
    on = (d < 1) & (YY < foot)
    lit = (XX - x) / a + (YY - foot + b) / b
    T.put(on, 'id_aspen', whole(np.where(lit < -0.3, 7.0, np.where(lit < 0.5, 6.0, 4.4)), 2))


def shore(T, row, x0=0, x1=N):
    """The far shore at the foot of the hills: a dark forest foot, then one pale row of gravel at the water."""
    cols = (XX >= x0) & (XX < x1)
    T.put(cols & (YY == row - 1), 'id_lodgepole', 1.0)
    T.put(cols & (YY == row), 'id_stone', 6.0 - 0.8 * (vn(XX, YY, 2.0, 5) > 0.6))


# ---- the trestle, laid out in metres from its middle (column 31.5) and drawn the same on both sides: 5.5 px a metre in the art, 4.4 on the face

MID = 31.5
# per version: px a metre; px between bents (1.8 m); half the steel span (2.7 m); the gentle and the steep step's rise in rows (0.4 and 1 m); the rail's and the truss's height in rows (1.1 m,
# 0.8 m); the pier's half width
GEO = {True: dict(px=5.5, bay=10, half=16, rise=(2, 3), rail=6, truss=4, pier=2.0),
       False: dict(px=4.4, bay=8, half=12, rise=(1, 3), rail=5, truss=3, pier=1.5)}


def seg(T, a, b, name, step, below=N):
    """A 1 px line from a to b, (column, row), its ends included; nothing at or below the row `below`."""
    (x0, y0), (x1, y1) = a, b
    n = int(max(abs(x1 - x0), abs(y1 - y0))) + 1
    for t in np.linspace(0, 1, n):
        x, y = int(round(x0 + (x1 - x0) * t)), int(round(y0 + (y1 - y0) * t))
        if y < below:
            T.dot(x, y, name, step)


class Trestle:
    """The trestle's plan for one version: the deck's top row (where a wheel rests) at every column, level on the low trestle, a gentle step up over one bay, a steep one over the next, then the
    level hump on the steel span; straight between the bends, so each step is a clear slope, and mirrored about the middle."""

    def __init__(self, art, low, water):
        g = GEO[art]
        self.g, self.low, self.water = g, low, water
        b, h = g['bay'], g['half']
        r1, r2 = g['rise']
        half = [(MID - h - 2 * b, low), (MID - h - b, low - r1), (MID - h, low - r1 - r2)]
        self.knots = half + [(2 * MID - x, y) for x, y in reversed(half)]
        self.d = self.row(np.arange(N))
        self.bents = [MID - h - k * b for k in range(6)][::-1] + [MID + h + k * b for k in range(6)]
        self.span = (MID - h, MID + h)

    def row(self, x):
        K = self.knots
        return np.round(np.interp(x, [k[0] for k in K], [k[1] for k in K]) + 1e-6).astype(int)


def trestle(art, low, water):
    """The trestle as its own painting: the deck's edge (a lit fascia over a dark stringer and the bents' cap), bents two posts wide (a lit left column, a shaded right one) from the cap down into
    the water, and one diagonal brace in each bay, all leaning up toward the hump, so each meets a post only at its top or its foot and none cross; on the hump a deck truss of pale steel (top and
    bottom chords and a web of single diagonals in a V) on one round concrete pier, open beneath for boats. Returns the painting and the plan."""
    R = Trestle(art, low, water)
    g = R.g
    T = Tones()
    D = R.d[None, :] + 0 * YY.astype(int)
    span = (XX > R.span[0]) & (XX < R.span[1])
    for b in R.bents:
        x = int(np.floor(b))                                         # a post's left (lit) column
        top = R.row(b) + 3
        for c, s in ((x, 7.4), (x + 1, 5.0)):
            T.put((XX == c) & (YY >= top) & (YY < water), 'id_log', s)
    for a, b in zip(R.bents, R.bents[1:]):
        if a >= R.span[0] - 0.5:
            if b <= R.span[1] + 0.5:
                continue
        xa, xb = int(np.floor(a)) + 2, int(np.floor(b)) - 1        # the bay's inner columns
        up = a < MID                                                 # rising toward the hump on both sides, so the two sides match
        ta, tb = R.row(a) + 3, R.row(b) + 3
        if up:
            seg(T, (xa, water - 1), (xb, tb), 'id_log', 6.0, water)
        else:
            seg(T, (xa, ta), (xb, water - 1), 'id_log', 6.0, water)
    # the steel span: top and bottom chords, a V web between them
    k = g['truss']
    T.put(span & (YY == D + 1), 'id_steel', 5.0)
    T.put(span & (YY == D + k + 1), 'id_steel', 6.2)
    top, bot = R.d[int(MID)] + 2, R.d[int(MID)] + k
    panel = 2 * (k - 1)
    for x in np.arange(R.span[0] + 0.5, R.span[1] - 1, panel):
        seg(T, (x, bot), (x + panel / 2 - 0.5, top), 'id_steel', 7.6)
        seg(T, (x + panel / 2 + 0.5, top), (x + panel - 1, bot), 'id_steel', 7.6)
    pier = (np.abs(XX - MID) <= g['pier']) & (YY >= D + k + 2) & (YY < water)
    T.put(pier, 'id_stone', np.where(XX < MID - 0.6, 7.0, np.where(XX > MID + 0.6, 4.4, 5.8)))
    # the deck's edge: a lit fascia, a dark stringer and the bents' cap
    T.put(~span & (YY == D + 1), 'id_log', 2.6)
    T.put(~span & (YY == D + 2), 'id_log', 3.8)
    T.put(~span & (YY == D), 'id_log', 7.0)
    T.put(span & (YY == D), 'id_white', 4.6)
    return T, R


def rail(im, R, light=0.0):
    """The near rail, laid over everything on the deck: a grey top rail 1.1 m over the deck, level or sloping with it, and below it the mesh, a light grey veil over what is behind (riders
    included). No posts: a post through a rider's frame would make a plus."""
    D = R.d[None, :] + 0 * YY.astype(int)
    k = R.g['rail']
    mesh = (YY > D - k) & (YY < D)
    pale = colours('id_wool', np.full((N, N), 6.4 + light))
    im = np.where(mesh[..., None], im + (pale - im) * 0.14, im)
    im = np.where((YY == D - k)[..., None], colours('id_steel', np.full((N, N), 6.8 + light)), im)
    return im


# ---- the lake's mirror

def mirror(far, near, horizon, water, calm=(), seed=8):
    """The still lake below the far shore: each pixel the reflection of what stands over it, the far hills and sky about the far shore and the trestle (with its riders) about its own foot, laid
    on the lake's ramp by its brightness and a little darker toward us; rows slid a pixel sideways in pairs and a few long level calm streaks (row, first column, last column) of plain sky blue break
    it into broad bands."""
    out = np.zeros((N, N, 3))

    def soft(g, wide=True):                                          # a still lake's mirror is a little soft: two rows averaged, and the far hills three columns too
        h = (np.roll(g, 1, 1) + g + np.roll(g, -1, 1)) / 3 if wide else g
        return (h + np.roll(h, 1, 0)) / 2
    g_far = soft(far @ np.array([0.299, 0.587, 0.114]))
    has = near[1]
    g_near = soft(np.where(has, near[0] @ np.array([0.299, 0.587, 0.114]), 0), False) / np.maximum(soft(has.astype(float), False), 1e-6)
    for y in range(horizon, N):
        shift = int(np.round(0.9 * np.sin(1.7 * ((y - horizon) // 2) + seed)))
        xs = np.clip(np.arange(N) + shift, 0, N - 1)
        sf = 2 * horizon - 1 - y
        g = g_far[max(0, sf), xs]
        q = (y - horizon) / (N - horizon)
        step = 5.2 + 4.2 * (g / 255) - 0.4 * q
        sn = 2 * water - 1 - y
        if y >= water and sn >= 0:
            on = has[sn, xs]
            step = np.where(on, 2.6 + 6.4 * (g_near[sn, xs] / 255) - 0.4 * q, step)
        if y == water:                                                # a pale line where the trestle's posts meet the water
            step = np.where(has[water - 1], np.maximum(step, 7.0), step)
        cols = np.arange(N)
        for r, a, b in calm:
            if r == y:
                rag = 2.5 * vn(cols * 1.0, float(r), 3.0, seed + r)
                step = np.where((cols >= a + rag) & (cols <= b - rag), np.maximum(step, 6.6 - 0.6 * q), step)
        out[y] = colours('id_trestle_lake', np.round(step * 4) / 4)
    return out


# ---- the riders, 8 rows by 7 px at 4.4 px a metre, facing right; the wheels are laid apart, each on the deck under its own hub

# H helmet, h hair, s skin, z its shade, c top, C its shade, t legs, T the far leg, b a pack, x saddle and bars, f the frame. Rows 0-3 ride with the body; rows 4-7 with the bike.
RIDER = {
    'upright': [['..HH...',
                 '..hs...',
                 '..cCc..',
                 '..cC.s.',
                 '..xtfx.',
                 '...t.f.',
                 '...t...',
                 '...k...'],
                ['..HH...',
                 '..hs...',
                 '..cCc..',
                 '..cC.s.',
                 '..xttx.',
                 '....tf.',
                 '...k...',
                 '.......']],
    'lean': [['.......',
              '...HH..',
              '.cCcs..',
              '.cC..s.',
              '..xtfx.',
              '...t.f.',
              '...t...',
              '...k...'],
             ['.......',
              '...HH..',
              '.cCcs..',
              '.cC..s.',
              '..xttx.',
              '....tf.',
              '...k...',
              '.......']],
    'pack': [['..hh...',
              '..hs...',
              '.bcCc..',
              '.bcC.s.',
              '..xtfx.',
              '...t.f.',
              '...t...',
              '...k...'],
             ['..hh...',
              '..hs...',
              '.bcCc..',
              '.bcC.s.',
              '..xttx.',
              '....tf.',
              '...k...',
              '.......']],
}
WHEEL = ['www', 'wuw', 'www']                                     # u the hub and spokes, a mid grey so the ring does not read as a plus
# the art's riders at 5.5 px a metre: 10 rows by 10 px, wheels 4 px (4 rows apart at the hubs... 6 px), the same letters
RIDER_ART = {
    'upright': [['...HH.....',
                 '...hs.....',
                 '..cCc.....',
                 '..cCcc....',
                 '..cC..sx..',
                 '..xttfff..',
                 '...ftT.f..',
                 '....TtF...',
                 '....fT....',
                 '.....t....'],
                ['...HH.....',
                 '...hs.....',
                 '..cCc.....',
                 '..cCcc....',
                 '..cC..sx..',
                 '..xtttff..',
                 '...fT.tf..',
                 '....ftF...',
                 '....Tt....',
                 '....T.....']],
    'lean': [['..........',
              '....HHh...',
              '..cCcsh...',
              '.cCcc.s...',
              '.cC....sx.',
              '..xttfff..',
              '...ftT.f..',
              '....TtF...',
              '....fT....',
              '.....t....'],
             ['..........',
              '....HHh...',
              '..cCcsh...',
              '.cCcc.s...',
              '.cC....sx.',
              '..xtttff..',
              '...fT.tf..',
              '....ftF...',
              '....Tt....',
              '....T.....']],
    'pack': [['...hh.....',
              '...hs.....',
              '.bcCc.....',
              '.bcCcc....',
              '.bcC..sx..',
              '..xttfff..',
              '...ftT.f..',
              '....TtF...',
              '....fT....',
              '.....t....'],
             ['...hh.....',
              '...hs.....',
              '.bcCc.....',
              '.bcCcc....',
              '.bcC..sx..',
              '..xtttff..',
              '...fT.tf..',
              '....ftF...',
              '....Tt....',
              '....T.....']],
}
WHEEL_ART = ['.ww.', 'w..w', 'w..w', '.ww.']
# three riders in plain modern clothes, unlike in colour and skin: who rides how, and their inks
RIDERS = [
    ('upright', dict(H=('id_white', 6.4), h=('id_fur', 0.8), s=('id_skin', 2.2), z=('id_skin', 1.4), c=('id_yellow', 6.4), C=('id_yellow', 4.6), t=('id_wool', 4.6), T=('id_wool', 3.0), k=('id_white', 5.4),
                     x=('id_steel', 1.4), f=('id_red', 5.0), F=('id_red', 3.6), w=('id_steel', 1.0))),
    ('lean', dict(H=('id_teal', 5.4), h=('id_fur', 5.6), s=('id_skin', 8.2), z=('id_skin', 6.8), c=('id_red', 6.0), C=('id_red', 4.2), t=('id_skin', 8.0), T=('id_skin', 6.6), k=('id_white', 6.0),
                  x=('id_steel', 1.4), f=('id_teal', 4.4), F=('id_teal', 3.0), w=('id_steel', 1.0))),
    ('pack', dict(h=('id_fur', 1.4), s=('id_skin', 5.8), z=('id_skin', 4.6), c=('id_denim', 6.0), C=('id_denim', 4.4), t=('id_log', 6.2), T=('id_log', 4.6), b=('id_orange', 4.8), k=('id_red', 5.4),
                  x=('id_steel', 1.4), f=('id_yellow', 4.4), F=('id_yellow', 3.0), w=('id_steel', 1.0))),
]
LAP = 96                          # px a rider travels in a loop, the visible deck and 32 px out of sight beyond the edges: 22 m in 9.6 s, a slow 8 km an hour
STARTS = (6, 38, 70)              # each rider's place on its lap at frame 0


def rider_at(i, p):
    """Rider i's left column at pose p (3 px a pose, so the loop closes) and its pedal stroke, which turns every pose."""
    x = (STARTS[i] + LAP * p // BEATS) % LAP - 16
    return x, (p + i) % 2


def ride(T, i, p, d, art=False):
    """Rider i at pose p on the deck d (its top row per column): each wheel resting on the deck under its own hub, the body on the middle of the two; on a slope the bike's columns behind the
    cranks follow the rear wheel and those ahead the front one, so both wheels touch the deck and the rider stays upright on the saddle."""
    x, stroke = rider_at(i, p)
    pose, ink = RIDERS[i]
    rows = (RIDER_ART if art else RIDER)[pose][stroke]
    wheel = WHEEL_ART if art else WHEEL
    w, h, gap = len(wheel), len(rows), (6 if art else 4)
    body = h - (5 if art else 3) - 1                                 # rows above this ride with the body
    crank = (w + gap) // 2 - (0 if art else 1)                       # the column between the wheels
    rest = lambda c: d[min(N - 1, max(0, c))] - 1                   # noqa: E731  the row a wheel's bottom rests on
    rb, fb = rest(x + w // 2), rest(x + gap + w // 2)
    mid = int(round((rb + fb) / 2))
    for cx, foot in ((x, rb), (x + gap, fb)):
        for j, row in enumerate(wheel):
            for c, ch in enumerate(row):
                if ch == 'w':
                    T.dot(cx + c, foot - w + 1 + j, *ink['w'])
                elif ch == 'u':
                    T.dot(cx + c, foot - w + 1 + j, 'id_steel', 4.6)
    for j, row in enumerate(rows):
        for c, ch in enumerate(row):
            if ch in ink:
                off = 0 if j <= body or c == crank else (rb - mid if c < crank else fb - mid)
                T.dot(x + c, mid - h + 1 + j + off, *ink[ch])


# ---- the osprey, a little nearer to us than the trestle (12 px across the wings in the art, 10 on the face), flying left with a fish, seen from below and a little ahead: both wings long
# and narrow, crooked at the wrist into a shallow M, white beneath with dark wrist patches and dark tips; a small white head turned left with a thin eye stripe, a white belly, a short tail,
# and a silver fish carried under the body, head forward

# W white underparts and underwing, w their shade, g the dark bar along the arm and the barred flight feathers, K the wrist patches, wing tips and eye stripe, B the short brown tail, k the talons, O the fish's silver side, o its tail
OSPREY = {
    True: {'up': ['..KK.....KK.',
                  '.KgWW...WWgK',
                  'K..ggWWWgg..',
                  '...WKWWWBB..',
                  '.....wWw....',
                  '.....k......',
                  '....OOOo....'],
           'mid': ['............',
                   '..KKW...WKK.',
                   'Kgg.gWWWg.gK',
                   '...WKWWWBB..',
                   '.....wWw....',
                   '.....k......',
                   '....OOOo....']},
    False: {'up': ['.KK....KK.',
                   'KgWW..WWgK',
                   '..ggWWWgg.',
                   '..WKWWWB..',
                   '....wWw...',
                   '....k.....',
                   '...OOOo...'],
            'mid': ['..........',
                    '..KW...WK.',
                    'Kgg.WWW.gK',
                    '..WKWWWB..',
                    '....wWw...',
                    '....k.....',
                    '...OOOo...']},
}
OSPREY_INK = dict(W=('id_white', 8.6), w=('id_wool', 6.2), g=('id_fur', 3.4), K=('id_fur', 1.4), B=('id_fur', 3.6), k=('id_steel', 2.6), O=('id_steel', 7.6), o=('id_steel', 5.0))


def bird_at(p, art):
    """The osprey's left column and top row at pose p, or None: it crosses once a loop from right to left, 100 px a loop, out of sight for the last few px beyond each edge."""
    x0, y0 = PLAN[art]['bird']
    x = (x0 + 18 - 100 * p / BEATS) % 100 - 18
    return int(round(x)), y0


# ---- the picture

PLAN = {
    True: dict(sky=[(0, 4.8), (10, 6.0), (22, 6.9), (40, 7.4)], low=34, water=48, horizon=40,
               ridge=[(-2, 19), (14, 18), (28, 16), (40, 17), (54, 19), (66, 18)],
               hill=[(-2, 11), (8, 13), (18, 18), (27, 23), (36, 24), (46, 19), (56, 14), (66, 12)], trees=(2.4, 6.0), haze=0.52,
               grass=(), gold=((3, 39, 3.2, 2.2), (9, 39, 2.2, 1.6), (51, 39, 2.6, 2.0), (60, 39, 3.4, 2.4)), bird=(30, 1),
               calm=((51, 30, 63), (52, 34, 63), (55, 0, 20), (58, 12, 44), (59, 16, 40), (62, 40, 64), (63, 30, 64))),
    False: dict(sky=[(0, 4.4), (4, 5.2), (24, 5.8), (34, 6.6), (46, 7.0)], low=42, water=53, horizon=46,
                ridge=[(-2, 28), (14, 30), (28, 29), (40, 30), (54, 29), (66, 28)],
                hill=[(-2, 20), (6, 24), (14, 31), (24, 36), (38, 36), (48, 31), (56, 25), (66, 21)], trees=(2.0, 4.6), haze=0.44,
                grass=(), gold=((2, 45, 2.6, 1.8), (8, 45, 1.8, 1.4), (55, 45, 2.2, 1.6), (61, 45, 2.8, 2.0)), bird=(30, 54),
                calm=((49, 0, 26), (50, 4, 20), (57, 34, 64), (60, 0, 30), (61, 6, 22))),
}


def backdrop(art):
    """The far layer, which the lake mirrors about the far shore: sky, the far ridge, the wooded hill and its shore."""
    P = PLAN[art]
    T = Tones()
    sky(T, P['sky'])
    H = P['horizon']
    ridge(T, P['ridge'], H, 5.0)
    hill = forest(T, P['hill'], H - 1, grass=P['grass'], size=P['trees'])
    shore(T, H - 1)
    for x, foot, a, b in P['gold']:
        birch(T, x, foot, a, b)
    uncross(T)
    land = (T.name != T.index('id_day')) & (YY < H - 1)
    T.haze = np.where(land, P['haze'], 0.0)
    del hill
    return T


def scene(art, p=0):
    """The far layer, and the near one (the trestle with its riders) at pose p."""
    P = PLAN[art]
    B = backdrop(art)
    S, R = trestle(art, P['low'], P['water'])
    for i in range(len(RIDERS)):
        ride(S, i, p, R.d, art)
    return B, S, R


def frame_at(p, art):
    P = PLAN[art]
    B, S, R = scene(art, p)
    far = np.zeros((N, N, 3))
    B.lay(far)
    far = far + (colours('id_trestle_haze', np.full((N, N), 6.4)) - far) * B.haze[..., None]
    near = np.zeros((N, N, 3))
    S.lay(near)
    im = far.copy()
    lake = mirror(far, (near, S.step >= 0), P['horizon'], P['water'], P['calm'])
    im[P['horizon']:] = lake[P['horizon']:]
    im = np.where((S.step >= 0)[..., None], near, im)
    im = rail(im, R)
    at = bird_at(p, art)
    if at:
        O = Tones()
        poses = OSPREY[art]
        O.sprite(poses['up' if p // 2 % 2 == 0 else 'mid'], at[0], at[1] + len(poses['up']) - 1, OSPREY_INK)
        bird = np.zeros((N, N, 3))
        O.lay(bird)
        im = np.where((O.step >= 0)[..., None], bird, im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'trestle ride')


if __name__ == '__main__':
    steps = {n: range(round(v * 10), 101) for n, v in SAFE.items() if v is not None}
    assert min(pk.contrast(rgb(t), rgb(pk.shade(n, i / 10))) for t in TEXT for n, r in steps.items() for i in r) >= 4.55
    skies = {'lake day': [(y, pk.shade('id_day', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
