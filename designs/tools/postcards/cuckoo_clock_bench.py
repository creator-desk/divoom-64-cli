"""cuckoo-clock-bench: a Black Forest workshop with a wall of cuckoo clocks, a carver at the bench, snow in the window, a tabby, and one bird that comes out late; Germany, on a 64x64 LED panel.

The picture. Level boards, warm where the lamp falls. Four clocks in the art, no two alike: a big one in chestnut wood with a carved crest, a small one of red-brown leaves, a chalet with a green roof and a geranium,
and one still in pale limewood; each has a round dial with plain marks, hands at its own time, two pine-cone weights at unlike heights and a pendulum. A carver of today, cropped grey hair, teal reading glasses, red
jumper and a denim apron, pushes a gouge away from the body into a spray of five limewood leaves. Snow falls past a window of two panes, one above the other, on spruces and a blue slope. The cat sits on the bench's end.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat), a joke in timing. All the little doors open together, but not the big clock's: the birds come out, bow twice and go in, and nobody looks
up. Quiet; only the pendulums, the snow and the gouge. Then the big clock's door opens and its bird comes out alone, calls and bows; the carver looks up at it over the glasses; the cat turns its head to us, half closes
its eyes and looks away. The film starts at that late bird, so that a still of it tells the joke.

How the loop closes. Everybody goes back to what they were doing: the bird goes in, the door shuts, the carver bends to the leaves, the cat turns to the clocks again. The pendulums make whole numbers of swings a loop (5, 4,
3 and 5), each flake falls one whole window, and a chip that curls off the blade rolls over the bench's edge and out of the picture. Two liberties: the leaves never get any further, and the clocks strike once every ten seconds.

The face. The clock and date have the bare boards. The red clock and the green one hang at the sides of them, the late one below row 28 between the carver and the window; the pale one is left out.

Scale. Everything stands at about 45 to 50 px a metre in both: a case of 0.3 m on 13 rows, the big one 0.45 m with its crest on 21 (19 on the face), the head 12 rows, the sitting cat 17.

New here: `clock` with `CASES` and `HANDS`, `door_and_bird`, `carver` with `HEADS`, `gouge`, `leaf`, `cat`, `lamp`, `tree`. The ramps, the text pair and the small helpers are the opener's (rhine_castle.py)."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'cuckoo-clock-bench'
FRAMES, SPEED = 48, 200
META = {"title": "The Clockmaker", "category": "creative",
        "description": "A Black Forest workshop with snow in the window: all the little doors open and the birds bow, and when everything is quiet again one cuckoo pops out late. The carver looks up from a "
                       "leaf of limewood. The cat is not impressed. #germany #blackforest #pixelart"}
TEXT_LIGHT = ('#FFF6EA', '#FFD482')          # the series' pair for lamplight

# from the opener of Germany (rhine_castle.py): the ramps this picture uses
pk.register_ramps({
    # mist and fog: blue in shade (0-4), rose cream in the sun (8-10)
    'de_mist': pk.make_ramp(['#4A5C80', '#7087A6', '#9CB0C2', '#C6CDD0', '#EADCCA', '#FFF3E0']),
    # snow: blue shade (0-5), lilac turn (6), cream to rose in the light (8-10)
    'de_snow': pk.make_ramp(['#33487A', '#5E7CAE', '#92AACE', '#C2CCDE', '#EEDFD8', '#FFF4E6']),
    # Elbe sandstone: grey-violet shade, buff in the light
    'de_sandstone': pk.make_ramp(['#2A2840', '#524E62', '#807472', '#AE9678', '#DABD90', '#FBE6BE']),
    'de_copper': pk.make_ramp(['#14303A', '#26525A', '#44807C', '#74A898', '#AECCB4', '#E6EED6']),
    # oxide red trim
    'de_trim': pk.make_ramp(['#2E1428', '#64202C', '#9C3630', '#C8583E', '#EA9068', '#FFD0A8']),
    'de_tile': pk.make_ramp(['#2C1A30', '#5A2E3C', '#904A40', '#BC6E4C', '#E0A070', '#FAD8AC']),
    'de_spruce': pk.make_ramp(['#0A1A2A', '#142E3E', '#24484C', '#426654', '#789068', '#C0C498']),
    'de_timber': pk.make_ramp(['#1A1420', '#38282E', '#5E4238', '#8C664A', '#BE946A', '#EECC9C']),
    # fresh carving wood
    'de_limewood': pk.make_ramp(['#3C2830', '#745040', '#AC7E54', '#D8AE74', '#F4D6A2', '#FFF2D4']),
    'de_iron': pk.make_ramp(['#0C1020', '#1E2434', '#363E4E', '#5A626C', '#8E9090', '#D0C8B4']),
    'de_steel': pk.make_ramp(['#182234', '#364458', '#5E6E80', '#8E9CA6', '#C0C6C4', '#F0ECDC']),
    # lamps and lit windows: dim rose (0-2), amber (4-6), bright (7-10)
    'de_lamp': pk.make_ramp(['#3A2234', '#7E4434', '#C87C34', '#F8B44A', '#FFDC8C', '#FFF7DC']),
    # papier-mache
    'de_paper': pk.make_ramp(['#5A3E52', '#96686C', '#CC9A86', '#EEC6A4', '#FCE2C2', '#FFF6E4']),
    'de_paint_red': pk.make_ramp(['#320E28', '#701830', '#B02A34', '#E04A3E', '#FA8C6C', '#FFD4BA']),
    'de_paint_yellow': pk.make_ramp(['#4E3038', '#966430', '#DA9C2C', '#FCCB46', '#FFE78C', '#FFF9D4']),
    'de_paint_blue': pk.make_ramp(['#121C46', '#1E3A78', '#3464AC', '#6494CC', '#A6C6E0', '#E8F0F0']),
    'de_paint_green': pk.make_ramp(['#0C2830', '#14503E', '#287C4A', '#58A85A', '#A2D084', '#E6F4CA']),
    'de_cat': pk.make_ramp(['#1C1820', '#40363A', '#6C5A52', '#98826E', '#C6B094', '#F2E4CA']),
    # skin: deep brown 1-3, brown 4-5, tan 6-7, fair 8-9
    'de_skin': pk.make_ramp(['#30162A', '#66342E', '#A05C3C', '#D69262', '#F6C29A', '#FFE8D2']),
    # hair: black (0-1), dark brown (2-3), brown (4-5), fair (6-8), grey white (9-10)
    'de_hair': pk.make_ramp(['#120E16', '#2C1E22', '#563628', '#885A38', '#C0905C', '#ECD8B0']),
    'de_denim': pk.make_ramp(['#141C34', '#263654', '#42587C', '#6C84A0', '#A2B4C0', '#DEE4DE']),
    'de_cloth_red': pk.make_ramp(['#34122E', '#701A32', '#AC2A32', '#DA4E3E', '#F6906E', '#FFD8BE']),
    'de_cloth_teal': pk.make_ramp(['#0E2A48', '#125870', '#1C8C92', '#4EC0B4', '#A2E2CE', '#EAF8EA']),
})
FINE = ('de_mist', 'de_snow')   # quarter steps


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


# ---- where things are. Art: the wall of clocks fills the top; face: the clock and date have it, a clock stands at each side of them and the late one hangs below
PLAN = {
    True: dict(clocks=[('walnut', 5, 2, 5), ('green', 17, 0, 4), ('late', 33, 0, 3), ('white', 4, 25, 5)], window=(46, 3, 63, 43), tall=1.0, carver=(17, 26), bench=(49, 58), crest=(27, 57), cat=(48, 55),
               lamp=(40, 32), chips=[(3, 53, 0), (12, 55, 1), (22, 53, 2), (26, 57, 0), (44, 57, 1)]),
    False: dict(clocks=[('walnut', 4, 3, 5), ('green', 59, 1, 4), ('late', 31, 28, 3)], window=(45, 28, 63, 49), tall=0.72, carver=(11, 31), bench=(55, 61), crest=(23, 62), cat=(48, 59),
                lamp=(40, 43), chips=[(2, 58, 0), (9, 60, 1), (18, 59, 2), (44, 60, 1)]),
}


def wall(T, P, art):
    """Broad level boards, each its own tone, faint seams; the lamp warms them round the bench."""
    k = np.floor((YY + 3) / 9.0)
    s = 2.6 + 0.5 * (_hash(k, 0 * k, 4) - 0.5) + 0.7 * (vn(XX / 9.0, YY / 1.3, 1.0, 6) - 0.5) - 0.8 * ((YY + 3) % 9 < 1)
    lx, ly = P['lamp']
    d = np.hypot((XX - lx + 4) / 1.25, YY - ly - 6)
    s = s + 1.5 * np.clip(1 - d / 26.0, 0, 1) ** 1.2
    T.put(np.ones((N, N), bool), 'de_timber', whole(s, 2))


# ---- the window

def window(T, P, p):
    """Two panes, one above the other: grey snow light, a dark wood, a slope, and slow flakes that each fall a whole number of panes a loop."""
    x0, y0, x1, y1 = P['window']
    h = y1 - y0
    bar = y0 + int(round(h * 0.40))
    T.put(box(x0, y0, x1, y1), 'de_timber', 5.6)
    T.put(box(x0, y0, x1, y0), 'de_timber', 6.6)
    T.put(box(x0, y0, x0, y1), 'de_timber', 6.6)
    g = box(x0 + 2, y0 + 2, 63, y1 - 1)
    T.put(g, 'de_mist', whole(2.1 + 1.2 * (YY - y0) / h, 4))
    # far wood, then nearer spruces, then the slope
    w0 = y0 + h * 0.50
    far = w0 + 2.6 * (vn(XX / 2.0, 0 * XX, 1.0, 31) - 0.5) + 1.8 * (vn(XX / 7.0, 0 * XX, 1.0, 9) - 0.5)
    T.put(g & (YY >= far), 'de_spruce', 4.4)
    slope = y0 + h * 0.66 - 0.16 * (XX - x0) + 0.8 * np.sin(XX / 5.0)
    snow = g & (YY >= slope)
    T.put(snow, 'de_snow', whole(4.0 + 1.0 * (vn(XX / 8.0, YY / 3.0, 1.0, 3) - 0.5) - 0.7 * (YY > slope + 7), 4))
    wood = ((5, 0.70, 0.42), (15, 0.62, 0.50), (9, 0.66, 0.27)) if h > 30 else ((13, 0.86, 0.74), (4, 0.72, 0.34))
    for x, foot, tall in ((x0 + a, y0 + h * b, h * c) for a, b, c in wood):
        tree(T, g, int(x), int(round(foot)), int(round(tall)))
    n = h - 2
    for i, (fx, fy, turns) in enumerate(FLAKES):
        y = y0 + 2 + int(np.floor((fy * n + p * turns * n / BEATS) % n))
        x = x0 + 3 + (fx + int(round(0.8 * np.sin(2 * np.pi * (p / BEATS + i * 0.37))))) % (62 - x0 - 1)
        if x <= 63 and g[y, x]:
            T.dot(x, y, 'de_snow', 9.0)
    T.put(box(x0, bar, x1, bar + 1), 'de_timber', 5.6)
    T.put(box(x0, bar, x1, bar), 'de_timber', 7.0)
    T.put(box(x0 - 1, y1, 63, y1), 'de_timber', 7.4)
    T.put(box(x0 - 1, y1 + 1, 63, y1 + 1), 'de_timber', 3.0)


FLAKES = [(0, 0.05, 1), (3, 0.62, 1), (6, 0.31, 1), (9, 0.84, 1), (12, 0.18, 1), (1, 0.45, 1), (7, 0.77, 1), (11, 0.53, 1), (13, 0.93, 1), (14, 0.38, 1), (8, 0.12, 1)]


def tree(T, on, x, foot, tall):
    """A spruce with loads of snow on its boughs: narrow, dark gaps between, left and right a row apart."""
    for j in range(tall):
        y = foot - tall + 1 + j
        half = 0.5 + j * 0.24 * (0.72 + 0.4 * ((j % 4) / 3.0))
        for side in (-1, 1):
            for d in range(int(round(half)) + 1):
                xx = x + side * d
                yy = y + (side > 0)
                if 0 <= xx < N and 0 <= yy < N and on[yy, xx]:
                    load = (j % 4 == 1 and d > 0) or (j % 4 == 0 and d > 1)
                    T.dot(xx, yy, 'de_snow' if load else 'de_spruce', 6.8 if load else 2.6 + 0.8 * ((j + d) % 3 == 0))


# ---- the clocks. Letters: L l v the carved leaves (light, middle, vein), R r the roof, C c the case, b the sill under the little door, D the door.
# After the letters' colours: the dial (its middle and radius), the door (its corner, width and height), the door's wood, how far each weight has run down
CASES = {
    'late': (['.......LLL.......',
              '...LL.LlvlL.LL...',
              '..LllLLlvlLLllL..',
              '...LvlLlvlLlvL...',
              '.....RRRRRRR.....',
              '...RRRrrrrrRRR...',
              '..RRrCDDDDDCrRR..',
              '.RRrCCDDDDDCCrRR.',
              'RR.cCCDDDDDCCc.RR',
              '...bbbbbbbbbbb...',
              '..LcCCCCCCCCCcL..',
              '.LlvCC.....CCvlL.',
              '.LlvC.......CvlL.',
              '..LvC.......CvL..',
              '.LlvC.......CvlL.',
              'LllvC.......CvllL',
              '.LlvC.......CvlL.',
              '..LlvCC...CCvlL..',
              '...LllvvvvvllL...',
              '.....LLlvlLL.....',
              '.......LlL.......'],
             dict(L=('de_timber', 7.8), l=('de_timber', 6.2), v=('de_timber', 3.6), R=('de_timber', 8.0), r=('de_timber', 3.0), C=('de_timber', 5.0), c=('de_timber', 4.0), b=('de_timber', 8.0)),
             (8, 14, 3.2), (6, 6, 5, 3), 'de_trim', (3, 6)),
    'walnut': (['.....R.....',
                '...RRRRR...',
                '.RRRrrrRRR.',
                'RRrCDDDcrRR',
                '..LCDDDcL..',
                '.LlbbbbblL.',
                '.lvC...cvl.',
                'LlC.....clL',
                '.lC.....cl.',
                'LlC.....clL',
                '.lvC...cvl.',
                '..LlcccLl..',
                '....LlL....'],
               dict(L=('de_tile', 6.0), l=('de_tile', 4.4), v=('de_tile', 2.4), R=('de_tile', 5.2), r=('de_tile', 2.6), C=('de_tile', 4.0), c=('de_tile', 3.0), b=('de_tile', 6.4)),
               (5, 8, 2.6), (4, 3, 3, 2), 'de_timber', (4, 6)),
    'green': (['...RRRRRRR...',
               '..RRRRRRRRR..',
               '.RRRRRRRRRRR.',
               'rrrrrrrrrrrrr',
               '..CCDDDCCCc..',
               '..CCDDDCCCc..',
               '..bbbbbbbbb..',
               '..CC...CCCc..',
               '..C.....CCc..',
               '..C.....CLc..',
               '..C.....LlL..',
               '..CC...CClc..',
               '.bbbbbbbbbbb.',
               '..l.l.l.l.l..'],
              dict(L=('de_paint_red', 6.0), l=('de_paint_green', 5.0), R=('de_copper', 5.4), r=('de_copper', 2.6), C=('de_sandstone', 6.8), c=('de_sandstone', 4.6), b=('de_timber', 6.6)),
              (5, 9, 2.6), (4, 4, 3, 2), 'de_timber', (6, 4)),
    'white': (['....LLL....',
               '..LLlvlLL..',
               '.LlvlvlvlL.',
               'LlCCDDDCClL',
               '.lCCDDDCCl.',
               '.bbbbbbbbb.',
               '.lCCCCCCCl.',
               'LlC.....ClL',
               '.lC.....Cl.',
               'LlC.....ClL',
               '.lC.....Cl.',
               '.LlCCCCClL.',
               '..LLlvlLL..',
               '....LLL....'],
              dict(L=('de_limewood', 8.2), l=('de_limewood', 6.8), v=('de_limewood', 4.0), C=('de_limewood', 5.8), c=('de_limewood', 5.0), b=('de_limewood', 8.6)),
              (5, 9, 2.6), (4, 3, 3, 2), 'de_limewood', (3, 5)),
}
# hands of each: hour, minute as (dx, dy) lists of pixels from the middle
HANDS = {'late': ([(0, 1)], [(2, -2), (1, -1), (0, 0)]), 'walnut': ([(1, 0)], [(-1, -1), (0, 0)]), 'green': ([(-1, 0)], [(1, -1), (0, 0)]), 'white': ([(-1, 1)], [(0, -1), (0, 0)])}


def solid(row):
    """A row of a case with the gap for its dial filled in."""
    a, b = row.find('C'), max(row.rfind('C'), row.rfind('c'))
    return row if a < 0 else row[:a] + row[a:b].replace('.', 'C') + row[b:]


def clock(T, spec, p, q):
    kind, cx, top, swings = spec
    rows, ink, (dx, dy, r), (ox, oy, ow, oh), door, drops = CASES[kind]
    short = kind == 'late' and top > 20                    # on the face: a row of crest and one of case less, a shorter pendulum
    if short:
        rows, dy, oy, drops = [w for i, w in enumerate(rows) if i not in (3, 10)], dy - 2, oy - 1, (1, 3)
    w, h = len(rows[0]), len(rows)
    x0 = cx - w // 2
    ink = dict(ink, D=(door, 2.2))
    rows = [solid(r) for r in rows]
    body = np.zeros((N, N), bool)
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch != '.' and 0 <= x0 + i < N and top + j < N:
                body[top + j, x0 + i] = True
    T.lift((shifted(body, 1, 1) | shifted(body, 2, 2)) & ~body, -1.3)
    foot = top + h - 1
    # pendulum: a thin rod and a carved leaf for a bob
    t = 2 * np.pi * (swings * when(p) / FRAMES + 0.11 * len(kind))
    big = kind == 'late'
    rod, amp = (2 if short else 7, 2.0 if short else 2.4) if big else (5, 2.0)
    a = amp * np.sin(t)
    for j in range(1, rod + 1):
        T.dot(cx + round(a * j / rod), foot + j, 'de_limewood', 5.0)
    bx, by = cx + int(round(a)), foot + rod
    T.sprite(['.LL.', 'LLll', 'Llll', '.ll.'] if big else ['Ll', 'll'], bx - 1 + (0 if big else (a <= 0)), by + (3 if big else 1), dict(L=('de_lamp', 7.4), l=('de_lamp', 5.4)))
    # weights: pine cones on chains, one higher than the other
    side = 6 if big else 4
    for s, n in ((-1, drops[0]), (1, drops[1])):
        x = cx + s * side
        for j in range(n):
            T.dot(x, foot - 1 + j, 'de_lamp', 4.4 if j % 2 else 2.6)
        T.sprite(['.a.', 'aba', 'bab', 'aba', 'bab', '.b.'] if big else ['aab', 'bba', 'aab', '.b.'], x - 1, foot - 1 + n + (5 if big else 3), dict(a=('de_tile', 5.8), b=('de_tile', 3.6)))
    T.sprite(rows, x0, foot, ink)
    # the dial
    d = np.hypot(XX - x0 - dx, YY - top - dy)
    T.put(d <= r + 0.75, 'de_timber', 2.0)
    T.put(d <= r, 'de_paper', 7.4)
    if big:
        for k in range(12):
            T.dot(x0 + dx + round(3.1 * np.sin(k * np.pi / 6)), top + dy - round(3.1 * np.cos(k * np.pi / 6)), 'de_paper', 3.6 if k % 3 == 0 else 5.4)
    for x, y in HANDS[kind][0] + HANDS[kind][1]:
        T.dot(x0 + dx + x, top + dy + y, 'de_iron', 1.6)
    return door_and_bird(T, kind, x0 + ox, top + oy, ow, oh, door, q)


BIRD = {'late': ['..bbb..', '.bebbb.', 'oobbbbt', '.wwbBtt', '.wwbBt.', '..wbb..'],
        'call': ['..bbb..', 'obebbb.', '..bbbbt', 'owwbBtt', '.wwbBt.', '..wbb..'],
        'bow': ['.......', '..bbbt.', '.bebbtt', 'oobbBt.', '.wwbB..', '..wbb..'],
        'small': ['.bb.', 'oebt', '.wb.'], 'smallbow': ['....', '.bbt', 'oeb.']}
BIRD_INK = dict(b=('de_paint_blue', 6.6), B=('de_paint_blue', 5.0), t=('de_paint_blue', 4.4), e=('de_iron', 0.6), w=('de_paper', 8.4), o=('de_paint_yellow', 5.6))


def door_and_bird(T, kind, x, y, w, h, door, q):
    s = act(kind, q)
    if s == 'shut':
        T.put(box(x, y, x, y + h - 1), door, 3.4)
        return
    T.put(box(x, y, x + w - 1, y + h - 1), 'de_iron', 0.6)
    T.put(box(x, y, x, y + h - 1), door, 6.6)
    if s == 'open':
        return
    if kind == 'late':
        rows = BIRD[s]
        T.sprite(rows, x - 1, y + 3, BIRD_INK)
    else:
        T.sprite(BIRD['small' if s == 'late' else 'smallbow'], x, y + 2, BIRD_INK)


# ---- the story: `q` counts the 32 poses from the start of the quiet; the film starts at OFF, with the late bird out
OFF = 23


def act(kind, q):
    """What a clock's door and bird do at pose q."""
    if kind == 'late':
        return {20: 'open', 21: 'late', 22: 'late', 23: 'call', 24: 'call', 25: 'late', 26: 'bow', 27: 'bow', 28: 'late', 29: 'late', 30: 'open'}.get(q, 'shut')
    return {5: 'open', 6: 'late', 7: 'late', 8: 'bow', 9: 'bow', 10: 'late', 11: 'late', 12: 'bow', 13: 'bow', 14: 'late', 15: 'open'}.get(q, 'shut')


