"""granite-elephants: four boulders of Elephant Rocks in a line along their hilltop at sundown, two children who squeeze between a pair of them, and a collared lizard on the biggest one's head; the fifth design of the Missouri series, for 21 April 2028, on a 64x64 LED panel.

The picture. Four rounded boulders of pink granite stand in one line on bare rock, each wider than high, falling gently in size from right to left, with a narrow slot of dark oak or sky between one and the next; the last is cut by the edge of the picture. They are stones and nothing else: no eye, ear, tusk, trunk or tail is drawn. What makes a second look see elephants is one outline in four sizes: a long level back, a haunch that drops steeply at the left, a dip, a broad round brow at the right, two rows lower than the back, and one low arch of shade under the belly. Each stone has broad planes of light and shade with clear steps, a thin rim of light along the back, a sparse grain, one curved joint and a flat patch of grey green lichen. The sun is outside the picture, low on the left, so every shadow starts at the foot of what throws it and runs to the right and toward us, the way the parade is heading.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). Both children are in the wide slot, side by side and sideways: the boy with his back and a hand against one boulder, the girl a step ahead with a hand on the flank of the biggest, neither stuck. She steps out, turns and gives him a hand. They come out on the open rock. Now the sun sinks a little. The lizard runs down from the biggest one's back, over the dip and onto its head, and stops there, chest up, and all the shadows on the rock grow forward together: for a moment the parade walks. The girl sees a shadow come to her shoes and hops aside, and the boy after her. Hand to the chin, they stare up at the leader. No boulder moves by a pixel: outline, joints, grain and lichen are the same in every frame.

How the loop closes. A long thin cloud has come in from the left and passes over the low sun. The shadows fade out where they are. In the flat light nothing walks any more, so the children go to see for themselves: off to the right, both of them, to come round behind the leader for another try. For a moment there is nobody in the picture, only the cloud, and the lizard that turns and runs home over the dip. When the cloud has gone by, the shadows come back at their first length, and first the girl and then the boy come through the slot again. The one liberty is that the sun stands as high as before once the cloud has passed.

Another light that creeps, three days before this one, comes down the edge of a steel arch as a glow. Here the glow stays where it is and the shadows on the ground move.

The face. The light text pair stands on plain evening sky down to row 24; the boulders, the children, the lizard and the cloud are all below row 27. In the art version the ground lies four rows higher, so that the shadows have more rock to lie on, and the biggest boulder is a row taller; everything else has the same size in both.

Facts, each from a page that was read. Missouri State Parks, Elephant Rocks State Park: granite about 1.5 billion years old, boulders that stand end to end like a train of circus elephants, and children who love to climb on and between them; horizontal and vertical cracks broke the granite into angular blocks, water in the cracks rounded their edges and corners while they were still underground, and freezing water goes on with it; grey green lichens grow on the surface. The largest boulder is 27 feet (8.2 m) tall, 34 feet (10.4 m) long and 17 feet (5.2 m) wide and weighs 680 tons; the leaflet of the Missouri Department of Natural Resources has it a foot longer, and gives a pinkish mineral as the reason for the colour. Missouri Department of Conservation, Elephant Rocks Natural Area: pink granite, blackjack oak, winged sumac and farkleberry in the crevices. The same department's field guide, eastern collared lizard: 8 to 14 inches (20 to 36 cm) with the tail, two dark lines round the neck, tan, yellow, green or blue green with small light spots; open rocky glades of the Ozarks, those of the St. Francois Mountains among them; males often perch on large boulders; active from April to September, by day, above all when it is sunny and warm. By the formulae of NOAA's solar calculator the sun sets at the park at 7:44 in the evening, daylight time, on 21 April 2028, 16 degrees north of west; it is 10 degrees high at 6:48 and 5 degrees at 7:14.

Sizes. The children give the scale, 8.5 px to the metre: the girl 12 px, 1.4 m, the boy 11 px, 1.3 m. The leader is 24 px long and 20 px high in the art, 2.8 by 2.4 m, a boulder of middling size: the largest of the park would be 88 px long and 70 px high. The lizard is 8 px from snout to tail; at the scene's scale a real one has 2 to 3, so it is drawn about three times larger than life, or it would be a speck.

Where it departs from them. A sun 5 to 10 degrees high throws shadows six to eleven times as long as the stones are high, and nearly along the line; here they are about as long as the stones are high and come toward us, so that each keeps its shape. The sun needs minutes for what it does here in two seconds. A collared lizard basks by day; one still out about an hour before sunset, on stone that is warm from the day, is late but not impossible.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'granite-elephants'
FRAMES, SPEED = 48, 200
META = {"title": "The Granite Elephants", "category": "nature",
        "description": "Low evening sun on Elephant Rocks in Missouri, where huge pink granite boulders stand in a line along the hilltop like a circus parade. Two children squeeze through the gap between a pair of them, and a lizard suns itself on the biggest one's head. Then the sun sinks a little, every shadow on the rock slides forward, and for one moment the whole parade walks. "
                       "#missouri #elephantrocks #granite #sunset #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'mo_dawnriver': pk.make_ramp(['#1C2A44', '#36466A', '#6E6E90', '#C08A94', '#F8BE88', '#FFF0C0']),
    'mo_moreltan': pk.make_ramp(['#3A2A1E', '#6A4C2A', '#A0793E', '#CCA862', '#ECD6A0', '#FEF8E0']),
    'mo_graniteshade': pk.make_ramp(['#1A2044', '#3E3E6C', '#6C6296', '#A08CB0', '#CEB8C2', '#F2E6DC']),
    'mo_chairred': pk.make_ramp(['#3C0E14', '#84200E', '#C23C1C', '#EA6A3C', '#FCA67C', '#FFEAD2']),
    'mo_greygranite': pk.make_ramp(['#38283A', '#6A4C58', '#A67470', '#D49E8E', '#EFCBB2', '#FBF0E0']),   # new with this design
    'mo_lichengrey': pk.make_ramp(['#2C3430', '#4C5A50', '#76846F', '#A0AB92', '#C8CFB8', '#EEF0DE']),    # new with this design
    'mo_chertbar': pk.make_ramp(['#44485A', '#7A7878', '#AEA494', '#D4C6AC', '#EFE4CA', '#FFFAEC']),
    # ---- carried over through Morocco's opener from earlier series, colours unchanged
    'mo_skinlight': pk.make_ramp(['#44262E', '#8A5848', '#CC8E6E', '#F0BC98', '#FFDEC2', '#FFF6EA']),
    'mo_parasolteal': pk.make_ramp(['#0E3446', '#146468', '#2C9A8E', '#70C8AE', '#BCE8CC', '#F6FCE8']),
    'mo_skintan': pk.make_ramp(['#301A2A', '#663C34', '#A46A42', '#D29A66', '#F0C898', '#FFEBCE']),
    'mo_nightpine': pk.make_ramp(['#0C1A2A', '#1C3440', '#345456', '#628078', '#A2B49C', '#E2E8CE']),
    'mo_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'mo_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
})
# drawn in quarter steps
FINE = ('mo_dawnriver',)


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

    def isa(self, *names):
        return np.isin(self.name, [self.index(n) for n in names])


def shifted(mask, dx, dy):
    """A mask moved by whole pixels (dx right, dy down), nothing wrapping round."""
    out = np.zeros_like(mask)
    h, w = mask.shape
    ys, xs = slice(max(0, dy), min(h, h + dy)), slice(max(0, dx), min(w, w + dx))
    yo, xo = slice(max(0, -dy), min(h, h - dy)), slice(max(0, -dx), min(w, w - dx))
    out[ys, xs] = mask[yo, xo]
    return out


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


def along(a, b, r):
    """The pixels within r of the line from a to b."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = np.clip(((XX - a[0]) * dx + (YY - a[1]) * dy) / (dx * dx + dy * dy or 1), 0, 1)
    return np.hypot(XX - a[0] - t * dx, YY - a[1] - t * dy) <= r


