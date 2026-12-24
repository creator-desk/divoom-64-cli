"""elfreths-alley-snow: blue hour and fresh snow in Elfreth's Alley, Philadelphia; a neighbour taps at a lit window and the cat inside turns its back; Pennsylvania, on a 64x64 LED panel.

The picture. A lane barely wider than a cart, seen along its length: brick fronts of unlike widths and heights close on both sides, shutters in green, blue and black, snow along every gutter and sill, one iron lamp with its pool of gold. Beside us at the right is a lit
ground-floor window with a black and white cat on the sill inside. Beyond it are the neighbour's blue door and stone step.

The story, once a loop (48 frames at 200 ms, on a three-frame beat, 32 poses). A neighbour in a big mustard scarf taps on the pane. The cat looks, shuts its eyes and turns its back, nose in the air. The neighbour shrugs, waves and goes home. The cat looks over
its shoulder; and once the door is shut it is up at the glass with a paw on the pane, looking after them. The door opens again, and the cat sits as if nothing had happened.

How the loop closes. The neighbour goes in at their own door and comes out of the same door, both in view. The footprints never change: the lane is already trodden, an earlier walker's line lies in the fresh snow at the left, and the neighbour always takes the same
trodden trail. Near flakes fall 64 rows a loop and far ones 32, and each sways by one whole wave.

The face. The lane runs toward the left-hand side, so that the clock and date have the near house's plain brick, and nothing changes at columns 10 to 54 above row 28. In the art the eye's row is higher, the lens longer and the houses lower: more roofs, more windows and a wider sky.

Facts, from written sources (the encyclopedia articles on the alley and the landmark's own pages): opened in the first years of the 1700s as a cart way between Front and Second Streets; 32 small brick houses in the Georgian and Federal styles, shoulder to shoulder, with
shutters; stone paving with narrow brick footways. From general knowledge only: a width of 4 to 5 metres, two to three floors, iron lamp posts.

Where it departs from them. The houses, their colours and their order are invented. On the face the near ones are drawn far taller than the real 7 to 9 metres, up past the panel's edge, to make the clock's wall. The trodden way shows brick for its whole width, where the real lane has stone in
the middle. The street at the lane's end is invented. The flags, plaques and numbers of the real houses are left out, and nothing is written anywhere.

Scale. One camera in metres, the eye at 1.5 m; from front to front it is 4.1 m in the art and 4.2 m on the face. Where the neighbour stands a metre is about 12 px in the art and 11 px on the face, and the neighbour is 24 px tall with the hat. The head is 7 px wide and the cat 13 px tall, both about twice
too large, so that they can be read.

New here: the ramps `pa_alleybrick`, `pa_worn` and `pa_tuxedo`; `house` (a front, its gable, roof and chimney, on the camera of the Australian lane), `ridge`, `pane`, `door`, `slab`, `snow` with its trodden way, `prints`, `lamppost`, `glow` (warm light laid on snow and brick), `snowfall`; the cat's five drawings and the neighbour's.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'elfreths-alley-snow'
FRAMES, SPEED = 48, 200
META = {"title": "Elfreth's Alley", "category": "creative",
        "description": "Blue hour and fresh snow in Elfreth's Alley, Philadelphia: a neighbour taps at a lit window, and the cat turns its back, until the neighbour has gone home. "
                       "#philadelphia #snow #cat #pixelart"}
# the series' light text pair, for the shaded brick
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- added for this lane
    'pa_alleybrick': pk.make_ramp(['#1C1430', '#3C2440', '#683C4C', '#9A5E58', '#CC9078', '#F2D0B0']),   # brick at the blue hour that still remembers its red; warmer than pa_brickshade
    'pa_worn': pk.make_ramp(['#20203E', '#3E3654', '#665668', '#94808A', '#C2B0B0', '#EADCD4']),   # brick paving with trodden snow in its joints
    'pa_tuxedo': pk.make_ramp(['#0C0A18', '#1C1828', '#383040', '#6A5A62', '#B4A49C', '#FCF2E0']),   # a black and white cat: black coat (0-2), warm rim (4), shirt front (8-10)
    # ---- from the opener
    'pa_bluehour': pk.make_ramp(['#0E1C4E', '#1C3678', '#325E9E', '#6490B4', '#AEC0B8', '#F6DCA8']),
    'pa_nightsnow': pk.make_ramp(['#101A3C', '#20305A', '#384E7C', '#5C76A0', '#92A6C2', '#D4DCE4']),
    'pa_brickshade': pk.make_ramp(['#181630', '#342442', '#5A3850', '#865866', '#B48C8C', '#E4CCC0']),
    'pa_shutter_green': pk.make_ramp(['#0A1C26', '#143830', '#245A44', '#4C8464', '#94B490', '#DEE8CC']),
    'pa_shutter_blue': pk.make_ramp(['#101A3A', '#1E3460', '#345888', '#6486AC', '#A6BCCC', '#E6ECE6']),
    'pa_shutter_black': pk.make_ramp(['#0A0C1A', '#1A1C2C', '#303442', '#545A66', '#8C9094', '#D0D0C8']),
    'pa_trim': pk.make_ramp(['#444A6E', '#7C82A0', '#B0B2BE', '#D8D4CC', '#F2EAD8', '#FFFAEC']),
    'pa_stone': pk.make_ramp(['#282A44', '#504E60', '#7E7878', '#ACA294', '#D6CAB0', '#F8EED2']),
    'pa_timber': pk.make_ramp(['#1A1426', '#3A2A32', '#66483C', '#967050', '#C8A074', '#F0D6A8']),
    'pa_window': pk.make_ramp(['#3A1C38', '#74383A', '#BE6C36', '#EEA648', '#FFD47E', '#FFF4D2']),
    'pa_lamp': pk.make_ramp(['#44243C', '#8C4838', '#D48436', '#F8BA54', '#FFE092', '#FFF9DE']),
    'pa_glass': pk.make_ramp(['#0E1A34', '#203858', '#406280', '#7298AC', '#B0CACC', '#ECF4EA']),
    'pa_paint_red': pk.make_ramp(['#340E2C', '#6E1A32', '#B02E34', '#DE523E', '#F6966E', '#FFDAB8']),
    'pa_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
    'pa_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'pa_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'pa_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'pa_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'pa_wool': pk.make_ramp(['#2E2A3E', '#5A5058', '#8E7E74', '#BEAC94', '#E4D6BC', '#FCF6E4']),
    'pa_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'pa_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'pa_cloth_rust': pk.make_ramp(['#30162E', '#6A2C32', '#A84E32', '#D67C48', '#F4B07C', '#FFE2BE']),
})
FINE = ('pa_bluehour', 'pa_nightsnow',)   # quarter steps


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


# ---- the lane: one camera in metres for both versions. The face's lane lies farther left and lower, so that the clock has one plain wall.

# mid: the column the lane runs toward; level: the row of the eye; lens: pixels to a metre at one metre; left, right: metres from the eye to each row of fronts; pane: how near and how far the cat's window reaches, metres away; sill, head: its foot and top above the paving;
# door: the neighbour's door, metres away; lamp: metres away
PLAN = {
    True: dict(mid=19, level=33, lens=56.0, left=1.9, right=2.2, pane=(2.92, 4.6), sill=0.72, rail=1.84, head=2.62, door=(5.9, 7.9), lamp=8.6),
    False: dict(mid=8, level=41, lens=50.0, left=1.35, right=2.85, pane=(2.98, 4.6), sill=0.74, rail=1.86, head=2.3, door=(6.0, 8.0), lamp=8.0),
}
EYE, END = 1.5, 34.0                      # the eye's height, where the lane meets the next street: metres


def spot(art, x, h, z):
    """Where a point x metres right of the eye, h up and z away stands on the panel."""
    P = PLAN[art]
    return P['mid'] + x * P['lens'] / z, P['level'] + (EYE - h) * P['lens'] / z


def wall(art, side):
    """A row of fronts, left (-1) or right (1): the pixels on its side, and each one's distance and height in metres."""
    P = PLAN[art]
    off = side * (XX + 0.5 - P['mid'])
    s = np.maximum(off / P['left' if side < 0 else 'right'], 1e-3)
    return off > 0, P['lens'] / s, EYE + (P['level'] - YY - 0.5) / s


