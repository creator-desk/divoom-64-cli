"""cuenca-hanging-houses: a sock slips off a balcony in Cuenca, rides once round the gorge on a vulture's back and is lifted off again; Spain, for 14 February 2029, on a 64x64 LED panel.

The picture. The old town of Cuenca stands on the western rim of the gorge of the Huécar. We stand on a neighbour's balcony and look north along the gorge: at the left a house corner with a wooden balcony, behind it the tall pale houses with their balconies built out over the rock, then the iron footbridge on two lattice piers with a small walker, and cold mist far below. The sun has just risen in the east-south-east, outside the picture at the right and a little behind us: it reaches the gorge sides of the houses and one upper corner, the rest is in lilac shade. Frost lies on the tiles and on the head of the corner post.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). Somebody has hung out the washing and turns away to smooth a sheet. A peg lets go, a yellow sock sails down, and a griffon vulture turning over the mist carries it off on its back without noticing. The walker on the bridge stops and stares. One whole circle; the person looks at the sock that is left. Then the bird rises past the balcony, the person puts out an arm, lifts the sock off as it goes by, holds it up and looks after the bird, and pegs it back.

How the loop closes. The sock is back on the line beside the other one, the vulture sinks back into its round, the walker has strolled back to the middle of the deck, and the person turns to the sheet again: the peg is no better than before. A second vulture, far down in the mist, glides past once; the mist drifts one and two whole turns of the panel. Frame 0 is the reach.

The face. Clock and date stand on plain morning sky. Nothing changes at x 10-54 above row 28. The houses across the way are cut down to one storey under the date, the near house rises at the left edge. In the art they stand full height.

Facts, from written sources (English Wikipedia and Atlas Obscura on the hanging houses; Structurae, a blog of the Universidad Politécnica de Madrid and the travel site La Maleta Inquieta on the footbridge of San Pablo; the Spanish environment ministry on the griffon vulture; a birding guide to the Huécar path). The houses are known from the 15th century and were rebuilt and restored in the 20th. The footbridge of iron and wood was designed in 1902 and opened in April 1903; it is about 100 m long and up to 60 m above the river. Griffons live in the gorge; their wings span 2.4 to 2.8 m.

Where it departs from them. The houses are a likeness, not a survey: which balcony hangs on which storey is invented, and so is the near balcony. The bridge is shown at about 23 columns and nearly level with the houses' foot, its piers alike, their stone stumps lost in the mist. The former monastery at its far end is left out. The mist is thicker than on most days. No griffon would let anybody do this.

Sizes. The person's head is 12 rows; the body is about half of that scale, as in the other designs of the set. The vulture is drawn by hand in nine views, without a wingbeat: 27 px across the wings as it comes toward us, 11 to 17 on the far side of its round. The second one is 9 px. The walker is 5 rows tall.

Set here: the ramps sp_frostmorning, sp_gorgemist, sp_gorgerock, sp_warmwall, sp_griffon; `beds`, `far_wall`, `cliff`, `footbridge`, `mist`, `roof`, `gallery`, `houses`, `balcony_back`, `balcony_front`, `wash`, `person`, `twin`, `big_one`, `far_one`, `walker`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'cuenca-hanging-houses'
FRAMES, SPEED = 48, 200
META = {"title": "The Hanging Houses", "category": "creative",
        "description": "Old houses lean their wooden balconies out over the gorge at Cuenca on a frosty morning. A sock slips off the line, lands on a vulture turning in the mist below, and comes round again. "
                       "#cuenca #spain #pixelart"}
# the series' dark text pair, for a pale morning sky
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
    # ---- new in this design
    'sp_frostmorning': pk.make_ramp(['#2C5C9C', '#5C92C4', '#94C0DC', '#BEDAE4', '#E2E4DC', '#F8E2CC']),      # the sky of a clear frosty morning: blue (0-2), pale ice blue (4-6), a breath of peach at the horizon (9-10)
    'sp_gorgemist': pk.make_ramp(['#24386A', '#41619A', '#6C90BE', '#98B6D4', '#C0D4E2', '#E8ECEA']),      # cold mist lying in a gorge: slate blue (0-2), blue (3-5), pale blue (6-8), lit top (10)
    'sp_gorgerock': pk.make_ramp(['#28285A', '#4C5088', '#8280A6', '#C4A69C', '#EEC896', '#FFECC4']),      # limestone of the gorge: violet blue shade (0-3), grey rose (4-5), first sun (7-10)
    'sp_warmwall': pk.make_ramp(['#4C4A7E', '#7E789E', '#B2A6B6', '#E6C2A4', '#FADC9E', '#FFF2CC']),      # old plaster: lilac shade (0-3), rose cream (5), first sun (6-8), glint (10)
    'sp_griffon': pk.make_ramp(['#241C38', '#5A3A3A', '#96643E', '#C8955A', '#ECD0A2', '#FFF6E2']),      # a griffon vulture: quills (0-1), brown (2-3), tawny back (4-6), pale ruff and head (8-10)
    # ---- the series' own, unchanged
    'sp_tile': pk.make_ramp(['#3A1C34', '#6E3440', '#A65440', '#CE7C54', '#EAAA7E', '#FCDCB6']),
    'sp_orange': pk.make_ramp(['#5A1E24', '#A63E1E', '#E0681C', '#F89028', '#FFBE5C', '#FFECB8']),
    'sp_corkoak': pk.make_ramp(['#141C24', '#283630', '#445440', '#6E7A52', '#A2A870', '#DCDCA8']),
    'sp_iron': pk.make_ramp(['#1C1626', '#3C2A34', '#6A4238', '#9E6444', '#D09468', '#F6D2A2']),
    'sp_darkwood': pk.make_ramp(['#1A1426', '#3A2A32', '#66483C', '#967050', '#C8A074', '#F0D6A8']),
    'sp_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'sp_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'sp_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'sp_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'sp_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'sp_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'sp_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'sp_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'sp_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'sp_cloth_rust': pk.make_ramp(['#30162E', '#6A2C32', '#A84E32', '#D67C48', '#F4B07C', '#FFE2BE']),
    'sp_slate': pk.make_ramp(['#161C30', '#28344E', '#42526E', '#68788E', '#98A6B2', '#D4DCDC']),
})
# drawn in quarter steps
FINE = ('sp_slate', 'sp_frostmorning', 'sp_gorgemist')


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


def curve(pts, x):
    """A line through (x, row) points, straight between them (in any order of x)."""
    pts = sorted(pts)
    return np.interp(x, [p[0] for p in pts], [p[1] for p in pts])


def sky_steps(stops, rows):
    """The sky's step at each row, from (row, step) stops."""
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])


