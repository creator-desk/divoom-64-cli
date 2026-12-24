"""curling-night: two sweepers bring a curling stone to the rings of a small-town rink on a Friday night while neighbours watch through the glass; North Dakota, on a 64x64 LED panel.

The picture. The eye stands above the near side of the sheet with a long lens. Pale ice fills the lower half, falling a little to the right; the blue and the red ring lie flat in it, the blue one cut off by the panel's edge. A grey granite stone with a yellow handle glides along the front. A sweeper in a plum jumper and a yellow headband walks beside it, one in a red jumper
and a green bobble hat walks backward ahead of it, both bent over wooden brooms whose blue and teal pads meet in front of the stone. Behind them a dark green wall and a long window into a warm room: a man in a flat cap, a white-haired woman in a pink cardigan, a bald man in green, a red-haired teenager in yellow, each with a mug, and the top of a child's red hat.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The stone comes in from the left and the two sweep hard. It slows, and stops a hair short of the white button. Brooms up. The sweepers lean the way it ought to go, one on one foot, the other tipping backward, and everybody behind the glass leans with them. Nothing moves. The child, who sees nothing over the sill, jumps
for a look and lands with a bump. The stone turns that last little bit and touches the white. Arms and mugs go up, and the bald man lifts the child to see. Those who lean carry the head over in one piece, two columns at most, the crown one more.

How the loop closes. One more time: the stone is swept back out the way it came, both walk back after it, the child is set down, and the stone comes in again from the same side. Nobody and nothing jumps back.

Time. The stone moves five columns a pose as it enters, then three, two and one. Each broom goes out or back once a pose, at most 1.7 strokes a second. The two sweepers never change place in the same pose and the neighbours follow each other by a pose or more, so that no more than a twentieth of the panel jumps in brightness in one step.

The face. The horizon lies nine rows lower than in the art, the window is a shorter band behind the sweepers' heads, with two people in it instead of five: the white-haired woman at the far left and the child in the gap between the sweepers, where no sweeper's head or arm cuts a face. There the child climbs a bench to cheer, and is below the sill while a sweeper is near. Rows 0-26 hold nothing but the hall's still dark wall. The light text pair stands on it. Both versions share the people, the stone and the tale.

Facts, from written sources (Wikipedia on curling, a copy of the World Curling rules, the state governor's office, a Williston newspaper on a rink with a glassed warm room). A stone is granite, weighs 17.2-20 kg, is at most 91.4 cm round, so 29 cm across, and at least 11.4 cm high. The rings are 12, 8 and 4 feet across, the button about 1 foot. A sheet is 45-46 m by 4.4-5 m. Two sweepers sweep ahead of
the moving stone to carry it farther and straighter; it makes about two and a half turns on its way. Curling became the state's official sport in 2023; the state counts eleven clubs, the first founded in 1901.

Sizes. The sweepers stand 27-28 rows tall, about 16 pixels to a metre at their feet; the heads are 9-11 rows. The stone is 10 columns wide where 4.6 would be true, so 2.2 times too large, to show its handle turning. The rings are 82, 54 and 27 columns wide, 1.4 times too large, and the button 7.

Where it departs from them. The stone glides about 1.1 m in the picture instead of the length of a sheet, and the handle goes round once. The tee line and the centre line are left out, since they would lay a cross in the middle of the rings. The long window is at the side of the sheet; it is as often at the end. A stone at rest does not start again because a child has jumped: that is the
joke. Pushing a stone back out with a broom is what players do between ends, but not before the other stones are thrown. No club, team, brand or score is shown.

Set here: `ice` (rings flat on ice by ray), `warm` (the window's bloom on it), `hall` and `boards`, `thick`, `sleeve` (with its `elbow`) and `cloth` (limbs from joint to joint), `sweeper` with POSES, `stone` (a handle that turns), `folk` (neighbours who lean, each head drawn upright and leaning), `script`; ramps nd_rinkwall, nd_stonegrey, nd_clubroom, nd_silver, nd_pinkwool.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'curling-night'
FRAMES, SPEED = 48, 200
META = {"title": "Friday Night Curling", "category": "creative",
        "description": "Friday night at a small-town curling rink: two sweepers bring a stone down to the rings, it stops a hair short, and everybody behind the glass leans to help it along. "
                       "#northdakota #curling #pixelart"}
# the series' text pairs: light for dark walls, dusk and night; dark for pale skies
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
    # ---- new in this design
    'nd_rinkwall': pk.make_ramp(['#0A1C28', '#12323E', '#225058', '#44747A', '#88A8A6', '#DCEAE2']),
    'nd_stonegrey': pk.make_ramp(['#20263A', '#40485E', '#666E82', '#949CA8', '#C6CCCE', '#F4F6F0']),
    'nd_clubroom': pk.make_ramp(['#2E1A30', '#5E3036', '#A05E3C', '#D49450', '#F6C878', '#FFF0C4']),
    'nd_silver': pk.make_ramp(['#3A4258', '#6A748A', '#98A2B2', '#C2C8CE', '#E2E4E2', '#FCFAF4']),
    'nd_pinkwool': pk.make_ramp(['#5A3444', '#925052', '#C67A8A', '#E6A4AC', '#F6CCCC', '#FEECE4']),
    # ---- of the series (winter_sunflowers.py)
    'nd_rinkice': pk.make_ramp(['#50688A', '#7A96B2', '#A8C0D0', '#CEDEE4', '#EAF2F0', '#FFFFFA']),
    'nd_rinkred': pk.make_ramp(['#4A1428', '#8C2036', '#C83A44', '#E87070', '#F6AEA6', '#FFE6DC']),
    'nd_rinkblue': pk.make_ramp(['#10265C', '#1C4890', '#2E70C0', '#649EDA', '#A8CCEC', '#E8F4FA']),
    # ---- from Illinois and Pennsylvania through France (fr_*), unchanged
    'nd_lampsnow': pk.make_ramp(['#2C2C58', '#5A4A70', '#9A6E6C', '#DA9C66', '#F8CE8A', '#FFF2CC']),
    'nd_drygrass': pk.make_ramp(['#342A3C', '#62503E', '#9A7C48', '#CCAA64', '#ECD094', '#FEF2CC']),
    'nd_shutter_black': pk.make_ramp(['#0A0C1A', '#1A1C2C', '#303442', '#545A66', '#8C9094', '#D0D0C8']),
    'nd_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'nd_timber': pk.make_ramp(['#1A1426', '#3A2A32', '#66483C', '#967050', '#C8A074', '#F0D6A8']),
    'nd_paint_red': pk.make_ramp(['#340E2C', '#6E1A32', '#B02E34', '#DE523E', '#F6966E', '#FFDAB8']),
    'nd_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
    'nd_paint_blue': pk.make_ramp(['#121C4A', '#20407C', '#3A6CAE', '#6C9CC8', '#AACADC', '#ECF2E8']),
    'nd_paint_green': pk.make_ramp(['#0E2430', '#1A4A3E', '#32744E', '#649E62', '#AACA8C', '#EAF2CE']),
    'nd_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'nd_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'nd_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'nd_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'nd_wool': pk.make_ramp(['#2E2A3E', '#5A5058', '#8E7E74', '#BEAC94', '#E4D6BC', '#FCF6E4']),
    'nd_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'nd_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'nd_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'nd_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'nd_cloth_rust': pk.make_ramp(['#30162E', '#6A2C32', '#A84E32', '#D67C48', '#F4B07C', '#FFE2BE']),
})
# drawn in quarter steps
FINE = ('nd_rinkice', 'nd_lampsnow')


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


# ---- the plan of each version

# A camera with a long lens stands above the near side of the sheet. hy: the row of its horizon; f: pixels to a radian; eye: metres above the ice; vp: how many columns left of the panel's middle the sheet's lines meet;
# foot: the row of the sweepers' feet; path: the row the stone slides on; top, sill, edge: rows of the glass's upper edge, of its sill and of the wall's foot, at the panel's middle; mid: the button's column
PLAN = {
    True: dict(hy=13.0, f=146.0, eye=2.5, vp=300.0, foot=55, path=59, top=5, sill=22, edge=31, mid=39, folk=((0, 13), (14, 9), (42, 12), (56, 10)), kid=31),
    False: dict(hy=22.0, f=146.0, eye=2.5, vp=300.0, foot=58, path=62, top=28, sill=41, edge=45, mid=39, folk=(None, (0, 9), None, None), kid=37),
}
RINGS = ((41.0, 'nd_rinkblue', 5.6), (27.0, None, 0), (13.5, 'nd_rinkred', 5.2))          # half widths in columns, ramp and step; None: bare ice


LAMPS = (10, 34, 56)                                         # the columns of the lamps in the room behind the glass


SHIFT = [0.0]                                                # rows by which every line of the hall is moved: the picture is the mean of three, which softens each step of a slanting edge over a few columns


def slope(P, row):
    """How many rows a line of the sheet at this row falls from one column to the next."""
    return (row - P['hy']) / P['vp']


def line(P, row):
    """The rows of a line along the sheet that passes the panel's middle at this row."""
    return row + slope(P, row) * (XX - 32) + SHIFT[0]


