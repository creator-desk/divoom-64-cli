"""laneway-coffee: a narrow Melbourne lane of tiny cafés in the morning, coffee going out through a hatch, and a sparrow with an eye for pastry; Australia, on a 64x64 LED panel.

The picture. Bluestone paving with a gutter down its middle runs between tall old walls, rendered and brick, to a slot of soft blue sky and a street in full sun. Near us the shade is blue and violet; the one warm light is the hatch in the left-hand wall, with a
barista behind its ledge from the chest up. An older woman sits on a low crate before it, another crate for a table; a young man sits across the lane with a cup of his own. Two sparrows are at work on the stones, and two people talk near the lane's end.

The story, once a loop (48 frames at 200 ms, on a three-frame beat). A tray comes out of the hatch with a coffee and a croissant on it. The sitter sets it on the crate, looks up again to say thank you, and in those two seconds a sparrow lands on the crate and
pulls the corner off the croissant. The neighbour sees it and points, too late. The sitter looks down at what is left, then at us. The sparrows share the corner in the gutter. She eats the rest quickly, drinks her coffee and hands the tray back up.

How the loop closes. Everything travels on the tray. The empty one goes in through the hatch and behind the barista's turned back; a full one comes out from there and is held out over the ledge, which is frame 0. The crumbs are eaten smaller and smaller, and the thief hops
home across the stones in front of the table. The steam goes round once a loop.

The light. The view is to the west with the morning sun behind the viewer, too low to reach into the lane: it lies on the house fronts across the next street, and the damp stones carry a little of that gold toward us.

The face. The lane runs toward the right-hand side, so that the clock and date have the big plain wall, and the hatch's shutter hangs lower than in the art to stay clear of the date. Nothing moves above row 28.

Facts. From written sources: older lanes in Melbourne are paved with bluestone pitchers and drain along a channel of pitchers in the middle; coffee is sold there from windows in the wall, and milk crates in the lane are the seats. From general knowledge only: a width of
three to four metres. No real lane or café is shown, and nothing is written anywhere.

Scale. One camera in metres, the eye at 1.5 m. From wall to wall it is 3.8 m in the art and 3.9 m on the face. Where the sitter's feet rest a metre is about 15 px in the art and 13 px on the face; a crate is 5 px high, a little over 0.3 m; the hatch is 1.2 to 1.4 m wide and 1.1 m high.
People are drawn with large heads, as in the rest of the library, and the sparrows are sized to those heads: 7 px, about twice what the paving would give them.

Set here: au_laneshade, au_shadebrick, au_bluestone, au_lanegold, au_hatchlight, au_pastry, au_sparrow; `spot`, `wall`, `on_wall` and `plank` for a street seen along its length, `opening`, `paving`, `limb`, `steam`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'laneway-coffee'
FRAMES, SPEED = 48, 200
META = {"title": "Laneway", "category": "creative",
        "description": "Morning in a narrow Melbourne lane: coffee and a croissant come out through a hatch, and while the thank-yous are said a sparrow helps itself to the corner. #australia #coffee #pixelart"}
# the series' light text pair, for the shaded wall
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- added for this lane
    'au_laneshade': pk.make_ramp(['#1A1C40', '#333A66', '#565F8C', '#8288AC', '#B2B0C4', '#E6DCD8']),   # rendered walls in the lane's cool shade
    'au_shadebrick': pk.make_ramp(['#1E1636', '#3E2A4C', '#6A465E', '#966670', '#C09488', '#EACBB0']),   # brick in the same shade
    'au_bluestone': pk.make_ramp(['#161C38', '#2C3856', '#4C5C7A', '#7C8494', '#C2A888', '#F6D8A0']),   # damp bluestone, gold where it mirrors the lane's end
    'au_lanegold': pk.make_ramp(['#6E4C5C', '#A8704E', '#DA9C50', '#F6C46A', '#FFE09A', '#FFF4D0']),   # the sunlit street at the lane's end
    'au_hatchlight': pk.make_ramp(['#4A2A34', '#7C4636', '#B87440', '#E8A654', '#FFD488', '#FFF2CC']),   # the warm room behind the hatch
    'au_pastry': pk.make_ramp(['#5A2C28', '#8E4C2C', '#C47C36', '#EAB054', '#FFDC8C', '#FFF4CC']),   # croissant
    'au_sparrow': pk.make_ramp(['#20182C', '#4A3230', '#865A3E', '#B48A66', '#DCC4A4', '#FAF0DC']),   # house sparrows
    # ---- from the opener
    'au_morning': pk.make_ramp(['#4A78AC', '#7AA2C6', '#A8C2D2', '#D6D6CC', '#F6E2BE', '#FFF4DC']),
    'au_gum': pk.make_ramp(['#1C2636', '#36443E', '#5C6A4C', '#8A9266', '#BEBE8E', '#EEE8C4']),
    'au_timber': pk.make_ramp(['#1E1628', '#3E2C36', '#6A4A40', '#9A7054', '#CAA076', '#F0D4A6']),
    'au_iron': pk.make_ramp(['#1E2438', '#3E485A', '#6C7880', '#9CA4A0', '#CECAB6', '#F8EED2']),
    'au_canvas': pk.make_ramp(['#443C64', '#7C7288', '#B2A298', '#DCC8A8', '#F6E6C6', '#FFFAE6']),
    'au_paint_green': pk.make_ramp(['#0E2430', '#1A4A3E', '#32744E', '#649E62', '#AACA8C', '#EAF2CE']),
    'au_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'au_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'au_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'au_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'au_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'au_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'au_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'au_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'au_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'au_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'au_cloth_rust': pk.make_ramp(['#30162E', '#6A2C32', '#A84E32', '#D67C48', '#F4B07C', '#FFE2BE']),
})
FINE = ('au_morning', 'au_lanegold', 'au_hatchlight', 'au_laneshade')   # quarter steps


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


def pvn(x, y, period, seed=0):
    """Smooth value noise that repeats every `period` cells in x, so that what drifts by whole periods closes its loop."""
    x0, y0 = np.floor(x), np.floor(y)
    tx, ty = x - x0, y - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    a, b = _hash(x0 % period, y0, seed), _hash((x0 + 1) % period, y0, seed)
    c, d = _hash(x0 % period, y0 + 1, seed), _hash((x0 + 1) % period, y0 + 1, seed)
    return (a + (b - a) * tx) * (1 - ty) + (c + (d - c) * tx) * ty


# ---- the lane, laid out in metres and seen by one camera

# mid: the column the lane runs toward; level: the row of the eye; left, right: metres from the camera to each wall; hatch: how near and how far the hatch reaches, metres away;
# prop: how far the shutter's outer edge is propped above the hatch's head, metres; foot: the row the near sitter's feet stand on
PLAN = {
    True: dict(mid=45, level=30, left=2.55, right=1.25, hatch=(2.62, 4.0), prop=0.42, foot=52),
    False: dict(mid=57, level=39, left=2.9, right=1.0, hatch=(2.59, 3.8), prop=-0.10, foot=59),
}
EYE, LENS, END = 1.5, 50.0, 21.0          # the eye's height, the lens, where the lane meets the street: metres
SILL, HEAD = 0.92, 2.02                   # the hatch's sill and head, metres above the paving


def spot(art, x, h, z):
    """Where a point x metres right of the camera, h up and z away stands on the panel."""
    P = PLAN[art]
    return P['mid'] + x * LENS / z, P['level'] + (EYE - h) * LENS / z


def wall(art, side):
    """A wall along the lane, left (-1) or right (1): the pixels on its side, and each one's distance and height in metres."""
    P = PLAN[art]
    off = side * (XX + 0.5 - P['mid'])
    s = np.maximum(off / P['left' if side < 0 else 'right'], 1e-3)
    return off > 0, LENS / s, EYE + (P['level'] - YY - 0.5) / s