# ---- the plan of each version: the row of the boulders' feet, and how a shadow lies on the rock for each row of height: columns to the right and rows toward us, at first and with the sun lower
PLAN = {False: dict(base=53, reach=((.56, .36), (.80, .515))), True: dict(base=49, reach=((.62, .42), (.92, .62)))}

# ---- the boulders, last to first in line: left column, and for each row from the top the first and last columns of the stone. One outline in four sizes: a long level back, a haunch dropping steeply at the left, a dip, a broad round brow at the right, two rows lower than the back
LEAD = ((4, 11), (2, 13), (1, 14, 17, 21), (1, 14, 16, 22), (0, 23), *[(0, 23)] * 11, (1, 23), (1, 22), (2, 22), (3, 21))
NEXT = ((3, 7), (1, 9), (1, 9, 12, 15), (0, 10, 12, 16), *[(0, 16)] * 7, (0, 16), (1, 16), (2, 15))
THIRD = ((1, 4), (0, 4), (0, 4, 6, 7), (0, 8), (0, 8), (0, 8), (0, 8), (1, 7))
SMALL = ((1, 2), (0, 3), (0, 5), (0, 5), (0, 5), (1, 4))
STONES = ((-4, SMALL), (3, THIRD), (13, NEXT), (40, LEAD))


