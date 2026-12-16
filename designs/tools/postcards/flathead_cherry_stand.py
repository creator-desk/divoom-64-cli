"""flathead-cherry-stand: an unattended cherry stand above a big blue lake, for the Montana series on a 64x64 LED panel.

The picture. A warm afternoon late in summer on the east shore of Flathead Lake. A small stand of weathered boards, its plank roof sloping toward us over a plain cloth hem, stands by the road with nobody in it. On its counter are shallow
boxes heaped with cherries so dark that they are almost black, some in pairs on their stems, and at the end a glass jar with a few coins and a folded note: people pay what they owe. Under the roof and past its side the land falls
away over round orchard crowns to the lake, strong blue, with a low wooded island, leaning sails, and a long blue wall of hills on the far shore. No sign, no price and no lettering.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). A wasp sits on a cherry, walks two steps and flies off to the right. For a while there is only the breeze along the hem, a glint that crosses the jar, and the
sails, which slip a little and come back. Then the wasp comes in again, circles once over the box and settles where it sat.

The face. The stand is lower and stands to the left, so that the lake shows at its right; above it is plain sky. Nothing at x 10-54 above row 28 changes.

The place. From the east shore one looks west at long, round-shouldered, wooded hills, not at the jagged Mission Mountains, which are behind the viewer: so the far wall here is long and soft."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'flathead-cherry-stand'
FRAMES, SPEED = 48, 200
META = {"title": "Flathead Cherries", "category": "nature",
        "description": "A roadside stand with nobody in it: boxes of dark cherries, a glass jar for the money and one curious wasp, high above the sailboats on Flathead Lake. "
                       "#montana #cherries #pixelart"}
# the series' dark pair, for pale skies: a clock in deep mountain blue and a date in dark rust
TEXT = ('#08244A', '#561804')

# The series' ramps used here (from going_to_the_sun.py): shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # huge clear day: strong blue (0-2), azure (3-4), pale blue (5-6), pearl (7), apricot haze over the horizon (8-10)
    'mt_day': pk.make_ramp(['#2C7CDC', '#4C9EEC', '#7CC0F6', '#BEDCF4', '#FBDCC2', '#FFC890']),
    # layered mountain rock, grey-violet: ink violet (0-1), slate violet (2-3), mauve (4-5), warm stone (6-7), apricot cream (8-10)
    'mt_rock': pk.make_ramp(['#1C1A48', '#3E3870', '#6E5A90', '#AC8AA0', '#E2BEAA', '#FFECCE']),
    # broadleaf and mixed forest: ink teal (0-1), deep green (2-4), leaf (5-6), sunlit (7-10)
    'mt_forest': pk.make_ramp(['#08284C', '#0C4E54', '#1C784E', '#50A64C', '#A2D05E', '#EEF6A4']),
    # spruce and fir: ink blue (0-1), blue green (2-4), cool green (5-7), pale needles (8-10)
    'mt_spruce': pk.make_ramp(['#071A3E', '#0A3852', '#125E5C', '#30866A', '#78B68A', '#CEE8BC']),
    # the deep valley in haze, far below: blue (0-1), blue-green (2-4), soft green (5-6), pale green (7-8), gold haze (9-10)
    'mt_valley': pk.make_ramp(['#1C4C84', '#286E90', '#409488', '#78BC80', '#BEDC90', '#FAF2BC']),
    # cottonwood leaf: deep teal (0-1), green (2-4), yellow green (5-6), gold green (7-8), pale gold (9-10)
    'mt_cottonwood': pk.make_ramp(['#0C3850', '#18624E', '#4C9444', '#9CC248', '#E6E068', '#FFF8BA']),
    # wheat, hay and dry grass: plum (0-1), copper (2-3), amber gold (4-5), gold (6-7), straw (8-10)
    'mt_wheat': pk.make_ramp(['#5E3058', '#A85A4C', '#E49440', '#FCC354', '#FFE28C', '#FFF8D2']),
    # paintbrush and orange cloth: wine (0-1), red (2-3), scarlet orange (4-5), coral orange (6-7), peach (8-10)
    'mt_brush': pk.make_ramp(['#4C1446', '#9A2444', '#E8483C', '#FF7E4C', '#FFB884', '#FFEAD2']),
    # yellow flowers, butter cloth, straw hats: plum brown (0-1), amber (2-4), yellow (5-7), butter (8-10)
    'mt_butter': pk.make_ramp(['#6C2E50', '#BE6444', '#F4A238', '#FFD04C', '#FFEA94', '#FFFBDC']),
    # fresh wood, crates, planks, log walls: plum (0-1), chestnut (2-3), honey brown (4-5), honey (6-7), pale (8-10)
    'mt_plank': pk.make_ramp(['#341640', '#6E3044', '#AE5C40', '#E29450', '#FCC884', '#FFEECA']),
    # black steel and tyres: ink (0-2), blue black (3-4), slate blue (5-6), steel sheen (7-8), pale (9-10)
    'mt_steel': pk.make_ramp(['#070920', '#141840', '#283262', '#50649C', '#92A6D4', '#E2EAF6']),
    # white and cream paint, aprons: blue violet (0-1), lilac blue (2-3), pearl (4-5), cream (6-8), white (9-10)
    'mt_white': pk.make_ramp(['#5066B4', '#8C9CD8', '#C6CAEC', '#F2E6E2', '#FFF4DC', '#FFFFF8']),
    # dark cherries: ink wine (0-1), black cherry (2-3), dark cherry (4-5), cherry red (6-7), shine (8-10)
    'mt_cherry': pk.make_ramp(['#240632', '#4E0A3C', '#860E40', '#C8284C', '#FA8490', '#FFE2DE']),
    # ---- this picture's own
    # the great lake in afternoon sun: navy (0-1), strong blue (2-4), clear blue (5-6), pale blue (7-8), warm shine (9-10)
    'mt_flathead_lake': pk.make_ramp(['#0C2A78', '#124AA4', '#1C74CC', '#4CA2E2', '#A4D4F0', '#FFF2D8']),
    # the long wooded hills across it: blue (0-2), slate blue (3-5), lilac blue (6-7), warm haze (8-10)
    'mt_flathead_hills': pk.make_ramp(['#28509C', '#4068B0', '#5C84C4', '#86A4D4', '#BCC4E0', '#F4DCD0']),
    # weathered boards in the sun: ink violet (0-1), plum grey (2-3), silver brown (4-5), warm silver (6-7), straw (8-10)
    'mt_flathead_board': pk.make_ramp(['#2A2148', '#5C4868', '#93757A', '#C4A28A', '#E8CDA4', '#FFF0D0']),
    # the wasp: near black (0-1), brown (2-3), amber (4-5), yellow (6-8), pale (9-10)
    'mt_flathead_wasp': pk.make_ramp(['#160A22', '#4A2226', '#C47418', '#FFC81C', '#FFE84C', '#FFF8C0']),
})
FINE = ('mt_day',)                    # ramps laid in quarter steps; the others in half steps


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


def sky(T, stops):
    """The sky: stops of (row, step of mt_day), laid in quarter steps."""
    T.put(YY < N, 'mt_day', whole(np.interp(YY, [r for r, _ in stops], [v for _, v in stops]), 4))


# ---- the far side: hills, lake, island, sails

def hills(T, crest, foot, spurs, light=0.0):
    """The long wall of hills across the lake: a smooth crest of (column, row) points that runs off both edges; spurs: hand-laid (column on the crest, columns it leans to the right for each row down, how wide its sunny side is),
    each sunny on the left and shaded on the right; hazier toward the foot."""
    top = np.round(curve(crest, XX))
    on = (YY >= top) & (YY <= foot)
    s = np.full((N, N), 3.0)
    for x, lean, wide in spurs:
        at = XX - (x + lean * (YY - top))
        s = np.where((at <= 0) & (at > -wide), 4.5, s)
        s = np.where((at > 0) & (at < 0.6 * wide), 2.0, s)
    T.put(on, 'mt_flathead_hills', np.clip(s + light + 0.8 * (YY >= foot - 1), 0, 10))


def lake(T, top, far=5.6, near=2.4, seed=4):
    """The lake from its far shore at the row `top`: clear blue far off, deep blue below us, with a few long level streaks."""
    q = YY - top
    s = np.interp(q, [0, 3, 10, 26], [far, far - 1.0, (far + near) / 2, near])
    n = vn(XX / 9.0, YY / 1.1, 1.0, seed)
    s = whole(s, 2) + np.where((n > 0.76) & (q > 1), 1.0, np.where((n < 0.2) & (q > 1), -0.5, 0))
    s = np.where(q == 0, far + 1.8, s)
    T.put(YY >= top, 'mt_flathead_lake', s)


def island(T, x, foot, tops):
    """A long, low wooded island in the haze: tops are the heights of its trees, column by column; a broken line of warm rock at the water and its shade beneath."""
    for i, h in enumerate(tops):
        for j in range(h):
            T.dot(x + i, foot - 1 - j, 'mt_spruce', 5.6 if j == h - 1 else 4.0 if i % 4 else 3.0)
        T.dot(x + i, foot, 'mt_rock', 5.6 if i % 7 in (1, 2, 3, 5) else 3.0)
        if 1 < i < len(tops) - 3:
            T.dot(x + i, foot + 1, 'mt_flathead_lake', 2.0)


# sailing boats leaning with the breeze: w the sunlit mainsail, v its shaded foot, j the foresail, h the hull, d the dark line at the water
BOATS = {
    'L': ['....w....', '...ww....', '...ww.j..', '..www.j..', '..www.jj.', '.wwww.jj.', '.wwwv.vjj', '.........', '.hhhhhhh.', '..ddddd..'],
    'M': ['...w...', '..ww...', '..ww.j.', '.www.j.', '.wwv.jj', '.hhhhh.', '..ddd..'],
    'S': ['..w...', '.ww...', '.ww.j.', 'www.j.', 'wwv.jj', '.hhhh.', '..dd..'],
}
BOATS['L'] = [r for r in BOATS['L'] if r.strip('.')]


def boat(T, x, foot, kind, sail='mt_white', fore='mt_brush'):
    """A sailing boat, its last row on `foot`."""
    T.sprite(BOATS[kind], x, foot, dict(w=(sail, 8.6), v=(sail, 5.4), j=(fore, 7.2 if fore == 'mt_brush' else 7.0), h=('mt_white', 7.0), d=('mt_flathead_lake', 0.6)))


def crowns(T, clumps, fruit=(), seed=2):
    """The tops of the orchard below us: round crowns (column, row, radius across, radius up) laid by hand, far ones first, each with a sunlit upper left and a dark foot; fruit: single far cherries among the leaves."""
    for k, (x, y, a, b) in enumerate(clumps):
        u, v = (XX - x) / a, (YY - y) / b
        d = np.hypot(u, v) + 0.34 * (vn(XX, YY, 1.5, seed + k) - 0.5)
        own = -0.5 * u - 0.85 * v + 1.1 * (vn(XX, YY, 1.5, seed + 20 + k) - 0.5)
        T.put(d < 1, 'mt_forest', np.select([own > 0.62, own > 0.12, own > -0.4], [6.4, 4.8, 3.4], 2.0))
    for x, y in fruit:
        T.dot(x, y, 'mt_cherry', 6.4)


# ---- the stand

def roof(T, top, eave, left, right, inset, boards, hem, wind=0.0):
    """The plank roof, sloping toward us: level at the ridge (row top) and at the eave, narrower by `inset` columns a side at the ridge. boards: the tone of each board from left to right. hem: (rows deep, scallop width), a plain cloth
    edge under the eave; wind: how many rows a breath of air lifts it, for each column."""
    u = (YY - top) / max(1, eave - top)
    a, b = left + inset * (1 - u), right - inset * (1 - u)
    on = (YY >= top) & (YY <= eave) & (XX >= np.round(a)) & (XX <= np.round(b))
    t = np.clip((XX - a) / np.maximum(b - a, 1), 0, 1) * len(boards)
    i = np.clip(np.floor(t).astype(int), 0, len(boards) - 1)
    seam = np.zeros((N, N), bool)
    seam[:, 1:] = i[:, 1:] != i[:, :-1]
    s = np.array(boards)[i] - 1.6 * (seam & (i > 0))
    s = np.where(YY == top, 8.4, s)
    s = np.where(YY == eave, 8.0, s)
    T.put(on, 'mt_flathead_board', s)
    deep, wide = hem
    x = XX - left - 1
    at = np.mod(x, wide)
    drop = deep - 1 * ((at < 1) | (at >= wide - 1)) + np.round(wind)
    cloth = (XX > left) & (XX < right) & (YY > eave) & (YY <= eave + drop)
    fold = np.select([at < 1, at >= wide - 2], [5.0, 5.4], 6.6)
    T.put(cloth, 'mt_brush', fold - 1.4 * (YY == eave + 1))


def post(T, x, top, foot):
    """A post 2 px wide, sunny on its left."""
    for y in range(top, foot + 1):
        T.dot(x, y, 'mt_flathead_board', 7.4 - 2.0 * (y < top + 2))
        T.dot(x + 1, y, 'mt_flathead_board', 4.0 - 1.0 * (y < top + 2))


def counter(T, row, left, right, foot, boards):
    """The counter: a pale top two rows deep, a dark line of shade, then upright boards of unlike tone (column where each starts, tone) down to the ground."""
    on = (XX >= left) & (XX <= right)
    T.put(on & (YY >= row) & (YY <= row + 1), 'mt_flathead_board', np.where(YY == row, 8.6, 7.0))
    T.put(on & (YY == row + 2), 'mt_flathead_board', 1.6)
    xs = [b[0] for b in boards]
    i = np.clip(np.searchsorted(xs, XX, side='right') - 1, 0, len(xs) - 1)
    s = np.array([b[1] for b in boards], float)[i]
    s = np.where(np.isin(XX, xs), 2.4, s)
    s = np.where(YY == row + 3, s - 1.2, s)
    T.put(on & (YY > row + 2) & (YY <= foot), 'mt_flathead_board', s)


# a cherry from each side of the light: h its one light pixel, a sunlit skin, b the skin, c its shaded edge
CHERRY = {4: ['.ab.', 'ahbc', 'bbbc', '.cc.'], 3: ['ab.', 'hbc', '.cc']}


def cherry(T, x, foot, size, tone=0.0):
    T.sprite(CHERRY[size], x, foot, dict(h=('mt_cherry', 8.6), a=('mt_cherry', 5.4), b=('mt_cherry', 4.0), c=('mt_cherry', 2.2)), light=tone)


def box(T, x, wide, foot, front, heap, stems=(), size=4, paint=('mt_plank', 7.6)):
    """A shallow box heaped with cherries: x its left column, foot its lowest row, front the rows of its front board. heap: (columns from the left, rows above the board, tone) of each cherry, the far ones first, never on one grid;
    stems: the pixels (columns from the left, rows above the board) of the thin stems that stand up from it."""
    top = foot - front + 1
    name, s = paint
    for dx, up, tone in heap:                                            # the dark between them
        T.put((XX >= x + dx) & (XX < x + dx + size) & (YY > top - up - size) & (YY <= top) & (XX > x) & (XX < x + wide - 1), 'mt_cherry', 0.8)
    for dx, up, tone in heap:
        cherry(T, x + dx, top - up, size, tone)
    for j in range(front):
        for i in range(wide):
            T.dot(x + i, top + j, name, s + (1.4 if j == 0 else 0) - (1.8 if i == wide - 1 else 0) - (1.6 if j == front - 1 else 0))
    for dx, up in stems:
        T.dot(x + dx, top - up, 'mt_cottonwood', 6.4)


def pair(T, x, row, size):
    """Two cherries caught by their stems over the edge of the counter; (x, row): where the stems meet, on its top."""
    a, b = (-4, 1) if size == 4 else (-3, 1)
    for dx, dy in ((0, 0), (-1, 1), (-2, 2), (1, 1), (2, 2), (a + 2, 3), (b + 1, 3), (b + 1, 4)):
        T.dot(x + dx, row + dy, 'mt_cottonwood', 3.4)
    cherry(T, x + a, row + 3 + size, size, 0.3)
    cherry(T, x + b, row + 4 + size, size, 0)


# the honesty jar: g and o the two edges of the glass, m and M its brass lid, i clear glass, w a gleam, n and N the folded note, c gold coins, s silver ones, k the dark under them
JAR = {
    'big': ['.mMMMMm.', '.giiiio.', 'gwiiiiio', 'gwiiiiio', 'gwNNNNio', 'gwNNNnio', 'giNNnnio', 'giNnnnio', 'gCCcSSco', 'gcSSkCCo', '.oooooo.'],
    'small': ['.mMMMm.', '.giiio.', 'gwiiiio', 'gwNniio', 'gwNniio', 'giNniio', 'gCcSSCo', '.ooooo.'],
}


def jar(T, x, foot, kind, glint=None):
    """The jar; glint: the column, from its left, of a slanting gleam that crosses the glass, or None."""
    rows = JAR[kind]
    top = foot - len(rows) + 1
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in 'iw':
                y, c = top + j, x + i
                T.step[y, c] = min(10, T.step[y, c] + (1.5 if ch == 'i' else 3.5))          # the lake and the trees seen through it, paler
    T.sprite(rows, x, foot, dict(g=('mt_white', 7.6), o=('mt_white', 3.4), m=('mt_butter', 4.0), M=('mt_butter', 6.6), n=('mt_valley', 5.0), N=('mt_valley', 7.8), c=('mt_butter', 4.6), C=('mt_butter', 7.6), s=('mt_steel', 6.4), S=('mt_white', 8.0), k=('mt_butter', 2.0)))
    if glint is not None:
        for j in range(2, len(rows) - 1):
            i = glint - (j - 2) // 2
            if 0 < i < len(rows[j]) - 1 and rows[j][i] in 'iwoNn':
                T.dot(x + i, top + j, 'mt_white', 9.2)


# the wasp, facing right: y yellow, k near black, b the brown waist, w pale wings, l legs
WASP = {
    'up':   ['ww.....', '.www...', '....kky', '..ykbkk', 'ykyk.l.', 'yky.l..'],
    'down': ['.......', '.ww....', '..wwkky', '..ykbkk', 'ykyk.l.', 'yky.l..'],
    'sit':  ['.ww....', '..ww...', 'yky.kky', 'ykybykk', '....l.l'],
    'walk': ['.ww....', '..ww...', 'yky.kky', 'ykybykk', '..l..l.'],
}


def wasp(T, x, foot, pose, flip=False):
    T.sprite(WASP[pose], x, foot, dict(y=('mt_flathead_wasp', 6.4), k=('mt_flathead_wasp', 0.4), b=('mt_flathead_wasp', 2.2), w=('mt_white', 7.4), l=('mt_flathead_wasp', 3.0)), flip=flip)


def ground(T, row, left, right):
    """The verge: dry gold grass at the stand's foot, a little longer against the boards."""
    T.put(YY >= row, 'mt_wheat', whole(5.4 + 1.6 * (vn(XX / 2.0, YY, 2.0, 6) - 0.5) - 1.6 * ((XX > left) & (XX < right + 4) & (YY == row)), 1))
    for x in range(N):
        h = int(3.4 * float(_hash(float(x), 2.0, 9)) ** 2)
        for j in range(h):
            T.dot(x + (j > 1), row - 1 - j, 'mt_wheat', 6.0 - 1.2 * (x % 3 == 0) + 0.6 * j)