def on_wall(art, side, z0, z1, h0, h1):
    """The pixels of a wall's rectangle: from z0 to z1 metres away and from h0 to h1 metres up."""
    on, z, h = wall(art, side)
    return on & (z >= z0) & (z < z1) & (h >= h0) & (h < h1)


def plank(T, art, side, z0, z1, h, out, ramp, top, edge, thick=0.12):
    """A ledge or a sill: its top (seen from above when it lies below the eye) and its front edge, both running to the vanishing point."""
    P = PLAN[art]
    x, y = side * P['left' if side < 0 else 'right'], side * (P['left' if side < 0 else 'right'] - out)
    a, b, c, d = spot(art, x, h, z0), spot(art, x, h, z1), spot(art, y, h, z1), spot(art, y, h, z0)
    T.put(poly([a, b, c, d]), ramp, top)
    e, f = spot(art, y, h - thick, z1), spot(art, y, h - thick, z0)
    T.put(poly([d, c, e, f]), ramp, edge)


# the buildings: side, near end, far end, height on the face and in the art, ramp, step
ROW = [
    (-1, 0.5, 6.6, 16.0, 13.0, 'au_laneshade', 3.0), (-1, 6.6, 11.0, 14.6, 10.4, 'au_shadebrick', 3.3), (-1, 11.0, END, 13.0, 9.4, 'au_laneshade', 4.2),
    (1, 0.5, 6.2, 12.0, 11.0, 'au_shadebrick', 3.2), (1, 6.2, 11.5, 9.0, 8.6, 'au_laneshade', 4.4), (1, 11.5, END, 11.0, 10.2, 'au_shadebrick', 4.6),
]


def street(T, art):
    """The morning sky, and at the lane's end the far side of the next street in the full sun."""
    P = PLAN[art]
    T.put(YY >= 0, 'au_morning', whole(np.interp(YY, [0, P['level'] - 14, P['level'] - 6], [0.4, 3.2, 6.0]), 4))
    s = LENS / 27.0
    top = P['level'] - 5.4 * s + (XX > P['mid'] + 0.6) * 1.6
    on = (YY >= top) & (YY < P['level'] + EYE * s)
    T.put(on, 'au_lanegold', whole(np.clip(7.6 - 0.16 * (YY - top), 5.0, 8), 4))
    # a cornice, a shaded side and a street tree
    T.lift(on & (YY - top < 2.2) & (YY - top >= 1.2), -1.0)
    T.lift(on & (XX <= P['mid'] - 4) & (YY - top >= 2.2), -1.4)
    r = np.hypot((XX - P['mid'] - 1.6) / 2.6, (YY - P['level'] + 3.6) / 2.6)
    T.put(on & (r < 1), 'au_gum', whole(6.6 - 1.6 * r * (YY > P['level'] - 4), 2))
    T.put((YY >= P['level'] + EYE * s - 1) & (YY < P['level'] + EYE * LENS / END + 1), 'au_lanegold', 8.0)


def fronts(T, art):
    """The walls: rendered ones plain, brick ones with a few courses that run to the vanishing point; paler with distance, and warm toward the lane's end."""
    for side, z0, z1, hf, ha, ramp, step in ROW:
        if side < 0 and not art:                          # on the face the brick runs on past the last digit
            z0, z1 = (12.3 if z == 11.0 else z for z in (z0, z1))
        on, z, h = wall(art, side)
        on &= (z >= z0) & (z < z1) & (h < (ha if art else hf)) & (h >= 0)
        up = np.clip(h / 9.0, 0, 1)
        T.put(on, ramp, whole(step + 0.9 * up * (z > 3) + 0.7 * (vn(z * 2.2, h * 1.6, 1.0, 11 + int(z0)) - 0.5) - 0.8 * np.clip(0.5 - h, 0, 0.5), 4))
        if ramp == 'au_shadebrick':
            course = np.floor(h / 0.42)
            T.lift(on & (h / 0.42 - course < np.clip(0.42 * z / LENS * 5.0, 0.2, 0.3)) & (_hash(np.floor(z / 0.5 + 0.5 * (course % 2)), course, 5) < 0.62) & (z < 13), -0.7)
        # the coping along the top
        T.lift(on & (h > (ha if art else hf) - 0.32), 1.6)


def opening(T, art, side, z0, z1, h0, h1, step, glass='au_iron', frame=1.5):
    """A window with one pane: a frame a shade lighter than the wall, dark glass that pales toward its top, and a sill."""
    on = on_wall(art, side, z0, z1, h0, h1)
    T.put(on, glass, step)
    T.lift(on & on_wall(art, side, z0, z1, (h0 + 2 * h1) / 3, h1), 0.9)
    if z0 < 7:
        plank(T, art, side, z0 - 0.1, z1 + 0.15, h0, 0.10, 'au_laneshade', 4.6, 4.8, 0.16)


