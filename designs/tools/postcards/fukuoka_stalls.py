"""fukuoka-stalls: a row of small food stalls on the quay at Nakasu in Fukuoka at night, a cook lifting noodles, and the lamps doubled in the river; Japan, on a 64x64 LED panel.

The picture. We look from low over the water. The nearest stall stands whole and square to us; beyond it the quay bends away with the river, and two more stalls grow smaller along it. `scale` gives the size of
things at each column and `level` the row of anything on the quay, so stalls, paving, edge and waterline all shrink toward one eye level, ten rows above the near stools' feet. Each stall has a low canvas roof, a
short plain curtain with a soft uneven hem and lamps under the eave. Behind stand dim buildings with a few steady windows, and a willow hangs in at the right.

The people. Three customers sit round the counter, one at each end and one with their back to us who turns to look; the cook stands behind it, facing us, in an apron and a headscarf. A grey cat waits on the quay.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The cook lifts noodles high out of the pot in a strainer, shakes the water off and tips them into the bowl. The bowl is set before the
customer at the left while the neighbour hands the chopsticks along. The customer bends over it, slurps, leans back glad and sips the broth; the others laugh.

How the loop closes. With the next helping: the customer holds the bowl out with broth still in it, the cook stands it on the board, dips the strainer again and tips fresh noodles into the same soup. That is the custom
with this city's ramen, a refill of noodles only, so each loop is one more helping. The steam and the river's slow breath go once round in the same time.

The river. `river` lays a long soft column of light under each lamp, amber for the bulbs and rose for the paper lantern, broken into level strokes that keep their places. Only their strength changes, by small steps
of the jp_river and jp_riverrose ramps. Under the quay the stall itself lies dim and upside down.

The face. The near stall is the same drawing seven rows lower with a flatter roof and a shorter curtain. The clock and the date have plain night sky, and nothing changes above row 28 between columns 10 and 54.

Scale. Near figures are about 13 px a metre: seated heads 16 rows above the quay for 1.25 m. A stall there is 3 m by 2.5 m at most; this one is about 3.6 m wide, so that three customers and a cook have room.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'fukuoka-stalls'
FRAMES, SPEED = 48, 200
META = {"title": "River Stalls", "category": "creative",
        "description": "Small food stalls glow along the river in Fukuoka, Japan, at night. A cook lifts noodles from the steaming pot and fills a bowl, a cat waits on the quay and the lamps lie doubled in the dark water. "
                       "#japan #food #pixelart"}
# the series' light text pair, for night skies
TEXT_LIGHT = ('#FFF7EC', '#FFDB96')

pk.register_ramps({
    # dusk: blue violet (0-4), mauve (5-6), rose (8), peach (10)
    'jp_dusk': pk.make_ramp(['#181C4A', '#2C326E', '#544E90', '#94669C', '#D68A9A', '#F8C0A6']),
    # night over lamps: ink (0-2), blue (3-6), the last light (8-10)
    'jp_night': pk.make_ramp(['#0A1030', '#121C48', '#203060', '#364A7C', '#6474A0', '#B4B8CC']),
    # a night river with warm lamps: ink (0-2), blue (3-4), rose brown (5-6), amber (8)
    'jp_river': pk.make_ramp(['#0A1230', '#142448', '#2C3A5E', '#6E4E5C', '#D0884C', '#FFD890']),
    'jp_cherrybark': pk.make_ramp(['#1A1626', '#332838', '#55424A', '#7E665F', '#AC9082', '#DAC4B0']),
    # young leaves: copper (2-4) to fresh green (6-10)
    'jp_youngleaf': pk.make_ramp(['#382A30', '#6E4838', '#A06E46', '#B2A254', '#CED47E', '#F2F6C0']),
    'jp_earth': pk.make_ramp(['#2A1E2E', '#503C40', '#806450', '#AE8E6A', '#D4B890', '#F4E4C4']),
    # dark inn wood
    'jp_timber': pk.make_ramp(['#160F1E', '#2E2028', '#4E3632', '#785442', '#A87E5E', '#DCB88E']),
    # pale counter wood, bamboo
    'jp_wood': pk.make_ramp(['#3A2230', '#704840', '#A87652', '#D4A470', '#F0CC98', '#FFEECA']),
    # lit paper: lanterns and windows
    'jp_paper': pk.make_ramp(['#4C2C46', '#8E4E4C', '#D0884E', '#F8BC66', '#FFE2A2', '#FFF8E2']),
    'jp_lamp': pk.make_ramp(['#3E1E3C', '#823A3C', '#D07434', '#FAB048', '#FFDC88', '#FFF8DC']),
    'jp_steel': pk.make_ramp(['#1A2640', '#384A64', '#627890', '#94A6B0', '#C8D0CC', '#F4F0DE']),
    'jp_rope': pk.make_ramp(['#3A2A34', '#6C5444', '#A0845A', '#CCB07C', '#E8D4A6', '#FAF0D2']),
    'jp_steam': pk.make_ramp(['#4C5672', '#7E889E', '#AEB2BE', '#D4D0D0', '#F0E8DE', '#FFFBF2']),
    'jp_paint_red': pk.make_ramp(['#3A1030', '#781C32', '#B83032', '#E45242', '#FB9270', '#FFD6BA']),
    'jp_paint_blue': pk.make_ramp(['#161E4C', '#243E7C', '#3A68AC', '#6A98C8', '#A8C8DC', '#EAF0E8']),
    'jp_paint_cream': pk.make_ramp(['#4C4464', '#867A90', '#C0AE9E', '#EAD6B0', '#FDEECA', '#FFFBE8']),
    'jp_mochi': pk.make_ramp(['#6A3458', '#A45A7A', '#D48A9E', '#F0B4BA', '#FCD8D4', '#FFF4EE']),
    'jp_bean': pk.make_ramp(['#1E0C1C', '#421A28', '#6E3034', '#9C5248', '#C88468', '#F0C09C']),
    'jp_broth': pk.make_ramp(['#381A24', '#6E3A28', '#A8662E', '#D69A48', '#F2CA7C', '#FFEEC0']),
    # skin: deep brown 1-3, brown 4-5, tan 6-7, fair 8-9
    'jp_skin': pk.make_ramp(['#32162E', '#683630', '#A4603C', '#D89662', '#F8C69A', '#FFEAD2']),
    # hair: black (0-1), dark brown (2-3), brown (4-5), fair (6-8), grey white (9-10)
    'jp_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B2A49C', '#ECE6E0']),
    'jp_denim': pk.make_ramp(['#181E3C', '#2C3C60', '#486088', '#748CA8', '#A8B8C0', '#E2E6DC']),
    'jp_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'jp_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'jp_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'jp_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'jp_cloth_blue': pk.make_ramp(['#141A46', '#22356E', '#345A9C', '#6088BE', '#9CB8D6', '#E2ECEE']),
    'jp_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    # the cloth at the back of a stall: ink (0-1), slate teal (2-5), sage and straw where a lamp is near (7-10)
    'jp_stallcloth': pk.make_ramp(['#151A34', '#24384C', '#3E5C62', '#6C8674', '#AEAA7C', '#F0DCA2']),
    # rose lamplight on night water: ink (0-2), blue (3), plum (4-5), rose (6-7), pink (9)
    'jp_riverrose': pk.make_ramp(['#0A1230', '#142448', '#363562', '#80406A', '#D06678', '#FFBFAE']),
    # a willow's young leaves at night
    'jp_willow': pk.make_ramp(['#14283A', '#264440', '#48683F', '#80934E', '#BCC46E', '#ECEBB0']),
    # a quay's stone, blue in the dark and tan under the lamps
    'jp_quaystone': pk.make_ramp(['#161C38', '#2A3050', '#4C4A60', '#7C6A68', '#B8967A', '#ECD0A0']),
    # roof canvas: bottle green, tan where a lamp lights its edge
    'jp_canvas': pk.make_ramp(['#101C30', '#1A3442', '#2C5254', '#587468', '#A89A6C', '#F2D898']),
    # rose paper with a lamp in it (from Blossom Picnic)
    'jp_lamprose': pk.make_ramp(['#4A2446', '#8A3E5A', '#CC6C78', '#F2A294', '#FFD0B4', '#FFF4E0']),
    # boiled noodles
    'jp_noodle': pk.make_ramp(['#5A3A34', '#94683E', '#CC9E54', '#EECB7C', '#FDE8AC', '#FFF8DC']),
})
FINE = ('jp_night', 'jp_river', 'jp_riverrose', 'jp_steam')          # quarter steps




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


# ---- the plan of each version: rows and columns on the panel

# foot: the row the near stools stand on; roof: how many rows the near roof has; hem: rows of curtain; sky: (row, step) stops on jp_night
PLAN = {True: dict(foot=40, roof=6, hem=5, sky=[(0, 2.2), (14, 3.8), (26, 5.6), (36, 6.6)]),
        False: dict(foot=47, roof=3, hem=2, sky=[(0, 2.2), (12, 3.0), (27, 4.4), (40, 6.4)])}
LEFT, RIGHT = 0, 46                                       # the near stall's posts


def scale(x):
    """How large things on the quay are at column x: whole size along the near stall, then smaller and smaller where the river bends away."""
    return np.interp(x, [0, 47, 50, 54, 58, 63], [1, 1, 0.70, 0.42, 0.27, 0.17])


def level(art, x, rows):
    """The row at column x of what lies `rows` below the near stools' feet: everything shrinks toward the eye's own level, ten rows above them."""
    f = PLAN[art]['foot']
    return f - 10 + (10 + rows) * scale(x)


def waterline(art):
    return np.round(level(art, np.arange(N), 4.0)).astype(int)


# ---- behind the stalls

# dim buildings: first and last column, rows above the near feet, step; and their few windows (column, row above the feet, step)
TOWN = {True: [(0, 9, 33, 3.0), (10, 17, 29, 2.4), (18, 30, 34, 2.8), (31, 39, 30, 2.3), (40, 49, 27, 2.9), (50, 56, 23, 2.4), (57, 63, 25, 3.0)],
        False: [(0, 6, 25, 3.0), (46, 51, 19, 2.9), (52, 57, 16, 2.4), (58, 63, 18, 3.0)]}
PANES = {True: [(3, 31, 6.0), (22, 32, 6.6), (27, 30, 5.0), (34, 28, 5.6), (43, 24, 6.4), (47, 19, 5.2), (53, 19, 6.2), (59, 22, 5.0), (61, 17, 6.4)],
         False: [(48, 16, 6.2), (54, 12, 5.4), (61, 15, 6.4), (59, 10, 5.0)]}


def town(T, art):
    f = PLAN[art]['foot']
    for a, b, up, s in TOWN[art]:
        T.put(box(a, f - up, b, f), 'jp_dusk', s - 1.4)
        T.put(box(a, f - up, b, f - up), 'jp_dusk', s - 0.6)
    for x, up, s in PANES[art]:
        T.put(box(x, f - up, x, f - up + 1), 'jp_paper', s - 1.0)


# strands of the willow: column, first row, last row
def willow(T, art):
    """A willow hangs in from the right, its young leaves lit a little from below."""
    end = 22 if art else 29
    for x in range(51 if art else 57, N):
        y = round(2.4 - 0.16 * (x - 51) + 0.03 * (x - 57) ** 2 if art else 1.5 + 0.05 * (x - 60) ** 2)
        T.dot(x, y, 'jp_cherrybark', 2.2)
        if x > 57:
            T.dot(x, y + 1, 'jp_cherrybark', 1.4)
    xs = [(50, 9), (52, 13), (54, 11), (55, 17), (57, 15), (59, 21), (60, 13), (62, 19), (63, 23)] if art else [(57, 14), (58, 9), (59, 21), (61, 17), (62, 26), (63, 20)]
    for i, (x, low) in enumerate(xs):
        for y in range(1, min(low, end) + 1):
            u = y / low
            c = x + round(1.2 * np.sin(0.24 * y + i))
            if _hash(i, y, 5) > 0.16:
                T.dot(c, y, 'jp_willow', 2.0 + 2.6 * u + 1.2 * (_hash(i, y, 6) - 0.5))
            if y % 3 == i % 3 and u < 0.92 and c < N - 1:
                T.dot(c + 1, y, 'jp_willow', 1.4 + 2.4 * u)


# ---- the quay

def quay(T, art):
    x = XX[0]
    back = np.round(level(art, x, -1.0))                  # where the paving begins, behind the stools
    lip = np.round(level(art, x, 2.0))
    wet = waterline(art)
    warm = np.exp(-((x - 22) / 22.0) ** 2) + 0.7 * np.exp(-((x - 53) / 4.0) ** 2)
    for c in range(N):
        for y in range(int(back[c]), int(wet[c])):
            if y < lip[c]:
                T.dot(c, y, 'jp_quaystone', 3.4 + 2.2 * warm[c] + 0.8 * (vn(c / 3.0, y * 1.0, 1.0, 5) - 0.5))
            elif y == lip[c]:
                T.dot(c, y, 'jp_quaystone', 4.6 + 2.0 * warm[c] - 1.2 * (c % 9 == 4 and c < 46))
            else:
                block = np.floor((c + 4 * (y - lip[c])) / 7.0)
                T.dot(c, y, 'jp_quaystone', 1.7 + 0.9 * _hash(block, y - lip[c], 7) - 0.3 * (y - lip[c]))


# ---- the stalls

def hem(x, i=0):
    """The curtain's hem: a soft uneven wave, 0 or 1 row."""
    return (np.sin(x * 0.78 + 0.6 * i) + 0.5 * np.sin(x * 0.37 + 1.0 + i) > 0.1).astype(int)


