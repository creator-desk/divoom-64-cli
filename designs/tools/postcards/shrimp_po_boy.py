"""shrimp-po-boy: a shrimp po'boy made in order from the open loaf to the two cut halves, while a gull outside the window stares at the one shrimp that got away; Biloxi, on the Mississippi Gulf Coast, for 22 February 2029, on a 64x64 LED panel.

The picture. We stand where the cook stands: two brown forearms come in from below. On the blue counter lies a sheet of deli paper with a long split loaf on it, below it a knife, flat on the counter all the time. Behind the counter a wide window with a teal frame: a pale sky, a calm blue harbour, a wooded shore, a white boat with one mast and its stays, a pier on piles. On the sill outside stands a gull.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The right hand tips a wire basket and fried shrimp tumble on the loaf. Seven land; the eighth bounces off the end of the bread and lies on the counter, right under the gull. Lettuce goes on, then three slices of tomato; the lid is folded over, both hands press it down, it is cut, and the halves are drawn apart so that the filling shows. All that time the gull looks only at the stray shrimp and taps its bill on the pane. Then the cook takes the shrimp away, and the gull looks the other way.

How the loop closes. Nothing is undone. The finished sandwich goes off to the right on its paper, the next open loaf is drawn in from the left on a new sheet, a full basket comes back, the first shrimp falls, and at frame 0 the gull looks round again.

The face. The same counter and hands under a taller sky: the sill lies five rows lower, clock and date stand on the plain sky with the dark text pair, and nothing changes above row 28 between columns 10 and 54.

Facts, each from a page that was read. The recipe of the Biloxi Shrimp Co.: 10-inch po'boy or French rolls, fried shrimp on the bottom half, on them shredded lettuce and sliced tomatoes, the halves stacked and the sandwich cut in two; "dressed and pressed" is the same po'boy put in a sandwich press. Our Mississippi Home: pressed means warmed and flattened in such a press, dressed means tomatoes, pickles and lettuce, and fried shrimp is the favourite. Deep South Dish on the old Biloxi crabmeat po'boy: pressed in a skillet or sandwich press with a wide spatula. Bread Club 20: the loaves are 12 inches long and about 3 wide, crusty outside and soft inside, and are slashed down their length. Penn State Extension: large tomatoes measure 2.75 to 3.5 inches. NOAA Fisheries: white shrimp grow to 7 or 8 inches. The FAA's human factors tables: a man's hand is 8.8 cm broad, elbow to fingertip 48 cm, the hand 19.6 cm of it.

Sizes. Food, hands and basket share one scale, about 143 px to the metre. The loaf is 41 px or 0.29 m long, a slice of tomato 10 px or 0.07 m, a hand 11 px or 0.077 m broad without the thumb, the forearm 38 px or 0.27 m from elbow to wrist, a shrimp 7 px or 0.05 m across its curl; no page gave the size of a fried, curled shrimp.

Where it departs from them. The sandwich is pressed by hand, not in a sandwich press. Mayonnaise and pickles are left out. The cut is seen from its result, a line and then a gap; the knife never leaves the counter and is shorter than a bread knife. The basket is small for a fryer's. The hands are drawn 9 to 13 px long, 0.06 to 0.09 m, less than half of life, so that they do not hide the food. The gull is drawn at about a third of the scale of the food, as something farther off.

Set here for the series: the ramps ms_harbour, ms_harbourwater, ms_poboycrust, ms_poboycrumb, ms_lettuce, ms_tomato, ms_counter, ms_deliwrap; the dark text pair on ms_harbour; `stack`, which lays one painted sheet of tones over another with an offset; `bend` and `arms`, two forearms from below with fixed bones and a body that leans; `finger`, which draws one of five hands seen from the back; `shrimp`, `basket`, `open_loaf`, `shut_loaf`, `lid_up`, `halves`, `gull`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'shrimp-po-boy'
FRAMES, SPEED = 48, 200
META = {"title": "Shrimp Po'boy", "category": "creative",
        "description": "At a counter in Biloxi with the harbour in the window, fried shrimp tumble onto a split loaf, lettuce and tomato go on, and the po'boy is pressed shut and cut in two. One shrimp bounces off the bread, and the gull outside the glass sees nothing else until the cook takes it away. "
                       "#poboy #mississippi #pixelart"}
# the series' dark text pair, for a light sky
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
    # ---- new in this series
    'ms_darkpine': pk.make_ramp(['#0A1A26', '#14323A', '#28504A', '#4E7658', '#92A270', '#E2DCA6']),
    'ms_friedgold': pk.make_ramp(['#44200E', '#8A4A16', '#C88028', '#ECB050', '#FCDC96', '#FFF6D6']),
    'ms_harbour': pk.make_ramp(['#3A6296', '#6A98C0', '#9CC4D8', '#C8E0E2', '#EAF2EA', '#FFFDF2']),
    'ms_harbourwater': pk.make_ramp(['#123A5A', '#1E5E84', '#3E8CB0', '#7CBAD0', '#C0E0E4', '#F8FCF0']),
    'ms_poboycrust': pk.make_ramp(['#4A2418', '#8E5230', '#C48448', '#E4B46C', '#F6DAA2', '#FFF4D8']),
    'ms_poboycrumb': pk.make_ramp(['#6A4636', '#B0875A', '#DDBC84', '#F2DCA8', '#FDF0CE', '#FFFCF0']),
    'ms_lettuce': pk.make_ramp(['#16402C', '#2E6E34', '#5CA440', '#9ACC5C', '#D4EC98', '#F8FCDC']),
    'ms_tomato': pk.make_ramp(['#4A0E1C', '#8E1E22', '#C83828', '#EC6A42', '#F8A87C', '#FFE4CC']),
    'ms_counter': pk.make_ramp(['#14223A', '#223E58', '#3A607A', '#668EA0', '#A4C0C4', '#E4EEE4']),
    'ms_deliwrap': pk.make_ramp(['#48587C', '#7488A2', '#9CB0BE', '#C4D2D4', '#E8EAE2', '#FFFCF2']),
    # ---- carried over through Mexico's opener from earlier series, colours unchanged
    'ms_haywood': pk.make_ramp(['#241C2E', '#483A46', '#766260', '#A28C7C', '#CEB89A', '#F6E4C0']),
    'ms_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'ms_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
    'ms_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'ms_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'ms_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'ms_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'ms_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'ms_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
})
# drawn in quarter steps
FINE = ('ms_harbour', 'ms_harbourwater',)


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

# sill: first row of the window's sill; sea: row of the horizon; pour: column and row of the middle of the basket; gull: column of its breast and row of its feet
PLAN = {
    True: dict(sill=34, sea=17, pour=(31, 20), gull=(9, 33), sky=[(0, 2.2), (8, 3.2), (17, 5.8)]),
    False: dict(sill=39, sea=31, pour=(31, 35), gull=(9, 38), sky=[(0, 1.7), (12, 2.0), (25, 3.0), (31, 5.4)]),
}
LEFT, RIGHT, BASE = 14, 54, 57                                                # the loaf on its paper: first and last column, lowest row


def at_pose(table, p):
    return table[max(q for q in table if q <= p)]


def stack(T, B, dx=0):
    """Lay the painted pixels of B over T, moved dx columns, keeping ramp and step."""
    if abs(dx) >= N:
        return
    step, name = np.full((N, N), -1.0), np.full((N, N), -1)
    a, b = slice(max(0, dx), min(N, N + dx)), slice(max(0, -dx), min(N, N - dx))
    step[:, a], name[:, a] = B.step[:, b], B.name[:, b]
    for i, n in enumerate(B.names):
        k = (step >= 0) & (name == i)
        if k.any():
            T.put(k, n, step)


def along(a, b, r, tip=None):
    """The pixels within r of the line from a to b; tip: the radius at b, when it tapers."""
    ax, ay = a
    dx, dy = b[0] - ax, b[1] - ay
    t = np.clip(((XX + .5 - ax) * dx + (YY + .5 - ay) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
    return np.hypot(XX + .5 - ax - t * dx, YY + .5 - ay - t * dy) <= (r if tip is None else r + (tip - r) * t)


def disc(x, y, a, b):
    return ((XX + .5 - x) / a) ** 2 + ((YY + .5 - y) / b) ** 2 <= 1


def bun(x0, x1, y0, y1):
    """A long shape with round ends, all four edges included."""
    h = (y1 - y0 + 1) / 2
    r = h * 1.25
    return box(x0 + r, y0, x1 - r, y1) | disc(x0 + r, y0 + h, r, h) | disc(x1 + 1 - r, y0 + h, r, h)


# ---- behind the glass
def harbour(T, art):
    P = PLAN[art]
    sea = P['sea']
    T.put(YY < sea, 'ms_harbour', sky_steps(P['sky'], YY))
    T.put(YY >= sea, 'ms_harbourwater', 5.0 - 2.6 * np.clip((YY - sea) / 14, 0, 1))
    # a low wooded island on the horizon
    top = sea - 2 - (vn(XX, 0, 3.0, 5) > .5) * 1 - (np.abs(XX - 40) < 12) * 1
    T.put((YY >= top) & (YY < sea) & (XX > 17) & (XX < 58), 'ms_darkpine', 5.2)
    T.put(YY == sea, 'ms_harbourwater', 6.6)
    for x, y, w in ((20, 3, 6), (31, 2, 5), (24, 6, 8), (38, 5, 4), (29, 8, 5), (21, 11, 5), (35, 11, 7), (26, 14, 6)):
        if sea + y < P['sill']:
            T.put(box(x, sea + y, x + w, sea + y), 'ms_harbourwater', 7.6 if y < 6 else 5.4)


def line(T, a, b, name, step):
    """A line one pixel thick: a stay, a mast, a boom."""
    n = int(max(abs(b[0] - a[0]), abs(b[1] - a[1])))
    for i in range(n + 1):
        T.dot(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n, name, step)


def boat(T, x, foot, tall):
    """A shrimp boat side on: wheelhouse forward, a mast, one boom raised aft and the stays round it."""
    line(T, (x + 6, foot - tall), (x - 1, foot - 3), 'ms_haywood', 5.4)
    line(T, (x + 6, foot - tall), (x + 14, foot - 3), 'ms_haywood', 5.4)
    line(T, (x + 7, foot - 4), (x + 10, foot - tall // 2 - 1), 'ms_haywood', 3.4)
    line(T, (x + 6, foot - 3), (x + 6, foot - tall), 'ms_haywood', 2.4)
    T.put(box(x + 1, foot - 5, x + 4, foot - 3), 'ms_cloth_white', 5.6)
    T.put(box(x + 1, foot - 4, x + 3, foot - 4), 'ms_denim', 2.4)
    T.put(box(x, foot - 6, x + 5, foot - 6), 'ms_cloth_teal', 3.4)
    T.put(box(x - 1, foot - 2, x + 14, foot - 2), 'ms_cloth_white', 6.4)
    T.put(box(x, foot - 1, x + 13, foot - 1), 'ms_cloth_white', 4.4)
    T.put(box(x + 1, foot, x + 12, foot), 'ms_cloth_teal', 2.4)


def pier(T, art):
    P = PLAN[art]
    y = P['sea'] + (9 if art else 4)
    T.put(box(44, y, 63, y), 'ms_haywood', 5.4)
    T.put(box(44, y + 1, 63, y + 1), 'ms_haywood', 2.8)
    for x in (45, 50, 55, 60):
        T.put(box(x, y + 2, x, P['sill'] - 1), 'ms_haywood', 2.2)


def room(T, art):
    """The window's wood, the sill and the counter."""
    P = PLAN[art]
    s = P['sill']
    T.put(box(0, 0, 1, s - 1) | box(62, 0, 63, s - 1) | box(0, 0, 63, 2), 'ms_cloth_teal', 2.0)
    T.put(box(1, 2, 1, s - 1) | box(62, 2, 62, s - 1) | box(1, 2, 62, 2), 'ms_cloth_teal', 3.8)
    T.put(box(0, s, 63, s), 'ms_paint_cream', 7.0)
    T.put(box(0, s + 1, 63, s + 1), 'ms_paint_cream', 3.4)
    T.put(YY > s + 1, 'ms_counter', 2.8 + .3 * np.clip((60 - YY) / 20, 0, 1))
    T.put(YY == s + 2, 'ms_counter', 1.8)