# ---- the picture

PLAN = {
    True: dict(
        sky=[(0, 1.0), (6, 2.0), (12, 4.0), (16, 6.0), (19, 8.0)],
        crest=[(-6, 17), (4, 17.4), (16, 15.2), (27, 16.0), (38, 18.0), (50, 16.6), (59, 15.0), (70, 16.0)], shore=21, spurs=((7, 1.2, 4), (17, 1.3, 6), (30, 1.0, 5), (47, 1.0, 3), (59, 1.2, 6)),
        island=(22, 24, (1, 1, 2, 2, 3, 3, 3, 4, 3, 3, 2, 2, 3, 3, 2, 2, 2, 1, 1)),
        boats=((7, 31, 'L', 0), (40, 31, 'M', 2), (56, 35, 'L', 1)),
        crowns=((0, 57, 3, 7), (6, 49, 6, 4), (20, 50, 6, 4), (33, 50, 6, 4), (57, 46, 5, 4), (64, 48, 6, 5), (56, 54, 5, 5), (64, 56, 6, 5), (57, 60, 6, 4)), fruit=((58, 47), (62, 49), (56, 55), (59, 52), (62, 57), (57, 60), (63, 47)),
        roof=dict(top=2, eave=8, left=-1, right=55, inset=5, boards=(6.4, 5.4, 6.8, 5.8, 6.2, 5.0, 6.6, 5.6, 6.2, 5.2), hem=(3, 7)),
        posts=(2, 51), counter=(51, 1, 53, 60, ((1, 5.2), (8, 4.4), (14, 5.6), (21, 4.8), (27, 5.2), (34, 4.2), (40, 5.4), (47, 4.6))), ground=61,
        size=4, jar=(43, 50, 'big'),
        boxes=(dict(x=4, wide=15, foot=50, front=4, heap=((6, 6, -0.9), (2, 7, 0), (8, 8, -0.2), (10, 4, -0.5), (1, 4, -0.5), (6, 3, 0), (0, 0, 0.2), (4, 0, -0.4), (8, 1, 0.2), (11, 0, -0.3)),
                    stems=((4, 11), (4, 12), (5, 13), (6, 14), (7, 14), (8, 13), (9, 12))),
               dict(x=20, wide=12, foot=50, front=3, heap=((2, 4, -0.2), (6, 3, -0.6), (0, 0, 0.2), (4, 0, -0.4), (8, 0, 0.2)), paint=('mt_plank', 8.8), stems=((9, 7), (10, 8), (11, 8))),
               dict(x=33, wide=9, foot=50, front=4, heap=((3, 5, 0), (1, 3, -0.6), (5, 2, -0.3), (0, 0, 0.2), (4, -1, 0)), paint=('mt_spruce', 7.4), stems=((5, 9), (5, 10), (6, 11), (7, 12)))),
        pair=(26, 51), perch=(21, 40)),
    False: dict(
        sky=[(0, 1.75), (4, 2.0), (14, 2.25), (20, 3.25), (25, 5.5), (29, 8.0), (33, 9.25)],
        crest=[(-6, 32), (6, 30), (16, 31), (27, 29.6), (38, 31), (44, 30.2), (55, 28.6), (70, 31.4)], shore=34, spurs=((6, 0.9, 4), (27, 1.0, 5), (56, 1.2, 6)),
        island=(48, 38, (1, 1, 2, 3, 3, 2, 3, 3, 2, 2, 1, 1)),
        boats=((47, 46, 'S', 2), (54, 49, 'L', 0)),
        crowns=((48, 60, 4, 6), (8, 51, 6, 3), (22, 52, 6, 3), (33, 52, 5, 3), (49, 54, 5, 4), (60, 55, 6, 4), (53, 59, 5, 4), (62, 61, 5, 4)), fruit=((49, 54), (52, 58), (58, 55), (62, 54), (60, 60), (55, 60)),
        roof=dict(top=27, eave=31, left=-1, right=47, inset=4, boards=(6.4, 5.4, 6.8, 5.8, 6.2, 5.0, 6.6, 5.6), hem=(3, 6)),
        posts=(1, 44), counter=(54, 0, 45, 61, ((0, 5.2), (6, 4.4), (12, 5.6), (19, 4.8), (25, 5.2), (32, 4.2), (39, 5.4))), ground=62,
        size=3, jar=(37, 53, 'small'),
        boxes=(dict(x=4, wide=12, foot=53, front=3, heap=((2, 5, 0), (7, 6, -0.3), (4, 4, -0.8), (1, 3, -0.4), (7, 3, -0.4), (4, 2, 0.2), (0, 0, 0), (3, 0, -0.5), (6, 0, 0.3), (9, 0, -0.2)), stems=((3, 8), (4, 9), (5, 10), (6, 11), (7, 10), (8, 9))),
               dict(x=17, wide=10, foot=53, front=3, heap=((2, 3, -0.2), (5, 2, -0.6), (0, 0, 0.2), (3, 0, -0.4), (6, 0, 0.2)), paint=('mt_plank', 8.8)),
               dict(x=28, wide=8, foot=53, front=3, heap=((2, 4, 0), (1, 2, -0.6), (4, 2, -0.2), (0, 0, 0.2), (3, 0, -0.3), (5, -1, 0)), paint=('mt_spruce', 7.4), stems=((4, 7), (4, 8), (5, 9)))),
        pair=(23, 54), perch=(18, 46)),
}