def near_stall(T, art):
    P = PLAN[art]
    f, a, b = P['foot'], LEFT, RIGHT
    top = f - 17 - P['hem']                               # the eave's row is top - 1
    # the back cloth, lit where the lamps hang
    light = sum(s * np.exp(-((XX - x) / 9.0) ** 2 - ((YY - (f - 17)) / 9.0) ** 2) for x, s in ((6, 0.8), (17, 0.5), (30, 1.0), (45, 0.5)))
    fold = 0.5 * (np.sin(XX * 0.9) > 0.5)
    T.put(box(a, top, b, f - 1), 'jp_stallcloth', whole(3.2 + 3.0 * light - fold, 2))
    # posts
    for x in (a, b):
        T.put(box(x, top, x, f), 'jp_timber', 4.2)
    # a shelf at the back with bowls, to the right of the cook
    T.put(box(a + 1, f - 3, b - 1, f - 1), 'jp_timber', 1.4)


def near_roof(T, art):
    P = PLAN[art]
    f = P['foot']
    top = f - 17 - P['hem']
    # the curtain in panels, with a gap where each lamp hangs and one before the cook
    for i, (x0, x1) in enumerate(((9, 26), (34, 45))):
        for x in range(x0, x1 + 1):
            low = top + P['hem'] - 1 + int(hem(np.array(x), i)) - (x in (x0, x1))
            fold = 0.7 * np.sin(1.15 * x + i)
            for y in range(top, low + 1):
                T.dot(x, y, 'jp_cloth_red', 3.6 + fold + 1.1 * (y == low) - 0.6 * (y == top))
    # the canvas roof: a low slope, its edge lit from below
    n = P['roof']
    for r in range(n):
        y = top - 1 - r
        d = (r * 1.4) if art else r * 1.6
        s = 5.0 if r == 0 else 3.5 - 0.22 * r
        x0, x1 = 0 + d, RIGHT + 4 - d
        T.put(box(np.ceil(x0), y, np.floor(x1), y), 'jp_canvas', s)
        if r:
            T.lift(box(np.ceil(x0), y, np.floor(x1), y) & (np.abs((XX - 25) * (1 + 0.03 * r)) % 11 < 1), -0.8)
    if art:
        T.lift(box(0, top - n, 63, top - n) & T.isa('jp_canvas'), 0.9)
    # the lamps under the eave: two plain amber ones and, outside the last post, a rose paper lantern
    y = top + P['hem'] - 2
    T.sprite(['kkk', 'aca', '.b.'], 6, y + 1, dict(k=('jp_timber', 2.0), a=('jp_lamp', 6.8), c=('jp_lamp', 9.0), b=('jp_lamp', 7.6)))
    T.sprite(['..k..', '.kkk.', 'kacak', '.aca.', '..b..'] if art else ['.kkk.', 'kacak', '..b..'], 28, y + 1, dict(k=('jp_timber', 2.0), a=('jp_lamp', 7.4), c=('jp_lamp', 9.6), b=('jp_lamp', 8.4)))
    T.sprite(['.kk.', 'abba', 'bccb', 'arra', 'bccb', 'abba', '.kk.'], 47, top + 6, dict(k=('jp_timber', 1.0), a=('jp_lamprose', 4.8), b=('jp_lamprose', 6.2), c=('jp_lamprose', 7.8), r=('jp_lamprose', 5.6)))