def paving(T, art):
    """Bluestone pitchers laid in rows across the lane, damp from the morning's hosing, with the gutter down the middle: gold where they mirror the lane's end."""
    P = PLAN[art]
    s = (YY + 0.5 - P['level']) / EYE
    on = s > LENS / END
    s = np.maximum(s, 0.1)
    z, x = LENS / s, (XX + 0.5 - P['mid']) / s
    on &= (x > -P['left']) & (x < P['right'])
    row = np.floor(np.log(z) / 0.085)
    stone = np.floor(x / 0.34 + 0.5 * (row % 2))
    near = np.clip((s - 5) / 7.0, 0, 1)
    step = 3.5 + 1.0 * near * (_hash(stone, row, 24) - 0.5) + 0.9 * np.clip((z - 6) / 12, 0, 1)
    joint = (np.log(z) / 0.085 - row < 0.24) | (x / 0.34 + 0.5 * (row % 2) - stone < 1.0 / (0.34 * s))
    step = step - 0.75 * joint * near
    T.put(on, 'au_bluestone', whole(step, 2))
    mid = (P['right'] - P['left']) / 2
    d = np.abs(x - mid)
    sheen = np.clip(1.25 - d / 0.62, 0, 1) * np.clip((z - 2.6) / 8, 0, 1)
    T.lift(on, whole((2.9 if art else 1.8) * sheen + 1.2 * np.clip((z - 9) / 10, 0, 1), 2))
    gut = on & (d < np.maximum(0.09, 0.5 / s))
    T.lift(gut, -1.3 * near - 0.3)
    T.lift(on & (np.abs(x - mid - 0.14) < np.maximum(0.05, 0.5 / s)), 0.9)
    T.lift(on & ((x < -P['left'] + 0.16) | (x > P['right'] - 0.12)), -1.0)


def opening_mask(art):
    z0, z1 = PLAN[art]['hatch']
    return on_wall(art, -1, z0, z1, SILL, HEAD)


def hatch(T, art):
    """The opening in the near wall with the warm room behind it: a shelf of cups, the end of the coffee machine, the light of a lamp out of sight."""
    P = PLAN[art]
    z0, z1 = P['hatch']
    room = opening_mask(art)
    T.put(on_wall(art, -1, z0 - 0.12, z1 + 0.14, SILL - 0.05, HEAD + 0.1), 'au_timber', 5.0)
    _, z, h = wall(art, -1)
    T.put(room, 'au_hatchlight', whole(4.2 + 1.8 * (h - SILL) / (HEAD - SILL) - 0.10 * np.abs(XX - 9), 4))
    T.lift(room & (h > HEAD - 0.12), -1.6)
    # the shelf on the far wall of the room, its cups in unlike pairs
    y = np.floor(P['level'] + (EYE - 1.80) * LENS / z * 0.92 + 0.5)
    T.put(room & (YY == y), 'au_timber', 4.0)
    for x, c, st, tall in ((1, 'au_paint_cream', 7.0, 2), (2, 'au_paint_cream', 5.6, 2), (4, 'au_cloth_teal', 5.0, 1), (5, 'au_cloth_teal', 4.0, 1), (13, 'au_paint_cream', 7.0, 1), (14, 'au_paint_cream', 5.6, 1), (16, 'au_cloth_rust', 4.6, 2)):
        if art and 3 < x < 6:                              # hidden behind the barista's head there
            continue
        b = y[0, x - (x in (2, 5, 14))]
        T.put(room & (XX == x) & (YY < b) & (YY >= b - tall), c, st)
    # the machine: a steel flank with a lit top edge
    top = P['level'] + (EYE - 1.36) * LENS / z
    on = room & (XX <= (2 if art else 4)) & (YY >= top)
    T.put(on, 'au_iron', whole(4.6 - 0.5 * (XX % 3 == 0), 2))
    T.lift(on & (YY < top + 1), 2.6)


def flap(T, art):
    """The hatch's own shutter, propped up as a little roof over the ledge."""
    P = PLAN[art]
    z0, z1 = P['hatch']
    x0, x1, rise = -P['left'], -P['left'] + 0.62, P['prop']
    a, b = spot(art, x0, HEAD + 0.12, z0 - 0.2), spot(art, x0, HEAD + 0.12, z1 + 0.2)
    c, d = spot(art, x1, HEAD + rise, z1 + 0.2), spot(art, x1, HEAD + rise, z0 - 0.2)
    T.put(poly([a, b, c, d]), 'au_paint_green', 3.2 if rise > 0 else 4.2)
    e, f = spot(art, x1, HEAD + rise - 0.09, z1 + 0.2), spot(art, x1, HEAD + rise - 0.09, z0 - 0.2)
    T.put(poly([d, c, e, f]), 'au_paint_green', 5.4)


def ledge(T, art):
    z0, z1 = PLAN[art]['hatch']
    plank(T, art, -1, z0 - 0.15, z1 + 0.2, SILL, 0.34, 'au_timber', 6.8, 4.4, 0.10)


def awning(T, art, side, z0, z1, h, out, ramp, step):
    """A small canvas awning over a café door farther along."""
    P = PLAN[art]
    x0 = side * P['left' if side < 0 else 'right']
    x1 = x0 - side * out
    a, b, c, d = spot(art, x0, h + 0.55, z0), spot(art, x0, h + 0.55, z1), spot(art, x1, h, z1), spot(art, x1, h, z0)
    T.put(poly([a, d, c, b]), ramp, step)
    T.put(poly([a, d, (d[0], d[1] + 0.5), spot(art, x0, h, z0)]), ramp, step - 1.4)


def dress(T, art):
    """Windows, doors, ledges, awnings and pots along both walls."""
    for side, z0, z1, h0, h1, st in ([(-1, 12.4, 14.6, 3.4, 5.2, 3.2), (1, 7.2, 9.0, 3.3, 5.0, 2.8)]
                                     + ([(-1, 4.6, 5.8, 3.7, 5.5, 1.8), (-1, 7.4, 9.4, 3.6, 5.4, 2.2), (-1, 7.4, 9.4, 6.8, 8.6, 2.6)] if art else [])):
        opening(T, art, side, z0, z1, h0, h1, st)
    # doors and windows on the ground floor, lamplight inside
    for side, z0, z1, h0, h1, st in ((-1, 7.6, 9.6, 0.1, 2.2, 3.6), (1, 6.8, 8.6, 0.9, 2.2, 3.4), (1, 12.4, 15.0, 0.1, 2.2, 4.4)):
        T.put(on_wall(art, side, z0, z1, h0, h1), 'au_hatchlight', st)
    # string courses
    for side, z0, z1, h in ((-1, 6.6, 11.0, 3.0), (1, 6.2, 11.5, 2.8), (-1, 11.0, END, 2.9)):
        plank(T, art, side, z0, z1, h, 0.08, 'au_laneshade', 4.6, 4.8, 0.13)
    awning(T, art, -1, 7.2, 10.0, 2.35, 0.8, 'au_cloth_rust', 5.0)
    awning(T, art, 1, 6.5, 9.0, 2.35, 0.55, 'au_canvas', 4.6)


