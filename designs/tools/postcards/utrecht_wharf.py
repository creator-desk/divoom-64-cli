"""utrecht-wharf: cafe tables stand on the old wharf at water level in Utrecht, a storey below the street; a paper plane thrown from the railing misses the table, is caught in a passing canoe and comes back by way of the wharf; the Netherlands, for 30 April 2028, on a 64x64 LED panel.

The picture. The first warm evening of the year, dusk just begun. A cut across a sunken canal, in three levels. Above is the street, with a railing, trees in fresh leaf and a child against the evening sky. Under its coping stands the brick quay wall with two cellar doors, one narrow and one wide, warm inside: the wide one has a shelf, a lamp and a counter. On the wharf in front of them stand two cafe tables; two people sit at the first and one at the second. Under the stone edge lies dark water, where the doors come back as a few broken strokes, and a green canoe with two paddlers passes from right to left.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The child behind the railing reaches out over it and throws a paper plane down to the parent at the table. The parent's hand goes up, but the plane sails past, over the other guest and out over the water. In the canoe that is just coming in, the bow paddler lets the paddle trail, puts up a hand and has it. The parent's hand goes up again, the plane is passed on from the canoe to the wharf, and from the wharf it goes up to the railing, where the child reaches down over the rail and takes it by the fold. The child lifts it a little and looks at it. Everybody goes on with their evening: the canoe paddles out, the guest at the second table drinks, and the child takes aim once more.

How the loop closes. The plane ends where it began, in the child's hand, and was handed on by a visible hand at every level. The canoe comes in at the right and goes out at the left with both people, cut only by the frame; the next round brings the next canoe. The strokes of light move aside for a hull and return behind it. Frame 0 shows the catch.

The face. The same wharf and water, with the street eight rows lower and the wall lowered from 25 rows to 17. The clock and the date stand on the plain evening sky with the light text pair: the sky is what tells the first warm evening, and a wall of brick behind the clock would have pushed the street out of the picture. Trees and child keep to the sides. Nothing changes at columns 10-54 above row 28; there the plane dives along the wall and rises at the edge.

Facts, each from a page or report that was read. The city's heritage department, English brochure on the wharves: about 4100 m of wharves with a total area of 14,500 m2, which makes a mean width of 3.5 m; iron railings replaced the parapets at street level; cellar fronts have a door and some window openings. An engineering study of the wharf cellars for the city: the wharves lie at about 1.0 m above the Dutch ordnance level; three vaults measured 5.05 to 7.26 m wide. The city's archaeology reports: one wharf at 1.10 m, the water at 0.6 m, and the street called Oudkerkhof between 4.75 and 5.75 m above the same level. So the wharf lies about half a metre above the water and the street about 4 m above the wharf. The city's report on the trees along the canals: they stand at street level, mostly 1 to 1.5 m from the wall, limes and elms among them. A site on vaulted cellars: 3 m of height under the crown occurs. Paddle Canada's manual: one hand over the top grip, between chin and forehead, the other on the shaft, the blade fully in the water. A furniture shop's page: a bistro table of 60 cm across and 71 cm high. A paddling site: touring paddles of 52 to 60 inches, 1.32 to 1.52 m. The Wikipedia article on canoes: 5.2 m is a popular length for touring.

Sizes. On the wharf about 10.8 px to the metre by the seated people, who are 14 rows. The table is 7 px across and 7 rows high, 0.65 m each way. On the art version the quay wall takes 25 rows between the coping and the wharf's paving, 2.3 m, and the wide door 11 px by 17 rows, 1.0 by 1.6 m. The canoe is nearer: 44 px long and 5 rows high at the ends, the paddle 13 px.

Where it departs from them. The wall is about three fifths of its height on the art version and two fifths on the face, and the doors are too low to walk through upright: at one scale the wall alone would take 43 rows. The canoe is short: 44 px are 4.1 m at the scale of the wharf, where 5.2 m would take 56, nearly the whole panel; the paddle is 1.2 m by the same measure. All heads are about twice life. The paper plane is 8 px long and 3 high, two to three times life, because it carries the story and has to read as a folded dart. The railing is low for the same reason as the wall. The cathedral tower is left out: the two levels are the subject.

New for the series here: `railing`, `arch`, `lights` (reflections that give way to a passing hull), `sitter`, `table`, `plane` with `FOLD` (one dart of 8 px: level, nose down, nose up) and `hold`, which closes the fingers over its fold, `paddler` with `STROKE` (one paddle of one length, both hands, four poses).
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'utrecht-wharf'
FRAMES, SPEED = 48, 200
META = {"title": "Down by the Water", "category": "creative",
        "description": "In Utrecht the canal has two streets, one at the water and one a storey above it. On the first warm evening of the year the cellar doors glow and the tables are out on the old wharf. A child up at the railing throws a paper plane down to the table. It sails past, out over the water, and somebody in a passing canoe has a hand to spare. "
                       "#utrecht #netherlands #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'nl_quaybrick': pk.make_ramp(['#1A1220', '#38222C', '#64383A', '#9A5E50', '#CE9A7C', '#F4DEC2']),
    'nl_hardstone': pk.make_ramp(['#222A3E', '#465068', '#727E8E', '#A4AEB0', '#D6D8CC', '#FAF6E6']),
    'nl_vermilion': pk.make_ramp(['#460C2C', '#9A2432', '#E64A30', '#FF7A58', '#FFB69C', '#FFE8DC']),
    'nl_elmgreen': pk.make_ramp(['#0E2C2E', '#275838', '#568A38', '#96BE48', '#CEE286', '#F6FAD4']),
    'nl_elmbark': pk.make_ramp(['#1A1826', '#38323E', '#625A58', '#94897A', '#C8BCA0', '#F0E8CC']),
    'nl_nightblue': pk.make_ramp(['#0A1028', '#162650', '#28467E', '#4C76AE', '#96B4D2', '#E6EEF0']),
    'nl_hullwhite': pk.make_ramp(['#3E4468', '#707898', '#A6ACB8', '#D8D6CC', '#F6F0DE', '#FFFDF2']),
    'nl_skinrose': pk.make_ramp(['#361A30', '#70403E', '#AC6C5E', '#DC9E8A', '#F8CDB8', '#FFF0E2']),
    'nl_skindeep': pk.make_ramp(['#1C0E22', '#42222E', '#6E3E38', '#A0654E', '#D29C7A', '#F8DABC']),
    'nl_tulipyellow': pk.make_ramp(['#4A3A12', '#947214', '#E0B41A', '#FFDC38', '#FFEE92', '#FFFBE0']),
    'nl_tulippink': pk.make_ramp(['#34104A', '#7A2470', '#C44494', '#F07EB4', '#FCB8D2', '#FFECEE']),
    'nl_firstwarm': pk.make_ramp(['#2E3E78', '#5E649C', '#A084AC', '#E0A6A0', '#FFD29A', '#FFF2CE']),
    'nl_cellarglow': pk.make_ramp(['#2A1420', '#64301E', '#AE6220', '#EA9E38', '#FFD47E', '#FFF6D4']),
    'nl_clinker': pk.make_ramp(['#301A2C', '#643A3A', '#9A5E4C', '#C48C6E', '#E6C0A0', '#FCEEDA']),
    'nl_slatewater': pk.make_ramp(['#101C36', '#24405E', '#466C88', '#7C9CAE', '#BCCED2', '#F2F6EE']),
    # ---- carried over through Mississippi's opener from earlier series, colours unchanged
    'nl_haywood': pk.make_ramp(['#241C2E', '#483A46', '#766260', '#A28C7C', '#CEB89A', '#F6E4C0']),
    'nl_varnish': pk.make_ramp(['#2E1626', '#6A3226', '#AE622C', '#DC9640', '#F6CC7C', '#FFF2CC']),
    'nl_paint_green': pk.make_ramp(['#0E2430', '#1A4A3E', '#32744E', '#649E62', '#AACA8C', '#EAF2CE']),
    'nl_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'nl_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'nl_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'nl_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'nl_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'nl_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
})
# drawn in quarter steps
FINE = ()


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


# ---- the plan of each version

# rows. kerb: the coping at the edge of the street; rail: rows of the railing over it; child: the child's column; sky: (row, step)
PLAN = {True: dict(kerb=19, rail=4, child=3, sky=[(0, 0.6), (6, 1.6), (12, 3.6), (18, 6.4)]),
        False: dict(kerb=27, rail=3, child=2, sky=[(0, 0.0), (12, 0.4), (23, 1.2), (24, 3.6), (26, 6.2)])}
S = 44                                                                        # the soles of those who sit on the wharf
EDGE = 45                                                                     # the stone edge; the water begins under it
W = 61                                                                        # the waterline of the canoe


def at_pose(table, p):
    return table[max(q for q in table if q <= p)]


def stack(T, B, dx=0, dy=0):
    """Lay the painted pixels of B over T, moved by whole pixels, keeping ramp and step."""
    on = B.step >= 0
    m = shifted(on, dx, dy)
    for i, n in enumerate(B.names):
        k = shifted(on & (B.name == i), dx, dy)
        if k.any():
            T.put(k, n, np.where(m, np.roll(B.step, (dy, dx), (0, 1)), 0))


def along(a, b, r):
    """The pixels within r of the line from a to b."""
    ax, ay = a
    dx, dy = b[0] - ax, b[1] - ay
    t = np.clip(((XX + .5 - ax) * dx + (YY + .5 - ay) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
    return np.hypot(XX + .5 - ax - t * dx, YY + .5 - ay - t * dy) <= r


def elbow(a, b, bone, side=1):
    """The elbow of an arm of two equal bones between shoulder and hand; the build stops when the hand is out of reach."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    far = max(np.hypot(dx, dy), .1)
    assert far <= 2 * bone + .05, ('out of reach', a, b, round(float(far), 1))
    out = side * np.sqrt(max(bone ** 2 - far ** 2 / 4, 0)) / far
    return (a[0] + b[0]) / 2 - dy * out, (a[1] + b[1]) / 2 + dx * out