# the two farther stalls, drawn by hand. r roof, e its lit edge, c curtain, i lit inside, l lamp, h hair, p clothes, w counter, v post
FAR = {'mid': ['..rrrrrr.',
               '.rrrrrrrr',
               'eeeeeeeee',
               '.cccclcc.',
               '.ciiiihi.',
               '.ihhiqqi.',
               '.ippwqqw.',
               '.wppwqqw.',
               '.v.v.d.d.'],
       'far': ['.rrr.', 'eeeee', '.ccl.', '.ihi.', '.wpw.']}


def far_stalls(T, art):
    x0 = 51
    r = int(round(float(level(art, x0 + 5, 0.0))))
    T.sprite(FAR['mid'], x0 - 1, r, dict(r=('jp_cloth_plum', 2.6), e=('jp_cloth_plum', 5.0), c=('jp_cloth_yellow', 4.6), i=('jp_paper', 5.4), l=('jp_lamp', 9.0), o=('jp_lamprose', 7.6), h=('jp_hair', 1.0),
                                          p=('jp_cloth_blue', 3.6), q=('jp_cloth_teal', 4.6), d=('jp_denim', 2.4), w=('jp_wood', 3.0), v=('jp_timber', 1.6)))
    r = int(round(float(level(art, 61, 0.0))))
    T.sprite(FAR['far'], 59, r, dict(r=('jp_bean', 3.0), e=('jp_bean', 5.6), c=('jp_cloth_teal', 3.6), i=('jp_paper', 5.0), l=('jp_lamp', 8.4), h=('jp_hair', 1.0), p=('jp_cloth_plum', 3.0), w=('jp_wood', 2.6)))


