"""starved-rock-eagles: a bald eagle swoops for a splendid fish below a dam on the Illinois River, the fish slips away over a sleeping neighbour, and the splash wakes it; Illinois, on a 64x64 LED panel.

The picture. A clear, cold, sunny morning. We look up the river from a wooded island below a lock and dam: the low dam at the back with three of its gates raised by unlike amounts and white water under each, a bluff of ochre sandstone in the sun at the left with its colour lying in broken strokes on blue open water, a few narrow wisps of steam that lean with the wind. In front stands a pale cottonwood at the right edge, with two bare limbs one above the other.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). One eagle sleeps on the lower limb; just in front of its bill a fine fish with an orange tail touches the surface. The eagle on the upper limb has seen it. It flies out over the river, turns at the bluff, comes down with its feet forward and lifts the fish out (pose 8), carries it dripping over the sleeper and lands. It is hardly down when the fish bends, springs from under its foot (17), sails over the
sleeper's head and goes in with a splash right beside it (20). The sleeper wakes with its wings thrown out, shakes itself and turns to glare up at the limb above. There the other has looked at its empty foot; now it looks the other way, as if it had nothing to do with it (24-28).

How the loop closes. The fish is back in the very water it was taken from: it can be seen swimming a small round under the surface and stops again in front of the sleeper's bill (30-31). The sleeper has closed its eyes, and the first eagle turns round, looks down and sees the fish. The steam moves one column a pose and repeats every 32, the ripples and foam repeat every 64 columns and move two, the falling water repeats every 8 rows, so each is back in its place after 32 poses.

The face. The dam stands 12 rows lower than in the art and the bluff rises at the left edge, so that the clock and date have plain clear sky and the dark text pair; nothing changes at x 10-54 above row 28. The eagle flies lower there; in the art it climbs over the woods behind the dam before it comes down.

Facts, from written sources (the Corps of Engineers and encyclopedia pages on Starved Rock Lock and Dam, the state's pages on the park and on the shorthead redhorse, the encyclopedia's page on the bald eagle). Eagles gather below the dam from December to February because the turbulent water stays open there. The dam has ten Tainter gates in about 207 m and stands 6 to 10 m high; the sandstone bluffs reach some 38 m. An eagle is 70 to 102 cm long and
carries about half its own weight. The shorthead redhorse, a river fish, is mostly 38 to 51 cm long, olive above and pale below, with a red tail.

Sizes. An eagle is 18 px from crown to tail where it stands and 19 px from bill to tail in the air: about 21 px to the metre. The fish is 11 px, so 0.5 m. A gate and its pier are 13 px for 20.7 m, 0.63 px to the metre, which puts the dam some 35 times as far away as the eagles; the bluff's 17 rows in the art are 27 m.

Where it departs from them. The dam is 10 rows high in the art and 8 on the face, where its 10 m would be 6, so that the gates can be read. The heads are about a third too large, so that eyes and bills can act. The fish shows through deep water more clearly than it would. The bluff is invented and stands nearer the dam than any there. Nobody is in the picture.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'starved-rock-eagles'
FRAMES, SPEED = 48, 200
META = {"title": "Eagles on the River", "category": "nature",
        "description": "Below a lock and dam on the Illinois River a bald eagle swoops for a splendid fish. The fish has other plans, and the neighbour asleep on the lower limb gets the splash. "
                       "#illinois #baldeagle #pixelart"}
# the series' dark text pair, for morning, late and overcast skies
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
    # ---- from the series
    'il_cottonwood': pk.make_ramp(['#4A4450', '#746A6C', '#9E9288', '#C4B8A4', '#E2D8C2', '#F8F2E0']),
    'il_morning': pk.make_ramp(['#5480B0', '#84AACC', '#B2CAD8', '#DADCD2', '#F8E6C6', '#FFF6E0']),
    'il_foam': pk.make_ramp(['#4C6080', '#7C92AA', '#ACBCC8', '#D2DADA', '#ECEEE8', '#FEFCF4']),
    'il_snow': pk.make_ramp(['#48628E', '#7A96BA', '#AEC2D6', '#D8E0E2', '#F2EEE2', '#FFFAEE']),
    'il_hillside': pk.make_ramp(['#1E2040', '#34355A', '#524E70', '#7A7086', '#AA9C9E', '#E0D2C2']),
    'il_hemlock': pk.make_ramp(['#0A1A28', '#14302E', '#26503E', '#4A7654', '#86A47C', '#D6E0BE']),
    'il_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'il_stone': pk.make_ramp(['#282A44', '#504E60', '#7E7878', '#ACA294', '#D6CAB0', '#F8EED2']),
    'il_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
    'il_eagle': pk.make_ramp(['#14101E', '#2C222C', '#4C3C3C', '#94887E', '#DCD8CC', '#FEFAEC']),
    'il_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'il_steam': pk.make_ramp(['#3A4866', '#66748E', '#98A0AE', '#C8C6C4', '#EAE2D4', '#FFFAEE']),
    # ---- new here
    'il_tailwater': pk.make_ramp(['#0E2446', '#1B4270', '#2F6496', '#5E92B8', '#A4C8D8', '#F0F4E8']),   # fine: open river on a clear cold morning: deep blue (0-3), clear blue (4-5), sky light (7-10)
    'il_ochrebluff': pk.make_ramp(['#4A3A58', '#7E5C5C', '#B4824E', '#DEAE66', '#F4D494', '#FFF0C8']),   # fine: weathered sandstone in the morning sun, violet in its joints
    'il_redhorse': pk.make_ramp(['#2C3440', '#5A6048', '#94A088', '#C8D0C0', '#ECEEDC', '#FFFEF4']),   # a river fish: olive back (1-3), silver side (6-9)
    'il_redfin': pk.make_ramp(['#5A1C28', '#A0341C', '#E0601C', '#F88C3C', '#FFBC7C', '#FFE4C0']),   # its tail and fins, orange red
    'il_bluffwater': pk.make_ramp(['#142846', '#2C4668', '#566A7C', '#94866E', '#D0A868', '#F6DCA0']),   # fine: the sunlit bluff's colour lying on blue water
})
FINE = ('il_tailwater', 'il_ochrebluff', 'il_bluffwater', 'il_morning', 'il_foam', 'il_snow')   # quarter steps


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


# ---- the plan of each version

# foot: the row where the dam's water meets the river; high: rows from there to the top of its piers; woods: rows of far bare trees over it; up, low: the rows of the two limbs the eagles stand on
PLAN = {
    True: dict(foot=22, high=10, woods=5, up=38, low=55, sky=[(0, 1.0), (6, 2.0), (12, 4.0), (17, 6.0)]),
    False: dict(foot=34, high=7, woods=2, up=49, low=61, sky=[(0, 1.1), (14, 1.9), (24, 3.4), (29, 5.0)]),
}


# ---- the bluff: sandstone in the sun, on the left

def bluff_top(art, x):
    """The row of the bluff's top edge at each column: a high flat-topped block with rounded shoulders, a notch, a lower one beside the dam."""
    if art:
        pts = [(0, 6), (3, 5), (8, 5), (12, 6), (14, 8), (15, 11), (16, 13), (19, 13), (21, 14), (22, 16), (23, 19), (25, 21)]
    else:
        pts = [(0, 7), (2, 6), (6, 6), (8, 8), (9, 13), (9.6, 25), (12, 26), (17, 26), (19, 28), (21, 30), (23, 32), (25, 34)]
    return np.interp(x, [a for a, _ in pts], [b for _, b in pts])


