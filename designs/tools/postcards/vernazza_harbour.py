"""vernazza-harbour: children jump off the breakwater one after another, and the smallest, from the lowest step, makes the greatest splash; Italy, for 26 May 2028, on a 64x64 LED panel.

The picture. We stand low at the edge of the water inside the tiny harbour of Vernazza, on a warm evening in May. Tall narrow houses in rose, ochre, brick and yellow stand close behind the quay, their shutters green; the sun is on their upper walls, and a slanting line of violet shade climbs from the quay. The deep green water carries them in broken level strokes. On the left the breakwater of honey stone reaches in, with three steps down to the water; on the right two small wooden boats lie on the round stones of the beach, and in the nearer one a grown-up sits, an orange towel ready.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The girl in red jumps as a ball. The smallest, in blue with yellow water wings, walks to the high edge, looks down, bends the knees, and straightens again. The boy with the lime shorts comes up, the smallest gives way, and he runs and leaps with both arms up. The smallest sits down on the edge and looks at the water, then goes down to the lowest step, holds the nose, shuts the eyes and jumps: the least height and the greatest splash. The girl throws up her arms, and the grown-up lifts the towel.

How the loop closes. Whoever has jumped comes up where the splash was, swims to the steps, climbs them in view and stands in line again; the girl walks to the edge and jumps as the smallest comes up the steps. Nobody vanishes and nobody appears; each splash falls back into rings before the next.

Splashes. The stages are drawn by hand, three to a splash, and each is held for 600 ms, so that the white never flashes.

Facts and sources, for shape and habit only. Vernazza has a small harbour with a mole that was built against heavy seas, and a small beach by the square inside it (Wikipedia: Vernazza); the beach is mostly of pebbles, and people of the place dive from the flat rocks beside the harbour (cinqueterre.travel); fishing boats lie by the square under the pastel houses (italian-riviera.com). Departures: the breakwater stands about one metre above the water, far lower than the true mole, so that the jump is a child's; its steps on this side are assumed; the jumping from it is the design's own idea, since the sources tell of the rocks and of the end of the pier; the green shutters are from general knowledge of the coast; the church, the tower and the cliffs are left out, and no house is a particular one.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'vernazza-harbour'
FRAMES, SPEED = 48, 200
META = {"title": "The Little Harbour", "category": "creative",
        "description": "Evening in the tiny harbour of Vernazza: small boats lie on the stones, tall pink and yellow houses stand close behind, and children jump off the breakwater one after another. The smallest takes the lowest step and makes the greatest splash. "
                       "#vernazza #harbour #pixelart"}
# the series' text pair for pale skies and lit walls
TEXT = ('#0A1844', '#4A0C28')

# the ramps this picture uses: 0 shadow to 10 light
pk.register_ramps({
    # ---- new here
    'it_lemonwall': pk.make_ramp(['#54345C', '#A4747C', '#CE9A58', '#F0C658', '#FCE28E', '#FFF6D0']),          # yellow plaster: plum rose shade (0-2), warm yellow (4-5), butter in the sun (7-10)
    'it_harbour': pk.make_ramp(['#072A34', '#0E4A4A', '#1C6E62', '#4A9C7E', '#A2CCA0', '#F6EEC2']),          # deep green harbour water: ink green (0-1), bottle green (2-4), sea green (5-6), pale evening glint (8-10)
    'it_evenblue': pk.make_ramp(['#245C92', '#4E8EB8', '#84B8CA', '#BCD2C6', '#EADFC0', '#FFEFCC']),          # the sky over the roofs opposite a low sun: deep blue green (0), soft blue (2-3), pale (5-6), cream (8-10)
    # ---- from Italy's opener (italy-a), unchanged
    'it_plasterrose': pk.make_ramp(['#4C2E58', '#8C5070', '#C87E80', '#E8A894', '#F8CEB2', '#FFEEDC']),
    'it_plasterbrick': pk.make_ramp(['#3E1E40', '#74344A', '#AE4E44', '#D67A56', '#F2AE84', '#FEDFC0']),
    'it_plastercream': pk.make_ramp(['#5A4A74', '#967E98', '#C8ACA6', '#E6D0B2', '#F8E8C8', '#FFF9EA']),
    'it_seagreen': pk.make_ramp(['#0A2C40', '#14505C', '#2C7E7C', '#66AC98', '#ACD4B4', '#F0F6D6']),
    'it_drystone': pk.make_ramp(['#3A3454', '#645C7C', '#968C98', '#C2B4A8', '#E4D4B8', '#FCF2DA']),
    'it_tile': pk.make_ramp(['#3A1C34', '#6E3440', '#A65440', '#CE7C54', '#EAAA7E', '#FCDCB6']),
    'it_violetshade': pk.make_ramp(['#1E1A40', '#383264', '#5A5088', '#8274A8', '#B0A0C4', '#DED2DE']),
    'it_foam': pk.make_ramp(['#4C6080', '#7C92AA', '#ACBCC8', '#D2DADA', '#ECEEE8', '#FEFCF4']),
    'it_shutter_green': pk.make_ramp(['#0A1C26', '#143830', '#245A44', '#4C8464', '#94B490', '#DEE8CC']),
    'it_glass': pk.make_ramp(['#0E1A34', '#203858', '#406280', '#7298AC', '#B0CACC', '#ECF4EA']),
    'it_paint_red': pk.make_ramp(['#340E2C', '#6E1A32', '#B02E34', '#DE523E', '#F6966E', '#FFDAB8']),
    'it_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
    'it_paint_blue': pk.make_ramp(['#121C4A', '#20407C', '#3A6CAE', '#6C9CC8', '#AACADC', '#ECF2E8']),
    'it_greens': pk.make_ramp(['#0C2428', '#1A4A30', '#388040', '#74B050', '#BCD880', '#F0F8CC']),
    'it_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'it_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'it_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'it_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'it_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'it_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'it_gravel': pk.make_ramp(['#4C4660', '#76687A', '#A28E88', '#C8B09A', '#E6D2B4', '#FCF0D8']),
    'it_orange': pk.make_ramp(['#5A1E24', '#A63E1E', '#E0681C', '#F89028', '#FFBE5C', '#FFECB8']),
    'it_honeystone': pk.make_ramp(['#3E3040', '#6E5250', '#A27C5C', '#CEA66E', '#EACB90', '#FCEEC8']),
    'it_honeywood': pk.make_ramp(['#3A1C22', '#7C3E22', '#C47A30', '#EBAE50', '#FBD68A', '#FFF0C2']),
})
# drawn in quarter steps
FINE = ('it_harbour', 'it_evenblue', 'it_seagreen', 'it_foam')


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


def curve(pts, x):
    """A line through (x, row) points, straight between them (in any order of x)."""
    pts = sorted(pts)
    return np.interp(x, [p[0] for p in pts], [p[1] for p in pts])


def sky_steps(stops, rows):
    """The sky's step at each row, from (row, step) stops."""
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])