_STILL = {}


def still(art):
    if art not in _STILL:
        T = Tones()
        street(T, art)
        fronts(T, art)
        paving(T, art)
        dress(T, art)
        planter(T, art)
        hatch(T, art)
        _STILL[art] = T
    return _STILL[art]


def planter(T, art):
    """A box of greenery on the right-hand wall, spilling over its edge."""
    if art:
        on = on_wall(art, 1, 3.9, 5.6, 2.55, 2.95)
        T.put(on, 'au_timber', 5.0)
        for x, y, r in ((56, 15, 1.4), (58, 12, 1.9), (61, 9, 2.2), (63, 7, 1.8), (59, 15, 0.9), (62, 13, 1.2), (62, 15, 0.8)):
            d = np.hypot(XX - x, YY - y) + 0.8 * (_hash(XX, YY, 8) - 0.5)
            T.put(d < r, 'au_gum', whole(4.4 - 0.5 * (YY - y) + 1.0 * (_hash(XX, YY, 9) - 0.5), 2))


def spill(im, art):
    """The hatch's warm light on the stones before it, strongest near the wall, gone within two metres."""
    P = PLAN[art]
    x, y = spot(art, -P['left'] + 0.7, 0.0, sum(P['hatch']) / 2 + 0.5)
    d = np.hypot((XX - x - 6) / 22.0, (YY - y) / 7.0)
    _, _, h = wall(art, -1)
    a = 0.30 * np.clip(1 - d, 0, 1) * ((h < 0) | (XX > P['mid']))
    a = np.round(a * 24) / 24
    im += (np.array([255.0, 176.0, 96.0]) * (0.35 + 0.65 * im.mean(2, keepdims=True) / 110.0) - im) * a[..., None]


# ---- the people and the birds, drawn by hand in letters, looking right (turned over where they look left)

HEADS = {
    # the sitter: an older woman, fair to tan, a silver bob
    'sitter': {'on': ['..hhiihh..', '.hhhhhhih.', '.Hhhhssss.', '.Hhhssess.', '.HhEsssssn', '.HHSssssm.', '..HSsssss.', '....SSs...'],
               'glad': ['..hhiihh..', '.hhhhhhih.', '.Hhhhssss.', '.Hhhssess.', '.HhEsrsssn', '.HHSssmMs.', '..HSsssss.', '....SSs...'],
               'down': ['..hhhihh..', '.hhhhhhih.', '.hhhhhhhs.', '.Hhhhssss.', '.HhhEsses.', '.HHhSssssn', '..HHSssm..', '....SSs...'],
               'us': ['..hhiihh..', '.hhhhhhih.', '.hhssssih.', '.hssssssh.', '.hsessesh.', '.HssnsssH.', '.HHsmmsHH.', '...SSSs...'],
               'shut': ['..hhiihh..', '.hhhhhhih.', '.Hhhhssss.', '.Hhhsssss.', '.HhEssSSsn', '.HHSssssm.', '..HSsssss.', '....SSs...']},
    # the barista: deep brown skin, black hair tied up in a teal band
    'barista': {'on': ['.hih......', '.hhttthh..', '..tthhhhh.', '..hhhllll.', '..hhslsel.', '..hEsssssn', '...Ssssm..', '....SSs...'],
                'glad': ['.hih......', '.hhttthh..', '..tthhhhh.', '..hhhllll.', '..hhslsel.', '..hEsssssn', '...SssmMl.', '....SSs...'],
                'down': ['.hih......', '.hhttthh..', '..tthhhhh.', '..hhhhhll.', '..hhhslll.', '..hhEssel.', '...Sssssln', '....SSm...'],
                'back': ['....hih...', '...ihhih..', '..tttttt..', '..hhhhhh..', '..hhihhh..', '..EhhhhE..', '...hhhh...', '....SS....']},
    # the neighbour: a young man, brown skin, black curls
    'other': {'on': ['..hihhi...', '.hhhhhhih.', '.hhhhhhss.', '.hhhhssss.', '.hhhssses.', '..hEsssssn', '...Ssssm..', '....SSs...'],
              'glad': ['..hihhi...', '.hhhhhhih.', '.hhhhhhss.', '.hhhhssss.', '.hhhssses.', '..hEsssssn', '...SssmM..', '....SSs...'],
              'down': ['..hihhi...', '.hhhhhhih.', '.hhhhhhhs.', '.hhhhhsss.', '.hhhhssss.', '..hEssses.', '...Sssssn.', '....SSm...']},
}
# on a low crate the knees come up almost to the elbows
SEATED = ['...cccc......',
          '..cccccc.....',
          '..Cccccc.....',
          '..Ccccccdd...',
          '..Cccccdddd..',
          '..CccddddDd..',
          '..dddddDDdd..',
          '..dddddD.dd..',
          '.uuuuuuu.dd..',
          '.bbbbbbb.dd..',
          '.BBBBBBB.dd..',
          '.bbbbbbb.kkk.',
          '.BBBBBBB.kkkk']
INK = {
    'sitter': dict(h=('au_hair', 8.6), i=('au_hair', 9.6), H=('au_hair', 7.4), s=('au_skin', 7.6), S=('au_skin', 6.0), E=('au_skin', 6.2), n=('au_skin', 8.2), r=('au_skin', 6.8), e=('au_hair', 0.0), m=('au_skin', 5.0), M=('au_skin', 2.8),
                   c=('au_cloth_red', 4.6), C=('au_cloth_red', 3.2), d=('au_denim', 6.6), D=('au_denim', 4.8), k=('au_paint_cream', 7.4), u=('au_paint_cream', 6.0), b=('au_cloth_teal', 3.6), B=('au_cloth_teal', 2.6)),
    'barista': dict(h=('au_hair', 0.6), i=('au_hair', 2.6), t=('au_cloth_teal', 5.6), l=('au_skin', 4.0), s=('au_skin', 3.2), S=('au_skin', 2.0), E=('au_skin', 3.4), n=('au_skin', 4.2), e=('au_hair', 0.0), m=('au_skin', 2.0), M=('au_skin', 0.6),
                    c=('au_cloth_white', 6.6), C=('au_cloth_white', 4.8), a=('au_cloth_plum', 4.0), A=('au_cloth_plum', 3.0)),
    'other': dict(h=('au_hair', 0.8), i=('au_hair', 3.0), s=('au_skin', 5.0), S=('au_skin', 3.8), E=('au_skin', 4.4), n=('au_skin', 5.8), e=('au_hair', 0.0), m=('au_skin', 3.4), M=('au_skin', 1.4),
                  c=('au_cloth_yellow', 5.4), C=('au_cloth_yellow', 3.8), d=('au_cloth_green', 3.2), D=('au_cloth_green', 2.0), k=('au_paint_cream', 7.0), u=('au_cloth_plum', 5.2), b=('au_timber', 6.0), B=('au_timber', 4.8)),
}
BODY = ['...cccc...',
        '..cccccc..',
        '.Ccaaacc..',
        '.Ccaaaac..',
        '.Caaaaac..',
        '.Caaaaac..',
        '.Caaaaac..',
        '.Caaaaac..',
        '.Caaaaac..']