def bluff(T, art):
    F = PLAN[art]['foot']
    top = np.round(bluff_top(art, np.arange(N) + 0.5))[None, :] + 0 * YY
    on = (YY >= top) & (YY < F) & (XX < 25)
    d = YY - top
    # buttresses of unlike width, each lit on the right, where the sun stands, and shaded on the left
    joints = [-4, 6, 13, 19, 27]
    j = np.searchsorted(joints, XX + 0.5 + 0.9 * np.sin(YY / 4.3 + 1), side='right') - 1
    a = np.array(joints)[np.clip(j, 0, len(joints) - 2)]
    b = np.array(joints)[np.clip(j + 1, 1, len(joints) - 1)]
    u = np.clip((XX + 0.5 - a) / (b - a), 0, 1)
    bed = vn(XX / 7.0 + 5 * j, YY / 1.3 + 0.12 * XX, 1.0, 3) - 0.5                 # weathered beds, tilting a little, each buttress its own
    step = 4.4 + 3.4 * ease(u * 1.2) + 1.5 * bed - 0.05 * d
    T.put(on, 'il_ochrebluff', whole(step, 2))
    T.lift(on & (u < 0.17) & (d > 1), -1.6)                                      # the joints between them
    T.lift(on & (d < 1), 1.2)
    for row, x0, x1 in ((4, 1, 5), (9, 7, 12), (12, 0, 4), (6, 15, 18)):         # shadows under a few overhangs
        T.lift(on & (np.round(d + 0.25 * (XX - x0)) == row) & (XX >= x0) & (XX <= x1), -2.2)
    talus = on & (YY >= F - 1 - 2.2 * vn(XX, 0 * YY, 3.5, 11))
    T.put(talus, 'il_snow', whole(3.4 + 1.6 * (vn(XX, YY, 2.0, 12) - 0.5), 2))
    # cedars and bare trees on the top
    for x, h, w_ in ((1, 4, 2), (5, 3, 1), (10, 3, 2), (18, 3, 1)) if art else ((1, 4, 2), (6, 3, 1), (15, 2, 1)):
        y0 = float(bluff_top(art, x + 0.5))
        tree = (YY < y0 + 1) & (YY >= y0 - h) & (abs(XX + 0.1 - x - 0.4 * np.sin(YY * 2.1 + x)) <= 0.6 + w_ * np.clip((YY - y0 + h + 0.5) / h, 0, 1))
        T.put(tree, 'il_hemlock', whole(3.0 + 1.5 * (XX > x) + 1.2 * (vn(XX, YY, 1.4, 14) - 0.5), 2))