# ---- the plan of each version

# sky: steps by row; near: the row of the near balcony's handrail; far: how many rows the houses across the way lie lower than in the art; bridge: the row of the footbridge's deck; floor: where the mist begins
PLAN = {
    True: dict(sky=[(0, 1.6), (10, 2.8), (20, 5.2), (29, 8.6)], near=46, far=0, bridge=31, floor=53),
    False: dict(sky=[(0, 2.5), (14, 2.9), (25, 3.9), (31, 6.0), (37, 8.4)], near=50, far=8, bridge=39, floor=59),
}
END = 29                                   # the column of the near balcony's outer corner


def at_pose(table, p):
    return table[max(q for q in table if q <= p)]


def thick(a, b, ra, rb):
    """The pixels of a limb from a to b, half widths ra and rb."""
    (x0, y0), (x1, y1) = a, b
    dx, dy = x1 - x0, y1 - y0
    t = np.clip(((XX - x0) * dx + (YY - y0) * dy) / max(dx * dx + dy * dy, 1e-6), 0, 1)
    return np.hypot(XX - x0 - t * dx, YY - y0 - t * dy) <= ra + (rb - ra) * t


# ---- the gorge
def sky(T, art):
    T.put(XX >= 0, 'sp_frostmorning', whole(sky_steps(PLAN[art]['sky'], YY), 4))


def beds(T, on, seed, tone, lit=0.0):
    """Limestone: a few thick beds that wander and break off, upright joints, frost on the ledges."""
    y = YY + 3.4 * vn(XX / 9.0, YY / 14.0, 1.0, seed)
    k = np.floor(y / 5.2)
    f = y / 5.2 - k
    face = vn(XX / 2.4, YY / 4.6, 1.0, seed + 4) - .5
    big = vn(XX / 6.0, YY / 7.0, 1.0, seed + 3) - .5
    here = vn(XX / 4.0, k * 3.0, 1.0, seed + 7)
    v = tone + 1.6 * big + 1.5 * face + 1.2 * ((f < .2) & (here > .45)) - 1.3 * ((f > .8) & (here < .6)) + lit
    T.put(on, 'sp_gorgerock', whole(v, 2))


def far_wall(T, art):
    """The gorge running away from us: low hills, spurs that reach in from both sides, darker the nearer, and the other wall, all in blue shade."""
    r = PLAN[art]['bridge']
    n = vn(XX / 5.0, 0 * XX, 1.0, 11) - .5
    hill = r - 4.5 + 1.6 * np.sin(XX / 7.0 + .4) + 1.2 * n
    T.put(YY >= hill, 'sp_gorgemist', whole(6.2 - .12 * (YY - hill), 4))
    for edge, right, v, seed in (([(30, r + 1), (38, r + 3), (44, r + 8), (50, r + 13), (56, r + 20), (64, r + 24)], 0, 4.4, 15), ([(64, r - 2), (56, r + 1), (50, r + 6), (46, r + 14), (42, r + 22), (36, r + 30)], 1, 3.8, 16)):
        top = curve(edge, XX) + 2.2 * (vn(XX / 2.2, 0 * XX, 1.0, seed) - .5)
        on = YY >= top
        band = vn(XX / 7.0, (YY + XX * (.25 if right else -.2)) / 2.4, 1.0, seed + 3) - .5
        T.put(on, 'sp_gorgemist', whole(v + 1.3 * band - .03 * (YY - top), 4))
        T.lift(on & ~shifted(on, 0, 1), .7)
    edge = np.interp(YY, [r - 9, r - 6, r, r + 6, r + 14, r + 22, 64], [64, 60, 57, 57.5, 55, 53, 52]) + 1.8 * (vn(YY / 2.6, 0 * YY, 1.0, 13) - .5)
    on = (XX >= edge) & (YY >= r - 9)
    beds(T, on, 21, 2.7)
    T.lift(on & ~shifted(on, 0, 1), 2.4)