BEHIND = ['...caac...', '..cccccc..', '.cccccccc.', '.cccccccc.', '.aaaaaaaa.', '.aaacCaaa.', '.aaaaaaaa.', '.aaaaaaaa.', '.aaaaaaaa.']


BONE = 3.4                              # half an arm, shoulder to elbow and elbow to the middle of the hand, the same for all three and in every pose


def elbow(a, b, side):
    """The elbow between shoulder a and hand b for an arm that goes to `side` (1 right, -1 left): below a hand held out, behind one held low; the build stops when the hand is out of reach."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    far = np.hypot(dx, dy)
    assert far <= 2 * BONE + 0.05, ('out of reach', a, b, round(float(far), 1))
    out = side * np.sqrt(max(BONE ** 2 - far ** 2 / 4, 0)) / far
    return (a[0] + b[0]) / 2 - dy * out, (a[1] + b[1]) / 2 + dx * out


def limb(T, a, b, side, ramp, step, skin):
    """An arm from the shoulder a over its elbow to the hand, whose middle b lies between pixels: two pixels thick, darker beneath, one at the wrist, and a hand of two by two."""
    path = []
    pts = [a, elbow(a, b, side), b]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = int(np.ceil(max(abs(x1 - x0), abs(y1 - y0), 1)))
        path += [(int(round(x0 + (x1 - x0) * i / n)), int(round(y0 + (y1 - y0) * i / n)), abs(y1 - y0) > abs(x1 - x0)) for i in range(n + 1)]
    x, y = int(np.floor(b[0])), int(np.floor(b[1]))
    path = [q for q in path if not (0 <= q[0] - x <= 1 and 0 <= q[1] - y <= 1)]
    for u, v, steep in path[:-1]:                                               # the second pixel lies in front of a steep part and under a level one
        T.dot(u + steep * side, v + (not steep), ramp, step - 1.2)
    for u, v, _ in path:
        T.dot(u, v, ramp, step)
    if len(path) > 1 and path[-2][0] != u and path[-2][1] != v:                 # nor may the wrist hang on the sleeve by a corner
        T.dot(path[-2][0], v, ramp, step - 0.6)
    if not (0 <= u - x <= 1 or 0 <= v - y <= 1):                                # a wrist that would touch the hand by a corner only
        T.dot(min(max(u, x), x + 1), v, ramp, step - 0.6)
    for dx, dy, s in ((0, 0, 0.5), (1, 0, 0.5), (0, 1, 0), (1, 1, 0)):
        T.dot(x + dx, y + dy, 'au_skin', skin + s)


# the tray: croissant at the left, cup at the right. l lit crust, g crust, G its folds, w cup, W its shade, f the milk
ROLL = {'whole': ['..lgl..', '.lGlGl.', 'lgGgGgl'],
        'short': ['...gl..', '..cGlG.', '..cGgGl'],
        None: []}
CUP = {'full': ['fff.', 'wwWw', 'wwWw', '.wW.'], 'empty': ['wWW.', 'wwWw', 'wwWw', '.wW.'], None: []}
THINGS = dict(c=('au_pastry', 9.0), l=('au_pastry', 7.2), g=('au_pastry', 5.4), G=('au_pastry', 3.4), w=('au_paint_cream', 7.0), W=('au_paint_cream', 4.8), f=('au_pastry', 4.6), t=('au_timber', 7.0), o=('au_timber', 3.6), O=('au_timber', 2.6))
WIDE = 12


def tray(T, x, y, roll, cup):
    """The tray with its left end at column x, its board on row y."""
    T.put(box(x, y, x + WIDE - 1, y), 'au_timber', 6.8)
    T.sprite(ROLL[roll], x, y - 1, THINGS)
    T.sprite(CUP[cup], x + 8, y - 1, THINGS)


def table(T, x, foot):
    """The crate that serves as a table: solid boards between two corner posts, wider than the tray, so that a sparrow finds room at its end."""
    T.sprite(['r' * 14, 'pbbbbbbbbbbbbp', 'pssssssssssssp', 'pbbbbbbbbbbbbp', 'pBBBBBBBBBBBBp'], x - 3, foot, dict(p=('au_cloth_rust', 4.6), s=('au_cloth_rust', 2.8), r=('au_cloth_rust', 5.4), b=('au_cloth_rust', 3.6), B=('au_cloth_rust', 3.0)))


# sparrows, looking left: h chestnut, G grey of the crown, b black bib, k bill, e eye, c pale cheek, w breast, B back, D dark streaks, wing and tail, l leg
BIRD = {
    'stand': ['.hGh....', 'khecB...', '.bccBB..', '.wwwBDB.', '..wwwBDD', '..l.l...'],
    'alert': ['.hGh....', 'khec....', '.bccB...', '..wwBB..', '..wwBDB.', '...wwBDD', '...l.l..'],
    'peck': ['...BBB..', '..BDBDDD', '.hBwwB..', 'Geccww..', '.kbl.l..'],
    'tug': ['.....DDD', '...BBBD.', '.hGBDBw.', 'kecwwww.', '.bc.l.l.'],
    'hop': ['.hGh....', 'khecB...', '.bccBBD.', '..wwBDDD', '..wwwB..', '...l.l..'],
    'fly': ['...DD....', '...DBD...', '.hG.BB...', 'khecBBB..', '.bccwwBDD', '...www...'],
}
FEATHERS = dict(G=('au_iron', 4.6), h=('au_sparrow', 4.2), b=('au_sparrow', 0.6), k=('au_iron', 3.4), e=('au_hair', 0.0), c=('au_sparrow', 8.2), w=('au_sparrow', 6.8), B=('au_sparrow', 5.2), D=('au_sparrow', 2.8), l=('au_sparrow', 6.4))


# ---- the story, pose by pose (32 to a loop; pose 0 is the still people see first)

# the tray: how far it has come from the ledge (0) down to the table (1)
TRAY = {0: 0.0, 1: 0.0, 2: 0.0, 3: 0.35, 4: 0.7, 24: 0.7, 25: 0.35, 26: 0.0}
# or how many columns inside the hatch it is; at 28 and 30 it is held in front of a turned back, at 29 set down out of sight
INSIDE = {27: 7, 28: 13, 30: 13, 31: 5}
SITTER = {**dict.fromkeys((3, 4, 12, 13, 14, 24, 25), 'down'), **dict.fromkeys((15, 16, 17), 'us'), **dict.fromkeys((20, 21, 22), 'shut'), **dict.fromkeys((28, 29, 30, 31, 0, 1, 2, 6, 7, 8, 9, 10, 11, 26, 27), 'glad')}
BARISTA = {**dict.fromkeys((28, 29, 30), 'back'), **dict.fromkeys((3, 4, 10, 11, 12, 13), 'down'), **dict.fromkeys((31, 0, 1, 2, 6, 7, 8, 14, 15, 16, 17, 18, 26, 27), 'glad')}
OTHER = {**dict.fromkeys((13, 14, 20, 21, 22), 'down'), **dict.fromkeys((8, 9, 10, 11, 15, 16, 17, 18, 19), 'glad')}
POINT = (8, 9, 10, 11)                                    # the neighbour has seen it and points, too late
SIP = (3, 4, 25, 26)
# each sparrow: pose -> (columns from the tray's left end when on the table, rows below the near feet, drawing, looks right?); a pose left out keeps the one before
THIEF = {0: (-11, 3, 'alert', True), 3: (-11, 3, 'stand', True), 5: (-11, 3, 'alert', True), 7: (-9, -3, 'fly', True), 8: (-5, -5, 'alert', True), 10: (-6, -5, 'tug', True), 11: (-6, -5, 'alert', True),
         12: (1, 1, 'fly', True), 13: (10, 3, 'stand', True), 15: (10, 3, 'peck', True), 16: (10, 3, 'stand', True), 18: (10, 3, 'peck', True), 19: (10, 3, 'stand', True), 21: (10, 3, 'peck', True), 22: (10, 3, 'alert', True),
         24: (7, 3, 'hop', False), 25: (4, 2, 'hop', False), 26: (1, 3, 'stand', False), 27: (-3, 2, 'hop', False), 28: (-7, 3, 'stand', False), 29: (-11, 3, 'hop', False), 30: (-11, 3, 'stand', True), 31: (-11, 3, 'alert', True)}
MATE = {0: (23, 3, 'stand', False), 4: (23, 3, 'peck', False), 5: (23, 3, 'stand', False), 11: (23, 3, 'alert', False), 14: (22, 2, 'hop', False), 15: (21, 3, 'stand', False), 17: (21, 3, 'peck', False), 18: (21, 3, 'stand', False),
        20: (21, 3, 'peck', False), 21: (21, 3, 'stand', False), 23: (21, 3, 'alert', False), 27: (22, 2, 'hop', False), 28: (23, 3, 'stand', False)}
# the stolen corner: in the bill, then on the stones between the two of them, smaller each time
BIT = {11: 'bill', 12: 'bill', 13: 'bill', 14: 4, 15: 4, 16: 4, 17: 3, 18: 3, 19: 2, 20: 2, 21: 1}
def at(table, p):
    """The entry of a pose table that holds at pose p: the last one at or before it, round the loop."""
    k = [q for q in table if q <= p]
    return table[max(k) if k else max(table)]


def stage(art):
    """Where everybody is: the tray's column on the table, the near feet, the tray's left end and row at the ledge, the barista's column and the row their neck ends on, the sitter's column, the neighbour's column and feet."""
    foot = PLAN[art]['foot']
    if art:
        return dict(table=17, foot=foot, tray=(15, 36), barista=(2, 32), sitter=28, other=(48, foot + 1))
    return dict(table=20, foot=foot, tray=(18, 44), barista=(6, 41), sitter=31, other=(51, foot - 2))