def stone_rows(art, i):
    """The rows of boulder i; on the face the leader is one row lower."""
    return STONES[i][1] if art or i < 3 else LEAD[:9] + LEAD[10:]


def size(art, i):
    rows = stone_rows(art, i)
    return max(q[-1] for q in rows) + 1, len(rows)


def stone_mask(art, i):
    x, rows = STONES[i][0], stone_rows(art, i)
    on = np.zeros((N, N), bool)
    for j, r in enumerate(rows):
        y = PLAN[art]['base'] - len(rows) + 1 + j
        for a, b in zip(r[::2], r[1::2]):
            on[y, max(0, x + a):max(0, x + b + 1)] = True
    return on


def boulder(T, art, i, grey):
    """A stone in broad planes: haunch and back in the sun from the low left, the middle, the side turned away; the belly's shade low down; a thin rim of light on the back."""
    on = stone_mask(art, i)
    w, h = size(art, i)
    u, v = (XX + .5 - STONES[i][0]) / w, (PLAN[art]['base'] + .5 - YY) / h
    round_ = np.sqrt(np.clip(1 - ((v - .50) / .56) ** 2, 0, 1)) + .16 * (vn(XX + 13 * i, YY, 4.0, 5 + i) - .5)   # the planes end in a curve, as the stone is round
    s = np.where(u < .04 + .36 * round_, 6.2, np.where(u < .46 + .38 * round_, 5.2, 3.2))
    s = np.where((s == 5.2) & (v < .40 - .1 * u), 4.4, s)                            # the lower flank turns under
    s = np.where(v < .13, np.minimum(s, 4.2) - .6, s)
    grit = _hash(XX + 31 * i, YY + 7 * art, 3)
    some = .01 + .10 * vn(XX + 5 * i, YY, 5.0, 21)
    s = s + np.where((grit < some) & (u < .60), -1.0, np.where((grit > 1 - .7 * some) & (u < .60), .9, 0))
    s = np.where(on & ~shifted(on, 0, 1) & (u < .93), np.where(u < .62, 7.6, 6.0), s)
    T.put(on, 'mo_greygranite', whole(s - np.where(s > 4, 1.1, .3) * grey, 2))
    arch = .23 * np.sqrt(np.clip(1 - ((u - .47) / .30) ** 2, 0, 1))
    T.put(on & (v <= arch), 'mo_greygranite', whole(.8 + .5 * (v < .08), 2))


def surface(art, x):
    """The top row of the leading boulder in column x."""
    r = np.nonzero(stone_mask(art, 3)[:, int(np.clip(x, 0, N - 1))])[0]
    return r[0] if len(r) else PLAN[art]['base']


# ---- one curved joint in each stone, below the dip, and flat patches of lichen on the shoulders: (boulder, columns and rows from its upper left corner)
JOINTS = ((3, ((15, 6), (15, 7), (15, 8), (14, 9), (14, 10), (13, 11))), (2, ((11, 5), (11, 6), (10, 7), (10, 8))), (1, ((5, 4), (5, 5))))
LICHEN = ((3, 5, 3, ('.lll', 'llm.')), (2, 3, 3, ('.ll', 'llm')), (1, 1, 2, ('ll', 'm.')))