# ---- the people

HEADS = {
    # deep brown skin, short black twists
    'a': {'on': ['..hihihi..', '.hhhhhhih.', '.hhhhhlll.', '.hhhhsles.', '..hhEsslln', '..hSssslm.', '...Ssslll.', '....SSs...'],
          'down': ['..hihihi..', '.hhhhhhhh.', '.hhhhhhll.', '.hhhhhsll.', '..hhEslel.', '..hSssslln', '...Ssslm..', '....SS....'],
          'glad': ['..hihihi..', '.hhhhhhih.', '.hhhhhlll.', '.hhhhsles.', '..hhEsslln', '..hSssmMl.', '...Ssslll.', '....SSs...']},
    # brown skin, dark brown hair in a long plait
    'c': {'on': ['...hhiih..', '..hhhhhhh.', '.hhhhhhss.', '.hhhhsses.', '.hhhEssssn', '.hh.Ssssm.', '.hh.Sssss.', 'hh...SSs..'],
          'down': ['...hhiih..', '..hhhhhhh.', '.hhhhhhhs.', '.hhhhhsss.', '.hhhEsses.', '.hh.Ssssln', '.hh.Sssm..', 'hh...SS...'],
          'glad': ['...hhiih..', '..hhhhhhh.', '.hhhhhhss.', '.hhhhsses.', '.hhhEssssn', '.hh.SssmM.', '.hh.Sssss.', 'hh...SSs..'],
          'back': ['...hiihh..', '..hhhihhh.', '..hhhhhhh.', '..hhhhhhh.', '..EhhhhhE.', '...hhhhh..', '...hhhhS..', '....hhS...']},
    # fair skin, short silver hair
    'b': {'on': ['...hhihh..', '..hhhhhih.', '..Hhhhsss.', '..Hhhsses.', '..HHEssssn', '...Sssssm.', '...Ssssss.', '....SSs...'],
          'down': ['...hhihh..', '..hhhhhih.', '..Hhhhhss.', '..Hhhhsss.', '..HHEsses.', '...Ssssssn', '...Sssms..', '....SS....'],
          'glad': ['...hhihh..', '..hhhhhih.', '..Hhhhsss.', '..Hhhsses.', '..HHEssssn', '...SsssmM.', '...Ssssss.', '....SSs...']},
}
SEATED = ['...cccc......',
          '..cccccc.....',
          '..Cccccc.....',
          '..Cccccc.....',
          '..Ccddddddd..',
          '..uuuuuDDdd..',
          '...v...v.dD..',
          '...v...vkkk..',
          '...v...v.....']
# from behind, half turned to the left
BACK = ['..ccccccc..',
        '.ccccccccC.',
        '.ccccccccC.',
        '.ccccccccC.',
        '..ddddddD..',
        '..uuuuuuu..',
        '...dD.dD...',
        '..kkv.vkk..',
        '...v...v...']
STOOL = dict(u=('jp_wood', 4.6), v=('jp_wood', 2.6))
INK = {
    'a': dict(h=('jp_hair', 0.6), i=('jp_hair', 3.0), l=('jp_skin', 3.7), s=('jp_skin', 3.0), S=('jp_skin', 2.0), E=('jp_skin', 3.6), n=('jp_skin', 4.2), e=('jp_hair', 0.0), m=('jp_skin', 1.6), M=('jp_skin', 1.6),
              c=('jp_paint_red', 6.6), C=('jp_paint_red', 5.0), d=('jp_denim', 4.0), D=('jp_denim', 2.6), k=('jp_paint_cream', 5.0), **STOOL),
    'c': dict(h=('jp_hair', 2.6), i=('jp_hair', 4.6), s=('jp_skin', 4.8), l=('jp_skin', 5.0), S=('jp_skin', 3.6), E=('jp_skin', 4.0), n=('jp_skin', 5.4), e=('jp_hair', 0.0), m=('jp_skin', 2.8), M=('jp_skin', 1.8),
              c=('jp_cloth_yellow', 5.6), C=('jp_cloth_yellow', 4.0), d=('jp_cloth_plum', 3.8), D=('jp_cloth_plum', 2.6), k=('jp_cloth_teal', 5.0), **STOOL),
    'b': dict(h=('jp_hair', 8.4), i=('jp_hair', 9.6), H=('jp_hair', 7.4), s=('jp_skin', 7.8), S=('jp_skin', 6.0), E=('jp_skin', 6.4), n=('jp_skin', 8.2), e=('jp_hair', 0.0), m=('jp_skin', 5.0), M=('jp_bean', 3.0),
              c=('jp_cloth_blue', 5.4), C=('jp_cloth_blue', 3.8), d=('jp_earth', 3.6), D=('jp_earth', 2.4), k=('jp_timber', 4.0), **STOOL),
}
# the cook from the front, looking to one side or the other, or down
COOK = {'left': ['..ttttt..', '.tttttttT', '.TTTTTTTT', '.ssssssSh', '.sessesSh', '.snssssS.', '..smmsS..', '...SSS...'],
        'down': ['..ttttt..', '.tttttttT', '.tttttttT', '.TTTTTTTT', '.ssssssSh', '.sessesSh', '..nMMsS..', '...SSS...'],
        'glad': ['..ttttt..', '.tttttttT', '.TTTTTTTT', '.ssssssSh', '.sessesSh', '.snssssS.', '..sMMsS..', '...SSS...']}