# ---- the gull outside on the sill. w white, g grey back, k black, y bill, r ring, l legs, d shade
GULLS = {
    'look': ['.........www...',
             '........wwwww..',
             '........wwkwyy.',
             '........wwwwyry',
             '.......wwwww...',
             '..gggggwwwww...',
             '.gGGGGggwwww...',
             'kkgGGGGgwwww...',
             '.kkkgggwwwd....',
             '...kddwwdd.....',
             '......l.l......'],
    'down': ['...............',
             '.........www...',
             '........wwwww..',
             '........wwwkw..',
             '.......wwwwwyy.',
             '..gggggwwwwwyy.',
             '.gGGGGggwwww.r.',
             'kkgGGGGgwwww...',
             '.kkkgggwwwd....',
             '...kddwwdd.....',
             '......l.l......'],
}
GULLS['press'] = ['...............',
                  '...............',
                  '...............',
                  '..ggggg........',
                  '.gGGGGgwwww....',
                  '.gGGGGGwwwww...',
                  'kkgGGGgwwkww...',
                  '.kkkggwwwwwy...',
                  '...kddwwd.yy...',
                  '......l.l.yr...']
GULLS['away'] = GULLS['look'][:2] + ['......yywkwww..',
                                      '.....ryywwww...',
                                      '.......wwwww...'] + GULLS['look'][5:]