def ice(T, art):
    P = PLAN[art]
    on = YY > np.round(line(P, P['edge']))
    d = (YY - P['edge']) / (63 - P['edge'])
    v = 3.0 + 0.9 * np.clip(d, 0, 1) + 0.35 * (vn(XX * 0.35 + YY, YY * 1.5, 9.0, 4) - 0.5)                    # a little whiter toward the viewer; pebbled, so no streaks of wet
    T.put(on, 'nd_rinkice', v)
    # the rings, painted under the ice: circles on the ground, seen flat
    x0, y0 = P['mid'], P['path'] - 1.0
    k = (y0 - P['hy']) / P['f']                                                                              # how flat a circle looks on this row
    dx, dy = XX - x0, YY - y0
    persp = np.maximum(1 + dy / (y0 - P['hy']), 0.1)
    r = np.hypot(dx / persp, dy / k / persp)
    for big, name, step in RINGS:
        m = on & (r <= big)
        if name:
            T.put(m, name, step + 0.5 * np.clip(d, 0, 1))
        else:
            T.put(m, 'nd_rinkice', v + 0.5 + step)
    b = P['path'] - 1                                                                                        # the button, two rows of white
    T.put(box(x0 - 3, b - 1, x0 + 3, b - 1) | box(x0 - 4, b, x0 + 2, b), 'nd_rinkice', 8.0)
    e = line(P, P['edge'])
    T.put(on & (YY == np.round(e) + 1), 'nd_rinkice', 2.4)                                                     # the shade at the wall's foot