# ---- the plan of each version. top: row of the breakwater's edge, on which feet stand; sea: first row of water at its foot; quay: row of the far quay's edge
PLAN = {
    True: dict(top=36, sea=48, quay=31, end=28),
    False: dict(top=46, sea=58, quay=41, end=28),
}
SKY = {True: [(0, 2.4), (5, 5.0), (9, 7.0)], False: [(0, 2.2), (10, 2.6), (18, 3.8), (26, 6.2), (30, 7.2)]}
# the houses, from left to right: first and last column, row of the eaves, plaster, its step in the sun, roof's overhang at the left and right,
# windows (left column, top row, kind). o: open shutters, s: shut, a: a small one
HOUSES = {
    True: [(0, 8, -4, 'it_plasterrose', 5.4, [(2, 1, 'o'), (2, 10, 's')]),
           (9, 19, 4, 'it_lemonwall', 5.8, [(11, 9, 's')]),
           (20, 29, -4, 'it_plasterbrick', 6.0, [(22, 2, 'o'), (23, 11, 'o')]),
           (30, 41, 6, 'it_plasterrose', 6.2, [(35, 10, 'o')]),
           (42, 51, 1, 'it_lemonwall', 6.4, [(44, 5, 'o'), (45, 14, 's')]),
           (52, 63, -4, 'it_plasterrose', 5.6, [(54, 1, 'o'), (60, 8, 'a'), (54, 11, 's')])],
    False: [(0, 7, 5, 'it_plasterrose', 5.0, [(2, 9, 'o'), (2, 18, 's')]),
            (8, 19, 28, 'it_lemonwall', 5.6, []),
            (20, 29, 26, 'it_plasterbrick', 6.0, []),
            (30, 42, 29, 'it_plasterrose', 6.0, []),
            (43, 54, 26, 'it_lemonwall', 6.2, [(47, 30, 's')]),
            (55, 63, 3, 'it_plasterrose', 5.2, [(57, 7, 'o'), (58, 16, 's')])],
}
SHADE = {True: (13.0, .24), False: (27.0, .16)}                               # the hill's shadow on the fronts: its row at column 0, rows more for each column


def at_pose(table, p):
    """The last entry at or before a pose."""
    return table[max(q for q in table if q <= p)]


def thick(a, b, ra, rb):
    """The pixels of a limb from a to b, half widths ra and rb."""
    (x0, y0), (x1, y1) = a, b
    dx, dy = x1 - x0, y1 - y0
    t = np.clip(((XX - x0) * dx + (YY - y0) * dy) / max(dx * dx + dy * dy, 1e-6), 0, 1)
    return np.hypot(XX - x0 - t * dx, YY - y0 - t * dy) <= ra + (rb - ra) * t


def dark(art, x, y):
    """How far a place on the fronts lies in the shade of the hill opposite: 0 to 1, soft over four rows."""
    a, b = SHADE[art]
    return np.clip((y - a - b * x + 2) / 4, 0, 1)