def cliff(T, art):
    """The rock that the houses stand on: undercut, its right side in the first sun."""
    d = PLAN[art]['far']
    top = 31 + d
    edge = np.interp(YY, [top, top + 4, top + 9, top + 14, top + 22, 64], [33, 34, 31.5, 32, 34, 35]) + 1.6 * (vn(YY / 2.4, 0 * YY, 1.0, 14) - .5)
    on = (XX <= edge) & (YY >= top)
    beds(T, on, 31, 4.2, 2.6 * np.clip(1 - (edge - XX) / 6.0, 0, 1))
    T.lift(on & (YY == top), 1.4)
    for x, y, rows in ((28, top + 13, ['.lm.', 'lmmd', '.dmd']), (32, top + 8, ['lm', 'md'])):
        T.sprite(rows, x, y, {c: ('sp_corkoak', v) for c, v in (('l', 6.0), ('m', 4.2), ('d', 2.6))})


def footbridge(T, art):
    """The iron footbridge, seen square on: a thin deck on two slim lattice piers, alike on both sides of its middle, each end on rock."""
    r = PLAN[art]['bridge']
    T.put(box(34, r, 57, r), 'sp_iron', 3.4)
    T.put(box(34, r + 1, 57, r + 1), 'sp_iron', 2.0)
    T.put(box(34, r - 2, 57, r - 2) & (XX % 2 == 1), 'sp_iron', 5.0)
    for c in (40, 51):                                                        # the piers: two legs that spread, a zigzag between them
        for j in range(2, 22):
            w = 1 + (j > 7)
            if w == 2:                                                        # the zigzag, mirrored on the other pier
                T.dot(c + (-1, 0, 1, 0)[j % 4] * (1 if c < 45 else -1), r + j, 'sp_iron', 4.6)
            T.dot(c - w, r + j, 'sp_iron', 2.4)
            T.dot(c + w, r + j, 'sp_iron', 3.6)
        for s in (-1, 1):                                                     # brackets under the deck
            T.dot(c + 2 * s, r + 2, 'sp_iron', 2.4)


PUFFS = ((2, 5.0, 0), (11, 6.5, 1), (21, 5.0, -1), (30, 7.0, 0), (41, 5.5, 1), (50, 6.5, -1), (59, 4.5, 0))


def mist(im, art, p):
    """Cold mist on the floor of the gorge: two banks with rounded tops, drifting one way, thinning upward into the blue air."""
    r = PLAN[art]['floor']
    for base, per, seed, v in ((r, 1, 0, 5.0), (r + 6.5, 2, 32, 6.0)):
        top = np.full((N, N), 99.0)
        for c, w, up in PUFFS:
            d = (XX - (c + seed + per * p) + N / 2) % N - N / 2
            top = np.minimum(top, base + up - np.sqrt(np.clip(1 - (d / w) ** 2, 0, 1)) * w * .55 + 9 * (np.abs(d) > w))
        top = np.minimum(top, base + 2)
        k = np.clip((YY - top + 1) / 2.5, 0, 1)
        k = np.round(k * 4) / 4 * .9
        c = colours('sp_gorgemist', whole(np.clip(v + 1.4 - .32 * (YY - top), v - .8, 9), 4))
        im[:] = im * (1 - k[..., None]) + c * k[..., None]


# ---- the houses across the way
def window(T, x, y, w, h, frame=5.0):
    """A dark window with a wooden lintel and a pale sill."""
    T.put(box(x, y, x + w - 1, y + h - 1), 'sp_slate', 2.0)
    T.put(box(x, y - 1, x + w - 1, y - 1), 'sp_darkwood', 2.6)
    T.put(box(x, y + h, x + w - 1, y + h), 'sp_warmwall', frame)


def roof(T, x0, x1, y, rows=2):
    """Old tiles under frost, a dark eave below."""
    for k in range(rows):
        v = 4.6 + 2.0 * (vn(XX / 1.7, YY, 1.0, 5 + k) - .5) + (XX > x1 - 5) * 1.4
        T.put(box(x0 - 1 + k, y - 1 - k, x1 + 1 - 2 * k, y - 1 - k), 'sp_tile', whole(v, 2))
    k = rows - 1
    T.put(box(x0 + k, y - rows, x1 - 2 * k, y - rows) & (vn(XX / 2.4, 0 * YY, 1.0, 9) > .35), 'sp_warmwall', 9.0)


