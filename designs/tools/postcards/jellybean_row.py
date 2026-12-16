"""jellybean-row: a steep street of painted wooden row houses in St. John's, going down to a foggy harbour, with washing on the line.

The picture. A clear cool morning, the sun low on the left. Wooden houses in strong house paint stand wall to wall down one side of a hill, each with a flat roof, white trim and a door with its steps, so that the
roof line falls like stairs toward the harbour. Each front is in the sun; the side that stands clear above the next roof is in shade. At the foot of the hill two dark headlands leave a narrow gap to the sea, and silver
fog lies in it. A clothesline runs from an upper wall out over the lower roofs and off the panel, with a towel, a shirt, a sheet, a pillowcase and trousers on it. A ginger cat sits in an open window of the blue house.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). A light breeze; a gust takes the washing, one piece after another from left to right, and lets it fall; the fog swells through the gap and thins;
the cat turns its head up to the washing, flicks its tail twice and looks back at us. One person in a yellow jacket climbs the hill.

How the loop closes: each roll of fog moves to the next one's place and size; the walker goes 2 px a pose, 64 px a loop, and starts again at the foot once out of sight at the top; everything else returns to its place.

The face. The two highest houses stand in the left side column, the stair of roofs passes below the date, and the clock and date lie on plain sky. The line hangs at row 29: nothing at x 10-54 above row 28 changes.

Helpers of its own: row_house (a joined house on a slope, flat roofed, with its stone foot, steps and shaded side), window (two panes told apart by tone), street, head (a rocky headland), puff with fog_behind and
fog_through (a file of fog rolls), WASH with washing and swing (garments drawn by hand that swing on a line), CAT, DORY. The others are copied from iceberg_alley.py.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'jellybean-row'
FRAMES, SPEED = 48, 200
META = {"title": "Jellybean Row", "category": "creative",
        "description": "Bright painted row houses step down a steep street in St. John's, washing flying on the line, a cat in a window and fog at the harbour "
                       "mouth. #newfoundland #stjohns #pixelart"}
TEXT = ('#4C0C1E', '#0A2460')         # the series' day pair: house red and iceberg cobalt

# The series' ramps used here, from iceberg_alley.py, then this design's own: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # sunrise and clear day sky: cool blue (0-2), ice blue (3-4), pale rose (5-6), peach (7-8), soft gold (9-10)
    'nl_sky': pk.make_ramp(['#6099DA', '#86B6E8', '#BCD8F0', '#F0D6DC', '#FFCCA4', '#FFEAB0']),
    # sea by day: deep blue-green (0-2), sea blue-green (3-4), clear teal (5-6), pale aqua (7-8), peach shine (9-10)
    'nl_sea': pk.make_ramp(['#0C2C54', '#124C70', '#237894', '#68AEBC', '#C0DCD8', '#FFE2BC']),
    # fog, silver and not grey: blue shade (0-2), silver blue (3-5), silver (6-7), pearl (8-10)
    'nl_fog': pk.make_ramp(['#6C98C4', '#94B8D8', '#B8D2E6', '#D6E6EE', '#ECF2F0', '#FFFAEC']),
    # bare wet rock: ink violet (0-2), slate plum (3-4), warm slate (5-6), rosy stone (7-8), sunlit edge (9-10)
    'nl_rock': pk.make_ramp(['#141C40', '#30345C', '#585478', '#8C7C90', '#CCA89C', '#FFDCB4']),
    # summer green, grass and low heath: deep teal (0-2), green (3-4), fresh green (5-6), yellow-green (7-8), sunlit (9-10)
    'nl_green': pk.make_ramp(['#0E3C50', '#1C6850', '#3C944C', '#80BC50', '#C8DC6C', '#F8F2A8']),
    # spruce: ink teal (0-2), spruce (3-5), light green (6-7), sunlit tips (8-10)
    'nl_spruce': pk.make_ramp(['#0A2440', '#103C4C', '#1C5C54', '#3C8458', '#88B468', '#E4DC94']),
    # house red: wine (0-2), barn red (3-4), clear red (5-6), coral (7-8), sunlit edge (9-10)
    'nl_red': pk.make_ramp(['#3C1038', '#801C3C', '#C42C38', '#F0503C', '#FF9468', '#FFDCB0']),
    # house yellow: umber (0-1), ochre (2-3), mustard (4-5), clear yellow (6-7), pale (8-10)
    'nl_yellow': pk.make_ramp(['#7C3C2C', '#BC6C20', '#EC9C1C', '#FFC830', '#FFE474', '#FFF8C8']),
    # house green: deep (0-2), bottle green (3-4), painted green (5-6), mint (7-8), sunlit (9-10)
    'nl_paint_green': pk.make_ramp(['#0C3448', '#105C58', '#1C8C68', '#54B87C', '#A8DC9C', '#F4F8C8']),
    # house blue: navy (0-2), royal (3-4), clear blue (5-6), sky blue (7-8), sunlit (9-10)
    'nl_blue': pk.make_ramp(['#142058', '#20408C', '#2C6CC4', '#5CA0E0', '#A8D0F0', '#F4F4E4']),
    # white paint: blue shade (0-2), pale blue (3-5), cold white (6-7), warm white (8-10)
    'nl_white': pk.make_ramp(['#4C74B0', '#80A4D0', '#B4CCE4', '#DCE6EE', '#FCF0E0', '#FFFCF0']),
    # roofs, tar paper, iron and dark boots: ink (0-2), blue slate (3-5), worn edge (6-8), sunlit (9-10)
    'nl_roof': pk.make_ramp(['#0E1434', '#202C54', '#3C4C78', '#6C7CA0', '#ACACBC', '#FFDCBC']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'nl_skin': pk.make_ramp(['#3C1C2C', '#6C3830', '#A45C40', '#D88C60', '#F8BC90', '#FFE4C8']),
    # plain warm cloth, sweaters and oilskin: plum (0-1), rust (2-4), orange ochre (5-6), oat (7-8), cream (9-10)
    'nl_wool': pk.make_ramp(['#3C1C40', '#7C3844', '#C06040', '#E8944C', '#F4CC8C', '#FFF4DC']),
    # plain cool cloth, denim and jackets: ink (0-2), navy (3-4), denim (5-6), pale denim (7-8), sunlit (9-10)
    'nl_denim': pk.make_ramp(['#101838', '#1C305C', '#34588C', '#6890B8', '#B0CCDC', '#FCF4E4']),
    # house orange: plum brown (0-1), rust (2-3), burnt orange (4-5), clear orange (6-7), apricot (8-10)
    'nl_row_orange': pk.make_ramp(['#54203C', '#983C30', '#D86424', '#FF9438', '#FFC078', '#FFEACC']),
    # the road and pavement in cool morning sun: ink violet (0-2), slate blue (3-4), lilac stone (5-6), pale stone (7-8), cream (9-10)
    'nl_row_road': pk.make_ramp(['#24284C', '#48487A', '#74749C', '#A2A0BC', '#D2CCD8', '#FFF4E4']),
    # teal cloth: deep (0-2), teal (3-5), bright (6-7), pale (8-10)
    'nl_row_teal': pk.make_ramp(['#0C3C54', '#10646C', '#189890', '#4CCCB4', '#A4ECD0', '#F0FFF0']),
    # a yellow rain jacket: rust (0-2), ochre (3-5), yellow (6-8), pale (9-10)
    'nl_row_rain': pk.make_ramp(['#6C3028', '#B06420', '#E8A01C', '#FFD034', '#FFEC84', '#FFF8D0']),
})
FINE = ('nl_sky',)          # laid in quarter steps; the others in half steps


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


def over(A, B, on=None):
    """Lay the painting B over A, where `on` is true."""
    on = (B.step >= 0) if on is None else (B.step >= 0) & on
    A.step[on] = B.step[on]
    for i, n in enumerate(B.names):
        A.name[on & (B.name == i)] = A.index(n)


def sky(T, stops, glow=None, ramp='nl_sky'):
    """The sky: stops of (row, step of the ramp); glow: (x, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 9.8), 4))