# ---- the dam

PIERS = [22, 35, 48, 61]                                                     # the left column of each pier, three columns wide
GATES = [2, 4, 1]                                                            # for each bay: rows of the raised gate that show over the water


def dam(T, art):
    P = PLAN[art]
    F, H = P['foot'], P['high']
    far = (YY >= F - H - P['woods'] - (2.6 if art else 0.7) * vn(XX, 0 * YY, 1.7, 21) + (1.2 if art else 0.4)) & (YY < F) & (XX > 15) & ~T.isa('il_ochrebluff', 'il_snow')
    T.put(far, 'il_hillside', whole(5.4 + 1.4 * (_hash(XX, 0 * YY, 22) - 0.5) + 0.22 * (F - H - P['woods'] + 3 - YY), 2))
    t = F - H
    T.put(box(22, t, 63, F - 1), 'il_steel', 2.6)
    for i, x in enumerate(PIERS[:-1]):
        a, b, g = x + 3, PIERS[i + 1] - 1, GATES[i] - (not art and i < 2)
        T.put(box(a, t + 1, b, t + 1), 'il_steel', 1.8)                          # the shade under the walkway
        T.put(box(a, t + 2, b, t + 1 + g), 'il_steel', 4.4)                      # the raised gate, its lower lip in shade
        T.put(box(a, t + 1 + g, b, t + 1 + g), 'il_steel', 2.6)
    for x in PIERS:
        T.put(box(x, t, x + 2, F - 1), 'il_stone', 5.0)
        T.put(box(x, t + 1, x, F - 1), 'il_stone', 3.4)
        T.put(box(x + 2, t + 1, x + 2, F - 1), 'il_stone', 6.6)
        T.put(box(x, F - 1, x + 2, F - 1), 'il_stone', 2.4)
    T.put(box(22, t, 63, t), 'il_stone', 7.4)                                  # the walkway along the top


def spill(T, art, p):
    """White water: a sheet under each raised gate, and the boil at their foot."""
    P = PLAN[art]
    F, H = P['foot'], P['high']
    t = F - H
    for i, x in enumerate(PIERS[:-1]):
        lip = t + 2 + GATES[i] - (not art and i < 2)
        on = (XX >= x + 3) & (XX < PIERS[i + 1]) & (YY >= lip) & (YY < F)
        run = pvn(XX / 1.3 + 40 * i, 0 * YY, 999, 25) - 0.5 + 0.35 * (_hash(XX, np.mod(YY - p, 8), 26 + i) - 0.5)      # threads of unlike white, falling a row a pose
        T.put(on, 'il_foam', whole(5.6 + 3.0 * run + 0.3 * (YY - lip) - 1.6 * (YY == lip), 2))
    q = 64.0 * p / BEATS
    edge = 1.4 + 2.6 * pvn((XX + q) / 4.0, 0 * YY, 16, 31) + 1.2 * np.exp(-((XX - 53) / 6.0) ** 2) + 0.8 * np.exp(-((XX - 29) / 5.0) ** 2)
    d = YY - F + 1
    boil = (d >= 0) & (d < edge) & (XX >= 21)
    T.put(boil, 'il_foam', whole(6.6 - 0.9 * d - 1.6 * (d >= edge - 1) * (d > 0) + 1.6 * (pvn((XX + q) / 2.0, YY, 32, 32) - 0.5), 2))


# ---- the river