COOK_BODY = ['..ccaacc..',
             '.ccaaaacc.',
             '.ccaaaacc.']
COOK_INK = dict(t=('jp_cloth_teal', 6.4), T=('jp_cloth_teal', 4.6), h=('jp_hair', 0.8), s=('jp_skin', 6.6), S=('jp_skin', 5.2), n=('jp_skin', 7.6), e=('jp_hair', 0.0), m=('jp_skin', 4.7), M=('jp_bean', 4.4),
                c=('jp_cloth_plum', 4.4), a=('jp_paint_cream', 5.8))


BONE = 3.5                                                # half an arm: 7 px from the shoulder over the elbow to the hand, for everybody and in every pose


def elbow(a, b, side):
    """The elbow between shoulder a and hand b: below the line between them for an arm that goes to `side` (1 right, -1 left); the build stops when the hand is out of reach."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    far = np.hypot(dx, dy)
    assert far <= 2 * BONE, ('out of reach', a, b, round(float(far), 1))
    out = side * np.sqrt(BONE ** 2 - far ** 2 / 4) / far
    return (a[0] + b[0]) / 2 - dy * out, (a[1] + b[1]) / 2 + dx * out


def limb(T, a, b, side, ramp, step, skin):
    """An arm from shoulder a over its elbow to hand b, two pixels thick, the hand in skin at its end."""
    pts = [a, elbow(a, b, side), b]
    path = []
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = int(np.ceil(max(abs(x1 - x0), abs(y1 - y0), 1)))
        path += [(x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n, abs(y1 - y0) > abs(x1 - x0)) for i in range(n + 1)]
    for x, y, steep in path:                              # the second pixel lies beside a hanging part and under a level one
        T.dot(round(x) + steep, round(y) + (not steep), ramp, step - 1.0)
    for x, y, _ in path:
        T.dot(round(x), round(y), ramp, step)
    for dx, dy, s in ((0, 0, 0.6), (1, 0, 0.6), (0, 1, 0), (1, 1, 0)):
        T.dot(b[0] + dx, b[1] + dy, 'jp_skin', skin + s)


# ---- the story, pose by pose (32 to a loop; pose 0 is the still people see first)

BASKET = ['..nNn.', '.nNnnN', 'nnNnNn', 'GnGGnG', '.nMMN.', '..MMn.', '....n.']
EMPTY = ['GGGGG', 'MMMMM', '.MMM.']
FULL = ['.nNn.', 'wbnbw', 'WwwwW', '.WWW.']
BROTH = ['.....', 'wbbgw', 'WwwwW', '.WWW.']
BARE = ['.....', 'WWWWw', 'WwwwW', '.WWW.']
THINGS = dict(n=('jp_noodle', 7.6), N=('jp_noodle', 4.8), g=('jp_steel', 6.4), s=('jp_steel', 4.0), G=('jp_steel', 6.0), M=('jp_steel', 2.6), w=('jp_paint_blue', 6.6), W=('jp_paint_blue', 4.8), b=('jp_broth', 6.0))
THINGS_G = dict(THINGS, g=('jp_youngleaf', 7.4))
# the strainer: rows its rim stands above the near feet, pose by pose; None while it is down in the pot
LADLE = {29: 11, 30: 14, 31: 17, 0: 17, 1: 16, 2: 17, 3: 16, 4: 17, 5: 15}
# the bowl: (column, rows its foot stands above the near feet, what is in it)
AT = 10                                                   # the bowl's column before the customer

def bowl_of(p):
    """Where the bowl is and how full: on the pot's edge while the cook fills it, set down before the customer, eaten, sipped from and held out again."""
    if p >= 28 or p <= 4:
        return 20, 7, BROTH                               # on the board before the cook, the broth left in it
    if p <= 7:
        return 13, 8, FULL if p >= 6 else BROTH
    if p <= 8:
        return 12, 9, FULL
    if p <= 22:
        return AT, 8, FULL if p <= 18 else BROTH
    if p <= 25:
        return AT, 11, BARE                               # lifted for a sip
    return {26: 12, 27: 14}[p], 10, BROTH                 # held out for more


def counter(T, art):
    f = PLAN[art]['foot']
    a, b = 12, RIGHT - 6
    T.put(box(a, f - 6, b, f - 1), 'jp_timber', 3.4)
    for x in range(a + 3, b, 5):                          # upright boards
        T.lift(box(x, f - 6, x, f - 1), -1.0)
    T.lift(box(a, f - 6, b, f - 6), -0.8)
    T.put(box(a - 1, f - 7, b, f - 7), 'jp_wood', 5.6)
    T.lift(box(a - 1, f - 7, a + 9, f - 7), 0.8)


def pot(T, art):
    f = PLAN[art]['foot']
    T.sprite(['GGGGg', 'pPPPp', 'pPPPq', 'pPPPq'], 13, f - 7, dict(G=('jp_steel', 6.8), g=('jp_steel', 5.4), p=('jp_steel', 4.4), P=('jp_steel', 3.4), q=('jp_steel', 2.4)))