def on_wall(art, side, z0, z1, h0, h1):
    """The pixels of a front's rectangle: from z0 to z1 metres away and from h0 to h1 metres up."""
    on, z, h = wall(art, side)
    return on & (z >= z0) & (z < z1) & (h >= h0) & (h < h1)


def edge(art, side, out=0.0):
    """How far right of the eye a front lies, or a thing that stands `out` metres proud of it."""
    return side * (PLAN[art]['left' if side < 0 else 'right'] - out)


def slab(T, art, side, z0, z1, h, out, thick, top, front, end=None):
    """A ledge, a sill or a step that stands proud of a front: its top when it lies below the eye, the side toward the lane and the end toward us, each a (ramp, step)."""
    x, y = edge(art, side), edge(art, side, out)
    p = [spot(art, *q) for q in ((x, h, z0), (x, h, z1), (y, h, z1), (y, h, z0), (y, h - thick, z1), (y, h - thick, z0), (x, h - thick, z0))]
    if h < EYE:
        T.put(poly(p[:4]), *top)
    T.put(poly([p[3], p[2], p[4], p[5]]), *front)
    T.put(poly([p[0], p[3], p[5], p[6]]), *(end or front))


# the houses, side by side, none like its neighbour: side, near end, far end, eaves on the face and in the art (metres), ramp, step
ROW = [
    (1, 0.5, 5.55, 14.0, 9.4, 'pa_alleybrick', 2.9), (1, 5.55, 9.3, 13.0, 7.0, 'pa_brickshade', 3.5), (1, 9.3, 14.5, 14.5, 8.6, 'pa_alleybrick', 3.6), (1, 14.5, 20.0, 6.6, 6.2, 'pa_brickshade', 4.4), (1, 20.0, END, 8.0, 7.6, 'pa_alleybrick', 4.6),
    (-1, 0.5, 6.7, 8.0, 7.6, 'pa_brickshade', 3.0), (-1, 6.7, 11.0, 6.4, 6.0, 'pa_alleybrick', 3.4), (-1, 11.0, 17.0, 8.4, 8.2, 'pa_brickshade', 4.0), (-1, 17.0, 23.0, 6.4, 6.0, 'pa_alleybrick', 4.4), (-1, 23.0, END, 7.6, 7.4, 'pa_brickshade', 4.8),
]
# windows: side, near end, far end, foot, top, lit step (or None: dark glass), curtain, shutters (ramp, step) or None. One sash rail each, never two bars.
PANES = {
    True: [(1, 6.3, 7.5, 3.7, 5.3, None, 'half', ('pa_shutter_blue', 3.6)), (1, 10.2, 11.7, 3.9, 5.6, 5.6, 'side', ('pa_shutter_green', 4.0)), (1, 10.4, 11.9, 0.9, 2.5, None, None, ('pa_shutter_green', 4.0)), (1, 12.6, 13.8, 6.4, 7.7, None, None, None),
           (1, 15.4, 17.2, 0.9, 2.4, 5.8, None, ('pa_shutter_black', 2.8)), (1, 16.0, 17.6, 3.6, 5.0, None, None, None), (1, 22.5, 26.0, 3.8, 5.4, 5.6, None, None), (1, 24.0, 27.0, 1.0, 2.4, 5.0, None, None),
           (-1, 5.15, 5.95, 3.7, 5.5, None, 'half', ('pa_shutter_green', 3.4)), (-1, 5.2, 5.9, 0.9, 2.5, 5.4, 'half', ('pa_shutter_green', 3.4)), (-1, 7.5, 8.7, 3.4, 4.9, 5.8, 'side', ('pa_shutter_blue', 4.0)),
           (-1, 12.2, 14.2, 0.9, 2.6, 5.6, None, ('pa_shutter_black', 2.8)), (-1, 12.0, 13.8, 3.8, 5.5, None, None, ('pa_shutter_black', 2.8)), (-1, 14.0, 16.0, 6.2, 7.3, 5.0, None, None), (-1, 18.5, 21.0, 1.0, 2.6, 5.4, None, None), (-1, 25.0, 29.0, 3.4, 5.2, 5.2, None, None)],
    False: [(1, 10.4, 11.8, 0.9, 2.5, 5.4, 'side', ('pa_shutter_green', 4.0)), (1, 10.6, 11.9, 3.7, 5.1, None, None, ('pa_shutter_green', 3.2)), (1, 15.4, 17.2, 0.9, 2.4, 5.8, None, ('pa_shutter_black', 2.8)), (1, 16.2, 17.8, 3.6, 5.0, None, None, None),
            (1, 22.5, 26.0, 3.8, 5.4, 5.6, None, None),
            (-1, 7.5, 9.0, 0.9, 2.5, 5.4, 'half', ('pa_shutter_blue', 4.0)), (-1, 7.7, 9.0, 3.4, 4.9, None, None, ('pa_shutter_blue', 4.0)), (-1, 12.2, 14.2, 3.6, 5.3, 5.6, None, ('pa_shutter_black', 2.8)), (-1, 18.5, 21.0, 1.0, 2.6, 5.4, None, None)],
}
# doors other than the neighbour's: side, near end, far end, ramp, step
DOORS = [(1, 12.6, 14.0, 'pa_shutter_black', 2.6), (1, 18.2, 19.6, 'pa_paint_red', 3.6), (-1, 9.6, 10.6, 'pa_paint_red', 3.2), (-1, 15.0, 16.4, 'pa_shutter_blue', 4.4)]