def warm(im, T, art):
    """The window's light on the ice along the wall: a warm bloom, strongest under the lamps, gone after a few rows."""
    P = PLAN[art]
    d = YY - np.round(line(P, P['edge']))
    lamp = sum(np.exp(-((XX - x - 0.4 * d) / 9.0) ** 2) for x in LAMPS)
    k = whole(0.4 * np.clip(1.1 - d / (13 if art else 8), 0, 1) * (0.45 + 0.55 * np.clip(lamp, 0, 1)), 16)[..., None]
    on = T.isa('nd_rinkice', 'nd_rinkblue') & (d > 0)
    im[on] = (im * (1 - k) + np.array(rgb('#FFCFB4'), float) * k)[on]


def hall(T, art):
    """The hall's dark wall, the long window with the room behind it, the low boards."""
    P = PLAN[art]
    T.put(YY >= 0, 'nd_rinkwall', whole(2.2 + 0.7 * np.clip(YY / max(P['top'], 1), 0, 1) if not art else 2.4 + 0 * YY, 4))
    T.lift((XX % 8 == 3) & (YY < 40), -0.25)                                                                  # upright boards, hardly to be seen
    top, sill = np.round(line(P, P['top'])), np.round(line(P, P['sill']))
    room = (YY >= top) & (YY < sill)
    d = (YY - top) / (sill - top)
    v = 4.4 - 1.5 * d if art else 5.3 - 0.6 * d                                                       # lighter on the face, where a brown face stands before it
    for x in LAMPS:                                                                                   # lamps of the room, their shades out of sight
        v = v + 1.5 * np.exp(-(((XX - x) / 6.0) ** 2 + ((YY - top) / 5.0) ** 2))
    T.put(room, 'nd_clubroom', whole(v, 2))
    T.put(room & (YY > sill - (6 if art else 4)), 'nd_clubroom', 2.2)                                         # panelling
    T.put(YY == top - 1, 'nd_rinkwall', 4.6)                                                                  # the frame
    return room, sill


def boards(T, art):
    """Everything under the glass, in front of the people behind it: the sill and the wall's foot."""
    P = PLAN[art]
    sill, edge = np.round(line(P, P['sill'])), np.round(line(P, P['edge']))
    T.put((YY >= sill) & (YY <= edge), 'nd_rinkwall', whole(4.2 - 0.6 * (YY - sill) / np.maximum(edge - sill, 1), 2))
    T.put(YY == sill, 'nd_timber', 6.6)
    T.put(YY == sill + 1, 'nd_timber', 3.4)
    T.put(YY == edge, 'nd_rinkwall', 2.6)


# ---- limbs
def thick(a, b, ra, rb):
    """The pixels of a limb from a to b, half widths ra and rb."""
    (x0, y0), (x1, y1) = a, b
    dx, dy = x1 - x0, y1 - y0
    t = np.clip(((XX - x0) * dx + (YY - y0) * dy) / max(dx * dx + dy * dy, 1e-6), 0, 1)
    return np.hypot(XX - x0 - t * dx, YY - y0 - t * dy) <= ra + (rb - ra) * t