def window(T, art, x, y, kind):
    """A window with green shutters: one row of light on the sill, no bars."""
    d = 1.6 * float(dark(art, x, y + 2))
    if kind == 'a':
        T.put(box(x, y, x + 1, y + 2), 'it_glass', 1.6)
        T.put(box(x, y + 3, x + 1, y + 3), 'it_plastercream', 5.0 - d)
        return
    T.put(box(x, y, x + 4, y + 4), 'it_shutter_green', whole(5.0 - 1.1 * ((YY - y) % 2) - d, 2))
    if kind == 'o':
        T.put(box(x + 1, y, x + 3, y + 4), 'it_glass', 1.4)
        T.put(box(x + 1, y, x + 1, y + 4), 'it_glass', 2.6)
    T.put(box(x, y + 5, x + 4, y + 5), 'it_plastercream', 6.0 - 1.4 * d)


def fronts(T, art):
    foot = PLAN[art]['quay']
    for k, (a, b, eaves, name, v, wins) in enumerate(HOUSES[art]):
        on = box(a, eaves, b, foot - 1)
        n = .7 * (vn(XX / 1.6, YY / 2.2, 2.4, 11 + k) - .5)
        T.put(on, name, whole(v + n - (v - (3.0 if name == 'it_plasterbrick' else 2.4)) * dark(art, XX, YY), 2))
        T.lift(on & (XX == a), -1.2)                                          # each front stands a little apart from the next
        if eaves > 0:
            T.put(box(a, eaves - 2, b, eaves - 1), 'it_tile', whole(6.4 - 1.4 * ((XX - a) % 2) - 1.6 * (YY == eaves - 1), 2))
            T.lift(on & (YY == eaves), -1.8)
        for w in wins:
            window(T, art, *w)


def doors(T, art):
    """What stands at the back of the little square: a low arch, a door, a bench of stone; the quay's edge."""
    q = PLAN[art]['quay']
    if art:
        T.put(box(46, q - 7, 49, q - 1), 'it_shutter_green', whole(3.0 - .8 * (XX == 48), 2))
        T.put(box(46, q - 8, 49, q - 8), 'it_plastercream', 3.6)
    for grow in (1, 0):                                          # a low wide arch, its stone rim first
        arch = box(56 - grow, q - 4 - grow, 62 + grow, q - 1) | box(57 - grow, q - 6 - grow, 61 + grow, q - 5)
        T.put(arch, *(('it_plastercream', 3.2) if grow else ('it_violetshade', whole(1.2 + .8 * (XX < 58), 2))))
    T.put(box(0, q, 63, q), 'it_drystone', 5.6)
    T.put(box(0, q + 1, 63, q + 1), 'it_drystone', 2.4)