def tray_at(art, p):
    """The tray's left end, its row and what is on it."""
    S = stage(art)
    low = (S['table'], S['foot'] - 5)
    u = TRAY.get(p, 1.0 if 5 <= p <= 23 else 0.0 if p in INSIDE else None)
    if u is None:
        return None
    x, y = (S['tray'][i] + (low[i] - S['tray'][i]) * u for i in (0, 1))
    roll = None if 18 <= p < 30 else 'short' if 11 <= p < 18 else 'whole'
    cup = None if 20 <= p <= 22 else 'empty' if 23 <= p < 30 else 'full'
    return round(x) - INSIDE.get(p, 0), round(y), roll, cup


def barista(C, art, p):
    """The barista behind the ledge, from the chest up; whatever of them lies outside the opening is behind the wall."""
    x, y = stage(art)['barista']
    B = Tones()
    if p in (28, 30):
        tray(B, *tray_at(art, p))
    B.sprite(BEHIND if p in (28, 29, 30) else BODY, x, y + 9, INK['barista'])
    B.sprite(HEADS['barista'][BARISTA.get(p, 'on')], x, y, INK['barista'])
    B.step[~opening_mask(art)] = -1
    B.name[~opening_mask(art)] = -1
    for i, name in enumerate(B.names):
        on = B.name == i
        C.put(on, name, B.step)


def arms(T, art, p):
    """The barista's arm over the ledge: under the tray while it is out, along the ledge when it is not."""
    x, y = stage(art)['barista']
    t = tray_at(art, p)
    if p in (28, 29, 30):
        return
    hand = (x + 11.5, y + 4.5)                            # on the ledge
    if p in (3, 25):                                      # as far down after the tray as the arm goes
        hand = (x + 12.5, y + 6.5)
    elif p in INSIDE:                                     # under it
        hand = (max(x + 8, t[0] + 1) + 0.5, t[1] + 1.5)
    elif p in (0, 1, 2, 26):                              # round its near end
        hand = (t[0] - 0.5, t[1] + 0.5)
    limb(T, (x + 7, y + 3), hand, 1, 'au_cloth_white', 7.0, 3.4)