def river(T, art, p):
    F = PLAN[art]['foot']
    d = YY - F
    on = d >= 0
    q = 64.0 * p / BEATS
    n = pvn((XX - q) / 8.0, YY * 1.0, 8, 41) - 0.5
    m = pvn((XX - q) / 4.0, YY * 1.0, 16, 42) - 0.5
    base = np.interp(d, [0, 3, 8, 18, 34], [5.0, 4.4, 3.4, 2.5, 1.9])
    T.put(on, 'il_tailwater', whole(base + 1.1 * n * np.clip(d / 6, 0.4, 1) + 0.7 * m, 2))
    warm = on & (XX < 23 - 0.45 * d) & (d < 16) & (n + 0.6 * m > -0.12 + 0.03 * d)    # the bluff lies on the water in broken strokes
    T.put(warm, 'il_bluffwater', whole(6.4 + 2.0 * n - 0.22 * d, 2))
    foam = on & (d >= 2) & (d < 13) & (XX > 18) & (m + 0.7 * n > 0.34 + 0.02 * d)    # foam drifting down from the gates
    T.put(foam, 'il_tailwater', whole(6.2 - 0.16 * d, 2))


# ---- steam: a few narrow torn wisps that lean and drift to the right with the wind; one strip that repeats after 32 columns and moves one a pose

# (column of the foot, height, half width, rows its foot stands below the dam's foot)
WISPS = [(22, 14, 1.4, 13), (8, 9, 1.0, 7)]


def wisps(art):
    """How thick the steam stands at each pixel of the strip."""
    F = PLAN[art]['foot']
    thick = np.zeros((N, N))
    for i, (x, h, w_, y) in enumerate(WISPS):
        up = F + y - YY
        t = np.clip(up / h, 0, 1.3)
        mid = x + 0.55 * np.maximum(up, 0) + 1.2 * np.sin(up / 2.4 + 2.1 * i) * t
        d = (XX + 0.5 - mid + 16) % 32 - 16
        wide = w_ * (0.8 + 1.5 * t) + 1.5 * np.clip(1 - abs(up) / 2.2, 0, 1)     # a thin sheet where it leaves the water
        rag = pvn(XX / 2.0, YY / 2.6, 16, 81 + i) - 0.5
        thick = np.maximum(thick, np.clip(1.25 - abs(d) / wide + 1.5 * rag * (0.4 + t), 0, 1) * np.clip(1.25 - t, 0, 1) * np.clip(0.4 + up / 4, 0, 1))
    return thick


_WISPS = {}


def steam(im, art, p):
    if art not in _WISPS:
        _WISPS[art] = wisps(art)
    a = _WISPS[art][:, (np.arange(N) - p) % 32]
    a = (0.5 * np.floor(a * 5) / 5)[..., None]
    return im * (1 - a) + colours('il_steam', np.full((N, N), 7.0)) * a


# ---- the cottonwood: pale bark, two limbs towards the left, one above the other

def stroke(T, pts, wide, step, name='il_cottonwood'):
    """A limb through (x, row) points, its width going from wide[0] to wide[1] pixels."""
    q = np.array(pts, float)
    d = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(q, axis=0).T))])
    on = np.zeros((N, N), bool)
    flat = abs(q[-1, 0] - q[0, 0]) > abs(q[-1, 1] - q[0, 1])
    for a in np.arange(0, d[-1] + 0.2, 0.25):
        x, y = np.interp(a, d, q[:, 0]), np.interp(a, d, q[:, 1])
        n = max(1, int(round(wide[0] + (wide[1] - wide[0]) * a / d[-1])))
        i, j = int(round(x - (n - 1) / 2)), int(round(y - (n - 1) / 2))
        on |= box(i, j, i, j + n - 1) if flat else box(i, j, i + n - 1, j)
    T.put(on, name, step)
    return on


def tree(T, art):
    P = PLAN[art]
    U, L = P['up'], P['low']
    grain = vn(XX * 1.4, YY * 0.3, 1.2, 51) - 0.5
    twigs = stroke(T, [(41, U + 1), (38, U - 1)] + ([(36, U - 4)] if art else []), (1, 1), 5.0)
    twigs |= stroke(T, [(22, L + 1), (17, L + 1)], (1, 1), 4.6)
    twigs |= stroke(T, [(59, 12), (56, 7), (55, 1)], (2, 1), 5.0)
    twigs |= stroke(T, [(56, 7), (53 if art else 55, 4), (51 if art else 55, 1)], (1, 1), 4.6)
    limb = stroke(T, [(61, U + 8), (56, U + 4), (51, U + 2), (46, U + 1), (39, U + 1)], (4, 2), 6.0)
    limb |= stroke(T, [(61, L + 6), (52, L + 3), (42, L + 1), (22, L + 1)], (4, 2), 6.0)
    limb |= shifted(limb, 1, 0) & shifted(limb, -1, 0)
    T.put(limb, 'il_cottonwood', 6.0)
    trunk = stroke(T, [(62, 70), (62, U + 6), (61, U - 10), (62, 8), (61, 0)], (7, 4), 5.6)
    T.lift(trunk, 2.6 * grain)
    T.lift(limb, 1.0 * grain)
    furrow = trunk & (_hash(XX, np.floor((YY + 5 * (XX % 3)) / 9.0), 52) < 0.34)
    T.lift(furrow, -2.6)
    T.lift(trunk & ~shifted(trunk, 1, 0), -1.6)
    T.lift(limb & ~shifted(limb, 0, 1), 1.6)
    T.lift(limb & ~shifted(limb, 0, -1), -1.8)