def gallery(T, x0, x1, y, high, posts, cloth=None):
    """A balcony on beams, seen from its narrow end and a little from the front: floor, uneven rails, posts and a small roof."""
    T.put(box(x0, y - high, x1, y - 1), 'sp_darkwood', 1.8)                   # the shade inside
    T.put(box(x0, y - high, x1 + 1, y - high), 'sp_darkwood', 4.6)            # its roof's edge
    T.put(box(x0, y - high - 1, x1, y - high - 1), 'sp_tile', 6.4)
    T.put(box(x0, y - 4, x1, y - 4), 'sp_darkwood', 6.4)                      # the handrail in the sun
    T.put(box(x0, y - 3, x1, y - 1) & (XX % 2 == x1 % 2), 'sp_darkwood', 4.4)
    for x in posts:
        T.put(box(x, y - high, x, y - 1), 'sp_darkwood', 5.6)
    T.put(box(x0, y, x1 + 1, y), 'sp_darkwood', 5.0)                          # the floor's beam
    T.put(box(x0, y + 1, x1 - 1, y + 1), 'sp_darkwood', 1.6)
    if cloth:
        x, w, name, step = cloth
        T.put(box(x, y - 4, x + w - 1, y - 1), name, step)
        T.put(box(x, y - 4, x, y - 1), name, step + 1.4)


def houses(T, art):
    """The hanging houses: one tall and narrow, one lower behind it, their balconies out over the drop."""
    d = PLAN[art]['far']
    # the farther, lower house on the left
    top = 12 if art else 25
    T.put(box(7, top, 14, 36 + d), 'sp_warmwall', whole(2.7 + .7 * (vn(XX / 3.0, YY / 3.0, 1.0, 41) - .5), 2))
    roof(T, 7, 14, top, 2)
    window(T, 10, top + 5, 2, 3, 4.6)
    # the tall one: its front in cold shade, its gorge side in the sun
    t = 3 if art else 27
    foot = 31 + d
    T.put(box(14, t, 28, foot), 'sp_warmwall', whole(3.6 + .9 * (vn(XX / 3.4, YY / 3.0, 1.0, 42) - .5), 2))
    T.put(box(25, t, 28, foot), 'sp_warmwall', whole(7.0 + .8 * (vn(XX / 2.0, YY / 3.0, 1.0, 43) - .5), 2))
    T.lift(box(14, t, 24, foot) & (XX - 17 > (YY - t) * .55), 2.4)            # the first sun has reached its upper corner
    roof(T, 14, 28, t, 2)
    T.put(box(14, t, 28, t), 'sp_warmwall', 2.4)
    if art:
        window(T, 17, 8, 2, 4)
        window(T, 21, 9, 2, 3)
        window(T, 20, 19, 2, 3)
        gallery(T, 25, 34, 15, 8, (30, 34))
        gallery(T, 25, 36, 27, 8, (29, 36), (31, 3, 'sp_cloth_teal', 4.6))
    else:
        window(T, 19, 31, 2, 3)
        gallery(T, 25, 35, 36, 7, (30, 35), (31, 3, 'sp_cloth_teal', 4.6))
    T.lift(box(25, foot - 2, 28, foot), -3.0)                                 # in the shade of the balcony
    for k in range(3):                                                        # the strut that carries the lowest floor
        T.put(box(32 - k, foot - 3 + k, 33 - k, foot - 3 + k), 'sp_darkwood', 3.0)


# ---- the near balcony
def balcony_back(T, art):
    """What lies behind the person: the corner of the near house, its wall in the sun, and the balcony's floor."""
    r = PLAN[art]['near']
    t = 0 if art else 8
    T.put(box(0, t, 6, 63), 'sp_warmwall', whole(3.8 + .9 * (vn(XX / 3.0, YY / 4.0, 1.0, 51) - .5), 2))
    T.put(box(6, t, 6, 63), 'sp_warmwall', 7.6)
    if not art:
        roof(T, 0, 6, t, 2)
        T.put(box(0, t, 6, t), 'sp_warmwall', 2.6)
    window(T, 2, 10 if art else 15, 2, 4, 6.4)
    T.put(box(0, r - 16, 2, r + 11), 'sp_darkwood', 2.6)                      # the balcony door
    T.put(box(3, r - 16, 3, r + 11), 'sp_darkwood', 5.0)
    T.put(box(0, r - 17, 3, r - 17), 'sp_darkwood', 4.0)
    T.put(box(5, r + 11, END, r + 11), 'sp_darkwood', 3.0)


BARS = (7, 10, 12, 15, 18, 20, 23, 26)