def sky(T, art):
    """The last clear light: straw low down at the lane's end, deep blue over the roofs."""
    y = YY - PLAN[art]['level']
    T.put(YY >= 0, 'pa_bluehour', whole(np.interp(y, [-41, -30, -20, -13, -8, -4], [1.4, 2.0, 3.0, 4.6, 6.6, 8.0] if art else [1.4, 1.8, 2.8, 4.6, 6.6, 8.0]), 4))


def beyond(T, art):
    """The far side of the next street: one low house with a snowy roof, a lit window and a dark one."""
    P = PLAN[art]
    s = P['lens'] / (END + 7)
    top, foot = P['level'] - 4.3 * s, P['level'] + EYE * s
    m = P['mid']
    T.put((YY >= top) & (YY <= foot + 2), 'pa_brickshade', 4.6)
    T.put((YY >= top - 1.5) & (YY < top), 'pa_nightsnow', 7.0)
    T.put(box(m - 2, round(P['level'] - 1.6 * s), m - 1, round(P['level'] - 0.2 * s)), 'pa_window', 5.8)
    T.put(box(m + 2, round(P['level'] - 2.8 * s), m + 2, round(P['level'] - 1.8 * s)), 'pa_window', 5.0)


def ridge(T, a, b, step):
    """A line of snow one pixel thick and without gaps from a to b, along a gutter or up a gable."""
    n = int(max(abs(b[0] - a[0]), abs(b[1] - a[1]), 1) * 2)
    for i in range(n + 1):
        T.dot(np.floor(a[0] + (b[0] - a[0]) * i / n), np.floor(a[1] + (b[1] - a[1]) * i / n) - 1, 'pa_nightsnow', step)