def cook(T, art, p):
    f = PLAN[art]['foot']
    x = 18
    look = 'down' if p in (5, 6, 7, 8) or p in (28, 29) else 'glad' if 17 <= p <= 27 else 'left'
    T.sprite(COOK_BODY, x, f - 7, COOK_INK)
    T.sprite(COOK[look], x, f - 10, COOK_INK)
    T.sprite(COOK_BODY[:1], x, f - 9, COOK_INK)
    sleeve = ('jp_cloth_plum', 5.6, 6.6)
    if p in LADLE:
        y = f - LADLE[p]
        limb(T, (19, f - 8), (17, min(f - 9, y + 3)), -1, *sleeve)
        T.sprite(BASKET if y + 6 < f - 9 else BASKET[:f - 9 - y], 11, min(y + 6, f - 10), THINGS)
        if p in (1, 3):                                   # shaken, it drips
            T.dot(13, y + 7, 'jp_steel', 7.6)
        elif p in (2, 4):
            T.dot(15, y + 8, 'jp_steel', 7.6)
    elif p in (6, 7):
        T.sprite(EMPTY, 13, f - 13 if p == 6 else f - 12, THINGS)
        limb(T, (19, f - 8), (17, f - 13), -1, *sleeve)
    elif p in (8, 9):
        limb(T, (19, f - 8), (17, f - 9), -1, *sleeve)


def customer(T, art, p):
    """The one the bowl is for: watches, bends over it, slurps, leans back glad, sips the broth and holds the bowl out for more noodles."""
    f = PLAN[art]['foot']
    x = 0
    eat = 12 <= p <= 17
    T.sprite(SEATED, x, f, INK['a'])
    head, hx, hy = ('down', 1, 1) if p in (12, 17) else ('down', 2, 2) if eat else ('glad', -1, 0) if 18 <= p <= 22 else ('on', 0, 0)
    T.sprite(HEADS['a'][head], x + hx, f - 9 + hy, INK['a'])
    b = bowl_of(p)
    if b:
        T.sprite(b[2], b[0], f - b[1], THINGS_G)
    if eat and p % 2:
        for y in range(f - 11, f - 8):
            T.dot(12, y, 'jp_noodle', 7.6)
    sleeve = ('jp_paint_red', 7.4, 3.4)
    if p in (9, 10, 11):
        limb(T, (7, f - 7), (14, f - 7) if p == 10 else (13, f - 6), 1, *sleeve)
    elif eat:
        limb(T, (6, f - 6), (11, f - 7), 1, *sleeve)
    elif 23 <= p <= 27:
        limb(T, (6 + (p > 25), f - 7), (b[0] - 1, f - b[1]), 1, *sleeve)
    else:
        limb(T, (6, f - 7), (10, f - 6), 1, *sleeve)


def neighbour(T, art, p):
    """The one beside, from behind: watches the noodles too, hands the chopsticks along, turns back to their own bowl and laughs at the slurping."""
    f = PLAN[art]['foot']
    head = 'back' if 12 <= p <= 16 or 24 <= p <= 28 else 'glad' if 17 <= p <= 23 else 'on'
    lean = 1 if p in (9, 10) else 0                       # toward the customer
    T.sprite(HEADS['c'][head], 28 - lean, f - 9, INK['c'], flip=True)
    sleeve = ('jp_cloth_yellow', 6.8, 5.0)
    if 8 <= p <= 11:
        reach = {8: 25, 9: 23, 10: 22, 11: 24}[p]
        limb(T, (29 - lean, f - 7), (reach, f - 8), -1, *sleeve)
        if p <= 10:
            for k in range(6):
                T.dot(reach - 1 - k, f - 8 + (k > 2), 'jp_rope', 7.0)
    else:
        limb(T, (29, f - 7), (26, f - 8), -1, *sleeve)
    T.sprite(BACK[4:], 28, f, INK['c'])
    T.sprite(BACK[:4], 28 - lean, f - 5, INK['c'])
    if head == 'back':                                    # the plait down the back
        T.sprite(['hi', 'ih', 'hi', '.h'], 33, f - 5, INK['c'])


def elder(T, art, p):
    f = PLAN[art]['foot']
    drink = 5 <= p <= 9
    T.sprite(SEATED, 34, f, INK['b'], flip=True)
    T.sprite(HEADS['b']['down' if 3 <= p <= 4 or 10 <= p <= 12 else 'glad' if 18 <= p <= 23 else 'on'], 37, f - 9, INK['b'], flip=True)
    y = f - 9 if drink else f - 6
    x = 35 if drink else 36
    T.sprite(['wwwww', 'WwwwW', '.WWW.'], x, y + 1, dict(w=('jp_paint_cream', 6.0), W=('jp_paint_cream', 4.2)))
    limb(T, (42, f - 7), (x + 3, y + 1), -1, 'jp_cloth_blue', 6.4, 7.6)


CAT = ['.k...k....',
       '.ggggg....',
       '.gegegG...',
       '.wwnwwG...',
       '..wwggGG..',
       '..wwgggGg.',
       '..wwgggGG.',
       '..ww.wGGGg']


def cat(T, art, p):
    """A grey cat sits on the quay before the counter, looking up; now and then its tail tip stirs."""
    f = PLAN[art]['foot']
    ink = dict(k=('jp_steel', 5.8), g=('jp_steel', 6.8), G=('jp_steel', 5.2), w=('jp_paint_cream', 6.8), n=('jp_mochi', 5.0), e=('jp_hair', 0.0))
    T.sprite(CAT, 15, f + 1, ink)
    for x, y in ([(25, 0)] if p % 16 < 11 else [(25, -1)]):
        T.dot(x, f + 1 + y, 'jp_steel', 5.2)