GULL = dict(w=('ms_cloth_white', 8.8), d=('ms_cloth_white', 5.0), g=('ms_steel', 6.2), G=('ms_steel', 7.2), k=('ms_hair', .6), y=('ms_paint_yellow', 5.4), r=('ms_hair', 1.0), l=('ms_paint_yellow', 4.4))


def gull(T, art, how):
    x, foot = PLAN[art]['gull']
    T.sprite(GULLS[how], x - 7, foot, GULL)
    if how == 'press':                                                        # two short strokes where the bill taps the pane
        for dx, dy in ((6, -3), (7, -4), (6, -1), (7, -1)):
            T.dot(x + dx, foot + dy, 'ms_harbourwater', 7.6)


# ---- the food. Fried shrimp: d dark edge, g gold, G lit crumbs, t tail fan, T lit tail
SHRIMP = ['...dgTt',
          '.gGGg.T',
          'gGGg...',
          'GGgd...',
          'gGGGgg.',
          '.gGgGGg',
          '..dggd.']
FRY = dict(g=('ms_friedgold', 4.0), G=('ms_friedgold', 5.4), d=('ms_friedgold', 2.0), t=('ms_tomato', 3.4), T=('ms_tomato', 5.4))


SHADED = {**FRY, 'g': ('ms_friedgold', 3.6), 'G': ('ms_friedgold', 4.6), 'd': ('ms_friedgold', 2.6)}