def house(T, art, side, z0, z1, eave, ramp, step):
    """One house: the snow on its roof, the gable end that shows over a lower neighbour, a chimney, the front with its courses and its cornice."""
    x = edge(art, side)
    deep, rise = side * 3.0, 2.3
    zz = max(z0, 1.0)
    T.put(poly([spot(art, x, eave, zz), spot(art, x, eave, z1), spot(art, x + deep, eave + rise, z1), spot(art, x + deep, eave + rise, zz)]), 'pa_nightsnow', 5.4)
    if z0 > 5:
        c = (z0 * 0.4 + z1 * 0.6)
        T.put(poly([spot(art, x + deep * 0.62, eave + 1.0, c), spot(art, x + deep * 0.62, eave + 2.9, c), spot(art, x + deep * 0.92, eave + 2.9, c), spot(art, x + deep * 0.92, eave + 1.0, c)]), 'pa_brickshade', step - 0.4)
        T.put(poly([spot(art, x + deep * 0.62, eave + 2.9, c), spot(art, x + deep * 0.62, eave + 3.2, c), spot(art, x + deep * 0.92, eave + 3.2, c), spot(art, x + deep * 0.92, eave + 2.9, c)]), 'pa_nightsnow', 6.6)
        T.put(poly([spot(art, x, 0, z0), spot(art, x, eave, z0), spot(art, x + deep, eave + rise, z0), spot(art, x + 2 * deep, eave, z0), spot(art, x + 2 * deep, 0, z0)]), ramp, step - 0.9)
        ridge(T, spot(art, x, eave, z0), spot(art, x + deep, eave + rise, z0), 6.8)
    on, z, h = wall(art, side)
    on &= (z >= z0) & (z < z1) & (h < eave) & (h >= -0.1)
    tone = step + 0.5 * (vn(z * 1.7, h * 1.3, 1.0, 11 + int(z0) + 5 * side) - 0.5) - 0.5 * np.clip(0.6 - h, 0, 0.6)
    T.put(on, ramp, whole(tone, 2))
    # brick: broken pieces of courses that run to the vanishing point, close in tone, some a little paler and some darker
    pitch = 0.30 if z0 < 5 else 0.62
    course = np.floor(h / pitch)
    piece = np.floor(np.log(z) * (9.0 if z0 < 5 else 13.0) + 5 * _hash(course, side, 3))
    q = _hash(piece, course, 5 + int(z0))
    row = np.abs(h / pitch - course - 0.5) < np.clip(0.52 * z / PLAN[art]['lens'] / pitch, 0.12, 0.5)
    fade = z < (6 if z0 < 5 else 15)
    T.lift(on & row & fade & (q < np.where(h < 0.8, 0.26, (0.15 if art else 0.09) if z0 < 5 else 0.24)), -0.5)
    T.lift(on & row & fade & (q > np.where(h < 0.8, 0.84, (0.91 if art else 0.95) if z0 < 5 else 0.86)), 0.5)
    T.put(on & (h > eave - np.maximum(0.3, 0.045 * z)), 'pa_trim', 0.6)              # the cornice, with snow along the gutter
    ridge(T, spot(art, x, eave, zz), spot(art, x, eave, z1), 7.0)


def pane(T, art, side, z0, z1, h0, h1, lit, curtain, shutters):
    """A window along the lane: glass, one sash rail, a pale lintel, snow on the sill, a shutter folded back at each side."""
    if shutters:
        w = (z1 - z0) * 0.42
        for a, b in ((z0 - w, z0), (z1, z1 + w)):
            on = on_wall(art, side, a, b, h0 - 0.05, h1 + 0.05)
            T.put(on, *shutters)
            T.lift(on & on_wall(art, side, a, b, h1 - 0.25, h1 + 0.05), 0.8)
    on = on_wall(art, side, z0, z1, h0, h1)
    _, z, h = wall(art, side)
    if lit is None:
        T.put(on, 'pa_glass', whole(1.6 + 1.6 * (h - h0) / (h1 - h0), 2))
    else:
        T.put(on, 'pa_window', whole(lit + 0.7 * (h - h0) / (h1 - h0), 2))
    if curtain == 'half':
        T.put(on & (h < h0 + 0.45 * (h1 - h0)), 'pa_paint_cream', 4.0 if lit else 1.8)
    elif curtain == 'side':
        T.put(on & (z > z1 - 0.35 * (z1 - z0)), 'pa_cloth_rust', 4.2 if lit else 1.8)
    if z0 < 12 and curtain != 'half':
        k = h0 + 0.52 * (h1 - h0)
        T.put(on & (np.abs(h - k) < 0.5 * z / PLAN[art]['lens']), 'pa_trim', 1.6)
    slab(T, art, side, z0 - 0.1, z1 + 0.1, h0, 0.14, 0.02 * z0, ('pa_nightsnow', 7.0), ('pa_nightsnow', 7.0))


def door(T, art, side, z0, z1, ramp, step):
    """A front door under a plain head, a stone step with snow on it."""
    T.put(on_wall(art, side, z0 - 0.22, z1 + 0.22, 0.2, 2.75), 'pa_trim', 1.0)
    on = on_wall(art, side, z0, z1, 0.3, 2.5)
    T.put(on, ramp, step)
    T.put(on_wall(art, side, z0, z1, 2.18, 2.5), 'pa_window', 5.6)
    T.lift(on_wall(art, side, z0 + 0.3 * (z1 - z0), z1 - 0.25 * (z1 - z0), 0.6, 1.1), -0.6)
    steps(T, art, side, z0, z1)


def steps(T, art, side, z0, z1):
    slab(T, art, side, z0 - 0.15, z1 + 0.15, 0.28, 0.6, 0.28, ('pa_nightsnow', 7.2), ('pa_stone', 1.6), ('pa_stone', 1.2))


def ground(art):
    """For each pixel of the lane's floor the place it shows: metres right of the eye and metres away."""
    s = np.maximum((YY + 0.5 - PLAN[art]['level']) / EYE, 0.05)
    return (XX + 0.5 - PLAN[art]['mid']) / s, PLAN[art]['lens'] / s


def track(art, z):
    """The middle of the trodden way, metres right of the eye, at a distance z: it wanders a little."""
    c = (PLAN[art]['right'] - PLAN[art]['left']) / 2
    return c + 0.16 * np.sin(z * 0.9) + (0.05 if art else -0.10) * np.clip(5 - z, 0, 3)