def when(p):
    """The frame at which pose p begins, so that a pendulum keeps true time on the shared beat."""
    return p // 2 * 3 + p % 2


# ---- the carver
HEADS = {
    'work': ['...hhhhh....',
             '..hHHHHHh...',
             '.hHHHHHHHh..',
             '.hHHHhhHSL..',
             '.hHhsSSSSSL.',
             '.hhsSkkSSkk.',
             '.hEttuutSuut',
             '..EstttSStt.',
             '..ssSSSSSSLN',
             '...sSSSSSSL.',
             '...sSSmmmS..',
             '....sSSSS...'],
    'up': ['...hhhhh....',
           '..hHHHHHSL..',
           '.hHHHHhkkSk.',
           '.hHHhsSSSSSL',
           '.hHhsSWeSWe.',
           '.hhsSSSSSSSL',
           '.hEttSStSSt.',
           '..EsSttSStLN',
           '..ssSSSSSmL.',
           '...sSSSmmL..',
           '...sSSSSSL..',
           '....sSSS....'],
}
HEAD_INK = dict(h=('de_steel', 4.2), H=('de_steel', 6.6), S=('de_skin', 5.2), L=('de_skin', 6.2), s=('de_skin', 4.2), k=('de_steel', 3.6), u=('de_skin', 1.8), N=('de_skin', 6.8), E=('de_skin', 4.8),
                t=('de_cloth_teal', 5.6), m=('de_skin', 3.0), W=('de_paper', 8.6), e=('de_hair', 0.4))