def water(T, art, p):
    """Deep green water; the fronts lie in it upside down, broken into level strokes that shift a pixel now and then."""
    P = PLAN[art]
    q = P['quay'] + 2
    on = YY >= q
    T.put(on, 'it_harbour', whole(2.0 + 1.0 * (vn(XX / 5.0, YY / 1.2, 1.0, 5) - .5) - .02 * (YY - q), 4))
    for y in range(q, N):
        t = (y - q) / (N - q)
        slip = (p // 4 + y) % 8 // 4 if y % 2 else 0                          # every other row slides by one pixel and back
        wob = int(round(2.2 * np.sin(y * 1.9) * t)) + slip
        for k, (a, b, eaves, name, v, _) in enumerate(HOUSES[art]):
            m = np.arange(max(0, a + 1 + wob), min(N, b + wob))
            keep = vn(m / 6.0, np.full(len(m), y * 1.0), 1.0, 40 + k) > .22 + .50 * t
            for x in m[keep]:
                if (y + k) % 3 or t < .25:
                    T.dot(x, y, 'it_lemonwall' if k == 2 else name, (3.3 if k in (1, 2, 4) else 3.0) + (.9 if y % 2 else 0) * (1 - t) - 1.0 * t)
    s, e = P['sea'], P['end']
    for y in range(s + 2, min(N, s + 9)):                                     # and before them the breakwater's own
        for x in range(1, e - (y - s) // 2):
            if (y - s) % 2 == 0 and vn(np.array([x / 3.0]), np.array([y * 1.7]), 1.0, 71)[0] > .48 + .04 * (y - s):
                T.dot(x + (p // 4 + y // 2) % 2, y, 'it_honeystone', 4.4 - .22 * (y - s))


def beach_edge(art, y):
    """The first dry column of the stones at a row."""
    q = PLAN[art]['quay']
    return curve([(q, 45), (q + 6, 49), (q + 12, 47), (q + 18, 45), (q + 24, 49), (q + 30, 43), (q + 34, 40)], y)


STONES = ['.ll./lmmd/.dd.', '.lm/lmd/.d.', 'lm./mmd', '.lll./lmmmd/.ddd.', 'lm/dd']


def beach(T, art, p):
    """Round grey and brown stones, larger toward us, wet at the edge; the water laps a pixel up and back."""
    q = PLAN[art]['quay']
    e = np.floor(beach_edge(art, YY))
    on = (YY > q) & (XX >= e)
    T.put(on, 'it_gravel', whole(3.0 + .8 * (vn(XX / 2.0, YY, 1.0, 21) - .5), 2))
    k, y = 0, q + 2
    while y < N + 2:                                                          # stones in uneven ranks, set by hand-drawn shapes
        big = (y - q) > 12
        x = 44 + 2.0 * _hash(y, 1, 3)
        while x < N:
            rows = STONES[[1, 2, 4, 2][k % 4] if not big else [0, 3, 1, 0, 2][k % 5]].split('/')
            h = 1.6 * (_hash(k, 2, 9) - .5)
            name = ('it_gravel', 'it_drystone', 'it_honeystone', 'it_gravel')[k % 4]
            for j, r in enumerate(rows):
                for i, ch in enumerate(r):
                    X, Y = int(x) + i, int(y + 1.4 * _hash(k, 3, 9)) + j
                    if ch != '.' and 0 <= X < N and q < Y < N and on[Y, X]:
                        T.dot(X, Y, name, dict(l=5.8, m=4.8, d=3.8)[ch] + h)
            x += len(rows[0]) + .4 + 1.2 * _hash(k, 4, 9)
            k += 1
        y += 2.4 if not big else 3.3
    T.lift(on & (XX < e + 3), -1.2)
    lap = p // 4 % 4 in (1, 2)
    foam = vn(XX * 0 + 3.5, YY / 2.2, 1.0, 17)
    T.put((YY > q) & (XX == e - 1 - lap), 'it_harbour', whole(np.where(foam > .55, 7.0, np.where(foam > .3, 4.6, 3.0)), 2))
    T.put((YY > q) & (XX < e) & (XX > e - 1 - lap), 'it_harbour', 3.6)


def boat(T, x0, x1, rim, deep, hull, band, inside=True, bow='left', chock=True):
    """A small wooden boat drawn up on the stones, side-on and a little from above: a bow that rises, a round stern, one coloured strake under the rim."""
    t = (XX - x0) / (x1 - x0)
    t = t if bow == 'left' else 1 - t
    ok = (t >= 0) & (t <= 1)
    top = rim - np.round(2.6 * np.clip(1 - t / .45, 0, 1) ** 1.6 + .9 * np.clip((t - .7) / .3, 0, 1))
    low = rim + deep - np.round(deep * 1.05 * np.clip(1 - t / .22, 0, 1) ** 1.5 + 1.6 * np.clip((t - .82) / .18, 0, 1) ** 1.4)
    side = ok & (YY >= top) & (YY <= low)
    if chock:
        T.lift(box(x0 + 3, rim + deep, x1 - 1, rim + deep + 1) & ~side, -2.4)          # its shade on the stones
    if inside:                                                                # the far rim and the boards inside
        far = ok & (t > .16) & (t < .95) & (YY >= top - 2) & (YY < top)
        T.put(far, 'it_honeywood', whole(np.where(YY == top - 2, 6.4, 2.6), 2))
        for u in (.42, .72):
            T.put(far & (np.abs(t - u) * (x1 - x0) < 1.1) & (YY == top - 1), 'it_honeywood', 6.0)
    v = (YY - top) / np.maximum(low - top, 1)
    T.put(side, hull[0], whole(hull[1] - 2.2 * np.clip(v - .35, 0, 1), 2))
    T.put(side & (YY == top + 1), *band)
    T.put(side & (YY == top), 'it_honeywood', 7.0)


def boats(T, art):
    q = PLAN[art]['quay']
    boat(T, 47, 60, q + 6, 4, ('it_cloth_teal', 4.6), ('it_plastercream', 6.6))
    boat(T, 46, 71, q + (23 if art else 17), 6, ('it_paint_blue', 4.8), ('it_plastercream', 7.0))


def breakwater(T, art):
    """The breakwater: big pale blocks, a sunlit top, three steps in front that lead down to the water."""
    P = PLAN[art]
    t, s, e = P['top'], P['sea'], P['end']
    T.put(box(0, t - 3, e, t), 'it_honeystone', whole(7.2 + .8 * (vn(XX / 3.0, YY, 1.0, 8) - .5) - .3 * (YY - t + 3) * 0, 2))
    T.put(box(0, t - 3, e, t - 3), 'it_honeystone', 8.0)
    face = box(0, t + 1, e, s - 1)
    T.put(face, 'it_honeystone', whole(4.0 + .9 * (vn(XX / 4.0, YY / 2.0, 1.0, 9) - .5) - .12 * (YY - t), 2))
    for y, xs in ((t + 1, ()), (t + 5, (22,)), (t + 9, (25,))):
        T.put(face & (YY == y), 'it_honeystone', 2.6)
        for x in xs:
            T.put(face & (XX == x) & (YY > y - 4) & (YY < y), 'it_honeystone', 2.8)
    T.put(box(e, t + 1, e, s - 1), 'it_honeystone', 6.0)
    for k, (a, b) in enumerate(((2, 6), (7, 11), (12, 20))):                  # the steps
        y = t + 3 * (k + 1)
        T.put(box(a, y, b, s - 1), 'it_honeystone', whole(5.2 - .10 * (YY - y), 2))
        T.put(box(a, y, b, y), 'it_honeystone', 8.0)
        T.put(box(b, y + 1, b, min(y + 3, s - 1)), 'it_honeystone', 6.4)
        T.put(box(b + 1, y + 1, b + 1, s - 1) & (YY <= y + 3), 'it_honeystone', 2.8)
    T.put(box(0, s - 1, e, s - 1), 'it_seagreen', 1.4)                        # weed at the waterline
    T.put(box(0, s, e + 1, s), 'it_harbour', .8)
    T.put(box(3, s + 1, e - 2, s + 1), 'it_harbour', 1.2)
# ---- people. Heads look right: h hair, H its light, s skin, S its shade, l lit, e eye, n nose, m mouth, c its corner, r a hair tie
def skin(v):
    return dict(s=('it_skin', v), l=('it_skin', v + .8), S=('it_skin', v - 1.0), n=('it_skin', v + 1.0), m=('it_skin', v - 2.4), d=('it_skin', v - 3.0), e=('it_hair', 0))


HEADS = {
    'girl': ['..hhhh..', '.hhHHhh.', '.hhhhss.', '.hhsses.', 'rhhssssn', 'h..sssm.', 'h..Sss..'],
    'boy': ['..hhhh..', '.hhHhhh.', '.hhhsss.', '.hhsses.', '..Sssssn', '..Ssssm.', '...Ss...'],
    'small': ['..hhH...', '.hhhhHh.', 'hhhhhhh.', 'hhhsses.', '.hSssssn', '...sssm.', '...ss...'],
    'woman': ['..hhhh..', '.hhHhhh.', '.hhhsss.', 'hhhsses.', 'hhSssssn', '.h.sssm.', '...Ss...'],
}
# bodies look right. T t o shirt from shade to light, p P shorts, s S skin, y Y water wings, G g a towel.
# each: the row of the shoulders, the head's column, rows
BODIES = {
    'stand': (0, -1, ['..tto.', '.Tttto', '.Tstto', '.Tstto', '.Tstt.', '..spp.', '..Ppp.', '..S.s.', '..S.s.', '..S.s.', '..SSss']),
    'bend': (0, 0, ['...tto..', '..Tttto.', '.sTttto.', 'ss.ttt..', '...Ppp..', '..PPppp.', '..SS.ss.', '...S.ss.', '..SS.s..', '..SSsss.']),
    'run': (0, 0, ['...tto.s', '..Tttoss', 'sssttts.', 's..ttt..', '...Ppp..', '..PPpps.', '.SS..sss', 'SS....s.', 'S.....ss']),
    'tuck': (0, 0, ['..Ttto....', '.TtttoSSs.', '.TtttSSsss', '.TtlllllSs', '.TttdddSss', '.PPppp.Sss', '..PPpssSs.', '.......SS.', '.......sss']),
    'vee': (6, 2, ['s..........s', 's..........s', 'ss........ss', '.s........s.', '.ss......ss.', '..ss....ss..', '...sTttos...', '....Tttt....', '....Tttt....', '....PPpp....', '...PPpppss..', '..SS...sss..', '.SS.....s...', '.S......ss..']),
    'climb': (0, -1, ['..tto...', '.Tttto..', '.Tstttss', '.Tsstts.', '..Ptt...', '..Pppp..', '..PPppss', '..SS..ss', '..S...s.', '..S...ss', '..SS....']),
    'walk': (0, -1, ['..tto..', '.Tttto.', '.Tstto.', '.sstto.', '.s.tt..', '..Ppp..', '..PPpp.', '.SS..s.', '.S...s.', 'SS...s.', 'S....ss']),
    'cheer': (5, 2, ['s..........s', 'ss........ss', '.s........s.', '.ss......ss.', '..ss....ss..', '...sttoos...', '....Ttto....', '....Ttto....', '....Ttto....', '....Ttt.....', '....spp.....', '....Ppp.....', '....S.s.....', '....S.s.....', '....S.s.....', '....SSss....']),
    # the smallest
    'sstand': (0, -1, ['.Ttto.', '.Tyyo.', '.TsYt.', '.PsPp.', '.PPpp.', '..S.s.', '..S.s.', '..SSss']),
    'sbend': (0, 0, ['..Ttto.', '.yyTto.', 'sYTttt.', 's.PPpp.', '..PPppp', '..SS.ss', '..SSsss']),
    'swalk': (0, -1, ['.Ttto..', '.Tyyo..', '.TsYt..', '.PsPp..', '.PPppp.', '.SS.ss.', 'SS...s.', 'S....ss']),
    'sclimb': (0, -1, ['.Ttto..', '.Tyyoss', '.TtYss.', '.PPpp..', '.PPppss', '.SS..s.', '.S...ss', '.SS....']),
    'snose': (0, -1, ['.Ttto..', '.Ttyys.', '.TttYss', '.PPpp..', '.PPpp..', '..S.s..', '..S.s..', '..SSss.']),
    'snosebend': (0, 0, ['..Ttto..', '..Ttyys.', '..TttYss', '..PPpp..', '..PPppp.', '..SS.ss.', '..SSsss.']),
    'ssit': (0, -1, ['.Ttto..', '.Tyyo..', '.TsYtp.', '.PPpppp', '....S.s', '....S.s', '....SSs']),
    'stuck': (0, 0, ['..Ttto..', '..Ttyyss', '..TttYss', '..PPpppS', '..PPppSs', '....SSss']),
    'scheer': (4, 1, ['s......s', 's......s', 'yy....yy', '.YY..YY.', '..Tttoy.', '..Tttt..', '..Tttt..', '..PPpp..', '..PPpp..', '...S.s..', '...S.s..', '...SSss.']),
    # the grown-up, sitting on a boat's rim with a towel
    'sit': (0, -1, ['..tto...', '.Tttto..', '.Tstto..', '.Tstto..', '.TsstsGg', '.PPsssGg', '.PPPpppg', '....PPpp', '......pp', '......sS', '......ss']),
    'hold': (0, -1, ['..tto...', '.TtttssG', '.TtttsGg', '.Tttt.Gg', '.Tttt.Gg', '.PPpppgg', '.PPPpppg', '....PPpp', '......pp', '......sS', '......ss']),
}
KID = dict(
    girl=('girl', dict(skin(6.6), h=('it_hair', 1.0), H=('it_hair', 3.0), r=('it_paint_yellow', 6.4), t=('it_paint_red', 5.0), T=('it_paint_red', 3.4), o=('it_paint_red', 6.4), p=('it_paint_red', 4.6), P=('it_paint_red', 3.0))),
    boy=('boy', dict(skin(3.2), h=('it_hair', .2), H=('it_hair', 2.0), t=('it_cloth_plum', 6.8), T=('it_cloth_plum', 5.0), o=('it_cloth_plum', 8.0), p=('it_greens', 7.2), P=('it_greens', 5.4))),
    small=('small', dict(skin(7.8), h=('it_honeywood', 4.4), H=('it_honeywood', 6.4), t=('it_paint_blue', 4.4), T=('it_paint_blue', 3.0), o=('it_paint_blue', 5.6), p=('it_paint_blue', 3.6), P=('it_paint_blue', 2.4), y=('it_paint_yellow', 7.4), Y=('it_paint_yellow', 5.4))),
    woman=('woman', dict(skin(5.6), h=('it_hair', 3.4), H=('it_hair', 5.0), t=('it_cloth_white', 7.0), T=('it_cloth_white', 4.4), o=('it_cloth_white', 8.4), p=('it_denim', 4.4), P=('it_denim', 3.0), G=('it_orange', 6.4), g=('it_orange', 4.6))),
)
KID['small'][1]['m'] = ('it_skin', 5.0)


def person(T, who, pose, x, foot, left=False, eye='on', mouth='shut', below=None):
    """Somebody with the middle of the shoulders at column x and the feet on row foot. eye: on, shut, down, up; mouth: shut, open; below: first row hidden by the water."""
    name, ink = KID[who]
    at, hx, body = BODIES[pose]
    face = [list(r) for r in HEADS[name]]
    if eye == 'shut':
        face[3][face[3].index('e')] = 'd'
    elif eye in ('down', 'up'):
        i = face[3].index('e')
        face[3][i] = 's'
        face[4 if eye == 'down' else 2][i] = 'e'
    if mouth == 'open':
        face[5][5] = 'm'
    if pose in ('snose', 'snosebend', 'stuck'):                               # fingers on the nose, the forearm below them
        face[4][7], face[5][5:8], face[6][5:8] = 'S', ['s', 'S', 's'], ['.', 'S', 's']
    mid = {'girl': 3, 'boy': 3, 'small': 3, 'woman': 3}[name] + hx + 1
    c = lambda q: x - (q - mid) if left else x + (q - mid)
    top = foot - len(body) + 1
    for rows, x0, y0 in ((body, 0, top), (face, hx, top + at - 7)):
        for j, r in enumerate(rows):
            for i, ch in enumerate(r):
                if ch in ink and (below is None or y0 + j < below):
                    T.dot(c(x0 + i), y0 + j, *ink[ch])


def swimmer(T, who, x, sea, stroke, left=True, mood='shut'):
    """Head and shoulders of somebody who swims; stroke 0: an arm reaches forward, 1: both under; 2: treading water, an arm up."""
    name, ink = KID[who]
    d = -1 if left else 1
    face = [list(r) for r in HEADS[name]]
    if mood == 'open':
        face[5][5] = 'm'
    for j, r in enumerate(face[:6]):
        for i, ch in enumerate(r):
            if ch in ink:
                T.dot(x + d * (i - 3), sea - 5 + j, *ink[ch])
    s, t, w = ink['s'], ink['t'], ('it_harbour', 8.4)
    back = [(-1, 1, t), (0, 1, t), (1, 1, t), (2, 1, ink['o']), (-2, 1, t)]
    if stroke in (0, 1):
        back += [(-3, 1, t), (-4, 1, ink['T']), (-5, 1, w), (-7, 1, w)]
    arm = {0: [(3, 1, s), (4, 0, s), (5, 0, s), (6, 0, s), (7, 1, w), (6, 1, w), (5, 1, w)], 1: [(3, 1, s), (4, 1, s), (5, 1, w), (6, 1, w)],
           2: [(3, 1, s), (4, 0, s), (5, -1, s), (6, -2, s), (6, -3, s), (-3, 1, s), (-4, 1, w), (4, 1, w)], 3: [(3, 1, s), (4, 1, s), (-3, 1, s), (5, 1, w), (-4, 1, w)]}[stroke]
    for i, j, c in back + arm:
        T.dot(x + d * i, sea + j, *c)
    for i in range(-3, 4):
        T.dot(x + d * i, sea + 2, 'it_harbour', 1.0)
# ---- the splashes, drawn stage by stage, each held for a beat. w white, f its shade, d water thrown up
SPLASH = {
    'mid': ['......w......../..w...w....w.../..w..wf....w.../..fw.wf..wwf.w./.w.fwffw.wf..w./.wwffdfwwffwwf./.fwfddddddfwff./..wffddddffww..',
            '.....w...w...../..w......w...w./.........f...../.w..f..w......./....f..f..f..w./..w.wf.fd.f.w../.wffwddfddwffw./..wffddddffww..',
            '.............../.............../.............../.............../....w......w.../.............../...f..w..f...../..wwffwwffwww..'],
    'great': ['...........w........./.....w.....w....w..../.....w....ww....w..../..w..wf...wf...fw..../..w...f...wf..wwf..w./..fw..fw.wff..wf..w../...f..wf.wfd.wwf.wf../.w.fw.wffwfdwwfd.wf.w/.ww.fwwfdffdwffdwwf.w/..wfffwfddfdffddwffw./..fwffddddddddddffwf./...wwffddddddddffww..',
              '.......w......w....../...w.......w......w../...........f........./.w....f......f...w.../.....w.f..w...f......w/..w....f......f...w.../...f.....ff.....f...../.w.f..w..fd..w..f..w./...fw.f.wfd.fw.ff.w../..wfffwfddfdffddwff.../..fwffddddddddddffwf./...wwffddddddddffww..',
              '...................../...................../...................../...................../...w.........w......../.........w........w.../...................../......f........f....../..w......f........w.../....f..w....f..w....../..wf.ffwwf.ffwwf.fw../...wwffddwwddffwww....']}
FOAM = dict(w=('it_foam', 8.6), f=('it_foam', 6.4), d=('it_harbour', 7.4))


def splash(T, kind, x, sea, stage):
    if stage > 2:
        return
    rows = [r for r in SPLASH[kind][stage].split('/')]
    T.sprite(rows, x - len(rows[0]) // 2, sea + 2, FOAM)


def rings(T, x, sea, age, reach):
    """Two rings on the water that widen and fade."""
    a = reach + 1.6 * age
    b = 1.2 + .5 * age
    for i in range(-int(a), int(a) + 1):
        if abs(i) > .9 * a or _hash(i + 40.0, 3.0, 5) < .16 * age:
            continue
        for side in (-1, 1):
            r, c = int(round(sea + 1 + side * b * np.sqrt(1 - (i / a) ** 2))), int(x + i)
            if 0 <= c < N and 0 <= r < N and T.names[T.name[r, c]] == 'it_harbour':
                T.dot(c, r, 'it_harbour', 5.4 - .8 * age)


# ---- the tale by pose. On stone: (pose, column, rows above the breakwater's edge, looks left, eye, mouth); in the water: (stroke, column, looks left, mouth); None: under water
GIRL = {0: ('tuck', 33, 5, 0, 'on', 'open'), 1: ('tuck', 35, -4, 0, 'shut', 'shut'), 2: None, 6: (2, 37, 1, 'open'), 7: (0, 32, 1, 'shut'), 8: (1, 26, 1, 'shut'), 9: ('climb', 17, -9, 1, 'on', 'shut'), 10: ('climb', 9, -6, 1, 'on', 'shut'),
        11: ('climb', 5, -3, 1, 'on', 'shut'), 12: ('stand', 5, 0, 0, 'on', 'shut'), 18: ('walk', 8, 0, 0, 'on', 'shut'), 19: ('stand', 9, 0, 0, 'on', 'shut'), 21: ('stand', 9, 0, 0, 'on', 'open'), 25: ('cheer', 9, 0, 0, 'on', 'open'),
        28: ('stand', 9, 0, 0, 'on', 'open'), 29: ('walk', 17, 0, 0, 'on', 'shut'), 30: ('bend', 25, 0, 0, 'on', 'shut'), 31: ('run', 29, 3, 0, 'on', 'open')}
BOY = {0: (1, 25, 1, 'shut'), 2: (0, 21, 1, 'shut'), 5: ('climb', 17, -9, 1, 'on', 'shut'), 7: ('climb', 9, -6, 1, 'on', 'shut'), 8: ('climb', 5, -3, 1, 'on', 'shut'), 9: ('stand', 5, 1, 0, 'on', 'shut'), 10: ('walk', 15, 1, 0, 'on', 'shut'),
       11: ('stand', 14, 1, 0, 'on', 'shut'), 13: ('run', 28, 2, 0, 'on', 'open'), 14: ('vee', 33, 5, 0, 'on', 'open'), 15: ('vee', 35, -4, 0, 'on', 'open'), 16: None,
       20: (3, 38, 1, 'open'), 22: (2, 39, 1, 'open'), 24: (3, 40, 1, 'open'), 27: (2, 39, 1, 'open'), 30: (0, 33, 1, 'shut'), 31: (1, 29, 1, 'shut')}
SMALL = {0: ('sclimb', 9, -6, 1, 'on', 'open'), 1: ('sclimb', 5, -3, 1, 'on', 'shut'), 3: ('swalk', 14, 0, 0, 'on', 'shut'), 4: ('swalk', 24, 0, 0, 'on', 'shut'), 7: ('sstand', 25, 0, 0, 'down', 'shut'),
         9: ('sbend', 25, 0, 0, 'down', 'shut'), 11: ('sstand', 25, 0, 1, 'on', 'shut'), 12: ('swalk', 21, 0, 1, 'on', 'shut'), 13: ('sstand', 21, 0, 0, 'on', 'shut'), 15: ('sstand', 21, 0, 0, 'on', 'open'),
         17: ('ssit', 21, -3, 0, 'on', 'shut'), 18: ('ssit', 21, -3, 0, 'down', 'shut'), 19: ('sstand', 18, -9, 0, 'on', 'shut'), 20: ('snose', 18, -9, 0, 'on', 'shut'), 21: ('snosebend', 18, -9, 0, 'shut', 'shut'),
         22: ('stuck', 23, -4, 0, 'shut', 'shut'), 23: ('stuck', 26, -10, 0, 'shut', 'shut'), 24: None, 29: (2, 25, 1, 'open'), 30: (0, 21, 1, 'shut'), 31: ('sclimb', 17, -9, 1, 'on', 'open')}
WOMAN = {0: ('sit', 'on', 'shut'), 20: ('sit', 'up', 'shut'), 24: ('hold', 'on', 'open'), 30: ('sit', 'on', 'shut')}
FALLS = (('mid', 36, 2), ('mid', 36, 16), ('great', 25, 24))                  # which splash, its column, the pose it begins


def kid(T, art, who, now):
    P = PLAN[art]
    if now is None:
        return
    if len(now) == 4:
        stroke, x, left, mouth = now
        swimmer(T, who, x, P['sea'] + 2, stroke, bool(left), mouth)
    else:
        pose, x, up, left, eye, mouth = now
        if up > 1 and not art:                                                # under the clock nobody flies higher than row 28
            up = min(up, {'vee': 0, 'tuck': 1}.get(pose, up))
        person(T, who, pose, x, P['top'] - up, bool(left), eye, mouth, below=P['sea'] + 3 if up < -9 or pose in ('tuck', 'vee', 'stuck') else None)


def scene(p, art):
    p %= BEATS
    P = PLAN[art]
    im = np.zeros((N, N, 3))
    T = Tones()
    T.put(YY >= 0, 'it_evenblue', sky_steps(SKY[art], YY))
    fronts(T, art)
    doors(T, art)
    water(T, art, p)
    for kind, x, at in FALLS:
        age = (p - at) % BEATS // 2
        if age < 6:
            rings(T, x, P['sea'] + 2, age, 9 if kind == 'great' else 6)
    beach(T, art, p)
    boats(T, art)
    pose, eye, mouth = at_pose(WOMAN, p)
    person(T, 'woman', pose, 58, P['quay'] + (28 if art else 22), True, eye, mouth)
    breakwater(T, art)
    now = [(who, at_pose(t, p)) for who, t in (('boy', BOY), ('girl', GIRL), ('small', SMALL))]
    wet = lambda q: q is not None and len(q) == 4
    high = lambda q: q is not None and len(q) == 6 and q[2] >= 0
    for part in (high, lambda q: q is not None and len(q) == 6 and q[2] < 0, wet):
        for who, q in now:
            if part(q):
                kid(T, art, who, q)
    for kind, x, at in FALLS:
        splash(T, kind, x, P['sea'] + 2, (p - at) % BEATS // 2)
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the little harbour')


if __name__ == '__main__':
    skies = {'evening': [(y, pk.shade('it_evenblue', s)) for y, s in SKY[False] if y < 26]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