def marks(T, art, grey):
    for i, spots in JOINTS:
        for c, r in spots:
            T.dot(STONES[i][0] + c, PLAN[art]['base'] - size(art, i)[1] + 1 + r, 'mo_greygranite', 3.4 - .3 * grey)
    for i, c, r, rows in LICHEN:
        T.sprite(rows, STONES[i][0] + c, PLAN[art]['base'] - size(art, i)[1] + r + len(rows), {'l': ('mo_lichengrey', 5.6 - .8 * grey), 'm': ('mo_lichengrey', 4.6 - .6 * grey)})


# ---- the sky, the thin cloud, the trees behind the hill
def back(T, art, cloud, thin):
    if art:
        s = np.interp(YY, (0, 10, 22, 34, 46), (.8, 1.6, 3.2, 5.4, 6.6))
    else:
        s = np.interp(YY, (0, 12, 25, 31, 37, 50), (.2, .8, 1.8, 3.4, 5.2, 6.4))
    T.put(YY >= 0, 'mo_graniteshade', whole(s, 4))
    b = PLAN[art]['base']
    warm = np.clip((YY - b + 15) / 13, 0, 1) * np.clip(1.3 - XX / 42, 0, 1)         # the sun is outside the picture, low on the left
    T.put(warm > .22, 'mo_dawnriver', whole(np.interp(warm, (.2, .55, 1), (5.2, 6.4, 7.2)), 4))
    y0 = b - (27 if art else 21)
    for dx, dy, long, thick in ((0, 0, 17, 1.6), (-7, 2, 13, 1.2), (4, -2, 8, .8)):
        c = cloud + dx
        e = 1 - np.abs(XX - c) / long
        m = (e > 0) & (np.abs(YY - y0 - dy + .8 * np.sin(XX / 5.0)) <= thick * np.sqrt(np.clip(e, 0, 1)))
        T.put(m & (thin > 0), 'mo_graniteshade', np.where(YY < y0 + dy, 6.6, 5.2))
    # blackjack oaks and cedars, low behind the hill
    top = b - 2.6 - 1.6 * vn(XX / 3.2, 0 * XX, 1.0, 7)
    for x, h, r in ((12, 7, 3.0), (31, 9, 4.5), (36, 11, 5.0), (63, 9, 3.0)):         # their crowns, broad and uneven
        e = 1 - ((XX - x) / r) ** 2
        top = np.where(e > 0, np.minimum(top, b - h * (.62 + .38 * np.sqrt(np.clip(e, 0, 1))) + 2.2 * (vn(XX / 1.9, 0 * XX, 1.0, 13) - .3)), top)
    on = (YY >= top) & (YY <= b)
    T.put(on, 'mo_nightpine', whole(1.2 + 1.8 * (vn(XX, YY, 2.4, 15) - .3) * np.clip((b - 5 - YY) / 6, 0, 1), 2))


# ---- the bare rock of the hilltop, and every shadow on it
def ground(T, art, grey):
    b = PLAN[art]['base']
    s = np.interp(YY, (b, b + 2, 63), (4.0, 4.6, 4.0)) + .8 * (vn(XX / 7.0, YY / 1.6, 1.0, 31) - .5)
    T.put(YY >= b, 'mo_greygranite', whole(s - .7 * grey, 2))
    T.put((YY == b - 1) & (XX > 28) & (XX < 42), 'mo_greygranite', 1.4)                # the floor of the wide slot, in the shade


def cast(m, foot, t):
    """The shadow of an upright shape m that stands on row foot, on rock that comes toward us."""
    v = YY - foot
    h = v / t[1]
    sx, sy = np.round(XX - t[0] * h).astype(int), np.round(foot - h).astype(int)
    ok = (v > 0) & (sx >= 0) & (sx < N) & (sy >= 0)
    return ok & m[np.clip(sy, 0, N - 1), np.clip(sx, 0, N - 1)]


def shade(T, on, k):
    """Shade on the rock at strength k, from 0 to 1."""
    T.lift(on & T.isa('mo_greygranite'), -whole(2.4 * k, 2))