def limb(T, a, b, r0, r1, name, step):
    """A limb from a to b, tapering, lit from above and the right where the lamp is, with a dark edge below."""
    (ax, ay), (bx, by) = a, b
    dx, dy = bx - ax, by - ay
    n = max(1e-6, dx * dx + dy * dy)
    t = np.clip(((XX - ax) * dx + (YY - ay) * dy) / n, 0, 1)
    ox, oy = XX - ax - t * dx, YY - ay - t * dy
    d, r = np.hypot(ox, oy), r0 + (r1 - r0) * t
    T.put((d < r + 0.7) & (oy > 0.2), name, max(0.6, step - 2.4))
    lit = 0.3 * ox - 0.9 * oy
    T.put(d < r, name, whole(step + np.where(lit > 0.5, 1.2, np.where(lit < -0.7, -1.0, 0.0)), 2))


def carver(T, B, P, q):
    """B: the layer in front of the bench, for the arms and hands."""
    x, y = P['carver']
    up = 22 <= q <= 29
    k = stroke(q)
    sh = y + 12
    foot = P['bench'][0] + 1
    r = YY - sh
    left = x - np.interp(r, [0, 1, 3, 6, 20], [3, 5, 6.6, 7.4, 7.4])
    right = x + np.interp(r, [0, 1, 3, 6, 20], [3, 4.4, 5.4, 6.4, 7.4])
    on = (r >= 0) & (YY <= foot) & (XX >= np.round(left)) & (XX <= np.round(right))
    T.put(on, 'de_cloth_red', whole(3.8 + 0.10 * (XX - x), 2))
    bib = on & (r >= 3) & (XX >= x - 1) & (XX <= x + 4)
    T.put(bib, 'de_denim', whole(4.2 + 0.12 * (XX - x), 2))
    T.put(bib & (np.round(r) == 3), 'de_denim', 6.4)
    for j in range(3):
        T.dot(x - 1 - (j == 0), sh + j, 'de_denim', 5.0)
        T.dot(x + 3 - (j == 0), sh + j, 'de_denim', 5.6)
    T.put(box(x - 2, sh - 1, x + 2, sh), 'de_skin', 4.0)
    T.put(box(x - 3, sh, x + 2, sh), 'de_cloth_red', 5.4)
    T.sprite(HEADS['up' if up else 'work'], x - 6 + (0 if up else 2), y + 11 + (0 if up else 1), HEAD_INK)
    # far arm, holding the wood down behind the blade; near arm, its palm behind the handle
    cx, cf = P['crest']
    tip = (cx + 3 + k, cf - 6)
    grip = (tip[0] - 12, tip[1] - 9)
    far = (tip[0] - 5, tip[1] - 4)
    limb(B, (x + 4, sh + 4), (far[0] - 4, far[1] - 1), 1.7, 1.4, 'de_cloth_red', 3.0)
    B.sprite(['.SSL', 'SSLL', '.sSL'], far[0] - 3, far[1] + 1, HEAD_INK)
    gouge(B, grip, tip)
    e = (x - 4, sh + 9)
    limb(B, (x - 3, sh + 4), e, 2.3, 2.1, 'de_cloth_red', 4.4)
    c = (e[0] + 0.55 * (grip[0] - e[0]), e[1] + 0.55 * (grip[1] - e[1]))
    limb(B, c, (grip[0] - 1, grip[1] + 1), 1.4, 1.2, 'de_skin', 5.0)
    limb(B, e, c, 2.0, 1.9, 'de_cloth_red', 5.0)
    B.sprite(['.LL.', 'SSLL', 'SSLS', '.ss.'], grip[0] - 1, grip[1] + 2, HEAD_INK)