def sitter(T, art, p):
    S = stage(art)
    x, f = S['sitter'], S['foot']
    T.sprite(SEATED, x, f, INK['sitter'], flip=True)
    head = SITTER.get(p, 'on')
    T.sprite(HEADS['sitter'][head], x + 1 - (head == 'down'), f - 13 + (head == 'down'), INK['sitter'], flip=head != 'us')
    t = tray_at(art, p)
    sleeve = ('au_cloth_red', 5.6, 7.4)
    s = (x + 6, f - 11)
    if p in (4, 24):                                      # holding the tray by its near end
        limb(T, s, (x + 0.5, f - 7.5), -1, *sleeve)
    elif p in (3, 25):                                    # and from below
        limb(T, s, (x - 0.5, t[1] + 1.5), -1, *sleeve)
    elif p in (31, 0, 1, 2, 26):                          # reaching up for it, or just let go
        limb(T, s, (x - 0.5, f - 11.5), -1, *sleeve)
    elif p in (18, 19):                                   # the rest of the croissant
        T.sprite(['.gl', 'lGg', 'gGl'] if p == 18 else ['gl', 'Gg'], x - 1 + (p == 19), f - 13 - (p == 19), THINGS)
        limb(T, s, (x + 0.5, f - 12.5), -1, *sleeve)
    elif 20 <= p <= 22:                                   # the coffee
        limb(T, s, (x + 0.5, f - 11.5), -1, *sleeve)
        T.sprite(['wwW', 'wwW', '.wW'], x - 1, f - 13, THINGS)
    elif p in (15, 16, 17):                               # well, where did that go?
        limb(T, s, (x + 1.5, f - 9.5), -1, *sleeve)
    else:
        limb(T, s, (x + 2.5, f - 8.5), -1, *sleeve)


def other(T, art, p):
    """The neighbour across the lane: sees the sparrow before anybody else, points, and laughs into the coffee."""
    x, f = stage(art)['other']
    T.sprite(SEATED, x, f, INK['other'], flip=True)
    head = OTHER.get(p, 'on')
    T.sprite(HEADS['other'][head], x + 1 - (head == 'down'), f - 13 + (head == 'down'), INK['other'], flip=True)
    sleeve = ('au_cloth_yellow', 6.6, 5.0)
    s = (x + 6, f - 11)
    if p in SIP:
        limb(T, s, (x + 0.5, f - 10.5), -1, *sleeve)
        T.sprite(['wwW', 'wwW', '.wW'], x - 1, f - 12, THINGS)
        return
    if p in POINT:                                        # with the far arm; the near hand keeps the cup
        limb(T, (x + 5, f - 11), (x - 1.5, f - 11.5), -1, 'au_cloth_yellow', 5.9, 5.0)
        T.dot(x - 3, f - 12, 'au_skin', 5.6)
    limb(T, s, (x + 4.5, f - 7.5), -1, *sleeve)
    T.sprite(['wwW', 'wwW', '.wW'], x + 1, f - 7, THINGS)


def birds(T, art, p):
    S = stage(art)
    for table_ in (MATE, THIEF):
        dx, dy, pose, flip = at(table_, p)
        rows = BIRD[pose]
        w = max(map(len, rows))
        T.sprite([r.ljust(w, '.') for r in rows], S['table'] + dx, S['foot'] + dy, FEATHERS, flip=flip)
    bit = BIT.get(p)
    if bit == 'bill':
        dx, dy, pose, _ = at(THIEF, p)
        y = S['foot'] + dy - {'alert': 5, 'fly': 2, 'stand': 4}[pose]
        T.sprite(['lg', '.G'], S['table'] + dx + len(BIRD[pose][0]) - (1 if pose != 'fly' else 1), y + 1, THINGS)
    elif bit:
        for i, (dx, dy) in enumerate(((0, 0), (-1, 0), (0, -1), (-1, -1))[:bit]):
            T.dot(S['table'] + 19 + dx, S['foot'] + 3 + dy, 'au_pastry', 6.8 - i % 2)


def far_pair(T, art):
    """Two people talking near the lane's end, small against the gold: they give the lane its length."""
    for k, (z, tall, c, d, hair, skin) in enumerate(((12.4, 7, 'au_cloth_plum', 'au_denim', 1.0, 6.0), (12.0, 6, 'au_cloth_teal', 'au_hair', 3.4, 3.0))):
        u, f = (41 if art else 46) + 3 * k, int(round(spot(art, 0, 0, z)[1]))
        T.put(box(u, f - tall + 2, u + 1, f - 3), c, 3.8)
        T.put(box(u, f - 2, u, f), d, 2.0)
        T.put(box(u + 1, f - 2, u + 1, f), d, 3.0)
        T.put(box(u, f - tall + 1, u + 1, f - tall + 1), 'au_skin', skin)
        T.put(box(u, f - tall, u + 1, f - tall), 'au_hair', hair)


_BACK = {}


def back(art):
    """The empty lane in colour, with the hatch's light on it."""
    if art not in _BACK:
        T = still(art).copy()
        far_pair(T, art)
        im = np.zeros((N, N, 3))
        T.lay(im)
        spill(im, art)
        _BACK[art] = im
    return _BACK[art]


def steam(im, art, p, x, y):
    """A thread of steam from the full cup: it leans a little, climbs slowly and goes round once a loop."""
    up = y - YY
    mid = x + 0.5 + 0.8 * np.sin(up / 2.2 + 2 * np.pi * p / BEATS)
    n = pvn((YY + 12.0 * p / BEATS) / 4.0, 0 * XX, 3, 41)
    a = np.exp(-((XX - mid) / (0.7 + 0.12 * np.clip(up, 0, 8))) ** 2) * (0.35 + 0.65 * n) * np.clip((8 - up) / 5.0, 0, 1) * (up >= 0)
    a = np.round(0.55 * a * 8) / 8
    im += (np.array([226.0, 222.0, 226.0]) - im) * a[..., None]


def scene(p, art):
    im = back(art).copy()
    T = Tones()
    barista(T, art, p)
    flap(T, art)
    ledge(T, art)
    table(T, stage(art)['table'], PLAN[art]['foot'])
    arms(T, art, p)
    t = tray_at(art, p)
    if t and p not in (28, 30):
        tray(T, *t)
    other(T, art, p)
    sitter(T, art, p)
    birds(T, art, p)
    T.lay(im)
    if t and t[3] == 'full':
        steam(im, art, p, t[0] + 9, t[1] - 4)
    return im