def steam(im, art, p, over=False):
    """Steam rolls up from the pot, catches the lamplight and slips out under the eave (`over`: the part before the curtain): broad soft billows that climb slowly, one round a loop."""
    f = PLAN[art]['foot']
    up = f - 10 - YY
    lively = 0.7 + 0.3 * float(ease(1 - min(p, 32 - p) / 9.0))
    n = pvn((YY + 12 * p / BEATS) / 4.0, (XX + 0.5 * up) / 3.4, 3, 41)
    mid = 15.5 - 0.12 * up + 1.1 * np.sin(up / 3.0 + 2 * np.pi * p / BEATS)
    a = np.exp(-((XX - mid) / (2.4 + 0.30 * np.clip(up, 0, 12))) ** 2) * (0.15 + 1.35 * n) * np.clip((up + 1) / 1.5, 0, 1) * np.clip((13.0 - up) / 6.0, 0, 1) * lively
    a = np.round(np.clip(a, 0, 0.8) * 8) / 8
    if p in LADLE:                                        # thinner round the noodles, so that they stand out
        a[(np.abs(XX - 14) < 4) & (np.abs(YY - (f - LADLE[p] + 2)) < 4)] *= 0.45
    a = np.round(a * 8) / 8
    a[(up < 0) | ((YY < f - 17) != over) | (YY < (0 if art else 28))] = 0
    im += (colours('jp_steam', np.clip(5.4 + 0.4 * up, 0, 8.4)) * np.array([1.0, 0.94, 0.82]) - im) * (0.95 * a)[..., None]


def behind(p, art):
    P = PLAN[art]
    T = Tones()
    T.put(YY >= 0, 'jp_night', whole(sky_steps(P['sky'], YY), 4))
    town(T, art)
    willow(T, art)
    far_stalls(T, art)
    quay(T, art)
    near_stall(T, art)
    pot(T, art)
    return T


def scene(p, art):
    im = np.zeros((N, N, 3))
    behind(p, art).lay(im)
    steam(im, art, p)
    T = Tones()
    cook(T, art, p)
    counter(T, art)
    near_roof(T, art)
    T.lay(im)
    steam(im, art, p, True)
    T = Tones()
    cat(T, art, p)
    customer(T, art, p)
    neighbour(T, art, p)
    elder(T, art, p)
    T.lay(im)
    river(im, art, p)
    return im


# ---- the river

# the lamps' columns of light on the water: column, half width, how far down they reach, strength, amber (0) or rose (1)
SHINE = [(7, 2.6, 21, 0.95, 0), (14.5, 1.8, 10, 0.45, 1), (30, 3.2, 27, 1.05, 0), (39, 2.0, 11, 0.45, 1), (48.5, 2.6, 26, 1.0, 1), (56, 1.8, 24, 0.85, 0), (61.5, 1.1, 14, 0.65, 0), (21, 3.0, 12, 0.4, 0)]


def river(im, art, p):
    """Dark water with the lamps doubled in it: long soft columns of amber and rose, broken into level strokes that keep their places; only their strength breathes, a small step at a time."""
    wet = waterline(art)
    on = YY >= np.broadcast_to(wet, (N, N))
    amber, rose = np.zeros((N, N)), np.zeros((N, N))
    row = np.floor(YY / 1.0)
    for i, (x, half, long, s, red) in enumerate(SHINE):
        d = YY - wet[int(x)]
        side = (0.5 + 0.13 * d) * 2 * (_hash(row, 0 * row, 60 + i) - 0.5)
        w = half * (0.75 + 0.05 * d) * (0.7 + 0.7 * _hash(row, 0 * row, 80 + i))
        g = s * np.exp(-np.abs((XX - x - side) / np.maximum(w, 0.4)) ** 2.4) * np.clip(1.1 - d / (long * 1.3), 0, 1) ** 0.65 * (d >= 0)
        g *= np.where(_hash(row, 0 * row, 90 + i) < 0.10 + 0.012 * d, 0.35, 1.0)
        g *= 1 + 0.10 * np.sin(2 * np.pi * (p / BEATS + 0.27 * i + 0.11 * row))
        if red:
            rose += g
        else:
            amber += g
    d = YY - np.broadcast_to(wet, (N, N))
    # the stall itself, upside down and dim, close under the quay
    up = np.clip(np.broadcast_to(wet, (N, N)) - 1 - np.round(d * 1.7).astype(int), 0, N - 1).astype(int)
    src = im[up, np.clip(XX + np.round(1.6 * (vn(XX / 9.0, YY, 1.0, 26) - 0.5) * 2), 0, N - 1).astype(int)]
    lum = src @ np.array([0.299, 0.587, 0.114])
    base = 1.0 + 0.012 * lum * np.where(XX > 48, 0.25, 1) * np.clip(1 - d / 22.0, 0.15, 1) + 0.9 * (vn(XX / 8.0, YY / 1.0, 1.0, 33) - 0.5)
    red = np.clip((src[..., 0] - src[..., 2]) / 90.0, 0, 1)
    base = base + 0.8 * red * np.clip(1 - d / 14.0, 0, 1)
    tot = amber + rose
    step = whole(np.clip(base + 6.8 * np.clip(tot, 0, 1.15), 0.5, 8.4), 4)
    share = np.where(tot > 0.02, rose / np.maximum(tot, 1e-6), 0.4)[..., None]
    share = np.round(share * 4) / 4
    out = colours('jp_river', step) * (1 - share) + colours('jp_riverrose', step) * share
    im[on] = out[on]