def balcony_front(T, art):
    """Rail, unevenly spaced bars, floor beam and struts."""
    r = PLAN[art]['near']
    for x in BARS:
        T.put(box(x, r + 1, x, r + 10), 'sp_darkwood', 4.0)
    T.put(box(END - 1, r - 1, END, r + 11), 'sp_darkwood', 4.4)               # the corner post, lit on its right
    T.put(box(END, r - 1, END, r + 11), 'sp_darkwood', 7.4)
    T.put(box(END - 1, r - 2, END, r - 2), 'sp_warmwall', 9.4)                # frost on its head
    T.put(box(5, r, END - 2, r), 'sp_darkwood', 6.4)
    T.put(box(5, r + 1, END - 2, r + 1), 'sp_darkwood', 2.4)
    T.put(box(5, r + 11, END + 1, r + 11), 'sp_darkwood', 6.0)
    T.put(box(5, r + 12, END, r + 12), 'sp_darkwood', 3.6)
    T.put(box(5, r + 13, END - 1, r + 13), 'sp_darkwood', 1.6)
    for k in range(6):                                                        # one strut back to the wall
        T.put(box(15 - 2 * k, r + 14 + k, 17 - 2 * k, r + 14 + k), 'sp_darkwood', 3.0)


SOCKS = {
    'hang': ['yyo', 'www', 'yyo', 'yyo', 'yyyo', '.yyy'],
    'slip': ['.yyo', '.www', 'yyo.', 'yyo.', 'yyyo', '.yyy'],
    'fly1': ['.yy...', 'yyywy.', '.yyywy', '...ow.'],
    'fly2': ['wyo..', 'ywyo.', '.oyyy', '..yyy'],
    'fly3': ['..yyw', 'yyyyw', 'yyo..'],
    'hold': ['yyo', 'www', 'yyo', 'yyyo', '.yyy'],
}
YELLOW = dict(y=('sp_cloth_yellow', 6.0), o=('sp_cloth_yellow', 4.2), w=('sp_cloth_white', 8.6), Y=('sp_cloth_yellow', 7.0))


def wash(T, art, p):
    """The line runs along the outside of the rail: a sheet folded over it, a small towel, and one pair of yellow socks."""
    r = PLAN[art]['near']
    fold = np.array([.4, -.6, -1.4, .6, .2, -1.0, .5, .9])
    for i, x in enumerate(range(6, 14)):
        T.put(box(x, r + 1, x, r + 8 - (i < 3)), 'sp_cloth_white', 5.4 + fold[i])
    T.put(box(6, r + 7, 13, r + 7) & (T.name == T.index('sp_cloth_white')), 'sp_cloth_plum', 5.0)
    for i, x in enumerate(range(15, 19)):
        T.put(box(x, r + 1, x, r + 5 + (i > 1)), 'sp_cloth_rust', 5.0 + (i == 1) - (i == 3))
    for x in (6, 13, 15, 18, 20):
        T.dot(x, r, 'sp_cloth_white', 7.6)
    T.sprite(SOCKS['hang'], 20, r + 6, YELLOW)
    if not 3 < p < 25:
        T.sprite(SOCKS['slip' if p == 3 else 'hang'], 24, r + 6 + (p == 3), YELLOW)
        if p != 3:
            T.dot(24, r, 'sp_cloth_white', 7.6)
    elif p < 8:
        x, y, key = FALL[p]
        T.sprite(SOCKS[key], x, y + (0 if art else 3), YELLOW)


FALL = {4: (27, 53, 'fly2'), 5: (31, 50, 'fly1'), 6: (36, 45, 'fly3'), 7: (42, 50, 'fly2')}


# ---- the person
SKIN = 4.4
INK = dict(s=('sp_skin', SKIN), l=('sp_skin', SKIN + .9), S=('sp_skin', SKIN - .9), n=('sp_skin', SKIN + 1.3), m=('sp_skin', SKIN - 2.0), d=('sp_skin', SKIN - 1.6), e=('sp_hair', 0),
           h=('sp_hair', .6), H=('sp_hair', 2.4), o=('sp_orange', 5.2), O=('sp_orange', 3.8), q=('sp_orange', 6.6))
HEAD = ['....hhhhh....',
        '..hhhHhhhh...',
        '.hhHhhhhhhh..',
        '.hhhhhhHhhh..',
        'hoOoooooooq..',
        'hhhhhhhsssh..',
        'hhHhhhSsesl..',
        'hhhhhsssssln.',
        '.hhHhSssssl..',
        '.hhhhsssssm..',
        '..hhhSssss...',
        '.....Sss.....']


def head(at):
    r = [list(q) for q in HEAD]
    if at == 'up':                                                            # the eye looks up
        r[5][8], r[6][8] = 'e', 's'
    if at == 'down':
        r[6][8], r[6][9] = 's', 'l'
        r[7][8] = 'e'
    if at in ('glad', 'shut'):
        r[6][8] = r[6][7] = 'd'
    if at in ('glad', 'smile'):
        r[9][8] = 'm'
    if at == 'oh':
        r[9][9], r[10][9] = 'm', 'm'
    return [''.join(q) for q in r]


COAT, CUFF, HAND = ('sp_cloth_green', 4.2), ('sp_cloth_white', 7.0), ('sp_skin', SKIN)