# ---- the eagles, drawn by hand. W head, w its shade, e eye, x shut eye, y bill and feet, B body, b breast in shade, N folded wing, n its darker feathers, m its lit fore-edge, T tail, t its shade, F far wing, k finger tips
# standing drawings look left and end with the tail; row 14 holds the feet, on the limb
BODY = ['.bBBBBBBmNNm',
        '.bBBBBBmNNNN',
        '.bBBBBBmNNNN',
        '.bbBBBBNNNnN',
        '..bBBBBNNNn.',
        '..bbBBBNNnN.',
        '...bbBbNNn..',
        '...yy.yyNn..',
        '.......TTT..',
        '.......TTTt.',
        '........TT..']
STAND = ['...WWWWW....',
         '..WWWWWWW...',
         '.yWeWWWWWw..',
         'yyyWWWWWWw..',
         'y..WWWWWww..',
         '...wWWWwwB..',
         '..bBwWwwBBm.'] + BODY
DOWN = ['............',
        '............',
        '..WWWWW.....',
        '.WWWWWWWB...',
        '.WWWWWWWBB..',
        '.WeWWWWwBBm.',
        'yyWWWWwBBBm.',
        'yywwwwBBBmNm',
        'y..bBBBmNNNN'] + BODY[2:]
SLEEP = ['............',
         '............',
         '............',
         '...WWWWW....',
         '..WWWWWWWB..',
         '..WxxWWWWBB.',
         '.yyWWWWWwBBm',
         '.yywWWWwBmNN',
         '.ybBwwBBmNNN'] + BODY[2:]
BACK = ['....WWWWW...',
        '...WWWWWWW..',
        '...wWWWWeWy.',
        '...wWWWWWyyy',
        '...wwWWWW..y',
        '...bwWWWwB..',
        '..bBwWwwBBm.'] + BODY
GLARE = ['.....WWWW..y',
         '....WWWeWWyy',
         '....WWWWWyy.',
         '...wWWWWWW..',
         '...wwWWWWw..',
         '...bwWWwwB..',
         '..bBwwwwBBm.'] + BODY
FOOT = ['..' + r for r in STAND]
FOOT[10:14] = ['y.y.bbBBBNNNnN', '.yy..bBBBNNNn.', '..ybbbBBBNNnN.', '.....bBbNNn...']
FOOT[9] = '...bBBBBBmNNNN'
FOOT[14] = '........yyNn..'
JOLT = ['......WWWWW.......',
        '.....WWWWWWW....k.',
        '....yWeWWWWWw..kNk',
        '...yyyWWWWWWw.kNN.',
        '...y..WWWWWww.NNN.',
        '......wWWWww.NNNn.',
        '......wWWWwwNNNNn.',
        '.k...bBwWwwBNNNn..',
        'kFFkbBBBBBBBNNNn..',
        '.kFFBBBBBBBNNNn...',
        '..kFBBBBBBBNNn....',
        '....bbBBBBNNn.....',
        '.....bBBBBNNn.....',
        '.....bbBBbNn......',
        '......yy.yyn......',
        '.........TTT......',
        '.........TTTt.....',
        '..........TT......']
SHAKE = ['..............',
         '....WWWWW.....',
         '...WWWWWWWB...',
         '..yWxxWWWWBB..',
         '.yyyWWWWWwBBm.',
         '.yBBwWWwwBBBm.',
         '.BBBBwwBBBmNN.',
         'BBBBBBBBBmNNNN',
         'bBBBBBBBBmNNNN',
         'bBBBBBBBmNNNNN',
         'bbBBBBBBNNNNnN',
         '.bbBBBBBNNNnN.',
         '..bbBBBNNNnn..',
         '...bbBbNNNn...',
         '....yy.yyNn...',
         '........TTT...',
         '........TTTt..',
         '.........TT...']
# in the air they look right and hang from their middle
UP = ['...kk..............',
      '...kNNk............',
      '....NNNk..kk.......',
      '....nNNNN.kFk......',
      '.....nNNNNkFF......',
      '.....nNNNNNFF......',
      '......nNNNNmF.WWW..',
      'TTT...BNNNNmBWWWWW.',
      'TTTTBBBBBBBBBWWWeW.',
      '.TTTBBBBBBBBBwWWWyy',
      '...tbBBBBBBBbww..y.',
      '......bbbbb........']