# ---- the children, 12 and 11 px: drawn facing right on a sheet of their own, the middle of the body on column 32, the shoes on row 60
BONE = 1.7
WHO = {'girl': dict(h=('mo_hair', 3.0), H=('mo_hair', 4.4), s=('mo_skintan', 6.0), m=('mo_skintan', 5.2), e=('mo_hair', 0), c=('mo_parasolteal', 5.4), C=('mo_parasolteal', 6.6), D=('mo_parasolteal', 3.8),
                    j=('mo_chertbar', 5.0), J=('mo_chertbar', 6.6), b=('mo_hair', 2.6)),
       'boy': dict(h=('mo_moreltan', 6.4), H=('mo_moreltan', 7.6), s=('mo_skinlight', 6.4), m=('mo_skinlight', 5.4), e=('mo_hair', 1), c=('mo_chairred', 5.0), C=('mo_chairred', 6.0), D=('mo_chairred', 3.8),
                   j=('mo_denim', 3.2), J=('mo_denim', 4.4), b=('mo_chertbar', 8.6))}
HEAD = {'girl': {'on': ['.hhh.', 'hHhss', 'hhses', 'hhsss', 'hhsm.'], 'up': ['.hhh.', 'hHses', 'hhsss', 'hhss.', 'hhs..'], 'down': ['.hhh.', 'hHhhs', 'hhsss', 'hhses', 'hhsm.']},
        'boy': {'on': ['.HHHh.', 'HHHhhs', 'hhhses', '.hssss', '..ssm.'], 'up': ['.HHHh.', 'HHhses', 'hhssss', '.hsss.', '..ss..'], 'down': ['.HHHh.', 'HHHhhh', 'hhhsss', '.hsses', '..ssm.']}}
# in the slot: hair pressed flat, so that both faces are seen
SLIM = {'girl': ['.hh.', 'hhss', 'hses', 'hsss', 'hsm.'], 'boy': ['.HHh.', 'HHhhs', 'hhses', '.hsss', '.ssm.']}
TRUNK = {'girl': ['.cC', 'ccC', 'ccC', 'ccc'], 'boy': ['ccC', 'ccC', 'ccc']}
LEGS = {'stand': ['.jJ.', '.jJ.', '.jJ.', '.bbb'], 'a': ['.jJ.', 'jj.J', 'j..J', 'b..bb'], 'b': ['.jJ.', '.jJ.', '.jJ.', '.bbb'], 'hop': ['.jJ.', 'jj.J', 'bb.bb']}
ARMS = []