def stroke(q):
    """How far the gouge has gone along the leaf: slow pushes away from the body, each followed by a lift and a wait. Still while the carver looks up."""
    return {0: 1, 1: 2, 2: 3, 3: 3, 4: 1, 5: 0, 6: 0, 7: 1, 8: 1, 9: 2, 10: 2, 11: 3, 12: 3, 13: 1, 14: 0, 15: 0, 16: 1, 17: 2, 18: 3, 19: 3}.get(q, 3 if q < 31 else 1)


def gouge(B, grip, tip):
    """The gouge: a turned handle, a dark ferrule, a short bright blade, always pointing away from the body."""
    (gx, gy), (tx, ty) = grip, tip
    n = tx - gx
    for i in range(n + 1):
        y = gy + (ty - gy) * i / n
        if i < 6:
            B.dot(gx + i, y, 'de_lamp', 5.2)
            B.dot(gx + i, y + 1, 'de_lamp', 3.2)
        else:
            B.dot(gx + i, y, 'de_iron' if i == 6 else 'de_steel', 2.0 if i == 6 else 7.6 if i == 7 else 5.2)


# ---- the crest: three leaves of pale limewood
# its leaves: where each springs from the stem, its tip, its half width (all from the stem's left end)
LEAVES = [((3.6, 0.4), (8.6, -6.0), 2.1), ((5.0, 0.8), (11.6, 5.6), 2.1), ((8.6, -0.4), (15.4, -6.4), 2.1), ((10.6, 0.2), (18.0, 3.8), 1.9), ((12.4, -1.0), (21.6, -2.2), 2.1)]