def limb(T, a, b, c, sleeve, wide=1.6, fist=True):
    """An arm from shoulder a over elbow b to wrist c, with its cuff and hand. Returns the place of the hand."""
    a, b, c = (np.array(q, float) for q in (a, b, c))
    name, v = sleeve
    on = thick(a, b, wide, wide * .9) | thick(b, c, wide * .9, wide * .8)
    T.put(on, name, v)
    T.lift(on & ~shifted(on, 0, 1), .9)
    T.lift(on & ~shifted(on, 0, -1), -1.0)
    d = (c - b) / max(1e-6, np.hypot(*(c - b)))
    T.put(thick(c - d * .3, c, wide * .8, wide * .8), *CUFF)
    q = c + d * 1.9
    if fist:
        on = thick(q - d * .5, q + d * .4, wide * .75, wide * .7)
        T.put(on, *HAND)
        T.lift(on & ~shifted(on, 0, 1), .7)
    return q


# poses of the person: smooth (tends the sheet, looking left), look, grab, watch, reach, take, high (looks after the bird), peg, done
WHO = {0: 'peg', 1: 'smooth', 5: 'grab', 6: 'oh', 9: 'watch', 11: 'peg', 15: 'oh', 17: 'ready', 18: 'reach', 20: 'take', 21: 'high', 24: 'peg', 27: 'glad', 29: 'peg'}
FACE = {'peg': 'down', 'smooth': 'down', 'grab': 'oh', 'oh': 'oh', 'watch': 'plain', 'ready': 'plain', 'reach': 'smile', 'take': 'smile', 'high': 'up', 'glad': 'glad'}


def person(T, art, p):
    r = PLAN[art]['near']
    at = at_pose(WHO, p)
    x = 14 + {'reach': 1, 'take': 2}.get(at, 0)
    y = r - 9                                                                 # the shoulders
    left = at == 'smooth'
    body = poly([(x + 1.6, r + 11), (x + 1.4, y + 4), (x + 3, y + .6), (x + 5.4, y - .6), (x + 9, y - .6), (x + 11, y + 1), (x + 11.8, y + 4), (x + 11.4, r + 11)])
    # the far arm rests on the rail
    if at not in ('peg', 'smooth'):
        limb(T, (x + 9.4, y + 2.4), (x + 10.4, y + 6.6), (x + 9.0, r - 1.4), (COAT[0], 2.8))
    T.put(body, COAT[0], whole(COAT[1] - .9 * (body & ~shifted(body, 1, 0)) + 1.5 * (body & ~shifted(body, -1, 0)) + .7 * (body & ~shifted(body, 0, 1)), 2))
    T.put(body & (YY > r + 1), 'sp_slate', 3.0)                               # trousers
    T.put(body & (YY == r - 3), COAT[0], 6.0)                                 # one pale stripe round the jumper
    # the head
    T.sprite(head(FACE[at]), x, y + 1, INK, flip=left)
    T.put(box(x + 4, y, x + 9, y), *CUFF)                                     # the collar
    sh = (x + 4.4, y + 2.8)
    if at == 'smooth':
        limb(T, sh, (x + .4, y + 6.4), (x - 2.6, r - 1.2), COAT)
    elif at == 'peg':
        limb(T, sh, (x + 5.4, y + 7.2), (x + 9.4, r - 1.0), COAT)
    elif at == 'grab':
        limb(T, sh, (x + 9, y + 6), (x + 15, y + 6.4), COAT)
    elif at in ('oh', 'watch', 'ready', 'glad'):
        limb(T, sh, (x + 3.6, y + 6.8), (x + 6.8, r - 1.0), COAT)
    elif at in ('reach', 'take'):
        limb(T, (x + 5.4, y + 2.8), (x + 11, y + 4.4), (x + 16.8, y + 5.4), COAT)
    elif at == 'high':
        q = limb(T, sh, (x + 8, y + 6), (x + 12.6, y + 2.2), COAT)
        T.sprite(SOCKS['hold'], int(q[0]) - 1, int(q[1]) + 6, YELLOW)
        limb(T, sh, (x + 8, y + 6), (x + 12.6, y + 2.2), COAT)


# ---- the vultures, drawn by hand from above and behind: l lit leading edge, s sandy coverts, D dark flight feathers, F fingers, B back, b its shaded side, W ruff, H head, k beak, T tail
def twin(half):
    """A view with two like wings, from its left half; the last letter of each row is the middle column."""
    return [r + r[-2::-1] for r in half]