# The 240 colours the picture was first fitted to, three numbers each: red, green and blue, two digits each and two more for the part below one, which settles near ties. Held here, so that a change in one place cannot shift a shade anywhere else.
HELD = np.array([int(v, 16) for v in '102A 1CD5 3E7F 1280 0E80 2080 1280 2080 4280 1380 2280 4580 1480 1E80 4B80 1480 2480 4880 17BD 240A 5156 17D1 272E 4B80 1880 1280 2480 1B1F 29E0 4E80 1BE4 29AE 58AE 1C80 8480 9080 1DBE 2C6A 50A9 1E21 3BC2 4621 1F70 2F70 5EE8 1FB4 1791 2827 20C3 2F56 53A9 215B 2AA4 525B 2280 2780 5C80 2380 4380 4B80 23CB 3251 5691 255E 2CA1 555E 2580 2B80 4A80 2583 35DF 66B1 2607 43AD 4043 2686 3480 5883 2780 2C80 6580 2880 1C80 2680 2880 4A80 5080 2966 2EC6 5891 29A5 376D 5B92 2A80 3080 5080 2A80 9E80 A080 2C80 3280 6E80 2C90 3A77 5E88 2E3A 30C5 5C5D 2E80 2080 2880 2E80 4D80 4080 3080 5180 9080 3180 4A80 5780 3253 33BD 5F77 3380 4580 6A80 3480 5A80 9C80 34A4 3C73 5E8C 3667 358E 6272 3672 2680 2F8F 3680 2680 2A80 3680 3980 7680 3780 5680 4080 3780 AB80 A780 3880 5380 5C80 3CA2 3F6E 5E88 3E80 5C80 6280 3F57 36BE 6363 4080 2C80 2E80 4080 5F80 4080 4280 5680 6F80 4280 6380 5E80 4580 3780 3980 4590 4270 5D8A 4680 3080 3080 4880 38AC 6457 4880 6080 8880 4880 6880 3F80 4A80 6680 6680 4D9B 447D 5D9D 4E80 3680 3280 527E 39D6 654E 5280 8080 BA80 5580 7C80 B680 5599 4673 5D8C 5626 7180 6BFC 5680 7380 4280 5880 2580 2E80 5880 5280 6280 5880 6C80 8580 5A80 2E80 3080 5A80 3280 7480 5B55 3A9C 6663 5CE6 494C 474C 5EA0 4967 5C98 5F64 3F9B 63C3 6080 4080 3080 6124 7C4A 70EF 6480 3C80 6780 6480 5A80 6480 6480 7E80 4680 6680 4380 6280 6680 CC80 BC80 668A 4C75 5C87 6857 7CFB 7551 6880 3680 3080 6C80 8680 7480 6E07 3DDA 6825 6E80 4E80 5C80 6E80 8480 9880 6F80 9480 C480 7080 6280 6680 70CB 43C7 6538 7226 8668 78AD 7480 5A80 4C80 7780 3E80 6980 79C9 4620 64DF 7A80 3880 3980 7A80 A480 CD80 7A84 557B 5A84 7B80 8F80 A080 7BA4 88C9 7F28 7BB2 8FE4 7B3A 7C80 4880 9080 7C80 6A80 6880 7E80 5480 4480 8080 4080 6A80 8166 9015 805E 8506 4AF9 6606 8680 2180 3680 8680 4B80 3680 8680 5C7F 5880 8880 5680 9A80 89AD 92C2 85EA 8A80 4580 6C80 8B70 98DD 8454 8B80 7580 6C80 8C80 5F80 4980 8D80 5380 6380 9080 4A80 4380 9157 99D3 8879 9268 9FF4 A880 9380 3780 4680 9380 6480 5680 9453 4ABB 6E27 9480 6380 A380 9480 A680 B080 9580 2680 3680 9580 5680 3980 99F2 A084 8C9A 9A60 5660 6740 9E80 4E80 6F80 9F80 6B80 5480 9FB5 A3E3 8F6D A080 3C80 4680 A080 4E80 5580 A080 7080 AC80 A1F3 A7E6 A780 A480 2B80 3680 A480 6080 3C80 A680 5980 6A80 A780 9280 8480 A880 5380 7180 AB21 AC2B 9549 AB80 5280 5580 AB80 7280 5280 AE07 6370 668F AE80 4080 4680 AF0B BB80 BDF4 B180 6E80 4680 B21C B059 98A3 B280 5880 7380 B380 8280 5A80 B480 3080 3680 B662 BB80 B69D B780 5580 5580 B780 6780 6580 B880 7A80 5080 BB09 B771 9CB9 BB80 C680 C580 BBF0 BB80 B310 BC80 4580 4680 BC80 5C80 7480 BE80 7B80 4F80 BEB5 7C8D 7480 BF80 3A80 3980 C080 AE80 9E80 C0A5 B587 AD80 C180 6B80 6580 C329 BBBF A0A2 C380 5980 5580 C480 8180 4E80 C580 4D80 4880 C680 6180 7680 C780 9180 8480 C780 C880 7480 C980 9880 6880 CA80 8080 7480 CAC5 435D 3C5D CB80 6180 5780 CB80 6E80 6580 CB80 8880 5880 CB80 C29B A433 CF80 5580 4B80 D080 6680 7880 D080 8880 4C82 D280 7480 6780 D280 8380 7480 D380 9580 8480 D480 A880 9480 D580 4C80 3F80 D680 7180 7F80 D680 9280 5480 D680 9A80 4880 D880 8880 7680 D880 9E80 3280 D980 7A80 6980 D9D5 6D2A 5BD5 DA80 C280 9180 DB80 AE80 7A80 DC80 7C80 8680 DC84 9C80 5D82 DD80 B480 6880 DE80 D680 CF80 DEA2 9BA2 8588 DF80 8780 8680 E080 8080 6B80 E080 A280 7080 E080 A980 3980 E115 9015 7904 E280 9F80 AC80 E38D AE86 94EF E780 A380 8880 E880 9480 8D80 E880 AE80 7E80 EA80 6280 4E80 EA80 D680 B080 EE80 AF80 6080 F080 BA80 8C80 F280 A280 9480 F280 BF80 4780 F480 E280 BD80 F680 8280 6480 F880 C680 9A80 FA80 CA80 4E80 FA89 E183 A07A FB80 C980 7280 FC80 C680 6880 FC80 D380 8080 FC80 D880 7180 FE67 D161 7892 FF28 EA28 B2D7 FF80 D080 B480 FF80 F180 C780'.split()]).reshape(-1, 3)


def hold(im):
    """Every pixel in the nearest of the held colours."""
    near = ((im[..., None, :] - HELD // 256 - (HELD % 256 - 127.5) / 256) ** 2).sum(-1).argmin(-1)
    return HELD[near] // 256


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: hold(np.clip(scene(p, art), 0, 255).round()) for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'evening')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('jp_night', i / 10))) for t in TEXT_LIGHT for i in range(0, 60)) >= 4.55
    skies = {'night': [(y, pk.shade('jp_night', s)) for y, s in PLAN[False]['sky'] if y <= 28]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