# the wasp's way, pose by pose: (columns and rows from its perch, drawing, whether it faces left); it is away in the poses that are missing
SITS = {0: (0, 0, 'sit', 0), 1: (0, 0, 'sit', 0), 2: (0, 0, 'sit', 0), 3: (1, 0, 'walk', 0), 4: (1, 0, 'sit', 0), 5: (2, 0, 'walk', 0), 6: (2, 0, 'sit', 0), 7: (2, 0, 'sit', 0)}
WAY = {
    True: {**SITS, 8: (9, -8, 'up', 0), 9: (17, -17, 'down', 0), 10: (27, -21, 'up', 0), 11: (36, -23, 'down', 0),
                        20: (35, -20, 'up', 1), 21: (26, -18, 'down', 1), 22: (17, -17, 'up', 1), 23: (8, -11, 'down', 1), 24: (-1, -9, 'up', 1), 25: (-7, -6, 'down', 1),
                        26: (1, -2, 'up', 0), 27: (10, -4, 'down', 0), 28: (10, -9, 'up', 1), 29: (4, -12, 'down', 1), 30: (-5, -8, 'up', 0), 31: (-1, -3, 'down', 0)},
    False: {**SITS, 8: (9, -6, 'up', 0), 9: (19, -5, 'down', 0), 10: (28, -6, 'up', 0), 11: (37, -8, 'down', 0),
                         20: (38, -8, 'up', 1), 21: (29, -6, 'down', 1), 22: (20, -6, 'up', 1), 23: (11, -6, 'down', 1), 24: (3, -6, 'up', 1), 25: (-5, -5, 'down', 1),
                         26: (3, -2, 'up', 0), 27: (9, -5, 'down', 0), 28: (7, -6, 'up', 1), 29: (-2, -6, 'down', 1), 30: (-6, -3, 'up', 0), 31: (-1, -2, 'down', 0)},
}