LOWER = ['..............WWW..',
         'TTT..BBBBBBBBWWWWW.',
         'TTTTBBBBBBBBBWWWeW.',
         '.TTTBBBNNNNmBwWWWyy',
         '...tbBNNNNNmbww..y.',
         '....nNNNNNNm.......',
         '...nNNNNNNmF.......',
         '..nNNNNNNmFF.......',
         '..kNNNNNm.F........',
         '.kkNNNk.k..........',
         '.k.kNk.............',
         '....k..............']
GLIDE = ['.....kk............',
         '......kFFk.........',
         '.......FFFF........',
         '........FFFFF.WWW..',
         'TTT..BBBBBFFBWWWWW.',
         'TTTTBBBBBBBBBWWWeW.',
         '.TTTBBBBmmmmBwWWWyy',
         '...tbNNNNNNNmbw..y.',
         '...nNNNNNNNm.......',
         '.kNNNNNNk..........',
         'kkNNNk.............',
         '.kk................']
STOOP = ['.TT...........',
         'TTT..kk.......',
         'TTBB.kFk......',
         '.BBBBFFFF.....',
         '..BBBBFFFF....',
         'k..BBBBBFFm...',
         'kNNNBBBBBBm...',
         '.nNNNBBBBBBWW.',
         '..nNNNNBBBWWWW',
         '...nNNNmBBWWeW',
         '....nNmm.wWWWy',
         '..........wWyy',
         '............y.']
REACH = ['.kk..kk.........',
         '.kNk.kFk........',
         '..NNk.FFk.......',
         '..nNNkFFF.......',
         '...NNNNFF.WWW...',
         '...nNNNNmWWWWW..',
         '....NNNNmWWWeW..',
         '....BBNNBwWWWyy.',
         '...BBBBBBBww.y..',
         '.TTBBBBBBb......',
         'TTTBBBBbbyy.....',
         'TTT.bbb..yyyy...',
         '.T.........y.y..']
SNATCH = REACH[:10] + ['TTTBBBBbbyy.....',
                      'TTT.bbb..yy.....',
                      '.T.......yy.....',
                      '..........yy....',
                      '..........yy....',
                      '.........y.y....']
EAGLE = dict(W=('il_eagle', 9.2), w=('il_eagle', 7.2), e=('il_hair', 0.0), x=('il_eagle', 4.4), y=('il_paint_yellow', 5.6), B=('il_eagle', 3.6), m=('il_eagle', 4.6), N=('il_eagle', 2.4), n=('il_eagle', 1.2), b=('il_eagle', 2.6),
             T=('il_eagle', 8.8), t=('il_eagle', 6.8), F=('il_eagle', 1.4), k=('il_eagle', 0.4))


