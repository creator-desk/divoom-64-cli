"""ten-layer-cake: in a Smith Island kitchen a grandfather lays ten thin yellow layers one after another, with chocolate icing between them, a boy counts them on his fingers, and the tower begins to lean; for the Maryland series, 1 May 2028, on a 64x64 LED panel.

The picture. A pale kitchen in window light, with dark digits on the wall. In the middle of a blue table stands a plate and on it the cake, round and striped, its top seen a little from above. On the left a stout grandfather with a white moustache, in a blue checked shirt and a cream apron, with a pile of baked layers at his elbow; on the right a boy of six in a red-brown striped shirt, a bowl of icing in front of him. Behind the cake a wide window: salt marsh with a winding creek, open water and a white workboat, its cabin forward and its deck open.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). One beat to a layer. The near hand slides a layer on with a short wide spatula under it, from his own side, and then spreads the icing; the far hand keeps the plate still by its rim. The boy nods once and puts out one finger more of the hand he holds up beside his head, five and then five again. Because every layer is pushed on from the same side, the fifth lies a column too far toward the boy, and the last three each a column farther, until the top is four columns off. The boy bends his head the way the cake bends, so for him it stands straight. The tenth gets a thick glossy coat that runs down over the side. When it is iced the grandfather looks across, sees the head and tries it himself: now it is straight for both of them.

How the loop closes. Nobody drops anything. The grandfather draws the finished cake along the table on its plate, past himself and out of the picture at the left, one hand on the rim all the way, and sits up straight while it goes by; the boy, his head still bent, brings the next empty plate after it. While the tall cake passes in front of the pile the next layers are put there, which is not shown. The heads come up again with nothing left to lean with, and the first layer goes on the new plate.

The face. The dark text pair stands on the plain wall at a middle step, because this design opens its week and follows one with dark digits on pale grey. Window and cupboard begin at row 27, the man's hair reaches row 26 when he sits up, and nothing moves above row 28 between columns 10 and 54. The art version lifts the table by eight rows and opens the window to the sky.

How a tall striped cake slides without a flash. Cake yellow, icing and what lies behind them are chosen by lightness: the yellow near L* 72 and darker at the ends, the icing near 38, table and marsh between 53 and 60, so that neither stripe is 20 steps from its ground.

Facts, each from a page that was read. Maryland State Archives, Maryland Manual On-Line: the Smith Island Cake is the state dessert, in effect since 1 October 2008; by tradition eight to ten layers of yellow cake with chocolate frosting between each layer and over the whole. Maryland Office of Tourism, recipe page: ten layers, each baked from three serving spoonfuls of batter in a pan of nine inches, two or three spoonfuls of icing between them, the rest over top and sides. U.S. Fish and Wildlife Service, Martin National Wildlife Refuge: the refuge takes in the northern half of Smith Island, eleven miles west of Crisfield, with tidal marsh, creeks, coves and ridges. An encyclopaedia page on the Chesapeake Bay deadrise: a small cabin forward and a large open cockpit and work area aft.

Sizes. The cake is 30 px wide for 9 inches (0.23 m) and 21 rows high with its icing and the far half of its top. No page read gives a height; at this width 21 rows would be 0.16 m, more than a cake of ten thin layers is likely to be, because a layer and its icing need a row each to be counted. The two people are at about 45 px to the metre (a head of 11 rows for the man, 10 for the boy), so the cake is almost three times too large beside them; at their scale it would be ten columns wide and no layer could be seen. The man sits, the boy stands: both show ten rows of chest above the table. The workboat is 14 px and far away.

Where it departs from them. The icing goes over the whole of a real cake; here it covers the top and runs down in a few drips, so that the layers can be counted. The boat is no real one and has no name.

New here: the ramps `md_islandkitchen` and `md_yellowcake`; `rise` and `sway`, `turned` (the light on something round), `DRIPS`, `head` with an upright and a leaning drawing, `COUNT` (a hand that opens finger by finger), and a cake whose layers each keep their own shift (`SHIFT`).
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'ten-layer-cake'
FRAMES, SPEED = 48, 200
META = {"title": "Ten Layers", "category": "creative",
        "description": "A pale kitchen on Smith Island in Maryland, with the marsh and a white workboat in the window. A grandfather lays one thin yellow layer after another on the plate, with chocolate icing between them, and a boy counts them on his fingers. The tower begins to lean, so the boy leans his head the same way, and for him it stands straight. Then his grandfather tries it too. "
                       "#maryland #smithisland #cake #kitchen #pixelart"}
# the series' text pair for this light
TEXT = ('#0A1844', '#4A0C28')


pk.register_ramps({
    # ---- new in this series
    'md_silverforenoon': pk.make_ramp(['#1C4468', '#3A6C94', '#7299B8', '#A9C3D2', '#D6E2E4', '#FAFCF6']),
    'md_marshgreen': pk.make_ramp(['#1E2E2C', '#3E5A40', '#6C8C4C', '#9CB45E', '#CCD48C', '#F2F0C8']),
    'md_islandkitchen': pk.make_ramp(['#263C42', '#54706C', '#A0AA94', '#CAD0AC', '#EEE6C0', '#FFF9E4']),
    'md_yellowcake': pk.make_ramp(['#4A2E2C', '#8E6234', '#C49A4E', '#E8CC7E', '#F8E8B4', '#FFF9E4']),
    # ---- carried over through Missouri's opener from earlier series, colours unchanged
    'md_skinolive': pk.make_ramp(['#3A2430', '#80543E', '#C48E64', '#EABE8E', '#FBDDB6', '#FFF4E0']),
    'md_skinwheat': pk.make_ramp(['#321E28', '#6C4430', '#AC7648', '#D8A470', '#F2CC9C', '#FFEED4']),
    'md_shirtblue': pk.make_ramp(['#1C2C5C', '#38609C', '#6C9CD0', '#A6CAE8', '#D8EAF2', '#FAFEFC']),
    'md_wadsilver': pk.make_ramp(['#44546C', '#728498', '#A0B0BA', '#CCD4D2', '#ECECE0', '#FFFEF4']),
    'md_seaglaze': pk.make_ramp(['#0E3240', '#1E5E60', '#3E9484', '#7CC0A4', '#C0E2C4', '#F8FAE4']),
    'md_chocolate': pk.make_ramp(['#140A10', '#2C161A', '#4C2822', '#74422E', '#A87450', '#E0B894']),
    'md_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'md_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'md_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'md_cloth_rust': pk.make_ramp(['#30162E', '#6A2C32', '#A84E32', '#D67C48', '#F4B07C', '#FFE2BE']),
})
# drawn in quarter steps
FINE = ('md_silverforenoon', 'md_islandkitchen', 'md_yellowcake')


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


# ---- the plan, in the rows of the face version; the art version lifts people, table and cake by LIFT rows
LIFT = {False: 0, True: 8}
EDGE, PLATE = 50, 59                                                         # back edge of the table, foot of the plate
LEFT, WIDE = 12, 30                                                          # first column of the lowest layer, width of the cake
WALL = 4.0                                                                   # step of the plain wall behind the text
START = 16                                                                   # the loop is shown from here on: eight layers lie and the ninth comes
SHIFT = (0, 0, 0, 0, 1, 1, 1, 2, 3, 4)                                       # how far each layer lies toward the boy


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


# ---- poses 0 to 19: ten layers, two poses to each (laid, then iced); 20 to 23: the two look; 24 to 31: the cake goes out along the table and the next plate comes
CAKE = {24: -5, 25: -10, 26: -18, 27: -25, 28: -31, 29: -37, 30: -44, 31: -52}
NEXT = {24: 43, 25: 38, 26: 33, 27: 27, 28: 20, 29: 13, 30: 6, 31: 0}
BOY_TILT = {0: 0, 10: 1, 16: 2, 29: 1, 30: 0}
OLD_TILT = {0: 0, 21: 1, 22: 2, 24: 1, 25: 0}


def layers(p):
    """How many layers lie on the plate, and whether the last has its icing."""
    return (10, True) if p >= 20 else (p // 2 + 1, p % 2 == 1)


# ---- the room
def room(T, art):
    T.put(YY >= 0, 'md_islandkitchen', WALL)
    # the sun through a second window that is not in the picture: one slanting patch, clear of the text
    c, r = (55, 3) if not art else (51, 3)
    T.lift((XX > c) & (XX < c + 11) & (YY >= r + (XX - c) // 2) & (YY <= r + 14 + (XX - c) // 2), .5)
    x0, x1, y0, y1 = (15, 48, 27, 48) if not art else (15, 48, 2, 40)
    T.put(box(x0, y0, x1, y1), 'md_wadsilver', 7.0)
    T.put(box(x0, y0, x0, y1) | box(x1 - 1, y0 + 1, x1 - 1, y1), 'md_wadsilver', 5.2)
    pane = box(x0 + 2, y0 + 2, x1 - 2, y1)
    h = 32 if not art else 18
    T.put(pane, 'md_silverforenoon', whole(np.interp(YY, (h - 14, h), (5.0, 6.4) if not art else (4.75, 6.25)), 4))
    T.put(pane & (YY == h - 1) & (vn(XX / 9.0, 0 * XX, 1.0, 5) > .3), 'md_marshgreen', 3.6)
    T.put(pane & (YY >= h), 'md_silverforenoon', whole(np.interp(YY - h, (0, 6), (5.0, 4.0)), 2))
    # the marsh, flat and wide: level belts of grass with water shining between them, and a creek that winds out to the open bay
    d = YY - h - 4
    m = np.round(.8 * np.sin(XX / 4.6 + .6) + .7 * (XX % 3 == 0))
    grass = pane & (d >= m)
    T.put(grass, 'md_marshgreen', np.where(d < m + 1, 5.6, np.where(vn(XX / 3.2, YY / .9, 1.6, 21) > .56, 4.6, 3.9)))
    creek = 35 + 5.5 * np.sin(d / 3.1 + .4)
    T.put(grass & (d > 0) & (np.abs(XX - creek) <= .8 + .2 * d), 'md_silverforenoon', 4.6)
    for at, a, b in ((4, 17, 27), (6, 39, 47), (10, 17, 23), (13, 40, 47)):
        T.put(grass & (d == at) & (XX >= a) & (XX <= b), 'md_silverforenoon', 4.6)
        T.put(grass & (d == at + 1) & (XX >= a - 1) & (XX <= b + 1) & (np.abs(XX - creek) > 1 + .2 * d), 'md_marshgreen', 5.6)
    T.sprite(BOAT, 22, h + 3, {'w': ('md_wadsilver', 9.4), 'k': ('md_steel', 2.6), 'g': ('md_wadsilver', 6.0)})
    # a tall cupboard behind the grandfather
    c0 = 27 if not art else 8
    T.put(box(0, c0, 13, 50), 'md_seaglaze', 1.7)
    T.put(box(0, c0, 13, c0), 'md_seaglaze', 4.4)
    T.put(box(13, c0 + 1, 13, 50) | box(0, c0 + 2, 10, c0 + 2) | box(10, c0 + 2, 10, 50), 'md_seaglaze', 1.2)


#       bow at the left, cabin forward, a long open deck
BOAT = ['...wwww.......', '...wkkw.......', 'wwwwwwwww.....', 'wwwwwwwwwwwwww', '.wwwwwwwwwwwww', '..ggggggggggg.']


def table(T, p, art):
    up = LIFT[art]
    e = EDGE - up
    T.put(YY >= e, 'md_silverforenoon', whole(np.interp(YY - e, (0, 7, 9, 13), (3.0, 3.0, 2.25, 1.75)), 4))
    T.put(YY == e, 'md_silverforenoon', 4.4)
    if art:
        T.put(YY >= 58, 'md_silverforenoon', 1.25)
        T.put(YY == 57, 'md_silverforenoon', 4.4)
    # the bowl of icing before the boy
    T.sprite(['ccccccccc', 'bbbbbbbbB', '.bbbbbbB.', '..bbbBB..'], 51, 57 - up, {'c': ('md_chocolate', 5.4), 'b': ('md_wadsilver', 7.4), 'B': ('md_wadsilver', 5.4)})


def pile(T, p, art):
    """The layers still to come, at his elbow."""
    n, foot = layers(p)[0] if p < 28 else 0, 57 - LIFT[art]
    for i in range((11 - n) // 2):
        T.put(box(0, foot - 1 - i, 5 - i % 2, foot - 1 - i), 'md_yellowcake', 5.0 - .8 * (i % 2))
    T.put(box(0, foot, 5, foot), 'md_steel', 3.4)


def plate(T, x, foot):
    T.put(box(x - 1, foot + 1, x + WIDE, foot + 1), 'md_silverforenoon', 1.0)
    T.put(box(x - 3, foot - 1, x + WIDE + 2, foot - 1), 'md_wadsilver', 7.4)
    T.put(box(x - 1, foot, x + WIDE, foot), 'md_wadsilver', 5.0)


def turned(x):
    """The light on something round that begins at column x: brightest a third in, darker to the right, dark at both ends."""
    c = XX - x
    e = np.minimum(c, WIDE - 1 - c)
    return np.where(e < 1, -1.6, np.where(e < 3, -.9, np.where((c > 5) & (c < 13), .5, np.where(c > 20, -.5, 0))))


#       where the chocolate runs down over the side: column, width, rows
DRIPS = ((1, 2, 2), (8, 2, 4), (14, 1, 1), (19, 2, 3), (26, 2, 4))


def cake(T, p, art):
    foot = PLATE - LIFT[art]
    d = at_pose(CAKE, p) if p >= 24 else 0
    plate(T, LEFT + d, foot)
    n, iced = layers(p)
    for i in range(n):
        new = i == n - 1 and not iced
        x, y = LEFT + d + SHIFT[i] - 2 * new, foot - 2 - 2 * i
        T.put(box(x, y, x + WIDE - 1, y), 'md_yellowcake', 4.75 + turned(x))
        if not new:
            T.put(box(x, y - 1, x + WIDE - 1, y - 1), 'md_chocolate', 6.5 + .6 * turned(x))
    # the top, seen a little from above: the far half of the round, shorter at both ends
    top = 'md_chocolate' if iced else 'md_yellowcake'
    y -= iced
    T.put(box(x, y, x + WIDE - 1, y), top, (7.0 if iced else 5.25) + .6 * turned(x))
    T.put(box(x + 3, y - 1, x + WIDE - 4, y - 1), top, 7.5 if iced else 5.75)
    if p >= 19:                                                              # the last coat: glossy, and running down over the side
        T.put(box(x + 7, y - 1, x + 14, y - 1), top, 8.6)
        for c, w, h in DRIPS:
            T.put(box(x + c, y + 1, x + c + w - 1, y + min(h, p - 18)), top, 7.5 + .5 * turned(x))
    if p >= 24:
        plate(T, LEFT + NEXT[p], foot)


# ---- the two at the table
GRAND = {'w': ('md_hair', 9.4), 'W': ('md_hair', 8.2), 's': ('md_skinolive', 5.0), 'e': ('md_hair', .8), 'n': ('md_skinolive', 5.8), 'm': ('md_skinolive', 4.0)}
OLD_HEAD = ['...wwwww...', '..wwwwwww..', '.Wwwwwwwww.', '.Wwsssssww.', '.Wsssssssw.', '.Wssessesw.', '.sssssnsss.', '..sswwwss..', '..swwwwws..', '..ssssmms..', '...sssss...']
OLD_LEAN = ['....wwwwww...', '..wwwwwwwww..', '..Wwwwwwwwww.', '..Wwssssswww.', '..Wsssssssww.', '..Wssesssssw.', '..sssssnessw.', '..sswwsssss..', '..swwwwwss...', '...sswwwws...', '...sssmms....', '....ssss.....']
KID = {'h': ('md_hair', .8), 's': ('md_skinwheat', 5.6), 'e': ('md_hair', .4), 'n': ('md_skinwheat', 6.2), 'm': ('md_skinwheat', 4.6)}
BOY_HEAD = ['..hhhhh..', '.hhhhhhh.', 'hhhhhhhhh', 'hhhhhhhhh', 'hsssssssh', '.sesssesh', '.ssnssss.', '.sssssss.', '..mmsss..', '..sssss..']
BOY_LEAN = ['....hhhhh..', '..hhhhhhhh.', '.hhhhhhhhhh', '.hhhhhhhhhh', '.sssssshhhh', '.sessssshh.', '.ssnsesshh.', '.ssssssss..', '..mmssss...', '..ssssss...', '..sssss....']


def head(T, rows, lean, x, foot, legend, tilt):
    """A head with its last row on `foot`: upright (0), its crown a column over (1), or leaning (2)."""
    if tilt == 2:
        T.sprite(lean, x, foot, legend)
        return
    n = len(rows)
    for j, r in enumerate(rows):
        T.sprite([r], x + (tilt if j < n - 2 else 0), foot - n + 1 + j, legend)


def joint(a, c, bone, side):
    """The elbow between shoulder a and hand c; both bones are `bone` long. Out of reach raises."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    r = np.hypot(dx, dy)
    if r > 2 * bone:
        raise ValueError(f'out of reach: {a} to {c} is {r:.1f}, the arm {2 * bone}')
    k = side * np.sqrt(bone ** 2 - r * r / 4) / r
    return a[0] + dx / 2 - dy * k, a[1] + dy / 2 + dx * k