def slip(p, late):
    """How many columns a sailing boat has slipped at pose p: a little on, and back again by the end of the loop."""
    return math.floor(1.5 * math.sin(2 * math.pi * (p - 2 * late) / BEATS) + 1.5 * math.sin(2 * math.pi * 2 * late / BEATS) + 0.5)


def breath(p, first=9, last=21):
    """How far a breath of air lifts the cloth hem at each column as it runs along the stand between the poses `first` and `last`: one row under its middle."""
    if not first <= p <= last:
        return 0 * XX
    at = -12 + 88 * (p - first) / (last - first)
    return -1.0 * (np.abs(XX - at) < 8)


def scene(art, p=0):
    P = PLAN[art]
    T = Tones()
    sky(T, P['sky'])
    hills(T, P['crest'], P['shore'], P['spurs'])
    lake(T, P['shore'])
    island(T, *P['island'])
    for x, foot, kind, late in P['boats']:
        boat(T, x + slip(p, late), foot, kind, fore='mt_brush' if kind == 'L' else 'mt_white')
    crowns(T, P['crowns'], P['fruit'])
    ground(T, P['ground'], P['counter'][1], P['counter'][2])
    for x in P['posts']:
        post(T, x, P['roof']['eave'] + 1, P['counter'][0] - 1)
    counter(T, *P['counter'])
    roof(T, wind=breath(p), **P['roof'])
    for b in P['boxes']:
        box(T, size=P['size'], **b)
    pair(T, *P['pair'], P['size'])
    jar(T, *P['jar'], glint=p - 12 if 12 < p < 24 else None)
    if p in WAY[art]:
        dx, dy, pose, left = WAY[art][p]
        wasp(T, P['perch'][0] + dx, P['perch'][1] + dy, pose, left)
    return T


def frame_at(p, art):
    im = np.zeros((N, N, 3))
    scene(art, p).lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'stand')


if __name__ == '__main__':
    skies = {'afternoon': [(y, pk.shade('mt_day', s)) for y, s in PLAN[False]['sky'][1:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