# ---- the two levels
def crown(T, puffs, seed, dim=0.0):
    """Young leaves at dusk: round puffs, warm at the rim toward the light, ragged, with holes of sky."""
    for x, y, a, b in puffs:
        d = np.hypot((XX + .5 - x) / a, (YY + .5 - y) / b)
        on = d < 1 - .5 * vn(XX / 1.5, YY / 1.5, 1.0, seed)
        T.put(on, 'nl_elmgreen', whole(np.clip(3.6 - dim + 1.2 * (YY + .5 - y) / b + 2.2 * (vn(XX / 1.7, YY / 1.4, 1.0, seed + 3) - .5), 1.6, 5.6), 2))


def trunk(T, x, top, foot, wide, fork=0):
    """A trunk that thickens at the foot; fork: the row where a limb leaves it, to the left when negative."""
    on = (YY >= top) & (YY <= foot) & (np.abs(XX - x) <= wide / 2 + .8 * (YY >= foot - 1))
    if fork:
        on |= along((x + .5, abs(fork)), (x + .5 + 5 * np.sign(fork), abs(fork) - 6), .8)
    T.put(on, 'nl_elmbark', whole(3.6 + .7 * (XX > x) - .7 * (XX < x) - .4 * (np.mod(YY, 5) == 2), 2))