def turnrows(rows, how):
    """A sprite turned by quarter turns (0-3), mirrored first when how is 4 or more."""
    a = np.array([list(r) for r in rows])
    if how >= 4:
        a = a[:, ::-1]
    return [''.join(r) for r in np.rot90(a, how % 4)]


def shrimp(T, x, y, how=0, gap=True, ink=FRY):
    """One curl with its middle at (x, y); gap: with the dark that parts it from what it lies on."""
    rows, x0, foot = turnrows(SHRIMP, how), int(round(x)) - 3, int(round(y)) + 3
    if gap:
        on = Tones().sprite(rows, x0, foot, FRY)
        T.put((shifted(on, 0, 1) | shifted(on, -1, 0)) & ~on & (T.step >= 0), 'ms_friedgold', 1.0)
    T.sprite(rows, x0, foot, ink)


PILE = [(LEFT + 6, 0, 0), (LEFT + 33, 0, 3), (LEFT + 19, -1, 5), (LEFT + 12, 1, 6), (LEFT + 26, 1, 0), (LEFT + 38, 1, 7), (LEFT + 16, 2, 2)]    # column, rows below the middle of the crumb, turn


def tray(T, y0, y1, crust):
    """Half a loaf with the cut side up: crumb from row y0 to y1 and the crust below it."""
    top = bun(LEFT, RIGHT, y0, y1)
    whole_ = top.copy()
    for k in range(1, crust + 1):
        whole_ |= shifted(top, 0, k)
    T.put(whole_, 'ms_poboycrust', whole(np.clip(4.6 - 1.0 * (YY - y1), 2.2, 5), 2))
    T.put(top, 'ms_poboycrust', 5.0)
    T.put(bun(LEFT + 1, RIGHT - 1, y0 + 1, y1), 'ms_poboycrumb', whole(5.0 - .5 * (vn(XX, YY * 1.6, 2.2, 3) > .62), 2))


def open_loaf(T, n, greens, reds, lid=True):
    """The split loaf: n shrimp on the lower half, handfuls of lettuce and slices of tomato on them."""
    if lid:
        tray(T, BASE - 16, BASE - 11, 2)
    tray(T, BASE - 9, BASE - 3, 3)
    for x, dy, how in PILE[:n]:
        shrimp(T, x, BASE - 7 + dy, how)
    for x in greens:
        lettuce(T, x, BASE - 9)
    for x in reds:
        tomato(T, x, BASE - 11)


LEAF = ['...G.GG..G.....',
        '.GGgGGgGGgGG.G.',
        'GgLGgLgGLgGLgGG',
        'gGgdGgGdgGgdGgg',
        '.gd.gdg.dg.gdg.']
GREEN = dict(G=('ms_lettuce', 6.0), g=('ms_lettuce', 4.2), d=('ms_lettuce', 2.0), L=('ms_lettuce', 7.8))


CALM = dict(G=('ms_lettuce', 4.6), g=('ms_lettuce', 4.0), d=('ms_lettuce', 3.0), L=('ms_lettuce', 5.0))      # inside the shut sandwich, in its shade


def lettuce(T, x, y):
    for dx in (-10, -4):
        T.sprite(LEAF, x + dx, y + 3, GREEN)


SLICE = ['..rrrrrr..',
         '.rRsRRsRr.',
         'rRsRRRRsRr',
         'rrRRsRRRrr',
         '.drrrrrrd.']
RED = dict(r=('ms_tomato', 3.4), R=('ms_tomato', 5.2), s=('ms_tomato', 7.6), d=('ms_tomato', 2.0))
GREENS, REDS = (LEFT + 10, LEFT + 30), (LEFT + 8, LEFT + 20, LEFT + 32)


def tomato(T, x, y):
    T.sprite(SLICE, x - 5, y + 2, RED)


def dome(T, y0, y1, dx0=0):
    """The upper half from outside: a rounded crust, lit from the window, with a pale split along it and a little crackle."""
    on = bun(LEFT + dx0, RIGHT - dx0, y0, y1)
    v = np.clip((YY - y0) / max(1, y1 - y0), 0, 1)
    T.put(on, 'ms_poboycrust', whole(np.clip(4.6 - 1.9 * v ** 1.4, 2.6, 4.6), 2))
    T.put(on & (vn(XX, YY * 2.4, 2.0, 8) > .74), 'ms_poboycrust', whole(np.clip(4.4 - 2.0 * v ** 1.4, 2.4, 5), 2))
    m = y0 + (y1 - y0) // 3
    T.put(on & box(LEFT + 6, m, RIGHT - 6, m), 'ms_poboycrust', 5.8)
    T.put(on & box(LEFT + 6, m + 1, RIGHT - 6, m + 1), 'ms_poboycrust', 3.4)