def elbow(a, b, bone, side):
    """The elbow of an arm of two equal bones between shoulder a and hand b: behind and below the line between them for somebody who faces `side` (1 right, -1 left); the build stops when the hand is out of reach."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    far = np.hypot(dx, dy)
    assert far <= 2 * bone, ('out of reach', a, b, round(float(far), 1))
    out = side * np.sqrt(bone ** 2 - far ** 2 / 4) / far
    return (a[0] + b[0]) / 2 - dy * out, (a[1] + b[1]) / 2 + dx * out


def sleeve(a, b, bone, side, r=(1.8, 1.5, 1.0)):
    """The pixels of a sleeve from shoulder a over the elbow to the wrist of hand b; half widths r at the shoulder, the elbow and the wrist."""
    el = elbow(a, b, bone, side)
    return thick(a, el, r[0], r[1]) | thick(el, (b[0] - (b[0] - el[0]) * 0.2, b[1] - (b[1] - el[1]) * 0.2), r[1], r[2])


def cloth(T, on, name, v, lit=0.9, dark=0.8):
    """A piece of clothing: light from the hall's lamps above, shade along its lower edge."""
    T.put(on, name, v)
    T.lift(on & ~shifted(on, 0, 1), lit)
    T.lift(on & ~shifted(on, 0, -1), -dark)


# ---- the sweepers. Heads look right; h, H hair, o O band or hat, s skin, l lit skin, n nose, m mouth, e eye, S shade of the skin, d a shut eye
HEADS = {
    'a': {'side': ['...hhhh..',
                   '.hhhHhhh.',
                   'hhHhhhhh.',
                   'hoooooooo',
                   'hOOOOOOOO',
                   '.hhhsssl.',
                   '.hhsssel.',
                   '.hSssssln',
                   '..sssssm.',
                   '...ssss..'],
          'front': ['..hhhhh..',
                    '.hhHhhhh.',
                    'hhHhhhhhh',
                    'ooooooooo',
                    'OOOOOOOOO',
                    'hsslllssh',
                    'hsesssesh',
                    '.sssnnss.',
                    '.sssssss.',
                    '.sssmmss.',
                    '..sssss..']},
    'b': {'side': ['...ww....',
                   '..www....',
                   '..tttt...',
                   '.ttTttt..',
                   '.tTtttttt',
                   '.wwwwwwww',
                   '.hhhsssl.',
                   '.hhsssel.',
                   '.hSssssln',
                   '..sssssm.',
                   '...ssss..'],
          'front': ['...ww....',
                    '..www....',
                    '..tttt...',
                    '.ttTttt..',
                    '.tTttttt.',
                    '.wwwwwww.',
                    '.hssssss.',
                    '.hesssesh',
                    '.sssnnss.',
                    '..sSmmSs.',
                    '...ssss..']},
}


def skin(v):
    return dict(s=('nd_skin', v), l=('nd_skin', v + 0.6), S=('nd_skin', v - 0.8), n=('nd_skin', v + 0.9), m=('nd_skin', max(v - 1.6, 0.6)), e=('nd_hair', 0.0), d=('nd_skin', max(v - 1.6, 0.3)))


WHO = {
    'a': dict(ink=dict(skin(3.0), h=('nd_hair', 1.0), H=('nd_hair', 2.4), o=('nd_cloth_yellow', 5.2), O=('nd_cloth_yellow', 3.8)), top=('nd_cloth_plum', 5.4), sleeve=('nd_cloth_plum', 6.0), legs=('nd_denim', 5.2), hand=('nd_skin', 3.4)),
    'b': dict(ink=dict(skin(8.2), h=('nd_steel', 6.0), H=('nd_steel', 7.0), t=('nd_paint_green', 5.0), T=('nd_paint_green', 6.4), w=('nd_wool', 7.6)), top=('nd_cloth_red', 5.4), sleeve=('nd_cloth_red', 6.0), legs=('nd_drygrass', 5.0), hand=('nd_skin', 8.2)),
}