def leaf(T, x0, foot, edge, tall=1.0):
    """The carved crest, lying on the bench: five pointed leaves on one stem, each with a lit half, a shaded half and a cut midrib, and one shadow under them."""
    ay = foot - 5
    on, parts = np.zeros((N, N), bool), []
    for (ax, a), (bx, b), w in LEAVES:
        a, b = a * tall, b * tall
        dx, dy = bx - ax, b - a
        n = np.hypot(dx, dy)
        px, py = XX + 0.5 - x0 - ax, YY + 0.5 - ay - a
        u, v = (px * dx + py * dy) / n / n, (py * dx - px * dy) / n
        m = (u > 0) & (u < 1.02) & (np.abs(v) <= w * np.sin(np.pi * np.clip(u, 0, 1) ** 0.8) ** 0.75 + 0.25)
        parts.append((m, u, v))
        on |= m
    stem = (np.round(-0.05 * (XX - x0)) + ay == YY) & (XX >= x0 - 1) & (XX <= x0 + 13)
    on |= stem
    T.lift((shifted(on, 0, 1) | shifted(on, 1, 2) | shifted(on, 0, 2)) & ~on & (YY < edge), -2.2)
    T.put(stem, 'de_limewood', 5.6)
    for m, u, v in parts:
        T.put(m, 'de_limewood', np.where(v < 0, 8.8, 6.6))
        T.put(m & (np.abs(v) < 0.5) & (u < 0.86), 'de_limewood', 3.8)