def snow(T, art):
    """The floor: fresh snow, banked along the fronts, and a trodden way down the middle where the brick paving shows."""
    P = PLAN[art]
    x, z = ground(art)
    on = (YY > P['level']) & (x > -P['left'] - 0.05) & (x < P['right'] + 0.05) & (z < END + 9)
    st = 6.0 + 0.8 * (vn(x * 1.3, np.log(z) * 5, 1.0, 31) - 0.5) - 0.7 * np.clip((6 - z) / 3, 0, 1)
    side = np.minimum(x + P['left'], P['right'] - x)
    st = st + 0.7 * (side < 0.35) * (z > 3.5)
    T.put(on, 'pa_nightsnow', whole(st, 4))
    d = np.abs(x - track(art, z))
    rag = 0.36 + 0.26 * (vn(x * 2.0 + 9, np.log(z) * 11, 1.0, 33) - 0.5)
    worn = on & (d < rag) & (z < 26)
    T.put(on & (d < rag + 0.16) & (z < 26), 'pa_nightsnow', 5.0)
    row = np.floor(np.log(z) / 0.075)
    brick = np.floor(x / 0.3 + 0.5 * (row % 2))
    bare = worn & (_hash(brick, row, 37) < 0.80)
    T.put(worn, 'pa_nightsnow', 4.6)
    T.put(bare, 'pa_worn', whole(3.6 + 1.1 * (_hash(brick, row, 38) - 0.5), 2))


def prints(T, art):
    """A line of footprints in the fresh snow, and the neighbour's own between their own step and the cat's window: left, right, left, always the same ones, a trodden trail."""
    # an earlier walker's line in the fresh snow at the left, coming toward us
    for i in range(14):
        z = 2.3 * 1.17 ** i
        x = (-0.62 if art else -0.42) - 0.02 * z + (0.17 if i % 2 else -0.17)
        c, r = (int(np.floor(v)) for v in spot(art, x, 0, z))
        w, t = (3, 2) if z < 3.6 else (2, 1) if z < 9 else (1, 1)
        soft = T.isa('pa_nightsnow')
        T.put(box(c, r, c + w - 1, r + t - 1) & soft, 'pa_nightsnow', 3.4)
        if w > 1:
            T.put(box(c, r + t, c + w - 1, r + t) & soft, 'pa_nightsnow', 7.0)
    a, b = trail(art)
    n = 7
    for i in range(n):
        u = i / (n - 1.0)
        z = 1 / ((1 - u) / a[1] + u / b[1])
        x = a[0] + (b[0] - a[0]) * u + (0.13 if i % 2 else -0.13)
        c, r = spot(art, x, 0, z)
        c, r = int(round(c)), int(round(r))
        T.put(box(c, r, c + (1 if z < 6.4 else 0), r) & T.isa('pa_nightsnow', 'pa_worn'), 'pa_nightsnow', 3.0)


def trail(art):
    """Where the trail begins and ends: metres right of the eye and metres away, at the door's step and before the window."""
    P = PLAN[art]
    return (P['right'] - 1.0, P['door'][0] + 0.4), (P['right'] - 0.62, P['pane'][1] + 0.1)


def lamppost(T, art):
    """A black iron post on the left with a glass lantern on top, no arm across it."""
    P = PLAN[art]
    x, z = -P['left'] + 0.45, P['lamp']
    c, foot = spot(art, x, 0, z)
    _, top = spot(art, x, 2.9, z)
    c, foot, top = int(round(c)), int(round(foot)), int(round(top))
    T.put(box(c, top, c, foot), 'pa_shutter_black', 1.4)
    T.put(box(c - 1, foot, c + 1, foot), 'pa_shutter_black', 1.8)
    T.sprite(['.s.', 'sss', 'kkk', 'gGg', 'gGg', 'lgl', '.k.'], c - 1, top, dict(s=('pa_nightsnow', 7.6), k=('pa_shutter_black', 1.4), g=('pa_lamp', 7.0), G=('pa_lamp', 9.6), l=('pa_shutter_black', 2.4)))
    return c, foot, top - 3


def fronts(T, art):
    for side, z0, z1, hf, ha, ramp, step in sorted(ROW, key=lambda r: -r[1]):
        house(T, art, side, z0, z1, ha if art else hf, ramp, step)
    for s, a, b, ramp, step in sorted(DOORS, key=lambda r: -r[1]):
        door(T, art, s, a, b, ramp, step)
    for w in sorted(PANES[art], key=lambda r: -r[1]):
        pane(T, art, *w)


# ---- the cat's window and the neighbour's door

def glass(art):
    P = PLAN[art]
    return on_wall(art, 1, *P['pane'], P['sill'], P['head'])


def near_window(T, art):
    """The lit window beside us: a frame, the warm room, a curtain tied back at the near side, a shutter at each side."""
    P = PLAN[art]
    z0, z1 = P['pane']
    for a, b in ((z1 + 0.16, z1 + 0.86), (z0 - 0.6, z0 - 0.1)):
        on = on_wall(art, 1, a, b, P['sill'], P['head'] + 0.04)
        T.put(on, 'pa_shutter_green', 3.6)
        T.lift(on & on_wall(art, 1, a + 0.2, b - 0.14, P['sill'] + 0.2, P['head'] - 0.2), -0.9)
    T.put(on_wall(art, 1, z0 - 0.1, z1 + 0.16, P['sill'], P['head'] + 0.13), 'pa_trim', 1.8)
    room = glass(art)
    _, z, h = wall(art, 1)
    T.put(room, 'pa_window', whole(5.0 + 1.0 * np.clip((h - P['sill']) / 1.6, 0, 1) + 0.5 * np.clip((z - 3) / 1.5, 0, 1), 2))
    fold = P['pane'][0] + 0.10 + 0.34 * np.clip((h - 1.0) / 1.5, 0, 1)
    T.put(room & (z < fold), 'pa_cloth_rust', whole(4.6 - 0.8 * (np.floor(XX) % 3 == 0), 2))


