"""hadrians-wall: the old wall runs over crags under thin snow, two walkers and a dog on the path, a curlew passing; United Kingdom, held for 2029, on a 64x64 LED panel.

The picture. Hadrian's Wall on the Whin Sill in Northumberland, seen from a little above standing height just south of it, looking roughly east. One wall, without a break: big at the left edge, away in
straight stretches that change direction at slight angles, into a dip, up the first crag, down, along the long back of the second, and up the last, a thin line against the sky. It shows a top of turf and thin
snow over one side of squared stone in level courses, darker and warm. It is a ruin: its height sags and rises, one stretch is worn low with turf crept over it, and a few fallen stones lie at its foot. The
crags have long tawny backs to the south; on the north, below the first crag's Wall, dark blue dolerite stands in upright joints. Beyond lie low moor, a small wood and a short lough. No towers, no steps, nobody
on top, and no tree in a gap.

The light. A pale low winter sun behind us and to the right, south: cream on the Wall's top, honey on its south side, blue on its north side, on the cliff and in the dip.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat, 32 poses). Two walkers go along the path beside the Wall, away from us, smaller as they go; the dog trots ahead, stops, looks
back, comes back towards them, turns short of them and goes on in front. One after the other they go down over the brow of the near ground, out of sight in the gap. A cloud's shadow slides over the crags from
right to left, each rise dimming and lighting in its turn. In the art a curlew crosses with slow beats and a glide; on the face the sky is the clock's. The loop closes while they are out of sight: the path
lies empty for a moment, then the dog and the walkers come in again at the left edge. Frame 0: all three beside the Wall, the dog looking back.

Feet are planted: a foot set down stays on its pixel while the body passes over it (`lead_x`, `stride`, `person`): 3 columns a pose near us, 2 farther on, 1 by the brow.

How the land is made. `march` works it out in depth: PLAN['runs'] has the corners of the Wall's straight stretches, PLAN['wall'] the rise and fall of its foot and how many times life size it is, RUIN how much
of its height still stands. So the top, the sides, the cliff and what hides what all follow. Beside us the Wall is 2.3 m high, about life size, and its turfed top is drawn about twice as broad as life so that it
shows from so low; it is drawn larger with distance, up to 4 times on the last crag, or it would be less than a pixel there. The walkers, 1.7 m, are 13 rows at the left edge, 10 in the middle, 6 by the brow; the
dog 3 to 4 rows at the shoulder. The face is the same land pressed down below the clock (`lower`).

The place, from written sources: the Wall follows the crest of the Whin Sill's dolerite crags, with a lough at their foot; the restored lengths near Steel Rigg stand up to seven courses high, 2.26 m wide, turf capped.

Set here: `march` (a wall and its hills from one line), `stone` (its top, sides and courses), `cliff` (upright joints), `person`, `FIGURES`, `DOGS`, `CURLEW`, `cloud`, `lower`."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'hadrians-wall'
FRAMES, SPEED = 48, 200
META = {"title": "Hadrian's Wall", "category": "nature",
        "description": "Hadrian's Wall runs over the Whin Sill crags under thin snow in pale low winter sun, two walkers and their dog on the path beside it, a curlew passing. "
                       "#hadrianswall #northumberland #pixelart"}
# the series' dark text pair, for pale winter skies
TEXT = ('#081640', '#4C0C2A')

pk.register_ramps({
    # the series' own, from cotswold_frost.py
    'uk_frost': pk.make_ramp(['#24345C', '#45608E', '#7492BC', '#AFC2DA', '#F4D9A8', '#FFF3D4']),
    'uk_moor': pk.make_ramp(['#22202E', '#443A46', '#6C5648', '#9A7848', '#CCA460', '#F2D89C']),
    'uk_limestone': pk.make_ramp(['#262C40', '#4C5468', '#7C808C', '#ACA496', '#DCCCA6', '#FAEECC']),
    'uk_reed': pk.make_ramp(['#262436', '#4C4648', '#7C6A4C', '#AE9054', '#DCC07A', '#F8E8B8']),
    'uk_evergreen': pk.make_ramp(['#0C1822', '#162E34', '#264A44', '#40684E', '#728E60', '#B4BE88']),
    'uk_sea': pk.make_ramp(['#101C34', '#203654', '#3A5674', '#627E94', '#9CB0B8', '#DCE0DA']),
    'uk_skin': pk.make_ramp(['#30142A', '#683230', '#A25C3C', '#DA9464', '#F8C49C', '#FFEAD6']),
    'uk_hair': pk.make_ramp(['#120C14', '#2C1C20', '#583426', '#8A5A36', '#C2905A', '#EED6A8']),
    'uk_cloth_red': pk.make_ramp(['#34102E', '#701632', '#AE2632', '#DC4C3C', '#F88E6C', '#FFD8BE']),
    'uk_cloth_teal': pk.make_ramp(['#0E2A4E', '#145A78', '#208E94', '#58BEB0', '#A6E0CC', '#ECF8EA']),
    'uk_cloth_navy': pk.make_ramp(['#0C1230', '#1A2650', '#304476', '#5C74A2', '#9CB0CC', '#E4EAEE']),
    'uk_cloth_yellow': pk.make_ramp(['#4E2E3C', '#966034', '#D89A30', '#FAC84C', '#FFE692', '#FFF8D6']),
    'uk_bark': pk.make_ramp(['#161424', '#2C2838', '#4A4148', '#6E5E54', '#A08664', '#DCBE8A']),
    # this place: a pale gold winter sky, grey-blue overhead (0-3), grey gold (4-5), pale gold (6-8)
    'uk_wall_sky': pk.make_ramp(['#566A92', '#8590A2', '#BBB094', '#DEC288', '#F2D08A', '#FCE8B8']),
    # dolerite, the Whin Sill's dark rock: blue in the shade it nearly always stands in, a dull bronze where the sun gets at it
    'uk_whin': pk.make_ramp(['#10172A', '#212C46', '#374560', '#596274', '#8C7F6C', '#C8AC78']),
    # squared sandstone in low sun: blue-violet joints and shade, honey, cream
    'uk_romanstone': pk.make_ramp(['#262E4C', '#4A5270', '#7C7680', '#B8966C', '#E2BE80', '#FBE6B4']),
    # a collie: black, tan, white
    'uk_collie': pk.make_ramp(['#0E0E18', '#262230', '#5A3E30', '#A06C3C', '#D4C0A4', '#FBF2E0']),
    # a curlew's streaked brown
    'uk_curlew': pk.make_ramp(['#2A2226', '#4E3E38', '#7A6048', '#A8865E', '#D6B88A', '#F6E4C0']),
})
FINE = ('uk_wall_sky', 'uk_frost', 'uk_sea')   # quarter steps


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


# ---- the land, worked out in depth from one line: the crest the Wall stands on; the sun low on the right and a little behind us

def smooth(pts):
    """A soft curve through (x, value) points."""
    xs, ys = np.array([p[0] for p in pts], float), np.array([p[1] for p in pts], float)
    m = np.gradient(ys, xs)

    def f(x):
        x = np.clip(np.asarray(x, float), xs[0], xs[-1])
        i = np.clip(np.searchsorted(xs, x, side='right') - 1, 0, len(xs) - 2)
        h = xs[i + 1] - xs[i]
        t = (x - xs[i]) / h
        return (2 * t**3 - 3 * t**2 + 1) * ys[i] + (t**3 - 2 * t**2 + t) * h * m[i] + (3 * t**2 - 2 * t**3) * ys[i + 1] + (t**3 - t**2) * h * m[i + 1]
    return f


AIR, TOP, SOUTH, NORTH, GRASS, LIP, CLIFF, LOW = range(8)
LENS, EYE, SUB = 50.0, 4.6, 5          # px a metre at 1 m off; the eye's height over the first length of Wall; samples a pixel each way

# a ruin: how much of its height stands at each distance; one low worn stretch, and long slow sags elsewhere
RUIN = [(4, 1), (8.5, 1), (9.6, 0.88), (11, 0.88), (12.2, 1.03), (13.2, 0.9), (14.3, 0.97), (15.6, 0.82), (17, 0.76), (20, 0.74), (23, 0.84), (27, 1.0), (33, 0.92), (40, 1.08), (50, 0.92), (60, 1.08), (90, 0.9), (120, 1.1), (180, 0.9), (300, 1)]
WORN = (15.0, 23.0)                    # where the turf has crept over it


def march(P):
    """What each pixel looks at. P['runs'] gives the Wall's straight stretches by their corners, (metres off, column); P['wall'] the rise and fall of its foot, (metres off, row, how many times life size). Going away from us step by step, each ray stops at the first thing it
    meets: the Wall's top, its south or north side, the grass on the south, the turf lip and the cliff on the north, or the low ground. Returns the kind and the distance of each pixel."""
    n = N * SUB
    r, c = np.mgrid[0:n, 0:n]
    u, v = ((c + 0.5) / SUB - 32) / LENS, (P['hor'] - (r + 0.5) / SUB) / LENS
    st = P['wall']
    runs = [(d, (x - 32) * d / LENS) for d, x in P['runs']]
    crest = smooth([(d, EYE - (y - P['hor']) * d / LENS) for d, y, k in st])
    size = smooth([(d, k) for d, y, k in st])
    kind, far, was = np.zeros((n, n), int), np.full((n, n), 999.0), np.zeros((n, n))
    for d in np.geomspace(st[0][0], st[-1][0], 1800):
        slant = float(curve(runs, d * 1.03) - curve(runs, d * 0.97)) / (d * 0.06)
        off = (u * d - float(curve(runs, d))) / np.hypot(1, slant)
        z, ground, k = EYE + v * d, float(crest(d)), float(size(d))
        half = P['thick'] / 2 * k * float(np.interp(d, (14, 30, 60, 200), P['slim']))
        off = off + half                                    # the stations stand at the foot of the south side
        edge = half + 0.25 * k
        south = ground - P['lean'] * np.maximum(off - half - 1.5 * k, 0)
        north = np.where(off > -edge, ground, np.maximum(P['low'], ground - 1.7 * (-off - edge)))
        wall = (np.abs(off) < half) & (z < ground + P['tall'] * k * float(curve(RUIN, d)))
        new = (kind == AIR) & (wall | (z < np.where(off > 0, south, north)))
        side = np.where(np.abs(was) < 1, TOP, np.where(was > 0, SOUTH, NORTH))
        land_ = np.where(off > 0, GRASS, np.where(off > -edge, LIP, np.where(north <= P['low'] + 0.01, LOW, CLIFF)))
        kind[new] = np.where(wall, side, land_)[new]
        far[new] = d
        was = off / half
    votes = np.stack([(kind == q).reshape(N, SUB, N, SUB).sum((1, 3)) for q in range(8)], -1)
    return votes.argmax(-1), np.median(far.reshape(N, SUB, N, SUB).swapaxes(1, 2).reshape(N, N, -1), -1)