# ---- the cat
CAT_BODY = ['....cccCbb....',
            '...wcCCcCbb...',
            '..wwcCcCCcbb..',
            '..wwcCCcCCcbb.',
            '..wccCCcCCCcb.',
            '..wccCcCCcCCbb',
            '..wccccCCCcCbb',
            '..wwcwwcCCCCbb',
            '..ww.wwwccccb.']
CAT_HEADS = {
    'watch': ['.k....k..', '.kk..kkc.', '.cppccpc.', 'cscscsccc', 'yecyeccsc', 'cwwwcccsc', '.nwwwccc.', '..sssscc.'],
    'front': ['.k.....k.', '.kk...kk.', '.cpcscpc.', 'ccscscscc', 'cddcccddc', 'scywnwycs', '.cwwmwwc.', '..cwwwc..'],
    'away': ['..k....k.', '.ckk..kk.', '.cpccppc.', 'cccscscsc', 'csccddccd', 'cscccwwwc', '.cccwwwn.', '.cc.www..'],
}
CAT_INK = dict(k=('de_cat', 2.6), c=('de_cat', 5.0), C=('de_cat', 3.4), b=('de_cat', 6.0), s=('de_cat', 2.8), w=('de_cat', 8.6), p=('de_skin', 6.4), y=('de_paint_green', 7.4), e=('de_iron', 0.6), d=('de_cat', 1.4),
               n=('de_skin', 5.0), m=('de_cat', 4.0))