GRIFFON = {
    # coming toward us, near
    'to': (twin(['...F..........',
                 '.F.F.F........',
                 '..F.FF.......T',
                 'F..F.DDD....TT',
                 '.FF.DDDDDD..TT',
                 '...DDDDDDDD.bB',
                 'FFDDssDDDDDDbB',
                 '..DsssssDDDDBB',
                 '..lsssssssssBB',
                 '...llssssssSBB',
                 '.....llllssSBB',
                 '.........ll.BB',
                 '............WW',
                 '............WW',
                 '.............H',
                 '.............k']), 13, 8),
    # turning past the balcony, the near wing short
    'turn': (['...................F..',
              '................F..F..',
              '.................F.F.F',
              '..............D..DFF.F',
              '............DDDDDDDFF.',
              '...........DDDDDDDsl..',
              '......T...DDDDDsssl...',
              '.....TTT.DDDDssssl....',
              '......TTbBDsssssl.....',
              '.......bBBBsssll......',
              '...DDDDbBBBBsl........',
              '.FDDDDDDBBBBB.........',
              'F.DDsssssBBBBWW.......',
              '.FFsssssssBBWWWW......',
              'F..lllssssl.WWWHH.....',
              '......llll.....Hk.....'], 9, 10),
    # passing level to the right, near
    'level': (['..F..F...........',
               'F..F.F...........',
               '.F.FDDl..........',
               '..FDDDsl.........',
               '...DDDssl........',
               '....DDDssl.......',
               '....DDDDssl......',
               '.....DDDssl......',
               '.....DDDsss......',
               'TTT..bBBBBBBWW...',
               'TTTTbBBBBBBBBWWH.',
               '.TT.bbBBBBBBWWHHk',
               '.....DDDsss......',
               '....DDDssl.......',
               '...DDDssl........',
               '..FDDssl.........',
               'FF.FDsl..........',
               '..F.F............',
               '.F..F............'], 8, 10),
    # going away to the right
    'off': (['....F.............',
             '.F..F.............',
             '..F.FD............',
             'F..FDDsl......Hk..',
             '.FFDDDssl....HH...',
             '....DDDssl..WW....',
             'FF.DDDDsssl.WW....',
             '.....DDDDssBBsslll',
             '......DDDDBBBsssssF',
             '........DBBBDsssDF.F',
             '.......bBBBDDDDDF.F',
             '......TTb..DDDFF.F',
             '.....TTTT....F..F.',
             '......TT..........'], 10, 8),
    # far off, going away
    'far': (twin(['.......H',
                  '..ll...W',
                  '.lssslWW',
                  'FDssssBB',
                  'F.DDsssB',
                  '.F.DDDDB',
                  'F..F.DDb',
                  '......TT',
                  '......TT']), 7, 4),
    # far off, going away to the right
    'farturn': (['..F...........',
                 'F.F........H..',
                 '.FDsl.....HH..',
                 'F.DDsl...WW...',
                 '.F.DDssl.BB...',
                 '....DDDsBBssl.',
                 '......DbBBsssF',
                 '......bBBDDDF.',
                 '.....TT..DDF.F',
                 '.....TT....F..'], 8, 6),
    # far off, level to the right
    'farlevel': (['.F.F.......',
                  'F.FDl......',
                  '.FDDsl.....',
                  '..DDDsl....',
                  '...DDDsl...',
                  '....DDss...',
                  'TT..BBBBWW.',
                  'TTTBBBBBWWH',
                  '.T.bBBBB...',
                  '...DDss....',
                  '..FDD......',
                  '.F.F.......'], 5, 7),
    # coming back toward the right, middle distance
    'back': (['.............F..',
              '...........F..F.',
              '.........DDDF.F',
              '..TT...DDDDsF..',
              '..TTT.DDDssl...',
              '....bBBDssl....',
              '.DDDbBBBsl.....',
              'FDDDDBBBB......',
              '.Fssss.BBWW....',
              'F.lllss..WWH...',
              '..........HH...'], 6, 6),
    # coming toward us, middle distance
    'near': (twin(['..F.F.....',
                   'F..F.D...T',
                   '.F.DDDD.TT',
                   '..DDDDDDTT',
                   'FFDssDDDbB',
                   '..sssssDBB',
                   '...llsssBB',
                   '.....ll.BB',
                   '........WW',
                   '.........W',
                   '.........H']), 9, 5),
}
FEATHERS = dict(l=6.6, s=5.4, S=5.0, D=2.2, F=1.6, B=4.0, b=3.0, W=9.2, H=8.0, k=2.0, T=1.4)
# the round, by pose: view, mirrored, column and row (in the art) of the middle of the back. A flat ellipse: near at the left and in front, small on the far side
FLIGHT = {8: ('turn', 0, 45, 53), 9: ('level', 0, 49, 52), 10: ('off', 0, 54, 49), 11: ('farturn', 0, 57, 45), 12: ('far', 0, 56, 41), 13: ('farturn', 1, 53, 40), 14: ('farlevel', 1, 49, 40),
          15: ('back', 1, 45, 41), 16: ('back', 1, 42, 43), 17: ('near', 0, 42, 47), 18: ('near', 0, 43, 50), 19: ('turn', 0, 42, 48), 20: ('turn', 0, 40, 47), 21: ('turn', 0, 43, 47), 22: ('off', 0, 49, 47), 23: ('off', 0, 54, 45),
          24: ('farturn', 0, 57, 43), 25: ('far', 0, 56, 41), 26: ('far', 0, 56, 40), 27: ('farturn', 1, 55, 39), 28: ('farturn', 1, 53, 39), 29: ('farturn', 1, 51, 39), 30: ('farlevel', 1, 49, 39), 31: ('farlevel', 1, 47, 40),
          0: ('back', 1, 46, 41), 1: ('back', 1, 45, 42), 2: ('back', 1, 44, 43), 3: ('back', 1, 43, 44), 4: ('near', 0, 43, 46), 5: ('near', 0, 43, 48), 6: ('to', 0, 44, 51), 7: ('to', 0, 44, 53)}