def street(T, art):
    """The upper level: evening sky, trees, the railing and the coping of the quay wall."""
    P = PLAN[art]
    k = P['kerb']
    T.put(YY < k, 'nl_firstwarm', whole(sky_steps(P['sky'], YY), 4))
    if art:
        trunk(T, 33, 4, k - 1, 2.6, -10)
        trunk(T, 53, 3, k - 1, 3.2, 12)
        crown(T, ((0, 1, 9, 5), (30, 0, 9, 5), (38, 3, 6, 4), (23, 1, 5, 3)), 5)
        crown(T, ((50, 1, 9, 6), (60, 3, 8, 6), (44, 3, 5, 3)), 9)
    else:
        trunk(T, 61, 6, k - 1, 2.6)
        crown(T, ((1, 0, 8, 6),), 5)
        crown(T, ((62, 4, 7, 9), (60, 0, 8, 5)), 9)
        T.put(box(57, 9, 57, 9), 'nl_firstwarm', .5)
    T.put(YY == k, 'nl_hardstone', whole(4.6 - .8 * (np.mod(XX, 9) == 4), 2))
    T.put(YY == k + 1, 'nl_hardstone', 2.4)


def railing(T, art, on=True):
    k = PLAN[art]['kerb']
    top = k - PLAN[art]['rail']
    for x in (0, 11, 25, 42, 58) if art else (11, 27, 44, 57):
        T.put(box(x, top, x, k - 1) & on, 'nl_nightblue', 1.4)
    T.put((YY == top) & on, 'nl_nightblue', 2.4)


DOORS = {'table': (14, 19, 32), 'wide': (33, 43, 31)}                          # first and last column and the crown's row


def arch(x0, x1, top):
    """A low round-headed opening."""
    mid, half = (x0 + x1 + 1) / 2, (x1 - x0 + 1) / 2
    rise = half * .62
    return (XX >= x0) & (XX <= x1) & (YY < S - 2) & ((YY + .5 - top - rise >= 0) | (((XX + .5 - mid) / half) ** 2 + ((YY + .5 - top - rise) / rise) ** 2 <= 1))