# a pose: hip, shoulder, head's lower left corner, the two feet, the two hands, the broom's pad and the shaft's other end; columns ahead of the figure's own place and rows above its feet's row
POSES = {
    'sweep': dict(hip=(-1.0, 10.5), sho=(4.5, 16.5), head=(4, 17), feet=((-6.5, 0), (3.0, 0)), hands=((9.2, 7.8), (7.4, 11.0)), pad=(14.5, -2.0), end=(5.2, 15.0), look='side'),
    'tip': dict(hip=(0.5, 10.5), sho=(4.5, 17.0), head=(3, 18), feet=((-4.5, 0), (2.0, 0)), hands=((9.4, 8.5), (7.5, 12.0)), pad=(13.0, 2.5), end=(5.5, 16.0), look='side'),
    'lean': dict(hip=(2.0, 10.5), sho=(8.0, 16.0), head=(7, 17), feet=((-6.5, 4), (1.5, 0)), hands=((12.7, 8.0), (10.2, 11.0)), pad=(16.0, 4.5), end=(7.5, 14.5), look='side'),
    'pull': dict(hip=(-2.0, 10.5), sho=(-4.5, 17.5), head=(-7, 18), feet=((-3.0, 0), (3.0, 0)), hands=((1.8, 9.5), (0.0, 13.2)), pad=(5.5, 2.5), end=(-2.0, 18.0), look='side'),
    'back': dict(hip=(-3.0, 10.0), sho=(-7.0, 16.0), head=(-10, 17), feet=((-1.5, 0), (5.0, 3)), hands=((0.8, 11.0), (-1.8, 12.8)), pad=(8.0, 6.5), end=(-5.5, 15.5), look='side'),
    'stand': dict(hip=(0.0, 11.0), sho=(0.0, 18.0), head=(-4, 19), feet=((-2.5, 0), (2.5, 0)), hands=((4.5, 9.5), (4.1, 13.0)), pad=(5.0, -1.0), end=(5.0, 18.0), look='side'),
    'cheer': dict(hip=(0.0, 11.0), sho=(0.0, 18.0), head=(-4, 19), feet=((-2.5, 0), (2.5, 0)), hands=((5.0, 9.5), (-7.0, 24.0)), pad=(5.0, -1.0), end=(5.0, 18.0), look='front'),
}


BONE = 4.75                                                 # half a sweeper's arm: 9.5 px from the shoulder over the elbow to the hand, in every pose


def sweeper(T, art, who, x, face, pose, rub=0, step=0, turn=False):
    """One sweeper: x the column of their place, face 1 right or -1 left; rub: how far the broom is pushed out; step: which foot is ahead."""
    P, W, Q = PLAN[art], WHO[who], POSES[pose]
    f = P['foot']

    def at(q, out=0.0):
        return x + face * (q[0] + out), f - q[1]
    hip, sho = at(Q['hip']), at(Q['sho'])
    far, near = Q['feet'] if not step else ((Q['feet'][0][0] + step, 0), (Q['feet'][1][0] - step, 0))
    # shade on the ice, then the far leg, the near leg, the far arm, the broom, the body, the near arm, the head
    lo, hi = sorted((at(far)[0], at(near)[0]))
    T.lift((YY == f + 1) & (XX > lo - 2) & (XX < hi + 3) & T.isa('nd_rinkice', 'nd_rinkblue', 'nd_rinkred', 'nd_lampsnow'), -0.8)
    for foot, v in ((far, -0.9), (near, 0)):
        a = at(foot)
        knee = ((hip[0] + a[0]) / 2 + face * 1.6, (hip[1] + a[1]) / 2)
        cloth(T, thick(hip, knee, 2.1, 1.7) | thick(knee, (a[0], a[1] - 1.5), 1.7, 1.2), W['legs'][0], W['legs'][1] + v, 0, 0)
        b = round(a[0]) - (1 if face > 0 else 2)
        g = f - foot[1]                                                                                      # a foot may be off the ice
        T.put(box(b, g - 1, b + 3, g), 'nd_shutter_black', 2.6)
        T.put(box(b, g, b + 3, g), 'nd_wool', 5.0)
    h1, h2 = at(Q['hands'][0], rub * 0.5), at(Q['hands'][1], rub * 0.3)
    pad, end = at(Q['pad'], rub), at(Q['end'], rub * 0.2)
    cheer = pose == 'cheer'
    if cheer:                                                                                                # from the front: one arm out to the broom, the other up, both elbows away from the body
        cloth(T, sleeve((sho[0] + face * 2.0, sho[1] + 1), h1, BONE, -face), W['sleeve'][0], W['sleeve'][1] - 0.4, 0.6, 0.9)
    T.put(thick(end, (pad[0], pad[1] - 0.6), 0.55, 0.55), 'nd_timber', 7.0)
    if not cheer:
        cloth(T, sleeve((sho[0] + face, sho[1] + 1), h1, BONE, face, (1.7, 1.4, 1.0)), W['sleeve'][0], W['sleeve'][1] - 1.1, 0, 0)
    cloth(T, thick(hip, sho, 2.9, 3.3), *W['top'])
    px, py = round(pad[0]), round(pad[1])
    T.put(box(px - 2, py, px + 2, py), 'nd_shutter_black', 4.0)
    T.put(box(px - 3, py + 1, px + 3, py + 1), 'nd_paint_blue' if who == 'a' else 'nd_cloth_teal', 3.4)
    a = (sho[0] - face * 1.5, sho[1] + 0.5) if cheer else sho
    cloth(T, sleeve(a, h2, BONE, -face if cheer else face), W['sleeve'][0], W['sleeve'][1] + 0.4, 0.6, 0.9)
    for h in (h1, h2):
        hx, hy = round(h[0]), round(h[1])
        T.put(box(hx - (face < 0 or h[1] < sho[1]), hy - 1, hx + (face > 0 or h[1] < sho[1]), hy), W['hand'][0], W['hand'][1] + 0.4)
    rows = HEADS[who][Q['look']]
    hx = x + face * Q['head'][0]
    T.sprite(rows, round(hx) if face > 0 else round(hx) - 8, round(f - Q['head'][1]), W['ink'], flip=(face < 0) != turn)