def stroke(a, b, w):
    """The pixels within w / 2 of the line from a to b."""
    ax, ay, bx, by = a[0] + .5, a[1] + .5, b[0] + .5, b[1] + .5
    px, py, dx, dy = XX + .5 - ax, YY + .5 - ay, bx - ax, by - ay
    t = np.clip((px * dx + py * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
    return np.hypot(px - t * dx, py - t * dy) <= w / 2


def arm(T, a, c, bone, side, cloth, step, w):
    e = joint(a, c, bone, side)
    on = stroke(a, e, w) | stroke(e, c, w)
    T.put(shifted(on, 0, 1) & ~on, cloth, step - 1.8)
    T.put(on, cloth, step)
    return e


def rise(p):
    """He sits up straight while the tall cake goes by in front of him."""
    return {24: 1, 25: 3, 26: 3, 27: 3, 28: 3, 29: 2, 30: 1}.get(p, 0)


def sway(p):
    """How far his shoulders go toward the boy, to get his hand behind the plate."""
    return {25: 2, 26: 5, 27: 3, 28: 1}.get(p, 0)


def grandfather(T, p, art):
    up = LIFT[art] + rise(p)
    y, mid = 40 - up, 6 + sway(p)
    half = np.interp(YY, (y, y + 2, y + 5, y + 10), (4, 6.5, 7.5, 8))
    on = (YY >= y) & (YY < EDGE - LIFT[art]) & (np.abs(XX - mid) <= half)
    T.put(on, 'md_shirtblue', np.where(((XX - mid) // 2 + YY // 2) % 2 == 0, 4.0, 3.4))
    T.put(on & (np.abs(XX - mid) <= 3) & (YY >= y + 4), 'md_paint_cream', 6.0)
    T.put(on & (np.abs(XX - mid) == 3) & (YY < y + 4) & (YY > y), 'md_paint_cream', 5.4)
    t = at_pose(OLD_TILT, p)
    head(T, OLD_HEAD, OLD_LEAN, 1 - (t == 2), 39 - up, GRAND, t)


def boy(T, p, art):
    up = LIFT[art]
    y = 42 - up
    half = np.interp(YY, (y, y + 1, y + 4), (3, 4.5, 5))
    on = (YY >= y) & (YY < EDGE - up) & (np.abs(XX - 52) <= half)
    T.put(on, 'md_cloth_rust', np.where((YY - y) % 4 < 2, 4.4, 3.6))
    nod = 1 if p < 20 and p % 2 == 0 else 0
    t = at_pose(BOY_TILT, p)
    head(T, BOY_HEAD, BOY_LEAN, 48 - (t == 2), 41 - up + nod, KID, t)


HAND = {'s': ('md_skinolive', 5.0), 'b': ('md_steel', 8.0), 'c': ('md_chocolate', 6.3)}
PALM = {'s': ('md_skinwheat', 5.8), 'S': ('md_skinwheat', 4.6)}
#       the boy's raised hand beside his head: shut, then one finger more with every layer, the thumb last
FIST = ['.sss.', '.ssS.', '.sss.', '..ss.']
COUNT = [['.s...', '.s...', '.s...'] + FIST, ['.s.s.', '.s.s.', '.s.s.'] + FIST, ['s.s.s', 's.s.s', 's.s.s', 'sssss', '.ssS.', '.sss.', '..ss.'],
         ['..S..', '.sSs.', '.sSsS', '.sSsS', '.ssss', '.sssS', '..ss.'], ['..S..', '.sSs.', '.sSsS', '.sSsS', 'sssss', '.sssS', '..ss.']]


def grand_hands(p):
    """Where the grandfather's far and near hand are. The far one keeps the plate still by its rim; the near one slides a layer on with the spatula under it, then spreads. Last he draws the plate out: by its near rim, then behind it, then with the far hand again."""
    n, iced = layers(p)
    if p >= 24:
        d = LEFT + CAKE[p]
        far = {24: (d - 4, 56), 25: (d - 1, 56), 29: (d + WIDE - 1, 56), 30: (0, 56), 31: (6, 57)}.get(p, (4, 55))
        return far, {24: (17, 54), 25: (20, 54), 29: (20, 54), 30: (20, 54), 31: (20, 54)}.get(p, (d + WIDE - 1, 56))
    y = PLATE - 2 * n - iced * 3
    return (6, 57), (11 + min(9, int(np.sqrt(13.5 ** 2 - (y - 44) ** 2))) - 2 * (n > 1 and not iced), y)


def arms_of_grandfather(T, p, art):
    up = LIFT[art]
    far, near = grand_hands(p)
    arm(T, (1 + sway(p), 45 - up), (far[0], far[1] - up), 7.0, 1, 'md_shirtblue', 3.8, 3)
    T.sprite(['sss', 'sss'], far[0], far[1] - up + 1, HAND)
    arm(T, (11 + sway(p), 44 - up), (near[0], near[1] - up), 7.0, 1, 'md_shirtblue', 4.6, 3)
    pile(T, p, art)
    if p >= 24:
        T.sprite(['ss.', 'sss'], near[0], near[1] - up + 1, HAND)
    elif layers(p)[1]:
        T.sprite(['ss.....', 'sssbbbb', '...cccc'], near[0], near[1] - up + 2, HAND)
    else:
        T.sprite(['ss......', 'sssbbbbb'], near[0], near[1] - up + 1, HAND)


def hand_on_the_rim(T, p, art):
    """While the cake goes out: the hand that moves it, on the rim and in sight."""
    far, near = grand_hands(p)
    x, y = near if 26 <= p <= 28 else far
    T.sprite(['ss.', 'sss'] if p >= 26 else ['.ss', 'sss'], x, y - LIFT[art] + 2, HAND)


def arms_of_boy(T, p, art):
    """One hand counts beside his head, its elbow on the table; the other holds the bowl and brings the next plate."""
    up = LIFT[art]
    n = layers(p)[0] if p < 29 else 0
    arm(T, (56, 45 - up), (61, 43 - up), 5.4, 1, 'md_cloth_rust', 5.0, 2)
    T.sprite(COUNT[(n - 1) % 5] if n else FIST, 59, 43 - up, PALM)
    x, y = {24: (50, 55), 25: (47, 55), 26: (47, 55), 27: (47, 55), 28: (47, 55), 29: (47, 55), 30: (47, 55), 31: (45, 54)}.get(p, (49, 54))
    arm(T, (48, 45 - up), (x, y - up), 5.4, 1, 'md_cloth_rust', 4.8, 2)
    T.sprite(['ss.', 'sss'], x, y - up + 1, PALM)


def scene(p, art):
    p = (p + START) % BEATS
    T = Tones()
    room(T, art)
    grandfather(T, p, art)
    boy(T, p, art)
    table(T, p, art)
    if 24 <= p < 31:                                                         # his hands are on the far side of the plate as the cake goes by
        arms_of_grandfather(T, p, art)
    cake(T, p, art)
    if 24 <= p < 31:
        hand_on_the_rim(T, p, art)
    else:
        arms_of_grandfather(T, p, art)
    arms_of_boy(T, p, art)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'ten layers')


if __name__ == '__main__':
    walls = {'the kitchen wall': [(y, pk.shade('md_islandkitchen', s)) for y, s in ((0, WALL), (26, WALL))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=walls)
    pk.finish(problems, code)