def near_frame(T, art):
    """What lies in front of the cat: the sash rail, and the snow on the outer sill."""
    P = PLAN[art]
    z0, z1 = P['pane']
    _, z, h = wall(art, 1)
    T.put(glass(art) & (np.abs(h - P['rail']) < 0.55 * z / PLAN[art]['lens']), 'pa_trim', 2.4)
    slab(T, art, 1, z0 - 0.16, z1 + 0.22, P['sill'], 0.2, 0.10, ('pa_nightsnow', 7.6), ('pa_nightsnow', 6.4))
    ridge(T, spot(art, P['right'], P['head'] + 0.07, z0 - 0.1), spot(art, P['right'], P['head'] + 0.07, z1 + 0.16), 7.4)


def own_door(T, art, ajar):
    """The neighbour's door. ajar: 0 shut, 1 wide open with the light of the hall in it."""
    P = PLAN[art]
    z0, z1 = P['door']
    T.put(on_wall(art, 1, z0 - 0.3, z1 + 0.3, 0.2, 2.85), 'pa_trim', 1.4)
    on = on_wall(art, 1, z0, z1, 0.3, 2.55)
    _, z, h = wall(art, 1)
    T.put(on, 'pa_shutter_blue', 3.6)
    T.lift(on_wall(art, 1, z0 + 0.5, z1 - 0.5, 0.6, 1.2), -0.8)
    if ajar:
        T.put(on & (z < z0 + ajar * (z1 - z0)), 'pa_window', 5.6)
    T.put(on_wall(art, 1, z0, z1, 2.2, 2.55), 'pa_window', 5.4)
    steps(T, art, 1, z0, z1)
# ---- the cat and the neighbour, drawn by hand in letters

# the cat looks left, out into the lane; turned over it looks into the room. k coat, K its warm edge, w white, p nose, e eye, E a shut eye
CAT = {
    'sit': ['.k...k......', '.kk.kk......', '.kkkkkk.....', '.ekkekk.....', '.wwwkkk.....', '.pwwkkk.....', '..wwkkkk....', '..wwkkkk...', '..wwkkkkk...', '..wwkkkkkk..', '..wwkkkkkk..', '..wkkkkkkkk.', '..wwkwwkkkkk'],
    'shut': ['.k...k......', '.kk.kk......', '.kkkkkk.....', '.EkkEkk.....', '.wwwkkk.....', '.pwwkkk.....', '..wwkkkk....', '..wwkkkk...', '..wwkkkkk...', '..wwkkkkkk..', '..wwkkkkkk..', '..wkkkkkkkk.', '..wwkwwkkkkk'],
    'snub': ['.....k.k....', '.....kkkk.p.', '.....kkEkww.', '.....kkkkww.', '.....kkkww..', '....kkkkw...', '...kkkkww...', '..kkkkkkw...', '..kkkkkkw...', '..kkkkkkw...', '.kkkkkkkw...', '.kkkkkkkkw..', '.kkkkkwwkww.'],
    'peek': ['....k...k...', '....kk.kk...', '....kkkkkk..', '....ekkekk..', '....wwwkkk..', '....pwwkk...', '...kkkkkw...', '..kkkkkkw...', '..kkkkkkw...', '..kkkkkkw...', '.kkkkkkkw...', '.kkkkkkkkw..', '.kkkkkwwkww.'],
    'long': ['...k..k.....', '...kk.kk....', '..kkkkkkk...', '..ekkekkk...', '..wwwkkkk...', '..pwwkkk....', '....wkkkk...', '....wwkkk...', '....wwkkkk..', '....wwkkkk..', '....wkkkkk..', '....wkkkkkk.', '....wkkkkkk.', '....wkkkkkkk', '...wwkwwkkkk'],
}
FUR = dict(k=('pa_tuxedo', 1.4), K=('pa_tuxedo', 3.4), w=('pa_tuxedo', 9.0), p=('pa_skin', 7.0), e=('pa_paint_yellow', 7.0), E=('pa_tuxedo', 4.6))

# the neighbour, looking right: b bobble, t hat, T its lit side, q its band, h hair, s skin, l lit skin, S shaded skin, e eye, n nose, m mouth, y scarf, Y its lit folds, c coat, C its shade, p trousers, P the far leg, k boots
HEAD = {
    'on': ['...bb....', '..tTTTt..', '.tTTTTTt.', '.qqqqqqq.', '.hhhslll.', '.hhsslel.', '.hhSsssln', '..hSssms.', '...Sssss.'],
    'glad': ['...bb....', '..tTTTt..', '.tTTTTTt.', '.qqqqqqq.', '.hhhslll.', '.hhsslel.', '.hhSsssln', '..hSsmms.', '...Sssss.'],
    'shut': ['...bb....', '..tTTTt..', '.tTTTTTt.', '.qqqqqqq.', '.hhhslll.', '.hhssEEl.', '.hhSsssln', '..hSsmms.', '...Sssss.'],
    'front': ['...bb....', '..tTTTt..', '.tTTTTTt.', '.qqqqqqq.', '.hslllsh.', '.hselesh.', '.hsslssh.', '..ssmms..', '...sss...'],
}
STAND = ['..yYYYYy.', '..yYYYYy.', '.yyccccc.', '.yYcccCc.', '.yYcccCc.', '.YycccCc.', '..Ccccc..', '..Ccccc..', '..CcccC..', '..CccCC..', '..pp.pp..', '..pp.pp..', '..PP.pp..', '..PP.pp..', '..kkkkkk.']
STRIDE = STAND[:10] + ['..ppppp..', '..pppppp.', '.PP...pp.', '.PP...pp.', 'kk....kkk']
MIDDLE = {'a': ['..bb...', '.tTTt..', 'tTTTTt.', 'qqqqqq.', '.hsllL.', '.hssel.', '.hSssn.', '.yYYYy.', '.yYYYy.', '.yYccc.', '.Yyccc.', '..cccC.', '..cccC.', '..CccC.', '..pppp.', '.pp.pp.', '.PP..p.', '.kk..kk'],
          'b': ['..bb...', '.tTTt..', 'tTTTTt.', 'qqqqqq.', '.hsllL.', '.hssel.', '.hSssn.', '.yYYYy.', '.yYYYy.', '.yYccc.', '.Yyccc.', '..cccC.', '..cccC.', '..CccC.', '..ppp..', '..Ppp..', '..Ppp..', '..kkkk.']}