def bird(T, rows, x, foot, flip=False):
    """An eagle with its middle on column x and its last row on `foot`; the sun edges its right-hand side."""
    S = Tones()
    on = S.sprite(rows, x - len(rows[0]) // 2, foot, EAGLE, flip)
    dark = on & S.isa('il_eagle') & (S.step < 4.7)
    S.lift(dark & ~shifted(on, -1, 0), 1.4)
    for y, x_ in np.argwhere(on):
        T.dot(x_, y, S.names[S.name[y, x_]], S.step[y, x_])


# ---- the fish: o olive back, s silver side, e eye, r red tail, f fins

FISH = {
    'level': ['...oo.....r',
              '.oooooooorr',
              'sesssssssr.',
              '.ssssssssrr',
              '...f..f...r'],
    'tail': ['.........rr',
             '........rrr',
             '..ooo..oor.',
             '.oooooooos.',
             'sessssssss.',
             '.ssssss.f..'],
    'arch': ['....ooo....',
             '..oooooo...',
             '.ooosssso..',
             'ses.f.ssso.',
             'ss.....ssrr',
             '........rr.',
             '.........r.'],
    'leap': ['.sss......',
             'sessso....',
             '.sssooo...',
             '..fssoo...',
             '...sssoo..',
             '....sssor.',
             '....f.srrr',
             '.......rr.',
             '.......r..'],
    'dive': ['.......r..',
             '......rrr.',
             '.....oorrr',
             '....oosr..',
             '...ooss...',
             '..ooss.f..',
             '.ooosf....',
             '.osss.....',
             '.ses......',
             '..s.......'],
}
SCALES = dict(o=('il_redhorse', 3.0), s=('il_redhorse', 7.4), e=('il_hair', 0.0), r=('il_redfin', 5.0), f=('il_redfin', 6.0))


def fish(T, name, x, y, flip=False):
    """The fish with its middle on (x, y)."""
    rows = FISH[name]
    T.sprite(rows, x - len(rows[0]) // 2, y + len(rows) // 2, SCALES, flip)


# ---- the tale, pose by pose. Rows count from the upper limb for the one that fishes (A), from the lower limb for the one that sleeps (B), from the fishing place's row for the water

A_PERCH = {0: (DOWN, 48, 0), 1: (DOWN, 48, 0), 14: (BACK, 48, 0), 15: (STAND, 48, 0), 16: (DOWN, 48, 0), 17: (STAND, 48, 0), 19: (DOWN, 48, 0), 21: (FOOT, 47, 0), 23: (DOWN, 48, 0), 24: (BACK, 48, 0), 29: (STAND, 48, 0), 30: (DOWN, 48, 0)}
# in the air: drawing, column of the middle, row of the middle against the upper limb (art, face), looking left
A_AIR = {2: (UP, 42, -11, -8, 1), 3: (LOWER, 33, -23, -11, 1), 4: (UP, 23, -29, -12, 1), 5: (GLIDE, 11, -28, -12, 1), 6: (STOOP, 8, -14, -9, 0), 7: (REACH, 8, 0, -2, 0), 8: (SNATCH, 11, 6, 2, 0), 9: (UP, 16, -3, -4, 0), 10: (LOWER, 21, -7, -7, 0),
         11: (UP, 27, -11, -10, 0), 12: (LOWER, 35, -13, -11, 0), 13: (REACH, 43, -6, -6, 0)}
B_PERCH = {0: (SLEEP, 31), 20: (JOLT, 31), 22: (SHAKE, 31), 23: (GLARE, 31), 27: (STAND, 31), 28: (SLEEP, 31)}
# the fish out of the water: drawing, column, row against the upper limb
FISH_AIR = {14: ('level', 39, -2), 15: ('tail', 39, -3), 16: ('arch', 38, -4), 17: ('leap', 32, -9), 18: ('arch', 24, -9), 19: ('dive', 18, 0)}
# the fish in the water: column of its middle, looking left; it swims a small round and comes back to where it fell
WATER = {22: (13, 1), 23: (10, 1), 24: (7, 1), 25: (6, 1), 26: (7, 0), 27: (9, 0), 28: (11, 0), 29: (13, 0), 30: (14, 0), 31: (15, 0), 0: (15, 0), 1: (14, 0), 2: (13, 0), 3: (12, 0), 4: (12, 0), 5: (13, 0), 6: (13, 0), 7: (13, 0)}
DEEP = -4                                                                    # its row against the lower limb


def under(im, art, p):
    """The fish as it shows through the water, and the ring where it touches the surface."""
    if p in WATER:
        x, left = WATER[p]
        y = PLAN[art]['low'] + DEEP
        S = Tones()
        fish(S, 'level', x, y, not left)
        full = im.copy()
        S.lay(full)
        im = np.where((S.step >= 0)[..., None], im * 0.5 + full * 0.5, im)
        for j, row in enumerate(KISS.get(p, [])):
            for i, ch in enumerate(row):
                if ch == 'r':
                    q = y - 3 + j - len(KISS[p]) // 2, 21 + i - len(row) // 2
                    im[q] = im[q] * 0.4 + 0.6 * colours('il_tailwater', np.full((1, 1), 8.0))[0, 0]
    return im


def ring(im, x, y, half, a):
    """A flat ring on the water."""
    r = np.hypot((XX - x) / half, (YY - y) / (0.36 * half))
    on = (abs(r - 1) < 0.42)
    on[on.sum(1) == 1] = False          # no lone point above or below it
    on[:, int(x)] &= abs(YY[:, 0] - y) > 0.2 * half      # nor a bar through its middle
    on &= ~(shifted(on, 1, 0) & shifted(on, -1, 0) & shifted(on, 0, 1) & shifted(on, 0, -1))
    im[on] = im[on] * (1 - a) + colours('il_tailwater', np.full((N, N), 8.5))[on] * a


KISS = {31: ['.rr.'], 0: ['.rrr.', 'r...r', '.rrr.'], 1: ['..rrrr..', 'r......r', '..rrrr..']}      # the ring where it touches the surface


# splashes: for each age in poses, the columns of water thrown up (column, height, width) and loose drops (column, row up)
CROWN = {'strike': [[(-9, 3, 1.5), (7, 5, 1.4)], [(-4, 5, 1), (-1, 6, 2), (3, 4, 1)], [(-1, 2, 1)], [], []],
         'plop': [[(-6, 3, 1.4), (-2, 8, 2.6), (1, 11, 2.2), (4, 5, 2.4)], [(-7, 5, 1), (-3, 8, 2.6), (0, 5, 3), (3, 13, 2.8), (6, 7, 2.4)], [(-3, 4, 2), (2, 5, 3), (7, 3, 2)], [(0, 2, 3)], []]}
DROPS = {'strike': [[(-10, 6), (9, 8), (11, 5)], [(-8, 6), (-5, 9), (5, 9)], [(-4, 4), (4, 6)], [], []],
         'plop': [[(-7, 7), (6, 12), (3, 14), (9, 9)], [(-9, 7), (-5, 13), (7, 15), (10, 16), (13, 15), (16, 13), (11, 12)], [(-9, 3), (8, 11), (14, 12), (18, 9), (22, 7), (12, 5)], [(9, 4), (23, 8), (24, 3), (8, 9)], []]}


def splash(im, x, y, kind, age, front=False):
    """The water a dive throws up. front: only what flies before the birds; otherwise what lies and stands behind them."""
    if not 0 <= age < 5:
        return
    white = colours('il_foam', np.full((N, N), 8.0))
    pale = colours('il_foam', np.full((N, N), 5.0))
    if front:
        for c, up in DROPS[kind][age]:
            i, j = int(round(x + c)), int(round(y - up))
            if 0 <= i < N and 0 <= j < N:
                im[j, i] = white[0, 0]
        return
    foam = np.hypot((XX - x) / (5 + 1.2 * age), (YY - y) / (1.6 + 0.25 * age)) < 1
    a = [0.9, 0.6, 0.3, 0.2, 0.1][age]
    foam &= (vn(XX + 3 * age, YY, 1.6, 71) > 0.12 * age)
    im[foam] = im[foam] * (1 - a) + pale[foam] * a
    if age > 1:
        ring(im, x, y, 5 + 1.6 * age, [0, 0, 0.32, 0.22, 0.12][age])
    for c, h, w_ in CROWN[kind][age]:
        h = float(h)
        lean = 0.06 * c
        up = y - YY
        on = (up >= 0) & (up < h) & (abs(XX - x - c - lean * up) <= 0.4 + w_ * (0.8 - 0.8 * up / h))
        im[on] = white[on]
        lo = on & (up < 0.45 * h) & (XX < x + c + lean * up)
        im[lo] = pale[lo]


def held(table, p):
    return table[max(k for k in table if k <= p)]


def scene_tones(T, art, p):
    P = PLAN[art]
    U, L = P['up'], P['low']
    B = held(B_PERCH, p)
    bird(T, B[0], B[1], L + len(B[0]) - 15)
    if p in A_AIR:
        rows, x, ya, yf, left = A_AIR[p]
        y = U + (ya if art else yf)
        foot = y + len(rows) // 2
        if 9 <= p <= 13:
            fish(T, 'level' if p % 2 else 'tail', x + 1, foot + (1 if rows is not LOWER else -3), True)
        if p == 8:
            fish(T, 'level', 14, L + DEEP, True)
        bird(T, rows, x, foot, bool(left))
    else:
        rows, x, left = held(A_PERCH, p)
        if p in FISH_AIR:
            fish(T, FISH_AIR[p][0], FISH_AIR[p][1], U + FISH_AIR[p][2])
        bird(T, rows, x, U + len(rows) - 15, bool(left))


def scene(p, art):
    p %= BEATS
    T = Tones()
    P = PLAN[art]
    T.put(YY >= 0, 'il_morning', whole(sky_steps(P['sky'], YY), 4))
    bluff(T, art)
    dam(T, art)
    spill(T, art, p)
    river(T, art, p)
    spill(T, art, p)
    im = np.zeros((N, N, 3))
    T.lay(im)
    im = steam(im, art, p)
    im = under(im, art, p)
    y = P['low'] + DEEP
    splash(im, 14, y, 'strike', p - 8)
    splash(im, 16, y, 'plop', p - 20)
    S = Tones()
    tree(S, art)
    scene_tones(S, art, p)
    S.lay(im)
    splash(im, 14, y, 'strike', p - 8, True)
    splash(im, 16, y, 'plop', p - 20, True)
    if p == 8:                                                                # its feet are in the water
        foam = (np.hypot((XX - 14) / 8.0, (YY - y - 2) / 2.0) < 1) & (vn(XX, YY, 1.5, 72) > 0.3)
        im[foam] = colours('il_foam', np.full((N, N), 3.4))[foam]
    if p in (9, 10, 11):                                                      # the fish drips on the way up
        for i, j in ((21, 7), (24, 11)) if p == 9 else ((25, 4), (27, 8)) if p == 10 else ((31, 2),):
            im[P['up'] + j - (0 if art else 3), i] = colours('il_tailwater', np.full((1, 1), 9.0))[0, 0]
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'eagles')


if __name__ == '__main__':
    skies = {'morning': [(y, pk.shade('il_morning', s)) for y, s in PLAN[False]['sky'] if y <= 24]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
