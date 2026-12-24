"""blue-agave-rows: a horse in the shade borrows a hat from a post, holds it up high while its owner looks for it below, and sets it back on its owner's head; an agave field in Jalisco, Mexico, for 12 March 2029, on a 64x64 LED panel.

The picture. Red tilled hills at sunset with rows of blue agave that run away from us and grow smaller up to the crest; behind them one dark, broad, old volcano under a glowing sky. Near us at the left a farm worker trims the low leaves of a large agave with a coa, a round flat blade on a long handle. At the right a grey horse stands in the long shade of a tree, a post between the two.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The worker cuts a leaf, stands up, takes off the hat and hangs it on the post, then bends to the next leaf. The horse picks the hat up by its brim. The worker turns for it: the post is empty, and nothing lies on the ground beside it. All the while the horse holds the hat up above the worker's head. When the worker gives up and bends to the plant again, the horse lowers the hat onto the head it came from. The worker feels for it, finds it there, and goes on working.

How the loop closes. The hat ends where it began, on the worker's head, and is in view all the time. Each cut leaf falls on the heap in front of the plant and settles among those that lie there; the next leaf of the plant sinks into the gap, as a leaf does that rested on the one below it. The horse ends with its head where it was.

The tool. Both hands are on the handle while it cuts, the blade stays at the foot of the plant and points away from the horse; at rest it stands on the ground in the left hand.

The face. The volcano and the hills stand low, all below the date, so that clock and date lie on plain evening sky with the dark text pair. The tree keeps to the right of the digits. Figures and tale are the same in both versions, at the same size, and nothing changes at x 10-54 above row 28.

Facts, each from a page that was read. LLIFLE's encyclopedia of succulents: Agave tequilana has leaves 0.9 to 1.2 m long and 8 to 12 cm wide, bluish to silver green, in a rosette of 1.2 to 1.8 m or more. Dimensions.com: 1.5 to 2.4 m high and 1.8 to 3 m across. A field trial in the Revista Mexicana de Ciencias Agricolas (INIFAP): rows 3 m apart with 1.5 m between the plants of a row, plants of 1.3 to 1.6 m after 77 months. The monograph on agave of SIAP, Mexico: every year the leaves are pruned, only those round the heart stay, and this is called barbeo. A data sheet of the toolmaker Truper: an agave coa with an oak handle of 105 cm. Wikipedia on the coa de jima: a sharp, half round blade on a long wooden handle. Wikipedia on the horse: light riding horses stand 1.42 to 1.63 m at the withers. Mexico Desconocido and Wikipedia on the Tequila volcano: a stratovolcano with a summit at 2,920 m over the sea, silent for a very long time, with a neck of old lava inside its worn crater.

Sizes. About 11 px to the metre, taken at the worker's shoulders (15 rows for about 1.4 m). The near agave is 17 rows high and 21 px wide: 1.5 m and 1.9 m. The coa is 17 to 18 px, 1.6 m with its blade. The horse is 16 rows at the withers, 1.45 m. Rows 3 m apart would be 33 px apart beside the worker; they are 27 px at the foot of the hill and 6 to 7 px at its crest.

Where it departs from them. Heads and hat are larger than life. The rows of the hill start behind the figures, so that faces and hands stand on plain earth. In a row the plants touch. The volcano is steeper in the picture without a clock than on the face. A leaf that sinks into the gap so quickly is a liberty. The blade is drawn round, as the plan's line has it, and a little large.

Set here for the series: the ramps mx_oldvolcano, mx_agaveheart, mx_tordillo and mx_workhat; mx_agave and mx_redearth in a finished picture; the dark text pair on mx_dusk; `volcano`, `plant`, `hills`, `leaf`, `near_agave`, `flat_leaf`, `horse` with its heads and one length of neck, `coa`, `hat`, `worker`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'blue-agave-rows'
FRAMES, SPEED = 48, 200
META = {"title": "Blue Agave", "category": "nature",
        "description": "Rows of spiky blue agave climb the red hills of Jalisco toward a dark old volcano at sunset. A farm worker trims the low leaves and hangs a hat on a post. The horse in the shade picks it up, holds it high while the worker looks for it, and sets it back on its owner's head. "
                       "#jalisco #mexico #pixelart"}
# the series' text pairs: dark for hazy mornings, late gold and pale walls; light for dusk, deep shade, fir woods and dim rooms
TEXT = ('#0A1844', '#4A0C28')
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'mx_dusk': pk.make_ramp(['#1A1848', '#3A2E72', '#74508E', '#C0748C', '#F0A47E', '#FFDCA4']),
    'mx_willow': pk.make_ramp(['#0C2832', '#184840', '#38743C', '#78A03C', '#BCCA5C', '#F4F0A4']),
    'mx_wallblue': pk.make_ramp(['#1A2060', '#28429C', '#3E74C6', '#74A8DC', '#B4D4E4', '#F0F4E8']),
    'mx_agave': pk.make_ramp(['#142C4A', '#24546C', '#4C8490', '#86B0A8', '#C0D4BC', '#F4F2D4']),
    'mx_redearth': pk.make_ramp(['#301030', '#642430', '#9C4030', '#CC6C40', '#EAA470', '#FCDCB0']),
    'mx_oldvolcano': pk.make_ramp(['#171530', '#2A2448', '#443A60', '#6C5678', '#A07C8C', '#DCB4A4']),
    'mx_agaveheart': pk.make_ramp(['#2C3438', '#5E6A50', '#98A070', '#CCCC98', '#EEE8C0', '#FFFAE4']),
    'mx_tordillo': pk.make_ramp(['#20203A', '#4A4860', '#86808E', '#B8AEB0', '#DED4CA', '#FAF2E2']),
    'mx_workhat': pk.make_ramp(['#4A2E38', '#8E6240', '#C89A54', '#ECCA7C', '#FCE6AC', '#FFF8DC']),
    # ---- carried over from Italy's opener and through it from earlier series, colours unchanged
    'mx_haywood': pk.make_ramp(['#241C2E', '#483A46', '#766260', '#A28C7C', '#CEB89A', '#F6E4C0']),
    'mx_shingle': pk.make_ramp(['#1C2032', '#383E50', '#5E6672', '#8C9290', '#BEBCA8', '#F0E6C6']),
    'mx_bark': pk.make_ramp(['#1E1626', '#3C2C38', '#62484A', '#8E6C60', '#BC9A80', '#EACDA8']),
    'mx_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
    'mx_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'mx_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'mx_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
})
# drawn in quarter steps
FINE = ('mx_dusk',)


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


def sky_steps(stops, rows):
    """The sky's step at each row, from (row, step) stops."""
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])