# ---- the stone
STONE = ['..gggggg..',
         '.GggggggG.',
         'pppppppppp',
         'gggggggggg',
         '.dddddddd.']


def stone(T, art, x, turn):
    """The stone on column x; turn: how far round its handle stands, in eighths."""
    P = PLAN[art]
    y = round(P['path'] + slope(P, P['path']) * (x - 32))
    T.lift(box(x - 6, y + 1, x + 4, y + 1) & T.isa('nd_rinkice', 'nd_rinkblue', 'nd_rinkred'), -1.0)
    T.sprite(STONE, x - 5, y, dict(g=('nd_stonegrey', 4.4), G=('nd_stonegrey', 5.4), p=('nd_stonegrey', 8.0), d=('nd_stonegrey', 2.6)))
    c = np.cos(turn * np.pi / 4)
    a, b = round(-1.6 * c), round(3.4 * c)
    lo, hi = min(a, b), max(a, b)
    if hi - lo < 2:
        lo, hi = -1, 1
    T.put(box(x - 1, y - 5, x, y - 5), 'nd_paint_yellow', 3.0)
    T.put(box(x + lo, y - 7, x + hi - 1, y - 7), 'nd_paint_yellow', 6.4)
    T.put(box(x + lo, y - 6, x + hi - 1, y - 6), 'nd_paint_yellow', 4.6)


# ---- the neighbours behind the glass
# each head: the crown upright, the crown when leaning (its top one column over), then eyes, nose and mouth looking left, ahead and right, and the neck; the mouth never touches the face's edge
FOLK = [
    dict(w=5, v=8.0, coat=('nd_cloth_teal', 4.6), mug='nd_wool', ink=dict(h=('nd_steel', 3.4), H=('nd_steel', 4.8)),
         up=['.HHHH..', '.HhHhh.', '.hhhhhh'], over=['..HHHH.', '.HhHhh.', '.hhhhhh'],
         face=(['.esess.', '.snsss.', '.smmss.'], ['.seses.', '.ssnss.', '.ssmms.'], ['.ssese.', '.sssns.', '.ssmms.']), neck='..sss..'),
    dict(w=5, v=2.8, coat=('nd_pinkwool', 5.0), mug='nd_paint_red', ink=dict(h=('nd_silver', 7.0), H=('nd_silver', 9.0)),
         up=['.hHHhh.', 'hHhhhhh', 'hhssshh'], over=['..hHHh.', 'hhHhhhh', 'hhssshh'],
         face=(['hesessh', 'hsnsssh', '.smmss.'], ['hsesesh', 'hssnssh', '.ssmms.'], ['hsseseh', 'hsssnsh', '.ssmms.']), neck='..sss..'),
    dict(w=7, v=6.6, coat=('nd_paint_green', 4.0), mug='nd_wool', ink=dict(h=('nd_skin', 6.9), H=('nd_skin', 7.8)),
         up=['..HHh..', '.HHhhh.', '.sssss.'], over=['..hHHh.', '.hHHhh.', '.sssss.'],
         face=(['.esess.', '.snsss.', '.smmss.'], ['.seses.', '.ssnss.', '.ssmms.'], ['.ssese.', '.sssns.', '.ssmms.']), neck='..sss..'),
    dict(w=5, v=7.4, coat=('nd_cloth_yellow', 3.8), mug='nd_paint_blue', still=True, most=1, ink=dict(h=('nd_cloth_rust', 2.6), H=('nd_cloth_rust', 4.0)),
         up=['.hhHhh.', 'hhHhhhh', 'hsssssh'], over=['..hhHh.', 'hhhHhhh', 'hsssssh'],
         face=(['hesessh', 'hsnsssh', 'hsmmssh'], ['hsesesh', 'hssnssh', 'hssmmsh'], ['hsseseh', 'hsssnsh', 'hssmmsh']), neck='h.sss.h'),
]
CHILD = ['...ww...', '..rrrr..', '.rrRRrr.', '.rRrrrr.', '.wwwwww.', '.hssssh.', '.hseses.', '..ssns..', '..smms..', '...ss...']