def joint(a, c, side):
    """The elbow between shoulder a and wrist c for two bones of one length; side: 1 to the right of the way from a to c, -1 to the left."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = float(np.hypot(dx, dy))
    if d > 2 * BONE + 1e-6:
        raise ValueError(f'the hand at {c} is out of reach of {a}: {d:.2f} px for two bones of {BONE}')
    h = float(np.sqrt(max(0, BONE ** 2 - d * d / 4))) * side
    return (a[0] + c[0]) / 2 - dy / (d or 1) * h, (a[1] + c[1]) / 2 + dx / (d or 1) * h


def arm(S, who, a, off, far):
    c = a[0] + off[0], a[1] + off[1]
    e = joint(a, c, -1 if off[0] < -2.5 else 1)
    ARMS.append((who, 'far' if far else 'near', a, e, c))
    for u, w in ((a, e), (e, c)):
        S.put(along(u, w, .5), *WHO[who]['D' if far else 'C'])
    x, y = int(round(c[0])), int(round(c[1]))
    if not any(S.step[y + j, x + i] >= 0 for i, j in ((1, 0), (-1, 0), (0, 1), (0, -1))):
        S.dot(x - (1 if off[0] > 0 else -1), y, *WHO[who]['D' if far else 'C'])      # the sleeve meets the hand with a full side
    S.dot(x, y, WHO[who]['s'][0], WHO[who]['s'][1] - .5 * far)


#             near wrist and far wrist from the shoulder (None: hidden by the body), legs, head
POSE = {'back': ((-3.0, -.4), None, 'stand', 'slim'), 'flank': ((-1.4, 2.6), (3.1, .4), 'stand', 'slim'),
        'wait': ((-1.4, 2.6), None, 'stand', 'on'), 'slip': ((2.6, 1.2), None, 'stand', 'on'), 'slip2': ((2.6, 1.2), None, 'b', 'on'),
        'give': ((-1.4, 2.6), (3.0, -.6), 'stand', 'on'), 'take': ((3.2, .4), None, 'stand', 'on'),
        'a': ((-1.4, 2.6), (2.4, 1.8), 'a', 'on'), 'b': ((2.3, 1.7), None, 'b', 'on'), 'down': ((-1.4, 2.6), None, 'stand', 'down'), 'up': ((-1.4, 2.6), None, 'stand', 'up'),
        'hop': ((2.4, .2), (-1.8, 1.8), 'hop', 'down'), 'oh': ((1.9, -.5), None, 'stand', 'up')}


def person(who, pose, flip):
    """The child on a sheet of its own; flip: facing left."""
    S = Tones()
    near, far, legs, head = POSE[pose]
    if who == 'boy' and near == (-1.4, 2.6):                                     # his shirt is a row shorter: the hand hangs level with the hem
        near = -1.4, 1.6
    C = WHO[who]
    rows, body_ = LEGS[legs], TRUNK[who]
    hem = 60 - len(rows)
    if far:
        arm(S, who, (32.4, hem - len(body_) + 1.6), far, True)
    S.sprite(rows, 30, 60, C)
    S.sprite(body_, 30, hem, C)
    slim = head == 'slim'
    S.sprite(SLIM[who] if slim else HEAD[who][head], 28 + (who == 'girl') + slim, hem - len(body_), C)
    if who == 'girl':                                                          # her long hair, down over the shoulder blades
        S.sprite(['h'] if slim else ['hh', 'h.'], 29 + slim, hem - 2 - slim, C)
    arm(S, who, (31.4, hem - len(body_) + 1.6), near, False)
    if flip:
        S.step, S.name = S.step[:, ::-1].copy(), S.name[:, ::-1].copy()        # column 32 becomes 31
    return S


def place(S, x, foot, flip):
    """The steps and names of a figure's sheet moved to column x and row foot."""
    dx, dy = x - (31 if flip else 32), foot - 60
    on = shifted(S.step >= 0, dx, dy)
    st, nm = np.full((N, N), -1.0), np.full((N, N), -1)
    ys, xs = np.nonzero(S.step >= 0)
    for y, u in zip(ys, xs):
        if 0 <= y + dy < N and 0 <= u + dx < N:
            st[y + dy, u + dx], nm[y + dy, u + dx] = S.step[y, u], S.name[y, u]
    return on, st, nm


def stamp(T, S, put, grey):
    on, st, nm = put
    for k, name in enumerate(S.names):
        T.put(on & (nm == k), name, st - .4 * grey)


# ---- the lizard: an eastern collared lizard, 8 px, on the leading boulder, belly on the stone
SKIN = {'h': ('mo_parasolteal', 6.6), 'b': ('mo_parasolteal', 6.0), 't': ('mo_parasolteal', 5.0), 'n': ('mo_parasolteal', .6), 'e': ('mo_hair', .4), 'l': ('mo_parasolteal', 3.0)}
LIZARD = {'sit': ['........', '.....hh.', '..nbnheh', 'ttbbbbh.', '..l..l..'], 'run': ['........', '.....hh.', '...bnheh', 'ttbbbbh.', '...ll...'],
          'up': ['.....hh.', '....nheh', '..bnbbh.', 'ttbbbb..', '..l..l..']}


def lizard(T, art, x, pose, flip):
    """Drawn column by column along the stone, bridging what is steeper than one row to a column; the head goes with the shoulders."""
    rows, last = LIZARD[pose], None
    ys = [surface(art, x + (7 - k if flip else k)) for k in range(8)]
    for _ in range(8):
        ys = [min(ys[max(0, k - 1):k + 2] + [ys[k] - 1]) + 1 for k in range(8)]
    ys[6:] = [ys[5]] * 2
    for k, y in enumerate(ys):
        c = x + (7 - k if flip else k)
        for j, q in enumerate(rows):
            if q[k] != '.':
                T.dot(c, y - 4 + j, *SKIN[q[k]])
        if k in (1, 2) and last != y:                                            # the tail is one piece where the stone drops
            for q in range(min(last, y), max(last, y) + 1):
                T.dot(c, q - 1, *SKIN['t'])
        last = y