def wall(T, art):
    k = PLAN[art]['kerb'] + 2
    row = np.mod(YY, 2) == 0
    on = (YY >= k) & (YY < S - 2)
    T.put(on, 'nl_quaybrick', whole(3.0 - .4 * row + .7 * (_hash(np.floor((XX + 2 * row) / 4), YY, 4) - .5), 2))
    up = 6 if art else 0                                                    # on the face the wall is low and so are its doors
    for name, (x0, x1, top) in DOORS.items():
        top -= up
        ring, on = arch(x0 - 1, x1 + 1, top - 1), arch(x0, x1, top)
        T.put(ring & ~on, 'nl_quaybrick', 4.6)
        mid = (x0 + x1 + 1) / 2
        lamp = top + 4.5
        glow = 7.0 - .32 * np.hypot((XX + .5 - mid - (1 if name == 'wide' else 0)), 1.1 * (YY + .5 - lamp))
        T.put(on, 'nl_cellarglow', whole(np.clip(glow, 3.6, 7.4), 2))
        if name == 'wide':
            y = top + 7
            T.put(on & box(x0, y, x0 + 4, y), 'nl_cellarglow', 2.6)             # a shelf, with bowls and jars
            for x, h, n, s in ((x0, 2, 'nl_cloth_teal', 3.4), (x0 + 2, 1, 'nl_paint_cream', 7), (x0 + 4, 2, 'nl_vermilion', 3)):
                T.put(on & box(x, y - h, x, y - 1), n, s)
            T.put(on & box(x0 + 6, S - 7, x1, S - 3), 'nl_varnish', 2.6)          # the counter
            T.put(on & box(x0 + 6, S - 7, x1, S - 7), 'nl_varnish', 5.0)
            T.put(box(x0 + 6, top + 2, x0 + 8, top + 2), 'nl_cellarglow', 3.4)   # the lamp: a shade and the light under it
            T.put(box(x0 + 6, top + 3, x0 + 8, top + 3), 'nl_cellarglow', 9.4)


def wharf(T, art):
    T.put(box(0, S - 2, 63, S), 'nl_clinker', whole(2.6 + .5 * (_hash(np.floor((XX + 2 * YY) / 3), YY, 8) - .5), 2))
    for x0, x1, top in DOORS.values():                                        # the light of the doors on the paving
        for j in range(3):
            T.put(box(x0 - j, S - 2 + j, x1 + j, S - 2 + j), 'nl_clinker', 5.0 - .7 * j)
    T.put(YY == EDGE, 'nl_hardstone', whole(3.0 - .8 * (np.mod(XX, 11) == 6), 2))
    T.put(YY == EDGE + 1, 'nl_hardstone', .6)


def water(T, art):
    on = YY > EDGE + 1
    T.put(on, 'nl_slatewater', whole(1.1 + .9 * (vn(XX / 8.0, YY * 1.2, 1.0, 32) - .5), 2))
    T.put(on & (vn(XX / 6.0, YY * 1.7, 1.0, 37) > .7), 'nl_slatewater', 2.0)


STROKES = ((0, 1, 6, 5.0), (0, 2, 3, 4.6), (1, 4, 5, 4.4), (-1, 5, 3, 4.0), (0, 8, 4, 3.8), (1, 12, 3, 3.2))       # broken light under a door: aside, down, width, step


def lights(T, art, p):
    """The doors in the water: level strokes that slowly shift; where the canoe passes the water is broken and dark."""
    tip = TIP[p]
    clear = (XX > tip - 6) & (XX < tip + LONG + 3)
    for i, (x0, x1, top) in enumerate(DOORS.values()):
        shown = []
        for j, (dx, d, wide, s) in enumerate(STROKES):
            wide += 2 * i
            dx += at_pose({0: 0, 8: 1, 16: 0, 24: -1}, (p + 5 * j + 9 * i) % BEATS)
            a = int(round((x0 + x1 + 1 - wide) / 2)) + dx
            stroke = box(a, EDGE + 1 + d, a + wide - 1, EDGE + 1 + d)
            if not (stroke & clear).any():
                shown.append((stroke, s))
        for stroke, s in shown if len(shown) > 2 else ():                     # never one lost stroke
            T.put(stroke, 'nl_cellarglow', s)


# ---- people. Letters: h hair, H lit hair, s skin, n nose, m mouth, e eye
def ink(skin, hair, ramp='nl_skin', locks='nl_hair', **more):
    return dict(h=(locks, hair), H=(locks, hair + .8), s=(ramp, skin), n=(ramp, skin + .7), m=(ramp, skin - .9), e=('nl_hair', 0), **more)


# far heads, six rows, and near ones, seven; all look right
CROP = ['.hhhh.',
        'hhHHhh',
        'hhsses',
        'hssssn',
        '.ssmm.',
        '.ssss.']