def drop(art, y):
    """The face keeps the art's flight, squeezed below the date and lower by the bridge's eight rows."""
    return y if art else round(47 + (y - 39) * .55)


def big_one(T, im, art, p):
    """The near vulture, with the sock on its back while it carries it. The iron behind it goes pale in the mist close round the bird, so that quills and lattice stay apart."""
    view, flip, x, y = FLIGHT[p]
    rows, cx, cy = GRIFFON[view]
    w = max(len(r) for r in rows)
    rows = [r.ljust(w, '.') for r in rows]
    y = drop(art, y)
    on = T.sprite(rows, x - (w - 1 - cx if flip else cx), y - cy + len(rows) - 1, {k: ('sp_griffon', v) for k, v in FEATHERS.items()}, flip=flip)
    ring = on.copy()
    for dx in (-1, 0, 1):
        for dy in (-1, 0, 1):
            ring |= shifted(on, dx, dy)
    ring &= still(art).isa('sp_iron') & (YY > PLAN[art]['bridge'] + 1)
    im[ring] = .35 * im[ring] + .65 * np.array(rgb('#7C9EC8'), float)
    if 8 <= p <= 20:
        small = view.startswith('far')
        if p == 20:                                                           # between finger and thumb, and still on the bird
            T.sprite(['yy..', 'yyy.', '.yyw', '.yo.'], 37, 47 + (0 if art else 3), YELLOW)
        else:
            T.sprite(['yyw', 'yyo'] if small else ['yyyw', 'yyyo', 'yo..'], x - 1, y + (0 if small else 1), YELLOW)


def far_one(im, art, p):
    """A second one far down in the mist: glides past once and is gone behind the balcony."""
    if not 21 <= p <= 31:
        return
    T = Tones()
    x, y = 64 - 4 * (p - 21), (58 if art else 60) + (p > 25)
    T.sprite(['.DD...DD.', 'DssD.DssD', 's..DBD..s', '....W....'], x - 4, y + 1, {k: ('sp_griffon', v) for k, v in FEATHERS.items()})
    far = im.copy()
    T.lay(far)
    im[:] = .25 * im + .75 * far


# ---- the walker on the footbridge
def walker(T, art, p):
    """A small walker in the middle of the deck: strolls, stops to stare, strolls back the way they came."""
    r = PLAN[art]['bridge']
    x = int(at_pose({0: 43, 2: 44, 4: 45, 6: 46, 24: 45, 26: 44, 28: 43, 30: 43}, p))
    walk = p % 2 if p < 7 or p >= 24 else 2
    right = p < 17
    T.put(box(x, r - 3, x + 1, r - 2), 'sp_cloth_red', 4.6)
    T.dot(x + (0 if right else 1), r - 3, 'sp_cloth_red', 3.6)
    T.put(box(x, r - 4, x + 1, r - 4), 'sp_skin', 7.0)
    T.put(box(x, r - 5, x + 1, r - 5), 'sp_hair', 3.0)
    T.dot(x + (0 if right else 1), r - 4, 'sp_hair', 3.0)
    T.dot(x, r - 1, 'sp_denim', 2.4)
    T.dot(x + 1, r - 1, 'sp_denim', 2.4)
    if walk == 1:
        T.dot(x + (0 if right else 1), r - 1, 'sp_denim', 4.6)


# ---- the whole
_STILL = {}


def still(art):
    if art not in _STILL:
        T = Tones()
        sky(T, art)
        far_wall(T, art)
        footbridge(T, art)
        cliff(T, art)
        houses(T, art)
        _STILL[art] = T
    return _STILL[art].copy()


def scene(p, art):
    p = (p + FIRST) % BEATS
    im = np.zeros((N, N, 3))
    T = still(art)
    walker(T, art, p)
    T.lay(im)
    mist(im, art, p)
    far_one(im, art, p)
    F = Tones()
    big_one(F, im, art, p)
    balcony_back(F, art)
    person(F, art, p)
    balcony_front(F, art)
    wash(F, art, p)
    F.lay(im)
    return im


FIRST = 19         # the pose of the tale that frame 0 shows
_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the hanging houses')


if __name__ == '__main__':
    skies = {'frosty morning': [(y, pk.shade('sp_frostmorning', s)) for y, s in PLAN[False]['sky'] if y <= 25]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