def shut_loaf(T, low):
    """The closed sandwich; low: how many rows it has been pressed down."""
    tray(T, BASE - 6, BASE - 3, 3)
    y = BASE - 8 + min(low, 2)
    T.put(bun(LEFT + 1, RIGHT - 1, y - 1, BASE - 3), 'ms_friedgold', 2.4)
    for x in range(LEFT + 4, RIGHT - 1, 6):
        shrimp(T, x, BASE - 5, (0, 5, 2, 7)[x // 6 % 4], False, SHADED)
    T.put(box(0, BASE - 2, 63, BASE) & bun(LEFT, RIGHT, BASE - 6, BASE), 'ms_poboycrust', whole(np.clip(4.6 - 1.0 * (YY - BASE + 3), 2.2, 5), 2))
    for x in (LEFT + 9, LEFT + 21, LEFT + 32):
        T.put(box(x - 4, y - 1, x + 4, y - 1), 'ms_tomato', 3.6)
        T.put(box(x - 2, y - 1, x + 1, y - 1), 'ms_tomato', 5.0)
    for x in (LEFT, LEFT + 13, LEFT + 27):
        T.sprite([r[:14] for r in LEAF[2:]], x, y + 2, CALM)
    dome(T, BASE - 17 + low, y - 1)


# the cut face of a half, turned a little to us, as tall as the loaf: c crust, W crumb, r R tomato, g G lettuce, f F shrimp cut through, d the dark between
CUT = ['..cccc.',
       '.cWWWWc',
       'cWWWWWc',
       'cWWWWWc',
       'cWWWWWc',
       'cWWWWWc',
       'crRRrRr',
       'gGLgGGg',
       'GgGGgLG',
       'dFWWFdF',
       'FFFWFdF',
       'dFFFFdd',
       'cWWWWWc',
       '.CWWWWC',
       '..CCCC.']
ENDS = {**CALM, 'c': ('ms_poboycrust', 4.6), 'C': ('ms_poboycrust', 2.8), 'W': ('ms_poboycrumb', 4.0), 'w': ('ms_poboycrumb', 3.2), 'r': RED['r'], 'R': RED['R'], 'f': SHADED['g'], 'F': SHADED['G'], 'd': ('ms_friedgold', 2.4)}
LOW = 3                                                                       # rows the sandwich stays pressed down


def halves(T, g):
    """The sandwich cut in two and drawn apart by g columns each way, the cut faces turned a little to us."""
    B = Tones()
    shut_loaf(B, LOW)
    mid = (LEFT + RIGHT) // 2
    rows = CUT if g > 2 else [r[0] + r[3] + r[6] for r in CUT]                # the faces come into view as the halves part
    n = len(rows[0])
    for side in (-1, 1):
        H = B.copy()
        off = (XX - mid) * side < n - 3
        H.step[off] = -1
        H.name[off] = -1
        beside = ((XX - mid) * side >= n - 3) & ((XX - mid) * side < n - 1) & (H.step > 1)
        H.step[beside] -= .8
        stack(T, H, side * g)
        T.sprite([r[::-1] if side > 0 else r for r in rows], mid - g - n + 2 if side < 0 else mid + g - 1, BASE, ENDS)


def lid_up(T, p):
    """The upper half on its way over: standing on its edge, then coming down with the crust to us."""
    if p == 0:
        on = bun(LEFT, RIGHT, BASE - 17, BASE - 9)
        T.put(on, 'ms_poboycrust', 2.8)
        T.put(bun(LEFT + 1, RIGHT - 1, BASE - 16, BASE - 9), 'ms_poboycrumb', whole(3.0 - .4 * (vn(XX, YY * 1.6, 2.2, 3) > .62), 2))
    else:
        dome(T, BASE - 17, BASE - 10)


def sheet(T, x0=0):
    T.put(box(5, 42, 62, 59), 'ms_deliwrap', 1.0)
    T.put(box(5, 58, 62, 59), 'ms_deliwrap', 1.4)


# ---- the wire basket
def basket(T, x, y, tipped, full):
    """A wire frying basket on its long handle; tipped: rolled over toward us, so that we look into its mouth."""
    wire = ('ms_steel', 5.8)
    T.put(box(x + 9, y - 1, x + 20, y), 'ms_steel', 6.4)
    T.put(box(x + 9, y, x + 20, y), 'ms_steel', 3.4)
    if tipped:
        body, mouth = bun(x - 9, x + 9, y - 6, y + 2), bun(x - 11, x + 11, y - 3, y + 5)
    else:
        body, mouth = poly([(x - 11, y - 2), (x + 12, y - 2), (x + 9, y + 7), (x - 8, y + 7)]), box(x - 11, y - 2, x + 11, y - 2)
    T.put(body & (np.mod(XX + YY, 3) != 0), 'ms_steel', 3.4)
    T.put(body & (np.mod(XX + YY, 3) == 0), 'ms_steel', 5.4)
    T.put(body & ~shifted(body, 0, 1), *wire)
    if tipped:
        T.put(mouth, *wire)
        T.put(bun(x - 10, x + 10, y - 2, y + 4), 'ms_steel', 2.4)
        T.put(bun(x - 10, x + 10, y - 2, y + 4) & (np.mod(XX - YY, 4) == 0), 'ms_steel', 4.0)
        for dx, dy, how in ((-6, 2, 0), (0, 1, 6), (6, 2, 3))[:full]:
            shrimp(T, x + dx, y + dy, how)
        T.put(mouth & ~shifted(mouth, 0, -1) & (np.abs(XX - x) > 6), *wire)
    else:
        for dx, dy, how in ((-6, -2, 1), (6, -2, 0), (0, -3, 5))[:full]:
            shrimp(T, x + dx, y + dy, how, False)
        T.put(body & (np.mod(XX + YY, 3) != 0), 'ms_steel', 3.4)
        T.put(body & (np.mod(XX + YY, 3) == 0), 'ms_steel', 5.4)
        T.put(mouth, *wire)
        T.put(body & ~shifted(body, 0, -1), *wire)


# ---- the hands: the two arms of one cook who stands on our side of the counter. Left hand, seen from its back, little finger first; s skin, l lit, n nail, d line between fingers
HANDS = {
    'flat': ['......nn.......',
             '...nn.ll.nn....',
             '...lldffdll....',
             '...ffdffdff....',
             'nn.ffdffdff....',
             'lldffdffdff....',
             'ffdffdffdff..ll',
             'ffdffdffdff..ll',
             'fssssllssss.fff',
             '.sssssslssssff.',
             '.ssssssssssss..',
             '.sssssssssss...',
             '..sssssssss....'],
    'rest': ['......nn.......',
             '...nn.ll.nn....',
             '...ll.ff.ll....',
             'nn.ff.ff.ff....',
             'll.ffdffdff....',
             'ffdffdffdff..nn',
             'fssssllssss.lff',
             '.sssssslssssff.',
             '.ssssssssssss..',
             '.sssssssssss...',
             '..sssssssss....'],
    'lid': ['......ll.......',
            '...ll.ff.ll....',
            'll.ff.ff.ff....',
            'ffdffdffdff....',
            'ffdffdffdff.nn.',
            'fssssllssssfll.',
            '.sssssslsssff..',
            '.sssssssssss...',
            '.ssssssssss....',
            '..sssssssss....'],
    'pinch': ['......nn.......',
              '...nn.ll.nn....',
              '...ll.ff.ll....',
              'nn.ff.ff.ff....',
              'll.ff.ff.ff....',
              'ffdffdffdff....',
              'fssssllssss....',
              '.sssssslsssss..',
              '.ssssssssssss..',
              '.sssssssssss...',
              '..sssssssss....'],
    'thumb': ['.............nn',
              '............lll',
              '............fff',
              '............ff.',
              '...........fff.',
              '...........ff..',
              '...............',
              '...............',
              '...............'],
    'hold': ['......ll......',
             '...ll.ff.ll...',
             'll.ffdffdff...',
             'ffdffdffdff...',
             'fssssssssssffn',
             'fssssllssssffn',
             '.ssssssllsss..',
             '.sssssssssss..',
             '..sssssssss...'],
}
SKIN = 3.3
UPPER, FORE = 51.0, 38.0                                                      # shoulder to elbow and elbow to wrist, in pixels, the same in every pose
SHOULDER = {-1: (5.0, 134.0), 1: (59.0, 134.0)}
ARMS = {}


def bend(a, b, side):
    """The elbow between shoulder and wrist, turned outward; the build stops when the wrist is out of reach."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    far = np.hypot(dx, dy)
    assert far <= UPPER + FORE, ('out of reach', a, b, round(float(far), 1))
    u = (UPPER ** 2 - FORE ** 2 + far ** 2) / (2 * far)
    h = np.sqrt(max(UPPER ** 2 - u ** 2, 0)) * side
    return a[0] + dx * u / far - dy * h / far, a[1] + dy * u / far + dx * h / far


def finger(T, how, x, y, side, lean_in):
    """One hand (or its thumb alone) with the wrist at column x, row y, each row moved inward by lean_in a row, and a dark edge where it lies on something."""
    rows = HANDS[how]
    out = []
    for j, row in enumerate(rows):
        d = int(round((len(rows) - 1 - j) * lean_in))
        out.append('.' * d + row + '.' * (4 - d))
    w = len(out[0])
    x0 = int(x) - 5 if side < 0 else int(x) + 5 - w + 1
    mask = T.sprite(out, x0, int(y), dict(s=('ms_skin', SKIN), f=('ms_skin', SKIN + .5), l=('ms_skin', SKIN + 1.0), n=('ms_skin', SKIN + 2.2), d=('ms_skin', SKIN - 1.5)), side > 0)
    if how == 'flat':                                                          # on the crust, which has nearly its own colour
        T.put(shifted(mask, 0, -1) & ~mask & (YY < y - 7), 'ms_poboycrust', 1.8)
    row = np.cumsum(mask, 1)
    outside = (row == 0) | (row == row[:, -1:])                                # not between two fingers
    edge = (shifted(mask, 1, 0) | shifted(mask, -1, 0)) & ~mask & outside & (T.name != T.index('ms_skin'))
    T.put(edge & (YY > y - len(rows) + 3) & (YY < (y - 6 if how == 'flat' else y - 2)), 'ms_skin', 1.6)


def arms(T, left, right, more=0.0):
    """Both arms; left, right: (shape, column and row of the wrist) or None when the hand is below the picture. The body leans in just as far as the farther hand asks, or more."""
    lean = more
    for side, h in ((-1, left), (1, right)):
        if h:
            a = SHOULDER[side]
            lean = max(lean, a[1] - (h[2] + np.sqrt((UPPER + FORE - 3) ** 2 - (h[1] - a[0]) ** 2)))
    for side, h in ((-1, left), (1, right)):
        if not h:
            continue
        how, x, y = h[:3]
        a = (SHOULDER[side][0], SHOULDER[side][1] - lean)
        e = bend(a, (x, y), side)
        ARMS.setdefault(side, []).append((round(float(np.hypot(e[0] - a[0], e[1] - a[1])), 1), round(float(np.hypot(x - e[0], y - e[1])), 1), round(float(lean), 1)))
        on = along((x + .5, y - .5), e, 3.9, 6.4)
        if how == 'hold':                                                      # the wrist stays below the handle
            on &= YY > y
        T.put((shifted(on, 1, 0) | shifted(on, -1, 0)) & ~on, 'ms_skin', 2.0)
        c = ((XX + .5 - x) * (e[1] - y) - (YY + .5 - y) * (e[0] - x)) / FORE        # across the arm, from -6 to 6
        T.put(on, 'ms_skin', whole(SKIN + .1 - .16 * c, 2))
        lean_in = 0 if how in ('hold', 'lid') else float(np.clip((x - e[0]) * -side / (e[1] - y), 0, .2))     # the fingers go on in the direction of the arm
        if how == 'hold':
            x, y = x - 4, y + 4
        if len(h) > 3 or how == 'pinch':
            finger(T, 'thumb', x, y, side, lean_in)
            bring(T, h, side)
        finger(T, how, x, y, side, lean_in)
        if how == 'hold':                                                      # the end of the handle, behind the hand
            T.put(box(x + 6, y - 6, x + 8, y - 6), 'ms_steel', 6.4)
            T.put(box(x + 6, y - 5, x + 8, y - 5), 'ms_steel', 3.4)


# ---- the tale, by pose
def knife(T, x):
    """It lies flat on the counter all the time."""
    T.put(box(x, 61, x + 16, 62), 'ms_steel', 7.6)
    T.put(box(x + 1, 62, x + 16, 62), 'ms_steel', 5.4)
    T.dot(x, 62, 'ms_counter', 2.8)
    T.put(box(x + 17, 61, x + 26, 62), 'ms_haywood', 2.2)
    T.put(box(x + 17, 61, x + 26, 61), 'ms_haywood', 4.0)


GULL_IS = {0: 'look', 5: 'down', 8: 'press', 10: 'down', 13: 'look', 15: 'down', 16: 'press', 18: 'down', 19: 'press', 20: 'down', 22: 'away'}
STRAY = (5, 46)
SWEEP = {30: 24, 31: 0, 0: 0, 1: 0, 2: 0, 3: 0, 4: 0, 5: 7, 6: 21}     # columns the basket stands from the middle of its pour
UPRIGHT = (5, 6, 30)
LEFTOVER = {0: 3, 1: 2, 2: 1, 3: 0, 31: 3}                                    # what one sees in the tipped basket
DOWN = [0, 1, 1, 2, 3, 3, 4]                                                  # the pose in which each shrimp of the pile lands
HOP = {True: {1: (11, 40), 2: (12, 45), 3: (8, 41)}, False: {1: (12, 45), 2: (9, 47), 3: (6, 45)}}      # the one that bounces off the end of the loaf; on the face it stays below the sill
GO = 21                                                                       # the cook takes the lost shrimp away, the finished sandwich goes to the right and the next loaf comes in right behind it
SLIDE = [7, 11, 16, 21, 26, 34, 43, 50, 56, 60]
G1, G2 = GREENS
R1, R2, R3 = REDS
GREEN_AT = {0: 0, 7: 1, 8: 2}
RED_AT = {0: 0, 9: 1, 10: 2, 11: 3}
# who holds what where: shape of the hand, column and row of the wrist, what it brings
LEFT_AT = {0: ('rest', 7, 62), 6: ('pinch', 9, 60, 'leaf'), 7: ('pinch', G1 - 3, 57), 8: ('pinch', 9, 60, 'slice'), 9: ('pinch', R1 - 4, 56), 10: ('pinch', 15, 60, 'slice'), 11: ('pinch', R2 - 4, 56),
           12: ('lid', LEFT, 47), 13: ('lid', LEFT + 1, 48), 14: ('flat', LEFT + 8, 56), 15: ('flat', LEFT + 8, 58), 19: ('rest', LEFT - 4, 60), 20: ('pinch', 3, 56, 'stray'), 21: ('pinch', 3, 62, 'stray'), 22: None,
           24: ('rest', 1, 63), 25: ('rest', 8, 63), 26: ('rest', 16, 63), 27: ('rest', 22, 63), 28: ('rest', 18, 63), 29: ('rest', 11, 63), 30: ('rest', 7, 62)}
RIGHT_AT = {0: None, 7: ('pinch', 57, 60, 'leaf'), 8: ('pinch', G2 + 3, 57), 9: ('pinch', 58, 60, 'slice'), 10: ('pinch', R3 + 4, 56), 11: ('lid', RIGHT, 49),
            12: ('lid', RIGHT, 47), 13: ('lid', RIGHT - 1, 48), 14: ('flat', RIGHT - 8, 56), 15: ('flat', RIGHT - 8, 58), 16: ('rest', 47, 63), 17: ('rest', 41, 63), 18: ('flat', RIGHT - 8, 58), 19: ('rest', RIGHT + 4, 60),
            21: ('rest', 60, 60), 22: ('rest', 64, 60), 23: None}


def bring(T, h, side):
    """What a hand holds between fingers and thumb."""
    if len(h) > 3:
        x, y = h[1] - 4 * side, h[2] - 11
        if h[3] == 'stray':
            shrimp(T, x - 1, y + 2, 3)
        else:
            (lettuce if h[3] == 'leaf' else tomato)(T, x, y)


def fallen(T, p, art):
    """Shrimp on their way from the lip of the basket to the bread."""
    bx, by = PLAN[art]['pour']
    q = p if p < 16 else p - BEATS
    for i, ((x, dy, how), t) in enumerate(zip(PILE, DOWN)):
        k = .5 - .28 * (i % 2)                                               # one pose in the air, two never side by side
        if t - q == 1:
            top, end = by + 8, BASE - 7 + dy
            shrimp(T, x + (bx - 2 - x) * (1 - k) * .3, top + (end - top) * k, how, not art and i > 0)     # on the face they fall in front of the filling and need the dark round them


def sandwich(p):
    """What lies on the paper in pose p."""
    S = Tones()
    sheet(S)
    if p < 12:
        open_loaf(S, sum(t <= p for t in DOWN), GREENS[:at_pose(GREEN_AT, p)], (R1, R3, R2)[:at_pose(RED_AT, p)])
    elif p < 14:
        open_loaf(S, 7, GREENS, REDS, False)
        lid_up(S, p - 12)
    elif p < 18:
        shut_loaf(S, {14: 0, 15: 4}.get(p, LOW))
        if p == 17:
            m = (LEFT + RIGHT) // 2
            S.put(box(m, BASE - 16 + LOW, m, BASE), 'ms_poboycrust', 1.0)
    else:
        halves(S, 2 if p == 18 else 4)
    return S


def scene(p, art):
    p %= BEATS
    T = still(art)
    gull(T, art, at_pose(GULL_IS, p))
    room(T, art)
    knife(T, 18 if p == 17 else 24)
    if p < GO:
        stack(T, sandwich(p))
    else:
        dx = SLIDE[min(p - GO, len(SLIDE) - 1)]
        stack(T, sandwich(GO - 1), dx)
        S = Tones()
        sheet(S)
        open_loaf(S, 0, (), ())
        stack(T, S, dx - SLIDE[-1])
    if 3 < p < GO - 1:
        shrimp(T, *STRAY, 3)
    if p in HOP[art]:
        shrimp(T, *HOP[art][p], p % 4, False)
    left, right = at_pose(LEFT_AT, p), at_pose(RIGHT_AT, p)
    more = 0
    fallen(T, p, art)
    if p in SWEEP:
        bx, by = PLAN[art]['pour']
        x = bx + SWEEP[p]
        basket(T, x, by, p not in UPRIGHT, 3 if p == 30 else LEFTOVER.get(p, 0))
        right, more = ('hold', x + 28, by + 1), 40
    arms(T, left, right, more)
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


def still(art):
    if art not in _STILL:
        T = Tones()
        harbour(T, art)
        pier(T, art)
        boat(T, 46, PLAN[art]['sea'] + (4 if art else 2), 15 if art else 11)
        _STILL[art] = T
    return _STILL[art].copy()


_STILL = {}


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = [np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)]
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], "shrimp po'boy")


if __name__ == '__main__':
    skies = {'harbour sky': [(r, pk.shade('ms_harbour', s)) for r, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