# ---- the plan of each version

# foot: row the soles stand on; top, base: rows of the volcano's summit and of its foot; hill: rows of the crest of the planted hill; near: first row of the bare ground in front
PLAN = {
    True: dict(foot=58, top=8, base=23, hill=24, near=43, sky=[(0, 3.2), (6, 4.8), (12, 6.8), (18, 8.8), (24, 9.4)]),
    False: dict(foot=61, top=27, base=37, hill=37, near=48, sky=[(0, 6.4), (12, 6.8), (25, 7.5), (31, 8.3), (37, 9.0)]),
}
AGAVE_X, WORKER_X, COA_X, POST_X, HORSE_X = 9, 28, 22, 36, 45                 # the heart, the hips, the resting tool, the post and the horse's shoulder


def at_pose(table, p):
    return table[max(q for q in table if q <= p)]


def stack(T, B, on=None):
    """Lay the painted pixels of B over T, keeping ramp and step."""
    m = B.step >= 0 if on is None else (B.step >= 0) & on
    for i, n in enumerate(B.names):
        k = m & (B.name == i)
        if k.any():
            T.put(k, n, B.step)


def along(a, b, r, tip=None):
    """The pixels within r of the line from a to b; tip: the radius at b, for what tapers."""
    ax, ay = a
    dx, dy = b[0] - ax, b[1] - ay
    t = np.clip(((XX - ax) * dx + (YY - ay) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
    return np.hypot(XX - ax - t * dx, YY - ay - t * dy) <= (r if tip is None else r + (tip - r) * t)


def elbow(a, b, bone, side=1):
    """The elbow of an arm of two equal bones between shoulder and hand; side 1 bends it below the line of a reach to the right."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    far = max(np.hypot(dx, dy), .1)
    assert far <= 2 * bone + .05, ('out of reach', a, b, round(float(far), 1))
    out = side * np.sqrt(max(bone ** 2 - far ** 2 / 4, 0)) / far
    return (a[0] + b[0]) / 2 - dy * out, (a[1] + b[1]) / 2 + dx * out


# ---- sky, volcano and hills
def volcano(T, art):
    """A broad old cone, long worn down: unlike slopes, a wide open summit with one low knob in it, gullies, haze at its foot."""
    P = PLAN[art]
    t, b = P['top'], P['base']
    h = b - t
    shape = [(-14, 1.0), (-4, .90), (4, .74), (11, .50), (16, .26), (20, .08), (22, .0), (24, .04), (26, .15), (29, .13), (31, .17), (33, .27), (37, .40), (44, .60), (52, .78), (62, .92), (72, 1.0)]
    crest = np.round(t + h * np.interp(XX, [x for x, _ in shape], [y for _, y in shape]) + .9 * (vn(XX / 3.1, 0 * XX, 1.0, 5) - .5))
    on = (YY >= crest) & (YY <= b + 3)
    rib = vn((XX - 25) / (2.0 + .22 * (YY - t)) + 40, YY / 9.0, 1.0, 6) - .5
    T.put(on, 'mx_oldvolcano', whole(np.clip(1.7 + 2.2 * rib + .05 * (XX - 25) + 2.4 * np.clip((YY - t) / h - .45, 0, 1), .8, 5), 2))
    T.put(on & (YY == crest) & (XX > 26), 'mx_oldvolcano', 3.8)                   # the last light along the side of the sun


SMALL = {9: ['..a...a..', 'a..a.b..b', '.ababab..', '..dabad..', '...ddd...'],
         7: ['.a..b.a', 'a.aab.b', '.dabbd.', '..ddd..'],
         5: ['a.b.b', '.aab.', '.ddd.'],
         4: ['a.b.', 'dabd'],
         3: ['aab', '.d.'],
         2: ['ab']}


def plant(T, x, y, size, far):
    """An agave of the rows by its size in columns: a low fan of stiff leaves, lit from the right, dark at its foot."""
    k = {'a': ('mx_agave', 4.6 + .3 * far), 'b': ('mx_agave', 6.2), 'd': ('mx_agave', 1.8 + 1.2 * far)}
    T.sprite(SMALL[size], x - size // 2, y, k)


def hills(T, art):
    """Red tilled hills: a far one with thin rows, then the near one with its rows of agave climbing away from us."""
    P = PLAN[art]
    h, n = P['hill'], P['near']
    # the far hill, seen on the right
    far = np.round(h + 2.0 - 3.2 * np.exp(-((XX - 54) / 15.0) ** 2) + .8 * np.sin(XX / 7.0))
    T.put(YY >= far, 'mx_redearth', whole(4.6 - .05 * (YY - far), 2))
    lines = np.mod((XX - 60) / (1.0 + .10 * np.maximum(YY - far, 0)) + .35 * (YY - far), 3.0) < 1.2
    T.put((YY > far) & lines & (np.mod(YY - far, 2) == 0), 'mx_agave', 3.8)
    # the near hill
    crest = np.round(crest_row(art, XX))
    grain = vn(XX / 3.2, YY / 1.2, 1.0, 12) - .5
    T.put(YY >= crest, 'mx_redearth', whole(4.5 + 1.0 * grain - .02 * (YY - crest), 2))
    T.put(YY == crest, 'mx_redearth', 5.6)
    plants = []
    for i in range(-9, 10):
        u = 0.0
        while u < .96:
            gap = GAPS[0] * (1 - u) + GAPS[1] * u
            x = 29.5 + 11 * u * u + (i + .5) * gap
            size = 9 if u < .12 else 7 if u < .40 else 5 if u < .62 else 4 if u < .80 else 3
            y = n + (crest_row(art, x) + 1 - n) * u
            if -5 < x < 69:
                plants.append((y, x, size, u))
            u += {9: 3.4, 7: 2.7, 5: 2, 4: 2, 3: 1.5}[size] / (n - crest_row(art, x))
    for y, x, size, u in sorted(plants):
        x, y = int(round(x)), int(round(y))
        T.put((np.abs(XX - x + 2) <= size / 2) & (YY == y) & (YY > crest), 'mx_redearth', 2.6)
        plant(T, x, y, size, u)
    # the bare ground we stand on
    T.put(YY >= n + 1, 'mx_redearth', whole(4.4 + 1.2 * (vn(XX / 5.0, YY / 1.1, 1.0, 14) - .5) - .03 * (YY - n), 2))


GAPS = (27.0, 6.4)                                                            # from row to row, at the foot of the hill and at its crest


def crest_row(art, x):
    h = PLAN[art]['hill']
    return h + (4.0 if art else 2.2) * (.5 - .5 * np.cos((np.asarray(x, float) - 40) / 13.0)) + .03 * np.abs(np.asarray(x, float) - 40)


# ---- the tree and its shade
def tree(T, art):
    f = PLAN[art]['foot']
    top = 26 if art else 27
    for a, b, r, q in (((64.5, f - 4), (63, f - 16), 1.7, 1.4), ((63, f - 16), (63, top - 4), 1.4, .9), ((63, f - 18), (56, top - 1), .9, .5)):
        on = along(a, b, r, q)
        T.put(on, 'mx_bark', 2.0)
        T.put(on & ~shifted(on, -1, 0), 'mx_bark', 4.6)
    for x, y, r in CROWN[art]:
        rag = 2.4 * (vn(XX / 1.5, YY / 1.3, 1.0, 30 + x) - .5)
        d = np.hypot((XX - x) / 1.5, YY - y) + rag
        T.put(d < r, 'mx_willow', whole(np.clip(2.7 + 1.0 * (y - YY) / r + 1.0 * (XX - x) / r + 1.8 * (vn(XX / 1.6, YY / 1.3, 1.0, 50 + x) - .5), .8, 5), 2))


CROWN = {True: [(63, 9, 5), (56, 14, 4), (62, 18, 5), (50, 20, 3), (57, 21, 3.4)], False: [(64, 8, 5), (60, 14, 4.6), (56, 20, 3.6), (63, 21, 5), (51, 25, 2.4), (57, 26, 2.8)]}


def shade(T, art):
    """The tree's long shade on the ground, the sun low at the right."""
    f = PLAN[art]['foot']
    rag = 2.2 * (vn(XX / 3.0, YY / 1.3, 1.0, 61) - .5)
    on = (XX + rag > 41 + .35 * np.abs(YY - f + 1) ** 1.4) & (YY + .5 * rag > f - 7) & (YY < f + 4)
    T.put(on, 'mx_redearth', whole(1.8 + .8 * (vn(XX / 4.0, YY, 1.0, 62) - .5), 2))


# ---- the agave under the blade
# leaves as angle in degrees, length, dimness; back ones first
LEAVES = [(103, 13, 2.2), (78, 13, 2.0), (128, 12.5, 2.2), (54, 12, 1.8), (151, 11, 2.0),
          (90, 10, .5), (66, 11, .2), (116, 11, .7), (140, 11, .6), (40, 11.5, 0), (166, 9.5, .6)]
LOW = 8.5                                                               # the low leaf that is cut


def leaf(T, a, angle, long, dim, r=1.6):
    q = np.radians(angle)
    b = (a[0] + long * np.cos(q), a[1] - long * np.sin(q))
    on = along(a, b, r, .5)
    T.put(on, 'mx_agave', 4.2 - dim)
    T.put(on & ~shifted(on, -1, 1) & (np.hypot(XX - a[0], YY - a[1]) > 3), 'mx_agave', 6.8 - dim)
    rim = (shifted(on, -1, 0) | shifted(on, 0, 1) | shifted(on, -1, 1)) & ~on & (np.hypot(XX - a[0], YY - a[1]) < .8 * long) & T.isa('mx_agave')
    T.put(rim, 'mx_agave', 1.6)                                                # the dark gap under it


def near_agave(T, art, low):
    """The big rosette: stiff leaves from one low heart, its lowest ones already trimmed, so that the pale heart shows below. low: the angle of the low right leaf, or None right after the cut."""
    x, f = AGAVE_X, PLAN[art]['foot'] - 1
    T.put(np.hypot((XX - x + 3) / 10.5, (YY - f - .5) / 1.6) <= 1, 'mx_redearth', 2.2)
    c = (x, f - 4)
    T.put((np.hypot((XX - x) / 7.0, (YY - f + 6) / 4.0) <= 1), 'mx_agave', 1.0)
    for a, long, dim in LEAVES[:5]:
        leaf(T, c, a, long, dim)
    on = np.hypot((XX - x) / 5.4, (YY - f + 2.4) / 3.3) <= 1
    T.put(on, 'mx_agaveheart', whole(4.6 + .35 * (XX - x) - .35 * (YY - f + 3), 2))
    T.put(on & (np.mod(XX + 2 * YY, 4) == 0) & (np.mod(YY, 2) == 0), 'mx_agaveheart', 2.6)
    leaf(T, (x - 3, f - 2), 196, 7, .9)
    leaf(T, (x - 2, f - 3), 180, 8.5, .4)
    if low is not None:
        leaf(T, (x + 3, f - 3), low, LOW, .2)
    for a, long, dim in LEAVES[5:]:
        leaf(T, c, a, long, dim)


def flat_leaf(T, x, y, tilt, dim=0.0):
    """A cut leaf in the air or on the ground: its thick pale end at the left."""
    q = np.radians(tilt)
    a, b = (x, y), (x + 9.5 * np.cos(q), y - 9.5 * np.sin(q))
    on = along(a, b, 1.05, .3)
    T.put(on, 'mx_agave', 4.6 - dim)
    T.put(on & ~shifted(on, 0, 1), 'mx_agave', 6.4 - dim)
    T.dot(x - 1, y, 'mx_agaveheart', 6.4 - dim)
    T.dot(x, y, 'mx_agaveheart', 5.6 - dim)


def heap(T, art):
    """The leaves cut before."""
    f = PLAN[art]['foot']
    T.put(box(1, f + 3, 17, f + 3), 'mx_redearth', 2.2)
    flat_leaf(T, 2, f + 2, 6, 1.4)
    flat_leaf(T, 8, f + 2, -2, .9)


# ---- the post and the hat
HAT = ['..CCCC..',
       '.cccCCc.',
       '.bbbbbb.',
       'BBBBBBBB']
STRAW = dict(C=('mx_workhat', 8.0), c=('mx_workhat', 6.8), b=('mx_wallblue', 2.6), B=('mx_workhat', 6.4))


def hat(T, x, y, flip=False):
    """A plain straw work hat, its brim on row y, its left end in column x."""
    T.sprite(HAT, x, y, STRAW, flip)


def cast(T, art):
    """Long shadows to the left, of the post and of the farm worker."""
    f = PLAN[art]['foot']
    ground = T.isa('mx_redearth')
    T.put(ground & (box(18, f, 31, f) | box(16, f + 1, 27, f + 1)), 'mx_redearth', 2.6)
    T.put(ground & (box(31, f - 1, 36, f - 1) | box(27, f, 34, f)), 'mx_redearth', 3.0)


def post(T, art):
    f = PLAN[art]['foot']
    T.put(box(POST_X, f - 16, POST_X + 1, f - 1), 'mx_haywood', 3.4)
    T.put(box(POST_X + 1, f - 16, POST_X + 1, f - 1), 'mx_haywood', 5.8)
    T.put(box(POST_X, f - 16, POST_X + 1, f - 14), 'mx_haywood', 7.0)


# ---- the horse. Its trunk is one hand-drawn sprite; neck and head move
TRUNK = ['.....hhhhhhHHHHhh...',
         '..hhhhHHHHHHHHhhhh..',
         '.hhhhhhhhhhhhhhhhhh.',
         '.hhhhhhhhhhhhhhhhh..',
         '.hhhhhhhhhhhhhhhhh..',
         '.hhhhhhhhhhhhhhhhh..',
         '..hhhhhhhhhhhhhhhh..',
         '..hhhdddddddddhhhh..',
         '..hhhDDddddDdhhhhh..',
         '..hhh.DD.....DDhhh..',
         '...hh.DD......Dhhh..',
         '...hh.DD......DDhhh.',
         '...kk.DD.......Dkkk.',
         '...kk.DD......DD.kk.',
         '...kk.DD......DD.kk.',
         '..ooo.ooo....ooo.ooo']
TAILS = (['.t..', '.tt.', '.tt.', '.tt.', '.tt.', '.tt.', '..t.', '..t.'],
         ['.t..', '.tt.', '..tt', '..tt', '...t', '...t', '...t', '....'])
# heads, the muzzle at the left; each with the column and row of its poll and of its lips
SLANT = (['......e.e',
          '......hhm',
          '.....hhhh',
          '....hohhh',
          '...hhhhh.',
          '..hhhhh..',
          '.hhhh....',
          'gghh.....',
          'ggh......'], (6.5, 2), (0, 7))
LEVEL = (['.......e.e',
          '......hhhm',
          '...hhhohhh',
          '.ghhhhhhhh',
          'gghhhhhhh.',
          '.gg.hhh...'], (7, 3), (0, 4))
TOSSED = (['gg........',
           'gghh...e.e',
           '.ghhhh.hhm',
           '...hhhohhh',
           '....hhhhhh',
           '......hhhh'], (7.5, 3), (0, 1))
HEADS = {'slant': SLANT, 'level': LEVEL, 'tossed': TOSSED}
# the angle of the neck, and the head: every neck is as long as every other
NECK = 12.5
HOLD = {'rest': (119, 'slant'), 'look': (106, 'slant'), 'take': (94, 'slant'), 'lift': (100, 'level'), 'high': (100, 'tossed'), 'over': (124, 'level'), 'down': (133, 'level')}


def horse(T, art, pose, tail):
    """The grey horse, whole and in profile. Returns where its lips are."""
    f = PLAN[art]['foot']
    x = HORSE_X
    k = dict(h=('mx_tordillo', 5.8), H=('mx_tordillo', 6.8), d=('mx_tordillo', 4.2), D=('mx_tordillo', 3.0), k=('mx_tordillo', 2.6), t=('mx_tordillo', 1.4), e=('mx_tordillo', 5.0), m=('mx_tordillo', 1.4), o=('mx_tordillo', 0), g=('mx_tordillo', 2.8))
    T.sprite(TAILS[tail], x + 13, f - 6, k)
    trunk = T.sprite(TRUNK, x - 4, f, k)
    angle, head = HOLD[pose]
    q = np.radians(angle)
    s = (x + .5, f - 13)
    px, py = s[0] + NECK * np.cos(q), s[1] - NECK * np.sin(q)
    n = (-np.sin(q), -np.cos(q))                                               # across the neck, toward the crest
    a = 1 if n[1] < 0 else -1
    n = (n[0] * a, n[1] * a)
    on = along((x + 1, f - 12.5), (px, py), 3.6, 2.1)
    T.put(on, 'mx_tordillo', 5.8)
    T.put(on & ~shifted(on, 1, 0) & ~trunk, 'mx_tordillo', 4.8)                    # the throat, darker than the side
    T.lift(trunk & (YY > f - 12) & (YY < f - 8), -.6)
    T.lift(trunk & (np.hypot(XX - x - 9.5, (YY - f + 11.5) * 1.2) < 3.0), .5)     # light on the haunch
    m = along((x + 3 + 2.4 * n[0], f - 13 + 2.6 * n[1]), (px + 2 + 1.0 * n[0], py + 1.4 * n[1]), .9)
    T.put(m, 'mx_tordillo', 1.4)
    rows, (ux, uy), (lx, ly) = HEADS[head]
    hx, top = int(round(px - ux)), int(round(py - uy))
    T.sprite(rows, hx, top + len(rows) - 1, k)
    return hx + lx, top + ly


# ---- the farm worker. Letters: h hair, H lit hair, s skin, n nose in profile, m mouth, e eye
def ink(skin, hair):
    return dict(h=('mx_hair', hair), H=('mx_hair', hair + 1.2), s=('mx_skin', skin), n=('mx_skin', skin + .7), m=('mx_skin', skin - .9), e=('mx_hair', 0))


FACE = ink(4.3, .6)
SHIRT, TROUSERS, BOOTS = ('mx_paint_yellow', 5.4), ('mx_denim', 2.6), ('mx_bark', 6.2)
SIDE = ['.hhhh..',
        'hhHHhh.',
        'hhhhss.',
        'hhhsss.',
        'hhsses.',
        '.hssssn',
        '.ssmms.',
        '..ssss.']
BONE = 4.9
ARMS = {}                                                                     # the length of every arm drawn, from shoulder to hand, for the report


def arm(T, who, a, c, side, light=0.0):
    """An arm of one length: a sleeve down to the cuff; `fist` puts the hand at its end."""
    e = elbow(a, c, BONE, side)
    T.put(along(e, c, .95) | along(a, e, 1.1), SHIRT[0], SHIRT[1] + light)
    ARMS.setdefault(who, set()).add(round(float(np.hypot(e[0] - a[0], e[1] - a[1]) + np.hypot(c[0] - e[0], c[1] - e[1])), 1))
    return c


def fist(T, c, dim=0.0):
    x, y = int(round(c[0])), int(round(c[1]))
    T.put(box(x - 1, y - 1, x + 1, y + 1), 'mx_skin', 5.0 - dim)


def coa(T, low, high):
    """The coa: a round flat blade on a long handle; low is the middle of the blade."""
    n = int(np.ceil(max(abs(high[0] - low[0]), abs(high[1] - low[1]))))
    for i in range(n + 1):
        T.dot(low[0] + (high[0] - low[0]) * i / n, low[1] + (high[1] - low[1]) * i / n, 'mx_haywood', 8.4)
    d = np.hypot(XX - np.floor(low[0]) - .5, YY - np.floor(low[1]) - .5)
    T.put(d <= 1.7, 'mx_shingle', 6.4)
    T.put((d <= 1.7) & (YY < low[1]), 'mx_shingle', 8.2)


# what the worker does: the way the body turns, the shift of the neck from the hip, whether the tool works or rests, and the far and near hands
def worker(T, art, act, stroke, wears):
    f = PLAN[art]['foot']
    x, hip = WORKER_X, f - 8
    work = act == 'work'
    way = -1 if act in ('work', 'stand', 'touch', 'lift') else 1
    lean = {'work': (-3, -7), 'search': (3, -7)}.get(act, (0, -8))
    nx, ny = x + lean[0], hip + lean[1]
    if work:
        low = (AGAVE_X + 6 + stroke, f - 2.2)
        u = np.array([.92, -.39])
        high = np.array(low) + 16 * u
        g1, g2 = np.array(low) + 7.6 * u, np.array(low) + 13.0 * u
    else:
        low, high = (COA_X, f - 1.2), (COA_X + 1, f - 17.8)
        g1 = (COA_X + .6, f - 10.6)
    far, near = ((nx - 1.6, ny + 2), (nx + 1.6, ny + 2)) if not work else ((nx - 1.4, ny + 2), (nx + 1.6, ny + 2))
    # legs, a little apart
    def leg(a, b, dim):
        T.put(along((a, hip + .5), ((a + b) / 2 - .4 * -way, hip + 4), 1.35) | along(((a + b) / 2 - .4 * -way, hip + 4), (b, f - 1), 1.1), TROUSERS[0], TROUSERS[1] - dim)
        T.put(box(int(round(b)) - 1, f - 1, int(round(b)) + 1, f) | box(int(round(b)) + (2 if way > 0 else -2), f, int(round(b)) + (2 if way > 0 else -2), f), BOOTS[0], BOOTS[1] - 1.5 * dim)
    leg(x + .8 * way, x + 2.6 * way, .9)
    leg(x - .6 * way, x - 2.4 * way, 0)
    if work:
        arm(T, 'worker', far, g1, 1, -1.6)
    elif way > 0:
        arm(T, 'worker', far, g1, 1, -1.6)
    # the trunk
    body = poly([(nx - 2.4, ny), (nx + 3.4, ny), (nx + 4.2, ny + 2), (x + 4, hip + 1), (x - 3, hip + 1), (nx - 3.2, ny + 2)])
    T.put(body, SHIRT[0], SHIRT[1] - .4)
    T.put(body & ~shifted(body, 1, 0), SHIRT[0], SHIRT[1] - 1.4)
    T.put(body & (YY == hip), TROUSERS[0], TROUSERS[1] + .6)
    # the head, and the arm that goes up to the hat on its far side
    hx, hy = int(round(nx)) - 3, int(round(ny)) - 1
    up = {'touch': (hx - 1, hy - 4.6), 'lift': (hx - 1, hy - 5.8)}.get(act)
    if act == 'stand':
        up = (COA_X + .8, f - 15)                                              # both hands rest on the handle, one above the other
    if up:
        arm(T, 'worker', far, up, -1, -1.6)
    T.sprite(SIDE, hx, hy, FACE, way < 0)
    if wears:
        hat(T, hx - (0 if way > 0 else 1), hy - 5)
    # tool and hands
    coa(T, low, high)
    if work:
        fist(T, g1, .5)
        arm(T, 'worker', near, g2, -1, 1.4)
        fist(T, g2)
    elif way < 0:
        if up:
            fist(T, up, .3)
        arm(T, 'worker', near, g1, -1, 1.4)
        fist(T, g1)
        if act == 'lift':
            hat(T, hx - 1, hy - 6)
    else:
        fist(T, g1, .5)
        c = {'hang': (POST_X - 2.5, f - 15), 'miss': (POST_X - 1.5, f - 16.5), 'search': (POST_X - 1, f - 9)}[act]
        arm(T, 'worker', near, c, 1, 1.4)
        fist(T, c)
    return hx, hy


# ---- the tale, by pose
ACT = {0: 'work', 5: 'stand', 6: 'touch', 7: 'lift', 8: 'hang', 10: 'stand', 11: 'work', 16: 'stand', 17: 'miss', 19: 'search', 21: 'stand', 22: 'work', 26: 'touch', 28: 'stand', 29: 'work'}
STROKE = {0: 0, 1: -1.5, 2: 0, 12: -1.5, 13: 0}
HORSE = {0: 'rest', 9: 'look', 12: 'take', 14: 'lift', 15: 'high', 20: 'lift', 23: 'over', 24: 'down', 25: 'over', 27: 'look', 28: 'rest'}
TAIL = {0: 0, 4: 1, 6: 0, 18: 1, 20: 0, 28: 1, 30: 0}
HAT_IS = {0: 'head', 7: 'hand', 8: 'post', 13: 'mouth', 25: 'head'}
# the low leaf: angle on the plant, or None; and the cut one on its way: column, row above the foot, tilt
LOWLEAF = {0: 8, 1: 8, 2: None, 5: 20, 6: 14, 7: 8, 13: None, 16: 20, 17: 14, 18: 8}
FALLS = {0: None, 2: (13, -2, -14), 3: (11, 1, -6), 4: (10, 2, -2), 6: None, 13: (13, -2, -14), 14: (11, 1, -6), 15: (10, 2, -2), 17: None}


def still(art):
    if art not in _STILL:
        T = Tones()
        T.put(YY >= 0, 'mx_dusk', whole(sky_steps(PLAN[art]['sky'], YY), 4))
        volcano(T, art)
        hills(T, art)
        shade(T, art)
        tree(T, art)
        cast(T, art)
        post(T, art)
        _STILL[art] = T
    return _STILL[art].copy()


_STILL = {}


def scene(p, art):
    p %= BEATS
    T = still(art)
    f = PLAN[art]['foot']
    near_agave(T, art, at_pose(LOWLEAF, p))
    heap(T, art)
    fall = at_pose(FALLS, p)
    if fall:
        flat_leaf(T, fall[0], f + fall[1], fall[2])
    where = at_pose(HAT_IS, p)
    lips = horse(T, art, at_pose(HORSE, p), at_pose(TAIL, p))
    if where == 'post':
        hat(T, POST_X - 3, f - 16)
    worker(T, art, at_pose(ACT, p), at_pose(STROKE, p), where == 'head')
    if where == 'mouth':
        hat(T, lips[0] - 7, lips[1])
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'blue agave')


if __name__ == '__main__':
    skies = {'sunset': [(y, pk.shade('mx_dusk', s)) for y, s in PLAN[False]['sky'] if y < 26]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