SMALL = ['.bb.', 'tTTt', 'qqqq', 'Sse.', 'hsl.', 'yYYy', 'yYYc', 'yccc', 'yccc', '.ccC', '.ccC', '.pp.', '.pp.', '.pp.', '.kkk']
WEAR = dict(b=('pa_wool', 7.0), t=('pa_cloth_rust', 3.6), T=('pa_cloth_rust', 4.8), q=('pa_cloth_rust', 6.0), h=('pa_hair', 0.8), s=('pa_skin', 4.6), l=('pa_skin', 5.6), L=('pa_skin', 5.6), S=('pa_skin', 4.0), r=('pa_skin', 5.2), e=('pa_hair', 0.0), E=('pa_skin', 2.4), n=('pa_skin', 5.8),
            m=('pa_skin', 3.6), y=('pa_cloth_yellow', 4.0), Y=('pa_cloth_yellow', 5.4), c=('pa_cloth_green', 3.6), C=('pa_cloth_green', 2.6), p=('pa_denim', 2.8), P=('pa_denim', 1.8), k=('pa_timber', 2.0))


def limb(T, pts, step):
    """A sleeve two pixels thick from shoulder over elbow to hand, a mitten at its end."""
    path = []
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = int(max(abs(x1 - x0), abs(y1 - y0), 1))
        path += [(x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n) for i in range(n + 1)]
    for x, y in path:
        T.dot(x, round(y) + 1, 'pa_cloth_green', step - 1.2)
    for x, y in path:
        T.dot(x, round(y), 'pa_cloth_green', step)
    x, y = pts[-1]
    T.put(box(x, y, x + 1, y + 1), 'pa_wool', 7.4)
# ---- the story, pose by pose (32 to a loop; pose 0 is the still people see first)

# where the neighbour is: at the window (3), walking up to it or away from it (2), at the foot of the steps (1), in the doorway (0), indoors (None)
WAY = {**dict.fromkeys(range(0, 13), 3), 13: 2, 14: 1, 15: 0, 27: 0, 28: 1, 29: 2, 30: 3, 31: 3}
FACE = {**dict.fromkeys((0, 1, 2, 3, 31), 'glad'), **dict.fromkeys((4, 5, 6, 7, 30), 'on'), **dict.fromkeys((8, 9, 10), 'shut'), 11: 'glad', 12: 'front'}
AJAR = {14: 0.6, 15: 1.0, 16: 0.5, 26: 0.5, 27: 1.0, 28: 0.6}
MOOD = {**dict.fromkeys((0, 1, 2, 3), 'sit'), 4: 'shut', 5: 'shut', **dict.fromkeys(range(6, 15), 'snub'), 15: 'peek', 16: 'peek', 17: 'sit', **dict.fromkeys(range(18, 27), 'long'), 27: 'shut'}
PAW = {18: 1, 19: 0, 20: 0, 21: 1, 22: 0, 23: 0, 24: 1, 25: 0, 26: 1}       # the paw on the pane: rows lower
TAIL = {7: 1, 8: 2, 9: 1, 11: 1, 12: 2, 13: 1}                             # the tail tip, flicked up


def stage(art):
    """Where things stand: the cat's left column and the row it sits on, the neighbour's left column and feet at each place."""
    if art:
        return dict(cat=(47, 45), walk={3: (33, 52), 2: (32, 48), 1: (32, 46), 0: (34, 43)})
    return dict(cat=(41, 51), walk={3: (26, 59), 2: (25, 55), 1: (25, 53), 0: (27, 51)})


_STILL = {}


def still(art):
    if art not in _STILL:
        T = Tones()
        sky(T, art)
        beyond(T, art)
        snow(T, art)
        fronts(T, art)
        prints(T, art)
        near_window(T, art)
        T.lamp = lamppost(T, art)
        _STILL[art] = T
    return _STILL[art]


def cat(T, art, p):
    """The cat on the inner sill, only inside the glass."""
    x, y = stage(art)['cat']
    C = Tones()
    mood = MOOD.get(p, 'sit')
    C.sprite(CAT[mood], x, y, FUR)
    if mood == 'long':
        r = y - 6 + PAW[p]                                                 # one paw on the pane, patting
        for dx, dy, k in ((4, 0, 'k'), (3, 0, 'k'), (2, 0, 'k'), (4, 1, 'k'), (3, 1, 'k'), (2, 1, 'k'), (1, 0, 'w'), (0, 0, 'w'), (1, -1, 'w'), (0, -1, 'w')):
            C.dot(x + dx, r + dy, *FUR[k])
    if mood == 'snub':
        t = TAIL.get(p, 0)
        for q in {0: [(1, 3), (0, 3)], 1: [(1, 3), (0, 4), (0, 5)], 2: [(1, 3), (0, 4), (0, 5), (-1, 6)]}[t]:
            C.dot(x + q[0], y - q[1], *FUR['k'])
    inside = glass(art)
    for i, name in enumerate(C.names):
        T.put((C.name == i) & inside, name, C.step)