GREY = ['.hhhh.',
        'hHHhhh',
        'hhsses',
        'hhsssn',
        'hssmm.',
        '.ssss.']
BUN = ['hh.hhhh.',
       'hhhhHHhh',
       '..hhsses',
       '..hssssn',
       '...ssmm.',
       '...ssss.']
KID = ['.hhhh.',
       'hhHHhh',
       'hhsses',
       'hssssn',
       '.ssmm.',
       '..sss.']
CURLS = ['.hhhhh.',
         'hhHHhhh',
         'hhhhss.',
         'hhsses.',
         'hhssssn',
         '.hsmms.',
         '..ssss.']
CAP = ['..ccccc..',
       '.ccccccC.',
       '.hhhsscCC',
       '.hhsses..',
       '.hhssssn.',
       '...smms..',
       '...ssss..']
BONE = {'near': 4.0, 'far': 3.1, 'kid': 2.7}
ARMS = {}                                                                     # the length of every arm drawn, from shoulder to hand


def arm(T, who, a, c, side, cloth, skin, dim=0.0, bone='far', bare=False):
    """An arm of two bones of one length: a sleeve (to the wrist, or to the elbow when bare) and a hand of its own shape, wider than the wrist. skin: (ramp, step)."""
    e = elbow(a, c, BONE[bone], side)
    ARMS.setdefault(who, set()).add(round(float(np.hypot(e[0] - a[0], e[1] - a[1]) + np.hypot(c[0] - e[0], c[1] - e[1])), 1))
    big = .1 if bone == 'near' else 0
    upper = along(a, e, .75 + big)
    near = max(np.hypot(c[0] - e[0], c[1] - e[1]), .1)
    wrist = (c[0] - .4 * (c[0] - e[0]) / near, c[1] - .4 * (c[1] - e[1]) / near)
    fore = along(e, wrist, .68 + big)
    fold = shifted(upper | fore, 0, 1) & ~(upper | fore) & T.isa(cloth[0]) & (dim == 0) & (c[1] > a[1])      # the shade under a sleeve parts it from the shirt
    T.lift(fold & (shifted(fold, 1, 0) | shifted(fold, -1, 0)), -1.0)
    if bare:
        T.put(fore, skin[0], skin[1] - .2 - dim)
    else:
        T.put(fore, cloth[0], cloth[1] - .4 - dim)
    T.put(upper, cloth[0], cloth[1] - dim)
    fist(T, c, skin, dim)
    return e


def fist(T, c, skin, dim=0.0):
    x, y = int(np.floor(c[0])), int(np.floor(c[1]))
    T.put(box(x, y, x + 1, y + 1), skin[0], skin[1] + .5 - dim)


# ---- the paper plane, a dart: w its long straight top edge with the wing, s the fold under its middle
DART = ['wwwwwwww',
        '.wwwwss.',
        '..sss...']
DIVE = ['ww......',
        '.www....',
        '.wwwww..',
        '..ssswww',
        '...ss...']
RISE = ['ww......',
        '.sww....',
        '..swww..',
        '...swwww',
        '....ssw.']


def mirrored(rows):
    return [q[::-1] for q in rows]


FOLD = {'right': DART, 'left': mirrored(DART), 'fall': DIVE, 'rise': RISE}         # fall: nose down to the right; rise: up to the left


def plane(T, x, y, way):
    """x, y: its left column and its top row."""
    rows = FOLD[way]
    T.sprite(rows, x, y + len(rows) - 1, dict(w=('nl_hullwhite', 9.6), s=('nl_hullwhite', 2.4)))


def hold(T, c, way, skin, aside=0):
    """The dart in a hand, always level: the fingers close on the fold from below and leave the white wing free."""
    plane(T, int(np.floor(c[0])) - 3 + aside, int(np.floor(c[1])) - 2, way)
    fist(T, c, skin)


# ---- those on the wharf
def side(x, f):
    """Columns counted forward from the middle of a figure that looks right (f = 1) or left (-1)."""
    return lambda d: x + f * d


def span(x, f, a, b, y0, y1):
    """A box between two columns counted forward from x."""
    u, v = sorted((x + f * a, x + f * b))
    return box(u, y0, v, y1)