TAIL = ['bcb', 'bcb', '.CC', '.bc', '.bc', '.CC', '.bc', 'bc.', 'CC.']


def cat(T, P, q):
    x, foot = P['cat']
    T.sprite(CAT_BODY, x, foot, CAT_INK)
    pose = 'front' if q in (25, 26, 31) else 'away' if 27 <= q <= 30 else 'watch'
    T.sprite(CAT_HEADS[pose], x + 1, foot - 8, CAT_INK)
    T.sprite(TAIL, x + 11, foot + 8, CAT_INK)


# ---- the bench and its lamp

def bench(T, P):
    b, f = P['bench']
    g = vn(XX / 9.0, YY / 1.0, 1.0, 21) - 0.5
    lx = P['lamp'][0] - 4
    pool = 1.5 * np.clip(1 - np.hypot((XX - lx) / 24.0, (YY - b - 4) / 12.0), 0, 1)
    on = (YY >= b) & (YY <= f)
    T.put(on, 'de_timber', whole(4.5 + 0.8 * g + pool, 2))
    T.put(YY == b, 'de_timber', whole(6.4 + pool, 2))
    T.put(YY > f, 'de_timber', whole(3.6 + 0.6 * g, 2))
    T.put(YY == f, 'de_timber', whole(7.4 + 0.5 * pool, 2))
    T.put(YY == f + 1, 'de_timber', 2.2)