# The 240 colours the picture was first fitted to, three numbers each: red, green and blue, two digits each and two more for the part below one, which settles near ties. Held here, so that a change in one place cannot shift a shade anywhere else.
HELD = np.array([int(v, 16) for v in '1280 0E80 2080 1680 6A80 8080 1880 1280 2480 1C80 8480 9080 1E80 4E80 3E80 1E80 9280 9880 1F80 1780 2880 2180 2A80 4780 2680 2D80 4780 2680 3180 4E80 2680 5F80 4680 2980 6080 4380 2A80 3A80 5E80 2A8F 1E8F 2D96 2C80 3080 4680 2C80 3480 4E80 2C80 3880 5680 3280 3780 4D80 3280 3B80 5580 3280 7480 4E80 3480 4180 5F80 3680 2680 2F80 3780 3680 4580 3780 3A80 4D80 3780 3E80 6B80 3780 AB80 A780 3880 4C80 7280 388F 3E89 557C 3A80 4480 5E80 3C80 4380 7080 3C80 4A80 6880 3D80 3D80 4C80 3E80 1E80 2D80 3E80 2A80 4C80 3E80 4880 5A80 4080 2C80 2E80 4080 4780 5D80 4080 4880 7480 4288 4D80 6788 4380 4480 5380 4480 4C80 7980 4480 5380 7180 4480 B880 AE80 4680 4A80 5C80 4880 5080 6680 4880 5180 7E80 4980 3180 5080 4980 5780 4580 4A80 3280 2D80 4A80 5676 7076 4C80 4D80 5B80 4C80 5C80 7A80 4D80 5680 8280 4F80 5380 6580 5180 5980 6F80 5180 5C80 7780 5280 4080 5F80 5280 5A80 8780 5280 6080 4880 5284 5082 5B7F 5380 5F80 7980 5480 3880 5580 5480 5A80 8280 5580 5680 6480 5580 6080 6D80 5680 5F80 8C80 5680 8280 B280 5780 5C80 6D80 5880 2C80 2F80 5880 5E80 8680 5880 6661 8070 5880 9480 5D80 5985 6280 778B 5B80 5980 6380 5C80 4780 6380 5C80 6280 8A80 5C80 6A80 4C80 5C80 7480 9680 5C80 8880 B680 5D3A 650B 9022 5E98 5F8C 6C7B 5F80 3F80 5A80 5F8F 6970 7F8F 6080 6580 7680 6080 6C80 7680 6180 5C80 6280 6180 6A80 9480 6280 8D80 B980 64D0 7061 875B 6580 6C80 7E80 6680 3480 3080 6680 4D80 6780 6680 6880 7480 6680 6F80 9880 6780 5780 7280 6880 4680 3780 6880 7480 5280 6880 9280 BC80 6980 9D80 6E80 6A80 4680 5E80 6A80 4A80 4080 6A80 6580 6A80 6C80 6F80 7C80 6C80 7080 9380 6C80 7480 9C80 6C80 7680 8D80 6CC9 7867 80B0 6D80 6B80 7380 6E80 9880 C080 6F80 5380 6B80 6F80 7480 9780 708E 7A85 8E85 7180 6780 6880 72A2 79A2 A09B 7380 7E80 5980 7480 6E80 7280 7480 9D80 C380 7580 4E80 6280 7680 5480 4580 7880 6280 7880 7880 8380 8880 7980 5980 6E80 7980 5C80 5480 7A80 7580 7980 7A80 A280 C680 7C80 4880 9080 7C80 8480 9480 7E80 6FD5 8580 7E80 8080 8A80 7E80 8880 6080 7F80 8380 A080 7F80 9580 AC80 8080 5680 6780 8080 6780 7C80 8080 A680 C880 8280 5D80 4A80 8280 8680 A380 8480 4980 3680 8680 5A80 3E80 8680 AA80 C980 8980 3D80 3280 8980 7680 8A80 8A80 9280 6680 8B80 5E80 6C80 8B80 AE80 CA80 8E80 6D80 5D80 8E80 8D80 9180 8E80 9280 B280 9180 B280 CC80 9380 5480 3980 943B 966E B06E 9480 6380 A380 9580 2680 3680 9680 6680 7080 9780 8A80 9080 9780 9D80 7080 9780 B680 CE80 9880 4680 3280 9A80 7D80 7080 9C80 BA80 CF80 9D6E 7274 528B 9F80 9680 8E80 A280 5E8E 3C80 A880 AE80 A680 A880 C280 D280 A980 6880 3E80 AB80 7D80 7C80 AC80 8E80 7880 AF5B C4ED D15B AF80 6C80 4680 B080 6E80 3F80 B280 8880 6580 B480 5A80 3880 B580 B780 AB80 B680 7080 3480 B880 7480 4080 B980 6A80 4D80 BC80 7980 4F80 BC80 7E80 4980 BE80 7A80 4280 BE80 9880 7680 BF80 3A80 3980 BF80 6580 3D80 BF80 CC80 CF80 C480 8080 4580 C580 B280 A180 C87D A780 8581 C97C 8694 5883 CA80 7080 4280 CA80 8780 4880 CD80 9280 5B80 CE80 8980 3E80 CF2A 9BD5 6DD5 D080 8D80 4A80 D080 9480 5280 D080 BF80 C480 D180 BE80 A380 D380 9E80 6780 D547 A950 7C34 D580 4C80 3F80 D677 9486 6275 D680 9380 4C80 D880 9D80 5F80 D880 9E80 3280 D980 A680 7280 D980 B680 9680 DC80 9A80 4F80 DC80 C080 9480 DC80 C488 A488 DEF8 A161 5361 DF80 D480 CB80 E080 A380 4C80 E180 A680 5680 E180 B280 7280 E180 B980 8580 E3FA AB53 5B5E E680 AC80 7E80 E680 D280 AC80 E880 B080 5D80 E880 D280 C880 EA80 B080 5480 EC80 B580 6080 EE80 B880 8C80 EE80 D980 CA80 EFB3 BAD5 64B3 F080 CC80 8C80 F080 DE80 B980 F280 BF80 4780 F480 C780 A380 F480 E080 CD80 F4C6 C6A9 7075 F580 E480 C080 F680 C480 9A80 F880 CB80 7680 F8F6 CE1D 7CA7 FA80 D280 8280 FB80 D180 6080 FC80 D980 8E80 FF80 E080 9A80 FF80 E880 AC80'.split()]).reshape(-1, 3)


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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'cups')


if __name__ == '__main__':
    walls = {'wall': [(4, pk.shade('au_laneshade', 3.6)), (25, pk.shade('au_laneshade', 3.6))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=walls)
    pk.finish(problems, code)