def sitter(T, x, f, head, who, shirt, trousers):
    """Somebody on a cafe chair, seen from the side: chair, legs, chest, head."""
    T.put(span(x, f, -4, -4, S - 8, S) | span(x, f, 1, 1, S - 2, S), 'nl_nightblue', 3.0)
    T.put(span(x, f, -3, 1, S - 2, S - 2), 'nl_nightblue', 3.6)
    T.put(span(x, f, -2, 4, S - 4, S - 3) | span(x, f, 3, 4, S - 2, S - 1), *trousers)
    T.put(span(x, f, 3, 5, S, S), 'nl_hullwhite', 3.4)
    on = span(x, f, -2, 2, S - 8, S - 4) & ~span(x, f, 2, 2, S - 8, S - 8)
    T.put(on, *shirt)
    T.put(on & (YY == S - 8), shirt[0], shirt[1] + .8)
    n = len(head[0])
    T.sprite(head, x + 3 - n + 1 if f > 0 else x - 3, S - 9, who, f < 0)


def table(T, x, things):
    """A round cafe table on one foot, with what stands on it."""
    T.put(box(x, S - 5, x, S - 1), 'nl_nightblue', 3.0)
    T.put(box(x - 1, S, x + 1, S), 'nl_nightblue', 3.0)
    T.put(box(x - 3, S - 6, x + 3, S - 6), 'nl_paint_cream', 7.0)
    T.put(box(x - 2, S - 5, x + 2, S - 5), 'nl_paint_cream', 4.0)
    for dx, h, name, step in things:
        T.put(box(x + dx, S - 6 - h, x + dx, S - 7), name, step)


SKIN = dict(parent=('nl_skindeep', 5.4), friend=('nl_skinrose', 5.8), reader=('nl_skin', 5.2), child=('nl_skindeep', 5.8), bow=('nl_skin', 6.0), stern=('nl_skindeep', 5.2))
TEAL, CREAM, BLUE, ROSE, MINT, OCHRE = ('nl_cloth_teal', 4.0), ('nl_paint_cream', 6.8), ('nl_denim', 5.0), ('nl_tulippink', 5.4), ('nl_hullwhite', 6.4), ('nl_tulipyellow', 4.4)
SEAT = dict(parent=5, friend=25, reader=57)


def guests(T, art, p):
    # the parent, at the left of the table
    x, skin = SEAT['parent'], SKIN['parent']
    how = at_pose(PARENT, p)
    arm(T, 'parent', (x + 1.3, S - 6.6), (x + 5.4, S - 4.4), 1, TEAL, skin, 1.4)
    sitter(T, x, 1, CROP, ink(skin[1], 1.0, skin[0]), TEAL, ('nl_denim', 2.6))
    # the friend, at its right
    x, skin = SEAT['friend'], SKIN['friend']
    at = side(x + .5, -1)
    arm(T, 'friend', (at(.8), S - 6.6), (at(5.6), S - 5.4), -1, CREAM, skin, 1.4)
    sitter(T, x, -1, GREY, ink(skin[1], 7.8, skin[0]), CREAM, ('nl_cloth_plum', 2.6))
    arm(T, 'friend', (at(-.2), S - 6.6), (at(5.0), S - 5.0), -1, (CREAM[0], CREAM[1] + 1.2), skin)
    table(T, 16, ((-1, 2, 'nl_cloth_teal', 7.0), (1, 3, 'nl_slatewater', 7.0)))
    # the second table
    x, skin = SEAT['reader'], SKIN['reader']
    at = side(x + .5, -1)
    arm(T, 'reader', (at(.8), S - 6.6), (at(5.4), S - 6.0), -1, BLUE, skin, 1.4)
    sitter(T, x, -1, BUN, ink(skin[1], .8, skin[0]), BLUE, ('nl_haywood', 3.0))
    table(T, 49, ())
    c, cup = {'rest': ((at(4.6), S - 5.0), (49, S - 7)), 'lift': ((at(5.4), S - 7.2), (51, S - 8)), 'sip': ((at(5.2), S - 8.4), (52, S - 10))}[at_pose(READER, p)]
    T.put(box(cup[0], cup[1] - 1, cup[0], cup[1]), 'nl_vermilion', 4.4)
    T.put(box(cup[0] + 1, cup[1] - 1, cup[0] + 1, cup[1]), 'nl_vermilion', 3.4)
    arm(T, 'reader', (at(-.2), S - 6.6), c, -1, (BLUE[0], BLUE[1] + 1.0), skin)
    # and the parent's near arm, in front of the table
    x, skin = SEAT['parent'], SKIN['parent']
    c = {'sit': (x + 6.4, S - 5.4), 'up': (x + 6.0, S - 9.0), 'have': (x + 2.8, S - 2.8)}[how]
    arm(T, 'parent', (x + .5, S - 6.6), c, 1, (TEAL[0], TEAL[1] + .8), skin)
    if how == 'have':
        hold(T, c, 'left', skin)
    return (c, skin) if how == 'up' else None