CHIPS = [['L.', 'mL'], ['.Ll', 'm..'], ['LL.', '..m']]


FALL = [(-2, 1), (-4, 3), (-5, 6), (-6, 10)]          # a chip from the blade over the bench's front edge


def chip(T, P, q):
    """At the end of a push a curl stands at the blade, then it rolls off the bench and out of the picture."""
    for born in (2, 11, 18):
        k = (q - born) % BEATS
        x, y = P['crest'][0] + 3 + stroke(q if k == 0 else born + 1), P['crest'][1] - 6
        ink = dict(L=('de_limewood', 9.4), l=('de_limewood', 7.4), m=('de_limewood', 4.6))
        if k <= 1:
            T.sprite(['LL.', 'm.L', '.m.'][:2 + k], x - 1, y - 1 + k, ink)
        elif k < 2 + len(FALL):
            dx, dy = FALL[k - 2]
            T.sprite(CHIPS[k % 3], x + dx, y + dy, ink)


def things(T, P):
    cx, cf = P['crest']
    leaf(T, cx, cf, P['bench'][1], P['tall'])
    for x, y, k in P['chips']:
        T.sprite(CHIPS[k], x, y, dict(L=('de_limewood', 8.4), l=('de_limewood', 7.0), m=('de_limewood', 5.0)))


def lamp(T, P):
    """A bench lamp: a foot on the bench, a bent arm, an enamel shade with its light on the wood."""
    x, y = P['lamp']
    b = P['bench'][0]
    for j in range(y + 1, b + 1):
        T.dot(x + 5 - (j - y) * 0.1, j, 'de_iron', 4.6)
    T.sprite(['..ggG..', '.ggggG.', 'gggggGG', 'wWWWWWw'], x - 3, y + 3, dict(g=('de_paint_green', 2.6), G=('de_paint_green', 4.4), w=('de_lamp', 7.0), W=('de_lamp', 9.4)))
    T.put(box(x + 3, y + 1, x + 5, y + 1), 'de_iron', 4.6)
    T.put(box(x + 3, b + 1, x + 6, b + 1), 'de_iron', 3.0)


def lay_over(A, B):
    m = B.step >= 0
    for i, n in enumerate(B.names):
        on = m & (B.name == i)
        if on.any():
            A.put(on, n, B.step)


def scene(art, p=0):
    P = PLAN[art]
    q = (p + OFF) % BEATS
    T = Tones()
    wall(T, P, art)
    window(T, P, p)
    for c in P['clocks']:
        clock(T, c, p, q)
    B = Tones()
    bench(B, P)
    lamp(B, P)
    things(B, P)
    carver(T, B, P, q)
    chip(B, P, q)
    cat(B, P, q)
    lay_over(T, B)
    out = np.zeros((N, N, 3))
    T.lay(out)
    return out


def frame_at(p, art):
    return scene(art, p)


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'bench')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('de_timber', i / 10))) for t in TEXT_LIGHT for i in range(0, 51)) >= 4.55
    skies = {'board wall': [(0, pk.shade('de_timber', 4.0)), (63, pk.shade('de_timber', 4.0))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