def neighbour(T, art, p):
    place = WAY.get(p)
    if place is None:
        return
    x, y = stage(art)['walk'][place]
    home = 12 < p < 20                                                     # on the way back they look left
    M = Tones()
    if place == 3:
        M.sprite(STRIDE if p == 30 else STAND, x, y, WEAR)
        M.sprite(HEAD[FACE[p]], x, y - 15, WEAR)
        t = y - 12                                                         # the shoulder
        if p in (31, 0, 1, 2, 3, 4, 5):                                    # tap, tap
            limb(M, [(x + 5, t), (x + 8, t + 2), (x + 12 - (p in (1, 3)), t + 1)], 5.0)
        elif p in (8, 9, 10):                                              # oh well: a shrug, both mittens up
            limb(M, [(x + 6, t), (x + 8, t + 3), (x + 10, t + (p == 9))], 5.0)
            M.put(box(x + 1, t + 2, x + 3, t + 5), 'pa_cloth_green', 3.5)
            limb(M, [(x + 2, t + 1), (x + 1, t + 3), (x - 2, t + (p == 9))], 4.0)
        elif p == 11:                                                      # see you
            limb(M, [(x + 5, t), (x + 9, t + 1), (x + 10, t - 4)], 5.0)
        else:
            limb(M, [(x + 4, t), (x + 5, t + 4)], 4.4)
    elif place == 2:
        M.sprite(MIDDLE['b' if home else 'a'], x, y, WEAR, flip=home)
    else:
        M.sprite(SMALL, x, y, WEAR, flip=home)
    show = np.ones((N, N), bool)
    if place == 0:                                                         # half behind the door's near jamb
        show = on_wall(art, 1, PLAN[art]['door'][0], 99, 0.2, 2.3)
    for i, name in enumerate(M.names):
        T.put((M.name == i) & show, name, M.step)


def glow(im, art, p):
    """Warm light: the lamp's pool on the snow and on the bricks beside it, the window's light on the snow before it, the hall's when the door is open."""
    P = PLAN[art]
    x, z = ground(art)
    floor = (YY > P['level']) & (x > -P['left']) & (x < P['right'])
    lx, lz = -P['left'] + 0.45, P['lamp']
    a = 0.75 * np.clip(1 - np.hypot((x - lx) / 1.9, (z - lz) / 3.0), 0, 1) ** 0.8 * floor
    c, _, top = still(art).lamp
    r = np.hypot(XX - c, YY - top - 4)
    a = np.maximum(a, 0.34 * np.clip(1 - r / 9.0, 0, 1) * (r > 1.8) * ~floor)
    b = 0.8 * np.clip(1 - np.abs(z - 3.7) / 2.0, 0, 1) ** 0.7 * np.clip(1 - np.abs(P['right'] - 0.9 - x) / 1.7, 0, 1) ** 0.6 * floor
    a = np.maximum(a, b)
    d = AJAR.get(p, 0)
    if d:
        q = 0.7 * d * np.clip(1 - np.hypot((x - P['right'] + 0.5) / 1.6, (z - sum(P['door']) / 2) / 1.8), 0, 1) * floor
        a = np.maximum(a, q)
    a = np.round(a * 14) / 14
    lum = im @ [0.299, 0.587, 0.114]
    im += (np.array([255.0, 176.0, 92.0]) * np.clip(0.30 + 0.62 * lum[..., None] / 115.0, 0, 1) - im) * a[..., None]


def flakes(p, art):
    """Snow in the air at a pose: (column, row, near). Near flakes fall two rows a pose, far ones one, so each comes back to its place after 32 poses; on the face none in the clock's space."""
    out = []
    for i in range(26):
        close = i % 5 == 0
        x, y = 64 * float(_hash(i, 1, 90)), 64 * float(_hash(i, 2, 90))
        r = (y + 2 * p) % 64 if close else (y + p) % 32 + 32 * (i % 2)
        c = (x + 1.3 * np.sin(2 * np.pi * (p / 32.0 + x))) % 64
        if art or r >= 29 or not 9 <= int(c) <= 55:
            out.append((int(c), int(r), close))
    return out


def lightness(im):
    c = im / 255.0
    v = np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4) @ [0.2126, 0.7152, 0.0722]
    return 116 * np.cbrt(np.maximum(v, 0.0089)) - 16


def snowfall(im, art, p, clear):
    """The falling snow: a far flake lies at most 19 L* above what is behind it, a near one is pale; none before the window's glass, the two of them or on lit panes."""
    L = lightness(im)
    for x, y, close in flakes(p, art):
        if clear[y, x] or L[y, x] > 62:
            continue
        steps_ = np.arange(3.0, 9.1, 0.5)
        lit = lightness(np.array([rgb(pk.shade('pa_nightsnow', s)) for s in steps_], float))
        k = np.nonzero(lit <= L[y, x] + (30 if close else 18.5))[0]
        im[y, x] = rgb(pk.shade('pa_nightsnow', float(steps_[k.max() if len(k) else 0])))


def scene(p, art):
    S = still(art)
    T = S.copy()
    own_door(T, art, AJAR.get(p, 0))
    im = np.zeros((N, N, 3))
    T.lay(im)
    glow(im, art, p)
    F = Tones()
    cat(F, art, p)
    near_frame(F, art)
    neighbour(F, art, p)
    F.lay(im)
    snowfall(im, art, p, (F.step >= 0) | glass(art))
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'alley')


if __name__ == '__main__':
    walls = {'brick': [(4, pk.shade('pa_alleybrick', 3.0)), (25, pk.shade('pa_alleybrick', 3.0))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=walls)
    pk.finish(problems, code)