# ---- the child at the railing
def child(T, art, p):
    """Behind the railing: rail and posts pass in front of the body, and only what reaches out comes over the rail."""
    k, x = PLAN[art]['kerb'], PLAN[art]['child']
    y, rail = k - 1, k - PLAN[art]['rail']                                    # the soles and the top rail
    skin = SKIN['child']
    how = at_pose(CHILD, p)
    s = y - 5                                                                 # the shoulders' row
    T.put(box(x - 1, y - 2, x - 1, y) | box(x + 1, y - 2, x + 1, y), 'nl_denim', 3.4)
    T.put(box(x - 2, s, x + 2, s + 3) & ~((YY == s) & (XX == x + 2)), *ROSE)
    T.put(box(x - 1, s, x + 1, s), ROSE[0], ROSE[1] + .8)
    T.sprite(KID, x - 2, s - 1, ink(skin[1], .8, skin[0]))
    near = (ROSE[0], ROSE[1] + .8)
    a = (x + .4, s + 1.2)
    if how == 'free':
        arm(T, 'child', a, (x + .8, s + 4.8), 1, near, skin, 0, 'kid')
    railing(T, art, XX < 13)
    arm(T, 'child', (x + 1.2, s + 1.2), (x + 4.2, rail - .8), 1, ROSE, skin, 1.0, 'kid')
    if how != 'free':
        c, way = {True: HANDS, False: HANDS | LOW}[art][how]
        c = (x + c[0], s + c[1])
        arm(T, 'child', a, c, 1, near, skin, 0, 'kid')
        if way:
            hold(T, c, way, skin)
    railing(T, art, (XX <= x + 1) & (YY == rail))
    return (c, skin) if how == 'reach' else None


HANDS = {'have': ((5.4, 2.2), 'right'), 'back': ((3.6, 2.2), 'right'), 'throw': ((5.6, .6), None), 'reach': ((4.6, 4.0), None), 'catch': ((5.0, 3.2), 'right')}
LOW = {'have': ((3.6, 2.2), 'right'), 'back': ((2.8, 2.2), 'right'), 'throw': ((5.0, 3.4), None), 'reach': ((4.6, 4.2), None), 'catch': ((3.6, 3.2), 'right')}     # on the face it stays left of the date


# ---- the canoe, drawn with its bow at column AT and then moved
AT, LONG = 14, 44
SEATS = (13, 33)
PADDLE, WET, APART = 13.0, 4.4, 3.8                                           # the paddle's length, that of its blade, and how far the hands stand apart on it
STROKE = {'reach': ((7.0, -1.2), 17), 'end': ((7.0, -1.4), -22), 'lift': ((3.6, .2), 66), 'fore': ((4.6, 1.4), 48), 'rest': ((5.8, 2.6), -52)}         # the hand at the grip (forward, down from the shoulders) and the slope forward of the upright in degrees
ROUND = ('reach', 'end', 'lift', 'fore')
WOOD = 'nl_paint_cream'


def hull(B, x0=0, x1=63):
    """An open canoe from the side: low, pointed and raised at both ends."""
    s = (XX + .5 - AT) / LONG
    end = np.clip(np.abs(s - .5) * 2, 0, 1)
    top = W - 2 - np.round(2.6 * np.clip((end - .66) / .34, 0, 1) ** 1.8)
    foot = W - np.round(2.6 * np.clip((end - .9) / .1, 0, 1) ** 1.2)
    on = (YY >= top) & (YY <= foot) & (s >= 0) & (s <= 1) & (XX >= x0) & (XX <= x1)
    B.put(on, 'nl_paint_green', whole(2.6 - .6 * (YY - top - 1), 2))
    B.put(on & (YY == top), 'nl_paint_green', 4.0)


def paddler(B, x, who, head, ink_, shirt, how, hand=None, load=None):
    """Kneeling low in the canoe and looking left. hand: where the far hand is when it is not on the grip. Paints what the hull may cover and returns what goes over the hull."""
    skin = SKIN[who]
    at = side(x + .5, -1)
    y = W - 6                                                                 # the shoulders' row
    (g, d), turn = STROKE[how]
    grip = np.array([at(g), y + d])
    u = np.array([-np.sin(np.radians(turn)), np.cos(np.radians(turn))])
    tip = grip + u * PADDLE
    low = tuple(grip if hand else grip + u * APART)
    arm(B, who, (at(1.2), y + 1.2), (at(hand[0]), y + hand[1]) if hand else tuple(grip), -1, shirt, skin, 0 if hand else 1.2, 'near', True)
    if load:
        hold(B, (at(hand[0]), y + hand[1]), load, skin, -2)
    on = box(x - 3, y, x + 3, W - 2) & ~((YY == y) & (np.abs(XX - x) == 3))
    B.put(on, *shirt)
    B.put(on & (YY == y), shirt[0], shirt[1] + .8)
    B.sprite(head, x - 4, y - 1, ink_, True)

    def over():
        arm(B, who, (at(.4), y + 1.4), low, -1, (shirt[0], shirt[1] + .5), skin, 0, 'near', True)
        hull(B, x - 4, x + 3)                                                 # the elbow stays inside
        B.put(along(grip + u * .6, tip, .55) & (YY <= W + 3), WOOD, 6.6)
        B.put(along(tip - u * (WET - 1), tip - u * .6, 1.2) & (YY <= W + 3), WOOD, whole(7.4 - 2.4 * (YY > W + 1), 2))
        if not hand:
            fist(B, tuple(grip), skin)
        fist(B, low, skin)
    return over