def sea(T, top, bands, ramp='nl_sea', seed=2):
    """Calm water in broad level bands: bands of (first row, step). Each edge between two bands is broken into long level dashes over two rows."""
    s = np.full((N, N), float(bands[0][1]))
    for row, step in bands[1:]:
        s = np.where(YY >= row + (vn(XX / 7.0, YY, 1.0, seed) > 0.55), step, s)
    T.put(YY >= top, ramp, s)


# ---- the street

def ground(P, x):
    """The row where the hill meets the house fronts at column x: one even slope, falling to the right."""
    return np.round(P['hill'][0] + P['hill'][1] * np.asarray(x, float))


def window(T, x, y, w, h, dark=2.0, glint=5.5, sill=True):
    """A sash window with white trim, x, y its top left pane: two upright panes told apart by tone, never a bar between them."""
    for j in range(-1, h + 1):
        for q in range(-1, w + 1):
            T.dot(x + q, y + j, 'nl_white', 8.8 if j < h else 5.5)
    for j in range(h):
        for q in range(w):
            T.dot(x + q, y + j, 'nl_denim', glint - 0.8 * (j > h // 2) if q < w / 2 and w > 1 else dark)


def row_house(T, P, h, after):
    """One joined wooden house. h: x its first column, w the columns of its lit front, roof the row of its cornice, side the columns of shaded wall that stand clear above the next roof, ramp and light its paint,
    panes (column from x, rows below the cornice, width, height), door (column from x, width, height, ramp, step). after: the next house's roof row, where the shaded side ends."""
    x0, w, top, name, up = h['x'], h['w'], h['roof'], h['ramp'], h.get('light', 0.0)
    floor = int(ground(P, max(0, x0)))
    for q in range(w):
        low = int(ground(P, x0 + q))
        for y in range(top, low + 1):
            board = -0.5 if (y - top) % 3 == 2 else 0.0                   # clapboard: every third row half a step darker
            T.dot(x0 + q, y, name, h.get('lit', 7.0) + up + board - (1.0 if y - top in (1, 2) else 0))
            if y > floor:
                T.dot(x0 + q, y, 'nl_rock', 4.6 if q % 4 else 3.6)        # the stone foot that takes up the slope
    for s in range(h['side']):                                            # the side away from the sun, seen over the next roof
        for y in range(top + (s > 1), after + 1):
            T.dot(x0 + w + s, y, name, h.get('shade', 3.2) + up)
    for q in range(w + h['side']):                                        # a flat roof: its worn edge, and the white cornice below it
        far = q >= w
        T.dot(x0 + q, top - 1 + (q - w > 1), 'nl_roof', 2.0)
        T.dot(x0 + q, top + (q - w > 1), 'nl_white', 3.0 if far else 9.2)
    if h.get('deck'):                                                     # a roof below our eye: its top shows
        for j in range(h['deck']):
            for q in range(w + h['side'] - j):
                T.dot(x0 + q + j, top - 2 - j, 'nl_roof', 3.6)
    for y in range(top + 1, int(ground(P, x0 + w - 1)) + 1):              # the corner board on the shaded side
        T.dot(x0 + w - 1, y, 'nl_white', 8.0)
    for pane in h['panes']:
        window(T, x0 + pane[0], top + pane[1], pane[2], pane[3])
    if 'door' in h:
        q, dw, dh, ramp, step = h['door']
        a = x0 + q
        foot = int(ground(P, a)) - P['steps'] + 1
        for y in range(foot - dh - 1, foot):
            for i in range(-1, dw + 1):
                T.dot(a + i, y, 'nl_white', 8.8)
        for y in range(foot - dh, foot):
            for i in range(dw):
                T.dot(a + i, y, ramp, step - (1.4 if i == dw - 1 else 0))
        for j in range(P['steps'] + 1):                                   # pale treads over shaded risers, wider toward the street
            for i in range(-1, dw + 1 + (j > 1)):
                T.dot(a + i, foot + j, 'nl_rock', 8.4 if j % 2 == 0 else 4.4)


def street(T, P):
    """The hill below the houses: a pale pavement, a kerb, and the road in broad bands that run with the slope."""
    g = ground(P, XX)
    d = YY - g
    T.put(d >= 0, 'nl_row_road', 5.0)
    T.put((d > 0) & (d <= P['walk']), 'nl_row_road', 8.0)
    T.put(d == P['walk'] + 1, 'nl_row_road', 2.6)
    worn = d - P['walk'] - 2
    T.put((worn >= 0) & (worn < 3), 'nl_row_road', 4.4)
    T.put((worn >= 6) & (worn < 9), 'nl_row_road', 5.6)
    T.put(worn >= 14, 'nl_row_road', 4.2)


# ---- the harbour mouth

def head(T, crest, foot, faces, green):
    """A dark rocky headland: crest (column, row) points down to the water at row `foot`, faces of (column at the crest, column at the foot, step), a thin cap of heath."""
    top = np.round(np.interp(XX, *zip(*crest)))
    on = (XX >= crest[0][0]) & (XX <= crest[-1][0]) & (YY >= top) & (YY <= foot)
    u = np.clip((YY - top) / np.maximum(1, foot - top), 0, 1)
    s = np.full((N, N), faces[0][2])
    for a, b, tone in faces:
        s = np.where(XX >= a + (b - a) * u, tone, s)
    T.put(on, 'nl_rock', s)
    T.put(on & (YY <= top + green - 1 + (vn(XX, 0 * XX, 2.3, 5) > 0.55)), 'nl_green', np.where(s > 3.4, 4.0, 2.8))
    T.put(on & (YY == foot), 'nl_rock', 0.4)


def puff(T, cx, cy, rx, ry, seed, lit=9.4):
    """One low roll of fog on a level foot: pearl on the crest, silver blue below, its top a little uneven."""
    if rx < 1.5 or ry < 0.7:
        return
    x, y = (XX - cx) / rx, (YY - cy) / (ry * (0.65 + 0.7 * vn(XX - cx, 0 * XX, 3.4, seed)))
    on = (np.abs(x) ** 2.4 + np.where(y < 0, y * y, 0) <= 1) & (YY <= round(cy) + (np.abs(x) < 0.7))
    T.put(on, 'nl_fog', whole(np.clip(lit - 4.8 * ease((y + 1.0) / 1.1), 0, 10), 1))


def fog_behind(T, P):
    """The bank that waits on the open sea, seen between the headlands."""
    for i, (cx, cy, rx, ry) in enumerate(P['bank']):
        puff(T, cx, cy, rx, ry, i, 8.0)


def fog_through(T, P, p):
    """Fog sliding in through the gap: rolls in file along one path, far ones first, each moving to the next one's place and size in a loop. They swell as the gust brings them in and thin again before the end."""
    path = P['fog']
    t = p / BEATS
    swell = 0.75 + 0.7 * ease((p - 4) / 9) * (1 - ease((p - 17) / 12))
    for i in range(len(path) - 1):
        cx, cy, rx, ry = (u + (v - u) * t for u, v in zip(path[i], path[i + 1]))
        puff(T, cx, cy, rx, ry * swell, 9, 8.4)


# an open boat at its mooring: w pale rail, r hull, d its shade, k the dark line where it sits in the water
DORY = ['w......', 'wwwwwww', '.rrrrr.', '.dddd..', '.kkkkk.']
DORY_INKS = dict(w=('nl_white', 9.0), r=('nl_red', 5.6), d=('nl_red', 3.4), k=('nl_sea', 0.4))


def boat(T, x, y):
    """The empty dory, its lowest row on row y, with a few level pieces of itself in the water."""
    T.sprite(DORY, x, y + 1, DORY_INKS)
    for row, a, b, name, step in ((2, 2, 5, 'nl_red', 2.6), (3, 3, 6, 'nl_sea', 5.0), (4, 1, 3, 'nl_red', 2.2)):
        for q in range(a, b):
            T.dot(x + q, y + row, name, step)


# ---- the washing, all drawn by hand: l lit edge, m the cloth, d a fold, w a white hem
WASH = [('nl_row_teal', ['lmmmmd', 'lmmmmd', 'lmmmmd', 'lmmmmd', 'lmmmmd', 'wwwwww', 'lmmmmd']),
        ('nl_red', ['.lmmmmmd.', 'lldmmmddd', 'll.mmm.dd', '..lmmmd..', '..lmmmd..', '..lmmmd..', '..lmmmd..']),
        ('nl_white', ['llmmmmmmd'] + ['llmmmdmmd'] * 7 + ['ddddddddd']),
        ('nl_yellow', ['lmmmmd', 'lmmmmd', 'lmmmmd', 'lmmmmd', 'lmmmmd', 'lmmmmd', 'dddddd']),
        ('nl_blue', ['lmmmmd', 'lmmmmd', 'lmd.md', 'lmd.md', 'lmd.md', 'lmd.md', 'lmd.md', 'lmd.md'])]
CLOTH = {'nl_row_teal': (7.6, 5.8, 4.2, 9.2), 'nl_red': (6.8, 5.2, 3.2, 8), 'nl_white': (10, 8.8, 5.6, 9), 'nl_yellow': (8, 6.6, 4.6, 9), 'nl_blue': (5.4, 3.6, 2.2, 8)}


def swing(p, i):
    """How far garment i swings from the upright at pose p, in degrees: a light breeze, then the gust that takes them one after another and lets them fall."""
    t = p - 4 - 2.2 * i
    gust = ease(t / 4) * (1 - ease((t - 6) / 7))
    return 14 + 44 * gust


def washing(T, P, p):
    """The line and what hangs on it. Each garment is a fixed drawing; a swing shifts its rows downwind and shortens it, whole pixels only."""
    a, b = P['line'][0], P['line'][-1]
    for x in range(a[0], b[0] + 1):
        T.dot(x, round(float(curve(P['line'], x))), 'nl_roof', 2.6)
    for i, (k, x0, short) in enumerate(P['wash']):
        ramp, rows = WASH[k]
        rows = rows[:len(rows) - short - 1] + rows[-1:] if short else rows
        tilt = math.radians(swing(p, i))
        tone = dict(zip('lmdw', CLOTH[ramp]))
        hooks = [round(float(curve(P['line'], x0 + q))) + 1 for q in range(len(rows[0]))]
        top = max(hooks)
        for j in range(len(rows)):
            src = int(j / math.cos(tilt) + 0.4)
            if src >= len(rows):
                break
            lee = int(j * math.tan(tilt) * 0.62 + 0.5)
            for q, ch in enumerate(rows[src]):
                if ch in tone:
                    for y in range(hooks[q] if j == 0 else top + j, top + j + 1):
                        T.dot(x0 + q + lee, y, ramp, tone[ch])


# ---- the cat and the walker
# the cat in the open window: o ginger, d its shade, w white paws, e eye, n nose
BODY = ['.ooo..', '.oood.', '.wood.']
CAT = {'ahead': ['o...o.', 'ooooo.', 'oeoeo.', '.ono..'] + BODY,
       'side': ['o..o..', 'ooooo.', 'oooeo.', '.ooown'] + BODY,
       'up': ['o..o..', 'oooeo.', '.ooown', '.ooo..'] + BODY}
CAT_INKS = dict(o=('nl_row_orange', 6.8), d=('nl_row_orange', 4.4), w=('nl_white', 9.0), e=('nl_spruce', 0.4), n=('nl_row_orange', 2.6))
LOOK = {**{p: 'side' for p in range(5, 9)}, **{p: 'up' for p in range(9, 22)}, **{p: 'side' for p in range(22, 25)}}
FLICK = (11, 12, 13, 17, 18, 19)
WALK = [['.hh.', '.sh.', '.cd.', 'ccd.', '.cd.', '.tq.', '.tq.', '.tq.'], ['.hh.', '.sh.', '.cd.', 'ccd.', '.cd.', '.tq.', 't.q.', 't..q']]
WALK_INKS = dict(h=('nl_wool', 1.4), s=('nl_skin', 8.0), c=('nl_row_rain', 7.0), d=('nl_row_rain', 4.8), t=('nl_denim', 1.6), q=('nl_denim', 2.8))


def cat(T, P, p):
    """The open sash and the ginger cat on its sill; it turns its head to the washing and flicks the tail that hangs over the sill."""
    x, y, w, h = P['cat']
    window(T, x, y, w, h)
    for j in range(h):
        for q in range(w):
            T.dot(x + q, y + j, 'nl_roof', 0.8)
    rows = CAT[LOOK.get(p, 'ahead')]
    T.sprite(rows, x + 1, y + h - 1, CAT_INKS)
    for q, j in ([(6, 0), (6, 1), (6, 2)] if p not in FLICK else [(6, 0), (7, 1), (8, 1)]):
        T.dot(x + q, y + h + j, 'nl_row_orange', 5.6 if j < 2 else 4.4)


def walker(T, P, p):
    """One person in a yellow rain jacket climbing the hill, 2 px a pose, 64 px a loop: gone at the top before starting again at the foot."""
    x = (P['walker'] - 2 * p) % 64
    x = x - 64 if x > 60 else x
    foot = int(ground(P, x + 2)) + P['walk'] + P['road']
    if foot < N + 4:                                                      # not while only a scrap of hair would show
        T.sprite(WALK[p // 2 % 2], x, foot, WALK_INKS)


# ---- the picture
PLAN = {
    True: dict(
        sky=[(0, 0.0), (10, 1.0), (19, 2.25), (25, 3.75), (31, 5.0)], horizon=31, hill=(43, 0.36), steps=2, walk=2, road=6,
        bands=[(31, 7.0), (34, 5.5), (38, 4.5), (44, 3.5), (51, 2.5)],
        left=dict(crest=[(28, 29), (34, 25), (39, 23), (43, 24), (46, 27), (48, 31), (50, 33)], foot=34, faces=[(0, 0, 3.6), (38, 35, 2.2), (43, 41, 4.4), (46, 45, 2.4)], green=2),
        right=dict(crest=[(54, 35), (55, 30), (57, 26), (60, 22), (63, 19), (66, 17)], foot=36, faces=[(0, 0, 4.8), (57, 57, 2.6), (60, 61, 3.8), (62, 64, 2.4)], green=2),
        bank=[(46, 31, 8, 3), (55, 31, 7, 4.4)], fog=[(53, 31, 4, 0.8), (57, 33, 9, 2.6), (55, 36, 13, 3.2), (50, 39, 13, 2.6), (42, 42, 9, 0.5)],
        boat=(54, 49),
        houses=[dict(x=0, w=12, roof=2, side=3, ramp='nl_red', panes=[(2, 5, 3, 7), (8, 5, 2, 7), (2, 17, 3, 7), (8, 17, 2, 7), (7, 30, 3, 6)], door=(2, 3, 9, 'nl_paint_green', 5)),
                dict(x=12, w=13, roof=15, side=3, ramp='nl_blue', lit=5.4, shade=2.0, panes=[(2, 4, 3, 6), (8, 4, 2, 6)], door=(9, 2, 8, 'nl_yellow', 6.5)),
                dict(x=25, w=9, roof=25, side=2, ramp='nl_yellow', shade=3.6, panes=[(2, 4, 4, 5), (5, 14, 2, 5)], door=(1, 2, 7, 'nl_red', 4.6)),
                dict(x=34, w=7, roof=34, side=2, ramp='nl_paint_green', lit=6.2, deck=1, panes=[(2, 3, 2, 4)], door=(3, 2, 6, 'nl_blue', 3.4)),
                dict(x=41, w=6, roof=41, side=2, ramp='nl_row_orange', deck=1, panes=[(2, 3, 2, 4)], door=(1, 2, 5, 'nl_paint_green', 4.4))],
        line=[(15, 4), (38, 6), (64, 4)], wash=[(0, 17, 0), (1, 25, 0), (2, 36, 0), (3, 47, 0), (4, 55, 0)], cat=(14, 28, 8, 8), walker=22),
    False: dict(
        sky=[(0, 0.0), (12, 0.5), (24, 1.25), (34, 3.0), (42, 4.75)], horizon=42, hill=(49, 0.29), steps=2, walk=2, road=4,
        bands=[(42, 7.0), (45, 5.5), (48, 4.5), (53, 3.5), (58, 2.5)],
        left=dict(crest=[(30, 43), (35, 41), (39, 39.6), (43, 40), (46, 41), (48, 43), (50, 45)], foot=45, faces=[(0, 0, 3.6), (38, 35, 2.2), (43, 41, 4.4), (46, 45, 2.4)], green=2),
        right=dict(crest=[(54, 46), (55, 42), (57, 39), (60, 36), (63, 34), (66, 33)], foot=47, faces=[(0, 0, 4.8), (57, 57, 2.6), (60, 61, 3.8), (62, 64, 2.4)], green=2),
        bank=[(46, 42, 8, 2.4), (55, 42, 7, 3.6)], fog=[(53, 42, 4, 0.8), (57, 44, 9, 2.4), (55, 46, 13, 2.8), (50, 49, 13, 2.2), (42, 51, 9, 0.5)],
        boat=(54, 57),
        houses=[dict(x=-3, w=9, roof=3, side=2, ramp='nl_row_orange', lit=6.0, panes=[(5, 5, 2, 7), (5, 17, 2, 7), (5, 29, 2, 7)]),
                dict(x=6, w=8, roof=15, side=2, ramp='nl_red', panes=[(2, 4, 3, 6), (2, 14, 3, 6)], door=(2, 3, 8, 'nl_paint_green', 5)),
                dict(x=14, w=12, roof=27, side=2, ramp='nl_blue', lit=5.4, shade=2.0, panes=[], door=(8, 2, 7, 'nl_yellow', 6.5)),
                dict(x=26, w=8, roof=39, side=2, ramp='nl_yellow', shade=3.6, deck=1, panes=[(5, 3, 2, 4)], door=(1, 2, 6, 'nl_red', 4.6)),
                dict(x=34, w=7, roof=45, side=2, ramp='nl_paint_green', lit=6.2, deck=1, panes=[(2, 3, 2, 3)], door=(3, 2, 5, 'nl_blue', 3.4)),
                dict(x=41, w=5, roof=50, side=1, ramp='nl_row_orange', deck=1, panes=[(1, 3, 2, 3)])],
        line=[(28, 29), (46, 30), (64, 29)], wash=[(0, 29, 1), (1, 36, 1), (2, 46, 2), (3, 56, 0)], cat=(16, 31, 8, 8), walker=22)}
_STILL = {}


def still(art):
    """What never moves: (sky, sea and headlands; the street and its houses)."""
    if art not in _STILL:
        P, A, B = PLAN[art], Tones(), Tones()
        sky(A, P['sky'])
        sea(A, P['horizon'], P['bands'])
        fog_behind(A, P)
        head(A, **P['left'])
        head(A, **P['right'])
        boat(A, *P['boat'])
        street(B, P)
        roofs = [h['roof'] for h in P['houses'][1:]] + [int(ground(P, 48))]
        for h, after in reversed(list(zip(P['houses'], roofs))):
            row_house(B, P, h, after)
        _STILL[art] = A, B
    return _STILL[art]


def frame_at(p, art):
    P = PLAN[art]
    A, B = still(art)
    T = Tones()
    over(T, A)
    fog_through(T, P, p)
    over(T, B)
    cat(T, P, p)
    walker(T, P, p)
    washing(T, P, p)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'washing')


if __name__ == '__main__':
    skies = {'morning': [(y, pk.shade('nl_sky', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