def mug(T, x, y, name):
    T.put(box(x, y - 2, x + 2, y), name, 7.0 if name == 'nd_wool' else 5.4)
    T.put(box(x, y - 2, x + 2, y - 2), 'nd_timber', 2.4)
    T.put(box(x + 3, y - 1, x + 3, y - 1), name, 6.0 if name == 'nd_wool' else 4.4)


def folk(T, art, p, room, sill):
    """The people behind the glass. Nobody sits where a sweeper's head passes, so the face has room for two of them only."""
    P = PLAN[art]
    hop, kid = HOP[p], (KID if art else KID_FACE)[p]
    S = Tones()
    gaze = STONE_AT[p] if STONE_AT[p] is not None else -5
    for i, F in enumerate(FOLK):
        if P['folk'][i] is None:
            continue
        x, tall = P['folk'][i]
        base = round(P['sill'] + slope(P, P['sill']) * (x + 3 - 32)) - 1 + hop
        q = (p - LATE[i]) % BEATS
        up = 0 if F.get('still') else MUGS[q]
        d = 0 if up else min((0, 1, 1, 2)[LEAN[q]], F.get('most', 2))                                          # columns the head goes over, in one piece; upright again to raise a mug
        neck = base - tall + 7
        mid = x + 3.5
        body = poly([(mid - F['w'] + d * 0.8, neck + 3), (mid - 1.5 + d, neck), (mid + 1.5 + d, neck), (mid + F['w'] + d * 0.8, neck + 3), (mid + F['w'], base + 9), (mid - F['w'], base + 9)])
        cloth(S, body, F['coat'][0], F['coat'][1])
        look = int(np.sign(gaze - mid)) * (abs(gaze - mid) > 9)
        S.sprite(F['over' if d > 1 else 'up'] + F['face'][look + 1] + [F['neck']], x + d, neck - 1, dict(skin(F['v']), **F['ink']))
        if up:                                                                                               # out to the side, past the brim of a cap
            mx, my = x + 9, neck - 3 + (up == 1) * 3
            S.put(sleeve((x + 7, min(neck + 3.6, base - 1)), (mx + 0.5, my + 1), 3.3, -1, (1.4, 1.3, 1.0)), F['coat'][0], F['coat'][1] + 0.8)
            S.put(box(mx, my + 1, mx + 1, my + 1), 'nd_skin', F['v'] + 0.4)
        else:
            mx, my = x + 4 + d, min(neck + 5, base)
            S.put(box(mx - 1, my, mx - 1, my), 'nd_skin', F['v'] + 0.4)
        mug(S, mx, my, F['mug'])
    # the child: at rest only the hat shows over the sill
    s = round(P['sill'] + slope(P, P['sill']) * (P['kid'] - 32)) - 1
    y = s + hop * (kid < 5) + 7 - kid
    kx = P['kid']
    if kid > 3:
        cloth(S, box(kx + 1, y + 1, kx + 6, 63), 'nd_cloth_rust', 5.0)
    if kid > 6:                                                                                              # held up, or on the bench: both arms up
        for q, w in ((kx, -1), (kx + 7, 1)):
            S.put(thick((q, y + 3), (q + w, y - 4), 0.9, 0.9), 'nd_cloth_rust', 5.6)
            S.put(box(q + w - (w < 0), y - 6, q + w + (w > 0), y - 4), 'nd_paint_cream', 7.0)
    S.sprite(CHILD, kx, y, dict(skin(6.8), h=('nd_hair', 3.0), r=('nd_paint_red', 4.8), R=('nd_paint_red', 6.2), w=('nd_paint_cream', 7.6)))
    on = room & (S.step >= 0)
    for i, name in enumerate(S.names):
        m = on & (S.name == i)
        T.put(m, name, S.step)


# ---- the story, pose by pose
STONE_AT = [14, 17, 19, 21, 23, 24, 25, 26, 27, 28, 28, 28, 28, 28, 28, 28, 29, 30, 31, 31, 31, 31, 31, 31, 24, 15, 6, -3, None, -4, 3, 9]
TURN = [0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 4, 4, 4, 4, 4, 5, 6, 6, 7, 7, 7, 7, 7, 7, 6, 5, 4, 3, 3, 5, 6, 7]