def canoe(p):
    B = Tones()
    how = at_pose(BOW, p)
    hand, load = {'up': ((7.8, -2.6), None), 'got': ((8.4, -1.6), 'right'), 'hold': ((7.4, .4), 'left'), 'send': ((8.4, -1.4), None)}.get(how, (None, None))
    turn, other = ROUND[p // 2 % 4], ROUND[(p + 3) // 2 % 4]                  # each pose of a stroke lasts two beats, and the two change in turn
    over = [paddler(B, AT + SEATS[1], 'stern', CAP, ink(SKIN['stern'][1], .8, SKIN['stern'][0], c=('nl_cloth_plum', 3.0), C=('nl_cloth_plum', 2.0)), OCHRE, other),
            paddler(B, AT + SEATS[0], 'bow', CURLS, ink(SKIN['bow'][1], 2.6, SKIN['bow'][0]), MINT, 'rest' if hand or how == 'rest' else turn, hand, load)]
    hull(B)
    for paint in over:
        paint()
    return B


# ---- the tale, by pose
TIP = [64, 61, 57, 54, 50, 47, 43, 40, 36, 33, 29, 25, 22, 19, 16, 13, 9, 5, 1, -2, -6, -9, -13, -16, -20, -23, -27, -30, -34, -37, -41, -60]
BOW = {0: 'row', 7: 'up', 9: 'got', 10: 'hold', 12: 'send', 14: 'row'}
PARENT = {0: 'sit', 3: 'up', 7: 'sit', 10: 'up', 15: 'have', 19: 'up', 22: 'sit'}
READER = {0: 'rest', 25: 'lift', 26: 'sip', 29: 'lift', 30: 'rest'}
CHILD = {0: 'have', 1: 'back', 2: 'throw', 4: 'free', 20: 'reach', 22: 'catch', 24: 'have'}
OVER = {8: (36, 44, 'fall'), 12: (21, 48, 'rise'), 13: (17, 45, 'rise'), 14: (10, 39, 'rise'), 19: (10, 31, 'rise')}                      # the dart in the air: left column, top row, view
FLY = {True: OVER | {2: (10, 12, 'right'), 3: (21, 12, 'right'), 4: (29, 17, 'fall'), 5: (33, 23, 'fall'), 6: (35, 31, 'fall'), 7: (36, 38, 'fall'), 20: (10, 26, 'rise'), 21: (7, 19, 'rise')},
       False: OVER | {2: (6, 26, 'fall'), 3: (13, 30, 'right'), 4: (29, 29, 'right'), 5: (33, 31, 'fall'), 6: (34, 35, 'fall'), 7: (35, 40, 'fall'), 20: (9, 29, 'rise'), 21: (7, 27, 'rise')}}
START = 9                                                                     # frame 0 shows this pose: the plane is caught


def still(art):
    if art not in _STILL:
        T = Tones()
        street(T, art)
        railing(T, art)
        wall(T, art)
        wharf(T, art)
        water(T, art)
        _STILL[art] = T
    return _STILL[art].copy()


_STILL = {}


def scene(p, art):
    p = (p + START) % BEATS
    T = still(art)
    lights(T, art, p)
    open_hands = child(T, art, p), guests(T, art, p)
    if abs(TIP[p] - AT) < N:
        stack(T, canoe(p), TIP[p] - AT)
    if p in FLY[art]:
        plane(T, *FLY[art][p])
        for hand in filter(None, open_hands):                                 # fingers over the paper where it leaves or comes
            fist(T, *hand)
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'utrecht wharf')


if __name__ == '__main__':
    skies = {'first warm evening': [(y, pk.shade('nl_firstwarm', s)) for y, s in PLAN[False]['sky'] if y < 24]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