# ---- what happens, pose by pose. Pose 0: both are in the slot side by side, his back and a hand against the second stone, her hand on the leader
#        first pose: column, how many rows in front of the boulders' feet (behind them when negative), what they do, facing left
GIRL = {0: (37, 2, 'flank', 0), 4: (39, 3, 'a', 0), 5: (42, 4, 'b', 0), 6: (41, 5, 'give', 1), 10: (45, 7, 'a', 0), 11: (50, 8, 'b', 0), 12: (50, 8, 'wait', 0), 13: (50, 8, 'down', 0), 14: (47, 8, 'hop', 0), 15: (46, 8, 'oh', 0),
        18: (51, 8, 'a', 0), 19: (56, 8, 'b', 0), 20: (61, 8, 'a', 0), 21: None, 26: (36, -1, 'slip', 0), 27: (36, 0, 'slip2', 0), 28: (37, 1, 'flank', 0), 29: (37, 2, 'flank', 0)}
BOY = {0: (32, 1, 'back', 0), 5: (33, 2, 'slip2', 0), 6: (34, 3, 'take', 0), 10: (34, 3, 'wait', 0), 11: (36, 5, 'a', 0), 12: (39, 7, 'b', 0), 13: (39, 7, 'wait', 0), 14: (39, 7, 'down', 0), 15: (36, 7, 'hop', 0), 16: (36, 7, 'oh', 0),
       19: (41, 7, 'a', 0), 20: (46, 7, 'b', 0), 21: (51, 7, 'a', 0), 22: (56, 7, 'b', 0), 23: (61, 7, 'a', 0), 24: None, 28: (31, -1, 'wait', 0), 29: (32, 0, 'wait', 0), 30: (32, 1, 'back', 0)}
#           pose: first column of the lizard, what it does, facing left
RUNNER = {0: (44, 'sit', 0), 12: (48, 'run', 0), 13: (52, 'run', 0), 14: (56, 'up', 0), 23: (56, 'sit', 1), 24: (52, 'run', 1), 25: (48, 'run', 1), 26: (44, 'sit', 1), 30: (44, 'sit', 0)}


def light(p):
    """How low the sun has come (0 to 1) and how grey it is under the thin cloud (0 to 1)."""
    return float(np.interp(p, (9, 11, 17, 22, 23), (0, .2, 1, 1, 0))), float(np.interp(p, (17, 21, 24, 28), (0, 1, 1, 0)))


def scene(p, art):
    p %= BEATS
    v = PLAN[art]
    low, grey = light(p)
    T = Tones()
    back(T, art, float(np.interp(p, (10, 31), (-18, 34))), 1 if 10 <= p <= 30 else 0)
    ground(T, art, grey)
    folk = []
    for who, table in (('girl', GIRL), ('boy', BOY)):
        t = at_pose(table, p)
        if t:
            S = person(who, t[2], t[3])
            foot = v['base'] + t[1]
            folk.append((S, place(S, t[0], foot, t[3]), foot))
    t = [a + (b - a) * low for a, b in zip(*v['reach'])]
    dark = np.zeros((N, N), bool)
    for i in range(4):
        dark |= cast(stone_mask(art, i), v['base'], t)
    for S, put, foot in folk:
        if foot > v['base']:                                                     # in the gap a child stands in the shade already
            dark |= cast(put[0], foot, t)
    shade(T, dark | (YY == v['base']), 1 - grey)
    for S, put, foot in folk:
        if foot <= v['base']:
            stamp(T, S, put, grey)
    for i in range(4):
        boulder(T, art, i, grey)
    marks(T, art, grey)
    lizard(T, art, *at_pose(RUNNER, p))
    for S, put, foot in folk:
        if foot > v['base']:
            stamp(T, S, put, grey)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the granite elephants')


if __name__ == '__main__':
    skies = {'evening shade over the rocks': [(y, pk.shade('mo_graniteshade', s)) for y, s in ((0, .2), (12, .8), (25, 1.8))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