def script(*parts):
    """A list with one entry a pose from (first pose, entry) pairs: each entry holds until the next begins."""
    out = []
    for (k, what), (end, _) in zip(parts, parts[1:] + ((BEATS, None),)):
        assert k == len(out), k
        out += [what] * (end - k)
    return out


# a sweeper's place, pose, push of the broom, and how far the feet have changed over. The two never change place in the same pose, so that little of the panel jumps at once
A_AT = script((0, (10, 'sweep', 0, 0)), (1, (10, 'sweep', 2, 0)), (2, (13, 'sweep', 0, 3)), (3, (13, 'sweep', 2, 3)), (4, (16, 'sweep', 0, 0)), (5, (16, 'sweep', 2, 0)), (6, (18, 'sweep', 0, 3)), (7, (18, 'sweep', 2, 3)),
              (8, (20, 'tip', 0, 0)), (10, (20, 'lean', 0, 0)), (17, (20, 'tip', 0, 0)), (19, (22, 'cheer', 0, 0)), (24, (21, 'stand', 0, 0)), (25, (18, 'stand', 0, 2)), (27, (15, 'stand', 0, 0)), (29, (11, 'tip', 0, 0)), (31, (10, 'sweep', 2, 0)))
B_AT = script((0, (43, 'sweep', 2, 0)), (1, (44, 'sweep', 0, 3)), (2, (44, 'sweep', 2, 3)), (3, (46, 'sweep', 0, 0)), (4, (46, 'sweep', 2, 0)), (5, (48, 'sweep', 0, 3)), (6, (48, 'sweep', 2, 3)), (7, (50, 'sweep', 0, 0)), (8, (50, 'sweep', 2, 0)),
              (9, (49, 'pull', 0, 0)), (11, (53, 'back', 0, 0)), (18, (52, 'pull', 0, 0)), (21, (53, 'cheer', 0, 0)), (23, (52, 'sweep', 0, 0)), (24, (52, 'sweep', 3, 0)), (26, (48, 'stand', 0, 0)), (28, (44, 'stand', 0, 2)), (30, (43, 'sweep', 0, 0)))
# the people behind the glass: how far each leans, the bounce of the floor, how far the child is up, the mugs (1 half way, 2 up); not all in the same pose
LATE = (0, 3, 4, 1)                                         # poses each is behind the first
LEAN = [0] * 3 + [1, 1, 2, 2] + [3] * 12 + [2, 1] + [0] * 11
HOP = [0] * 14 + [1] + [0] * 17
KID = [0] * 12 + [-1, 6, 0, 0, 0, 0, 0, 0, 0, 0, 9, 9, 9, 9, 9, 9, 9, 9, 9, 4]
KID_FACE = [-9] * 10 + [0, 0, -1, 6, 0, 0, 0, 0, 0, 8, 9, 8, 0, -9, -9, -9, -9, -9, -9, -9, -9, -9]    # on the face: out of sight while a sweeper's head is near
MUGS = [0] * 18 + [1, 2, 2, 2, 2, 2] + [0] * 8
for q in (STONE_AT, A_AT, B_AT, TURN, LEAN, HOP, KID, KID_FACE, MUGS):
    assert len(q) == BEATS, len(q)


def crew(T, art, p):
    x, pose, rub, step = B_AT[p]
    sweeper(T, art, 'b', x, -1, pose, rub, step)
    x, pose, rub, step = A_AT[p]
    sweeper(T, art, 'a', x, 1, pose, rub, step, turn=24 <= p <= 28)


def painted(p, art):
    """One pose, with every line of the hall moved by SHIFT."""
    T = Tones()
    room, sill = hall(T, art)
    folk(T, art, p, room, sill)
    boards(T, art)
    ice(T, art)
    crew(T, art, p)
    if STONE_AT[p] is not None:
        stone(T, art, STONE_AT[p], TURN[p])
    im = np.zeros((N, N, 3))
    T.lay(im)
    warm(im, T, art)
    return im


def scene(p, art):
    """One pose: the mean of three pictures whose slanting lines lie a fourteenth of a row apart."""
    out = np.zeros((N, N, 3))
    for by in (-0.07, 0.0, 0.07):
        SHIFT[0] = by
        out += painted(p % BEATS, art) / 3
    SHIFT[0] = 0.0
    return out


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'rink')


if __name__ == '__main__':
    skies = {'hall wall': [(y, pk.shade('nd_rinkwall', s)) for y, s in ((4, 2.25), (25, 3.0))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