def sky(T, P):
    T.put(YY < N, 'uk_wall_sky', whole(np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']]), 4))
    for x0, x1, y, v in P['streaks']:                       # long level streaks of thin cloud, lit
        T.lift(box(x0, y, x1, y), v)


def lens(x, y, rx, ry, tilt):
    """A soft low lens lying along the hillside: 1 in its middle, 0 at its edge, less outside."""
    dx = XX - x
    return 1 - np.hypot(dx / rx, (YY - y - tilt * dx - 0.5 * np.sin(dx / 2.7 + x)) / (ry * (1 - 0.25 * np.sin(dx / 3.1 + y))))


def drifts(T, on, P, white=6.6):
    """Thin snow left lying in a few long drifts, whiter in the middle, thin at the rim."""
    for x, y, rx, ry, tilt in P:
        q = lens(x, y, rx, ry, tilt)
        lie = (q > 0) & (shifted(q > 0, 1, 0) & shifted(q > 0, 2, 0) | shifted(q > 0, -1, 0) & shifted(q > 0, -2, 0) | shifted(q > 0, 1, 0) & shifted(q > 0, -1, 0))
        T.put(on & lie, 'uk_frost', whole(white - 0.6 + 0.9 * np.clip(q * 1.6, 0, 1), 4))


def valley(T, P):
    """North of the crags, on the left: a far ridge, then rolling tawny moor with thin snow lying in the folds, a small dark wood and one short lough in a hollow, the pale sky in it."""
    n = vn((XX + 1.5 * YY) / 5.0, (YY - 0.12 * XX) / 1.2, 1.0, 6) - 0.5
    for i, pts in enumerate([P['far']] + P['mid']):          # each fold of the moor a little nearer and warmer, its brow in the sun
        on = YY >= np.round(curve(pts, XX))
        T.put(on, 'uk_moor', whole((3.4, 4.6, 5.2)[i] + 0.8 * n, 2))
        T.put(on & ~shifted(on, 0, 1), 'uk_moor', (4.4, 5.8, 6.2)[i])
    drifts(T, YY > curve(P['far'], XX) + 1, P['folds'], 6.4)
    x, y, rows = P['lough']                                 # drawn by hand: an uneven shore, the pale sky on its far side, a rim of snow on the near one
    T.sprite(rows, x, round(y), dict(s=('uk_sea', 7.2), m=('uk_sea', 5.8), d=('uk_sea', 4.4), w=('uk_frost', 6.0)))
    for x, y, w, h in P['wood']:
        top = y - h + np.round(1.4 * _hash(XX, 0 * XX, 13))
        T.put((XX >= x) & (XX < x + w) & (YY >= top) & (YY <= y), 'uk_evergreen', whole(2.6 + 1.6 * (vn(XX / 1.3, YY / 1.3, 1.0, 12) - 0.3), 2))


def slope(T, on, far, P):
    """The crags' long south backs: tawny moor grass in the sun, paler with distance, a few long drifts of thin snow along the hillside."""
    n = vn((XX + 0.4 * YY) / 6.0, (YY - 0.35 * XX) / 2.0, 1.0, P['seed']) - 0.5
    f = vn(XX / 1.6, YY / 1.1, 1.0, P['seed'] + 1) - 0.5
    away = np.clip(np.log(far / 25.0) / np.log(10), 0, 1)
    T.put(on, 'uk_moor', whole(4.5 + 1.4 * away + 0.8 * f + 0.9 * n, 2))
    drifts(T, on & shifted(on, 0, 2), P['backs'])


def cliff(T, on, P):
    """The dolerite: a dark face in upright joints of unlike width, standing straight down from the turf at the Wall's foot; a few buttresses take a little light, a few short ledges hold snow."""
    j = np.floor(XX / 2.0 + 0.8 * _hash(np.floor(XX / 4), 0 * XX, 90))
    lit = _hash(j, 0 * j, 87)
    T.put(on, 'uk_whin', whole(3.6 + 2.6 * (lit - 0.5) - 1.0 * (shifted(j, 1, 0) != j), 2))
    T.put(on & (_hash(j, np.floor((YY + 7 * lit) / 5), 88) > 0.72) & (np.floor((YY + 7 * lit) % 5) == 0), 'uk_frost', 3.4)


def stone(T, kind, far, P):
    """The Wall: everywhere a pale level top of snow and turf over one coursed side, honey where it looks south, blue where it looks north, with a crisp edge between them."""
    top, south, north = kind == TOP, kind == SOUTH, kind == NORTH
    rim = south & ~shifted(top | south, 0, 1)               # where the top is hidden its lit edge still shows, one line without a break
    top, south = top | rim, south & ~rim
    edge = np.where(south.any(0), south.argmax(0), 0)       # the top's own lie: along it and across it
    n = vn(XX / 7.5, (YY - edge[None, :]) / 2.6 + 0.04 * XX, 1.0, 76)
    away = np.clip(np.log(far / 12.0) / np.log(20), 0, 1)
    worn = (far > WORN[0]) & (far < WORN[1])
    worn = worn | top & (far < WORN[1]) & (XX >= np.flatnonzero((top & worn).any(0))[0])
    T.put(top, 'uk_moor', whole(9.2 - 0.7 * away, 2))       # turf, pale in the sun, less bright with distance
    T.put(top & (n > 0.40) & (far < 60), 'uk_frost', 7.5)  # thin snow in long patches
    T.put(top & (n > 0.62) & (far < 30), 'uk_frost', 7.75)
    T.put(top & worn, 'uk_moor', whole(8.4 + 0.8 * (n - 0.5), 2))
    T.put(north, 'uk_romanstone', 3.0)
    T.put(south, 'uk_romanstone', whole(6.2 - 0.6 * away, 2))
    # the courses: beds that run evenly between the top and the foot, closing up and fading with distance; joints staggered
    own = south & (far < 34)
    seen = np.flatnonzero(own.sum(0) >= 4)
    rows = own[:, seen]
    x = np.arange(N)
    up_ = np.polyval(np.polyfit(seen, rows.argmax(0), 3), x)
    down = np.polyval(np.polyfit(seen, rows.argmax(0) + rows.sum(0), 3), x)
    h = np.clip(down - up_, 1, None)
    fade = np.clip((h - P['joints']) / 5.0, 0, 1)
    u = P['along'] / h                                      # metres along it: distance goes as 1 / height
    line = [np.round(up_ + h * k / P['courses']) for k in range(P['courses'] + 1)]
    for k in range(P['courses']):
        course = own & (YY > line[k]) & (YY < line[k + 1])
        stone_ = np.floor(u + 0.5 * (k % 2) + 0.1 * k)
        T.lift(course, whole((1.1 * fade) * (_hash(stone_, k, 74) - 0.4), 2))
        if k:
            T.lift(own & (YY == line[k]) & (h > P['joints'] - 1), -0.7 - 0.9 * fade)
        joint = np.append(stone_[1:] != stone_[:-1], False) & (fade > 0.3)
        T.lift(course & joint, -0.5 - 1.1 * fade)
    foot = own & ~shifted(south, 0, -1)
    T.lift(foot, -1.4)
    # the low stretch: turf has crept down over the broken courses; below the Wall a few fallen stones lie in the grass
    creep = south & worn & (YY < edge + np.round(1.9 * vn(XX / 2.4, 0 * XX, 1.0, 77)))
    T.put(creep, 'uk_moor', 7.0)
    for x, y, w in P['fallen']:
        for c in range(w):
            T.dot(x + c, y, 'uk_romanstone', 6.8 - 0.8 * (c == w - 1))
            T.dot(x + c, y + 1, 'uk_moor', 2.4)


def near_ground(T, P, own):
    """The hill we stand on: tawny grass, thin snow between the tussocks, and the trodden path beside the wall. Returns its mask."""
    on = own & (YY >= np.round(curve(P['brow'], XX)))
    d = np.clip((YY - 38) / 26, 0.1, 1)
    s = vn((XX + 0.9 * YY) / (7 * d + 1.5), (YY - 0.25 * XX) / (2.4 * d + 0.5), 1.0, 61) - 0.5
    f = vn(XX / 1.5, YY / 1.1, 1.0, 62) - 0.5
    T.put(on, 'uk_moor', whole(P['tawny'] + 1.1 * f + 1.2 * s, 2))
    drifts(T, on, P['ground'], 6.5)
    brow = (XX > 30) & on & shifted(own & ~on, 0, 1)
    dip = own & ~on & (XX > 32)                             # beyond the brow the ground falls into the gap, in blue shade
    T.lift(dip, -whole(np.clip(1.9 - 0.32 * (curve(P['brow'], XX) - YY), 0, 1.8), 2))
    T.put(brow, 'uk_moor', whole(P['tawny'] + 2.0 + f, 2))
    # the path: worn earth, a little snow trodden into it, its far edge under the wall's foot
    a = curve(P['path'], XX)
    w = 0.08 * (a - 33) + 0.4
    path = on & (np.abs(YY - a - 0.3 * w) <= w) & (XX <= P['over'])
    T.put(path, 'uk_moor', whole(P['trod'] + 1.0 * f, 2))
    return on


# ---- those who move

def person(T, size, x, foot, step, lift, ink, clip):
    """A walker from the side and a little behind, going right. `foot(c)` gives the ground's row at column c; step: (front foot, rear foot) from the hips in columns; lift: the rear foot is off the ground."""
    rows, legs, hip = FIGURES[size]
    fy = int(round(foot(x)))
    for q, (dx, up) in enumerate(((step[1], lift), (step[0], False))):
        c0, c1 = x, x + dx
        r1 = int(round(foot(c1))) - (1 if up else 0)
        r0 = fy - legs
        n = max(abs(c1 - c0), r1 - r0, 1)
        for i in range(n + 1):
            c, r = c0 + (c1 - c0) * i / n, r0 + (r1 - r0) * i / n
            for w in range(2 if size == 'big' else 1):
                put(T, round(c) - w, round(r), ('uk_cloth_navy', 1.4 if q == 0 else 2.6) if i < n else ('uk_hair', 0.8), clip)
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in ink:
                put(T, x - hip + i, fy - legs - len(rows) + 1 + j, ink[ch], clip)


def put(T, x, y, ink, clip):
    x, y = int(x), int(y)
    if 0 <= x < N and 0 <= y < N and not clip[y, x]:
        T.dot(x, y, *ink)


# h hat, H hair, s cheek, j jacket, J its shaded back, k pack, g hand
FIGURES = {
    'big': (['..hhh.', '.hhhhh', '..Hss.', '..Hss.', '.JJjj.', 'kkJjjj', 'kkJjjj', 'kkJjjg', '..Jjj.'], 4, 3),
    'mid': (['..hh.', '..hhh', '..Hs.', '.Jjj.', 'kkJjj', 'kkJjg', '..Jj.'], 3, 2),
    'low': (['.hh.', '.Hs.', 'kJj.', 'kJjg', '.Jj.'], 3, 1),
    'far': (['.h', '.s', 'kj', 'kj'], 2, 1),
}
CLOTHES = [dict(h=('uk_cloth_yellow', 5.4), H=('uk_hair', 2.0), s=('uk_skin', 4.4), j=('uk_cloth_red', 5.0), J=('uk_cloth_red', 3.4), k=('uk_cloth_navy', 2.4), g=('uk_skin', 4.4)),
           dict(h=('uk_cloth_navy', 2.2), H=('uk_hair', 5.0), s=('uk_skin', 8.0), j=('uk_cloth_teal', 4.4), J=('uk_cloth_teal', 2.8), k=('uk_moor', 2.6), g=('uk_skin', 8.0))]
LATE = 5                              # poses the second walker is behind the first


def lead_x(q):
    """The first walker's hips at pose q of the walk: 3 columns a pose while near, 2 farther on, 1 by the brow."""
    return -7 + 3 * min(q, 6) + 2 * min(max(q - 6, 0), 13) + max(q - 19, 0)


def stride(q):
    return 3 if q < 6 else 2 if q < 19 else 1


def shadow(T, x0, x1, row, clip):
    """The long low sun lays a figure's shadow on the ground behind it, to the left."""
    for c in range(int(x0), int(x1) + 1):
        if 0 <= c < N and 0 <= row < N and not clip[row, c] and T.step[row, c] >= 0:
            T.step[row, c] = max(1.4, T.step[row, c] - 1.6)


def walkers(T, P, p, clip):
    foot = lambda c: curve(P['path'], c)
    for i, late in ((0, 0), (1, LATE)):
        q = (p + P['start'] - late) % BEATS
        x = lead_x(q)
        s = P['sizes']
        size = 'big' if x < s[0] else 'mid' if x < s[1] else 'low' if x < s[2] else 'far'
        head = round(foot(x)) - FIGURES[size][1] - len(FIGURES[size][0]) + 1
        if q > BEATS - 1 - LATE or (x >= P['over'] and curve(P['brow'], x) - head < 3):      # all but gone behind the brow: gone
            continue
        step = (stride(q), -stride(q - 1)) if q % 2 == 0 else (0, 0)
        w = {'big': 7, 'mid': 5, 'low': 4, 'far': 2}[size]
        shadow(T, x - w - 1, x - 1, int(round(foot(x - 1))), clip)
        person(T, size, x, foot, step, q % 2 == 1, CLOTHES[i], clip)


# the dog, a black and white collie with tan on its cheek and legs, going right; feet on the last row
# b black coat, B its sunlit back, w white collar, muzzle and tail tip, t tan leg
DOGS = {
    'near1': ['......b..', '.....bbbt', 'w....bbw.', '.BBBBbww.', '.bbbbbw..', '.b.b..w.w'],
    'near2': ['......b..', '.....bbbt', 'w....bbw.', '.BBBBbww.', '.bbbbbw..', '..bb..ww.'],
    'far1': ['.....b.', '....bbt', 'wBBBbw.', '.bbbbw.', 'b.b.w.w'],
    'far2': ['.....b.', '....bbt', 'wBBBbw.', '.bbbbw.', '..b.ww.'],
    'stand': ['.....b.', '....bbt', 'wBBBbw.', '.bbbbw.', '.b.b.w.'],
    'back': ['...b.b.', '..tbbb.', '....bw.', 'wBBBww.', '.bbbbw.', '.b.b.w.'],
}
COLLIE = dict(b=('uk_collie', 0.8), B=('uk_collie', 2.0), t=('uk_collie', 5.6), w=('uk_collie', 9.0))


def dog(q):
    """The dog at pose q of the walk: (column of its middle, picture, turned to the left). It trots well ahead, stops, looks back, comes back towards the walkers, turns short of them and goes on in front."""
    if q <= 8:
        return 8 + round(30 * q / 8), ('near' if q < 4 else 'far') + '12'[q % 2], False
    if q <= 10:
        return 38, 'back', False
    if q <= 12:
        return 38 - 2 * (q - 10), 'far' + '12'[q % 2], True
    if q == 13:
        return 34, 'stand', False
    return 34 + 3 * (q - 13), 'far' + '12'[q % 2], False


def dogs(T, P, p, clip):
    q = (p + P['start']) % BEATS
    x, name, flip = dog(q)
    if x > 42:
        return
    rows = DOGS[name]
    fy = int(round(curve(P['path'], x) + np.interp(x, [30, P['over'] + 2], [P['heel'], 0])))
    w = len(rows[0])
    shadow(T, x - w // 2 - 2, x + w // 2 - 1, fy, clip)
    for j, row in enumerate(rows):
        for i, ch in enumerate(row[::-1] if flip else row):
            if ch in COLLIE:
                put(T, x - w // 2 + i, fy - len(rows) + 1 + j, COLLIE[ch], clip)


# the curlew, flying right: d dark wing, b brown, l pale belly, w white rump, k the long bill, curving down
CURLEW = {
    'up': ['..dd...b.....', '..ddd.bb.....', '...bddb......', '....bdb......', 'tbbbbbbbb....', '..wlllb.kk...', '..........k..'],
    'mid': ['.............', '.............', '.ddd.........', '..dbbdb......', 'tbbbbbbbb....', '..wlllb.kk...', '..........k..'],
    'down': ['.............', '.............', '.............', '.............', 'tbbbbbbbb....', '..wbbbb.kk...', '...bdd....k..', '..ddd........', '..d..........'],
    'glide': ['.............', 'dd...........', '.ddd.........', '...dddbb.....', 'tbbbbbbbb....', '..wlllb.kk...', '..........k..'],
}
CURLEW_INK = dict(d=('uk_curlew', 1.0), b=('uk_curlew', 3.6), l=('uk_curlew', 7.8), w=('uk_curlew', 9.6), t=('uk_curlew', 2.2), k=('uk_curlew', 0.6))
WAVE = ['up', 'mid', 'down', 'mid']
BEAT = WAVE + ['glide'] * 4 + WAVE * 2 + ['glide'] * 4 + WAVE * 2 + ['glide'] * 4


def curlew(T, P, p):
    """It crosses at 3 columns a pose: slow wing beats, then a glide on wings held a little up."""
    q = (p + P['bird'][0]) % BEATS
    x = -13 + 3 * q
    if x >= N:
        return
    rows = CURLEW[BEAT[q]]
    T.sprite(rows, x, int(round(curve(P['bird'][1], x))) + len(rows) - 1, CURLEW_INK)


def cloud(T, P, p, far):
    """A cloud's shadow slides over the crags from right to left once a loop, each rise in its turn going dim and coming back to the light: every material steps down its own ramp."""
    c = 86 - 110.0 * p / BEATS + 0.35 * (YY - 30)
    d = 1 - ease((np.abs(XX - c + 2.0 * (vn(YY, 0 * YY, 4.0, 91) - 0.5)) - 9) / 8.0)
    T.lift(far, -whole((2.0 - 0.9 * T.isa('uk_whin')) * d, 4))


def lower(P, a, r0, r1, k):
    """The face's plan: the art's, pressed down below the clock: row r goes to r1 + a (r - r0); the Wall k times as high."""
    def m(q):
        return r1 + a * (q - r0)
    out = dict(P, hor=m(P['hor']), wall=[(d, m(y), s * k) for d, y, s in P['wall']])
    for q in ('far', 'brow', 'path'):
        out[q] = [(x, m(y)) for x, y in P[q]]
    out['mid'] = [[(x, m(y)) for x, y in pts] for pts in P['mid']]
    out['wood'] = [(x, round(m(y)), w, h) for x, y, w, h in P['wood']]
    x, y, rows = P['lough']
    out['lough'] = (x, m(y), rows[:3])
    for q in ('folds', 'backs', 'ground'):
        out[q] = [(x, m(y), rx, 0.85 * ry, a * tilt) for x, y, rx, ry, tilt in P[q]]
    out['fallen'] = [(x, round(m(y)), w) for x, y, w in P['fallen']]
    return out


PLAN = {True: dict(
    sky=[(0, 0.8), (8, 1.7), (16, 3.6), (25, 6.0)], streaks=[(4, 24, 6, 0.6), (12, 34, 7, 0.5), (30, 46, 10, 0.6)],
    hor=16, thick=2.6, slim=(2.0, 0.74, 0.42, 0.36), tall=2.3, lean=0.35, low=-16, seed=87,
    runs=[(4, -54), (21, 29.1), (40, 36), (61, 33.6), (112, 49), (300, 66)],
    wall=[(4, 78, 1), (8.3, 58, 1), (12.5, 49, 1), (17, 45, 1), (22, 42, 1), (30, 37.4, 1.0), (40, 31.4, 1.15), (50, 28.4, 1.25), (61, 27.6, 1.4), (75, 28.6, 1.8), (90, 27.4, 2.2),
          (110, 24, 2.6), (130, 21.6, 2.9), (150, 20.4, 3.2), (175, 21.6, 3.4), (200, 20.4, 3.6), (250, 16, 3.8), (300, 14, 4)],
    far=[(0, 21), (5, 20), (9, 20), (13, 21.4), (22, 23), (30, 22.4), (40, 22)], mid=[[(0, 25.6), (10, 26.4), (20, 25), (40, 27)], [(0, 32), (8, 30.6), (20, 31), (40, 29)]], lough=(9, 30, ['.....sssss...', '..sssssmmmss.', 'mmmmmddmmm...', '..wwwddd.....']), wood=[(3, 30, 5, 1)],
    folds=[(6, 23.6, 6, 0.9, 0.02), (26, 25, 4, 0.8, 0.0), (9, 35, 8, 1.4, -0.03), (24, 33, 5, 1.0, -0.05)],
    backs=[(47, 33, 7, 1.3, 0.22), (58, 27, 5, 1.1, 0.3), (59, 40, 6, 1.2, 0.2)],
    ground=[(47, 54, 8, 1.4, 0.06), (25, 60.5, 8, 1.4, -0.04), (57, 60, 8, 1.5, 0.05)],
    sags=[(3, 9), (14, 16)], fallen=[(12, 51, 2), (17, 50, 1), (21, 48, 2), (25, 46, 1)],
    brow=[(0, 44), (30, 44), (36, 45), (44, 45), (52, 47), (64, 51)], tawny=4.5, trod=3.6,
    path=[(-12, 65), (0, 61), (12, 55.6), (24, 50.6), (34, 47), (41, 45.6), (48, 57)], over=41, sizes=(8, 22, 32), start=10, heel=3, bird=(8, [(-13, 9), (20, 6), (64, 1)]),
    low_sun=-0.4, courses=4, along=42.0, joints=7.0)}
PLAN[False] = dict(lower(PLAN[True], 0.74, 13, 30.5, 0.8), sky=[(0, 0.6), (4, 1.9), (24, 2.5), (30, 2.9), (39, 5.2)], tawny=3.8, streaks=[], bird=None, sags=[(9, 15)], low_sun=-0.9, courses=3, joints=5.5, along=36.0, sizes=(4, 19, 32), heel=2)


_LAND = {}


def land(art):
    """All that keeps still. Returns the painting, and where the crags and the valley are."""
    if art not in _LAND:
        P = PLAN[art]
        T = Tones()
        sky(T, P)
        valley(T, P)
        kind, far = march(P)
        for x0, x1 in P['sags']:                            # the far edge of the top beside us has sunk by a pixel here
            for x in range(x0, x1 + 1):
                kind[np.flatnonzero(kind[:, x] == TOP)[0], x] = LOW
        air = ((kind == AIR) | (kind == LOW)) & (YY < np.round(curve(P['far'], XX)))
        slope(T, kind == GRASS, far, P)
        T.put(kind == LIP, 'uk_frost', 4.4)
        cliff(T, kind == CLIFF, P)
        near = near_ground(T, P, kind == GRASS)
        stone(T, kind, far, P)
        T.lift(~air & ~T.isa('uk_frost'), P['low_sun'])
        _LAND[art] = T, ~air & ~near & (far > 27)
    return _LAND[art]


def frame_at(p, art):
    P = PLAN[art]
    still, far = land(art)
    T = still.copy()
    cloud(T, P, p, far)
    clip = (XX >= P['over']) & (YY >= np.round(curve(P['brow'], XX)))          # past the brow of our hill they go down out of sight
    walkers(T, P, p, clip)
    dogs(T, P, p, clip)
    if P['bird']:                                         # the art's sky only: on the face the clock has it
        curlew(T, P, p)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'wall')


if __name__ == '__main__':
    skies = {'pale gold winter sky': [(y, pk.shade('uk_wall_sky', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
