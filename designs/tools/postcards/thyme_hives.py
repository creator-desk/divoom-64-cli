"""thyme-hives: one of the Greece series, for 10 June 2028. A beekeeper on a hill of flowering thyme on Kythira lifts a frame out of a pale blue hive, a bee settles on the very tip of the veil, and the two look at each other. For a 64x64 LED panel.

The picture. A warm afternoon, the sun from the left. A dry, pale hill falls from the left to the sea, purple cushions of thyme on it, and between them rows of pale blue hives with flat pale lids that get smaller up the slope. Behind it a level strip of deep blue sea. In front, large, an open hive, its lid on the ground beside it with the stone that held it down, and behind the hive a woman of fifty: cream overall, the far sleeve in its own shade, pale green gloves, silver hair, a light straw hat with a wide brim. From the brim hangs a dark net. It is drawn as its outline only, with everything behind it a step and a half darker, so that her face stays in its own colours; at the height of her nose it stands out to a small tip.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses; the first frame is the look). The bee sits on the tip and looks in. Her pupil has gone to the front of the eye. Both her hands are full, so she can only move her head: she lifts her chin to look past it, and the bee goes up with the net; she lowers it, and the bee comes down, still looking. They are level again. The bee wipes its feelers, she shuts her eyes for a moment. Then it flies off to the big thyme in the corner. She lowers the frame, bending as far as her arms need.

How the loop closes. The bee has had its thyme and flies home low over the lid to the dark slot of the open hive, where a bee belongs. She lifts the same frame again, tilts it to the light, and up from the comb comes a bee, turns once over the slope before her face and settles on the tip of the veil.

The face. The light text pair stands on the high blue. The sea begins at row 28 and the hill below it; hat, net and the flight of the bee stay below row 28. In the art version the hill stands eleven rows higher with a third row of hives and more thyme, and the sky pales towards the sea. She, the frame, the front hive and the bee are the same in both.

Sizes. The woman, the frame and the front hive share one scale, 0.3 px to the centimetre: a deep frame is 48.3 by 23.2 cm in a beekeeping guide and 15 by 9 px here; the box, about 50 cm long in an encyclopedia's photograph of such hives, is 21 px and so a third larger than life, to give the frame room; the head with the chin about 11 rows, which is large. She is seen from the hat to the thigh, about 35 rows. The bee is not to scale: a worker is 12 to 15 mm, which would be less than half a pixel, and is 6 px long here, some fifteen times life size, because it is the other half of the look. Three more bees, over the thyme and the dry earth, are single points, larger than life too. Cushions of thyme are 20 to 50 cm in a flora, 3 to 9 rows here.

Facts, each from a page that was read. A local site on Kythira: thyme grows in all dry and infertile places of the island, its flowering tops are gathered from May to October, and its honey is the best known product of the island. The municipality's page on the beekeepers' cooperative: thyme honey is its main product. A flora of Crete: the thyme flowers purplish pink, late April to early August, on dry rocky slopes. An encyclopedia, on the worker bee: 12 to 15 mm long; on the Langstroth hive: boxes of about 40 by 50 cm, frames 48 cm long and about 23 cm deep. A beekeeping guide: the frame to the millimetre.

Not found in a source: that hives on Kythira are blue. Ours are, by choice.

Where it departs from them. The sun lights hat, hives and thyme from the left and casts no shadows. A bee does not look at faces for long; this one does. There is no smoker in the picture. The hill, the hives and the woman are nobody's in particular.

New here: `cushion`, a low heap of thyme with a dark foot; `hive`; `EDGE` and `BACK`, the net as an outline that darkens what is behind it; the gaze as pupil and white changing places.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'thyme-hives'
FRAMES, SPEED = 48, 200
META = {"title": "Purple Hill", "category": "nature",
        "description": "A dry hill on Kythira above the sea, wild thyme in flower and rows of pale blue hives. A beekeeper lifts out a frame to look at the honey, and one bee settles on the very tip of the veil, right in front of her nose. Both hands are full. She looks at the bee, the bee looks at her. She lifts her chin: up goes the bee. She lowers it: down comes the bee, still looking. Then there is thyme to see to. "
                       "#greece #kythira #honeybees #thyme #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'gr_noonsea': pk.make_ramp(['#081C4C', '#0C3E84', '#1468B4', '#3C9CD0', '#90D0E4', '#F0FCF6']),
    'gr_thyme': pk.make_ramp(['#2C3A34', '#54604E', '#86689A', '#B486C4', '#DCBCE2', '#FAF0F8']),
    'gr_dryearth': pk.make_ramp(['#4A3830', '#846C50', '#B69C72', '#DAC698', '#F0E4C0', '#FFFBE8']),
    # ---- carried over through Indiana's opener from earlier series, colours unchanged
    'gr_fountainnoon': pk.make_ramp(['#0A3C94', '#1A5EC0', '#4488DC', '#88B8EE', '#CCE2F8', '#FAFEFF']),
    'gr_fencewhite': pk.make_ramp(['#30547C', '#668EB0', '#A2C2D0', '#DCE8E0', '#FEF8DC', '#FFFFF2']),
    'gr_skinwheat': pk.make_ramp(['#321E28', '#6C4430', '#AC7648', '#D8A470', '#F2CC9C', '#FFEED4']),
    'gr_shirtblue': pk.make_ramp(['#1C2C5C', '#38609C', '#6C9CD0', '#A6CAE8', '#D8EAF2', '#FAFEFC']),
    'gr_livewoods': pk.make_ramp(['#14282E', '#24443C', '#40664A', '#748C5C', '#B4BC86', '#ECEAC8']),
    'gr_sycamore': pk.make_ramp(['#3A3E48', '#6A6C6A', '#9E9C8E', '#CECAB6', '#F0ECDA', '#FFFFF6']),
    'gr_brass': pk.make_ramp(['#32201C', '#745018', '#B88A20', '#E8C244', '#FFEA96', '#FFFCE4']),
    'gr_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'gr_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'gr_honeywood': pk.make_ramp(['#3A1C22', '#7C3E22', '#C47A30', '#EBAE50', '#FBD68A', '#FFF0C2']),
    'gr_straw': pk.make_ramp(['#3E2630', '#7C5430', '#B88A3C', '#E0B656', '#F6DC90', '#FFF6D2']),
})
# drawn in quarter steps
FINE = ('gr_fountainnoon',)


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


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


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


def seg(a, b, r):
    """The pixels within r of the line from a to b (points in columns and rows, a pixel's middle at .5)."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = np.clip(((XX + .5 - a[0]) * dx + (YY + .5 - a[1]) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
    return np.hypot(XX + .5 - a[0] - t * dx, YY + .5 - a[1] - t * dy) <= r


# ---- the story, pose by pose (32 poses; pose 0 is the look)
#      the head: (columns, rows) it has moved, and where her eye goes
HEAD = {0: (0, 0, 'bee'), 4: (1, -1, 'bee'), 6: (0, 0, 'bee'), 7: (-1, 1, 'bee'), 9: (0, 0, 'bee'), 12: (0, 0, 'shut'), 13: (0, 0, 'ahead'), 14: (0, 0, 'down'), 25: (0, 0, 'ahead'), 30: (0, 0, 'bee')}
#      the frame: (row of its top bar at the left end, at the right end)
FRAME = {0: (46, 46), 14: (47, 47), 15: (49, 49), 16: (52, 52), 17: (54, 54), 20: (52, 52), 21: (49, 49), 22: (46, 46), 23: (42, 45), 26: (45, 45), 27: (46, 46)}
#      how far she bends forward: (columns, rows) of shoulders and head
LEAN = {0: (0, 0), 16: (-1, 1), 17: (-2, 2), 20: (-1, 1), 21: (0, 0)}
#      the bee: (how, column, row of its feet)
BEE = {0: ('sit', 0, 0), 10: ('wipe', 0, 0), 11: ('sit', 0, 0), 13: ('up', 28, 40), 14: ('down', 21, 45), 15: ('up', 13, 50), 16: ('down', 6, 54), 17: ('feed', 2, 58), 20: ('up', 7, 56), 21: ('down', 14, 58), 22: ('up', 21, 61), 23: None, 25: ('up', 29, 42), 26: ('down', 24, 38), 27: ('up', 25, 34), 28: ('down', 29, 32), 29: ('up', 31, 34), 30: ('sit', 0, 0)}

EARTH, THYME, HIVE = 'gr_dryearth', 'gr_thyme', 'gr_shirtblue'


def crest(art):
    """The row where the hill begins, for each column: high at the left, falling to the right."""
    return np.interp(XX, (0, 12, 25, 32, 48, 63), (17, 18, 27, 40, 45, 47) if art else (30.6, 31.4, 36, 41, 45, 47))


def cushion(T, x, foot, w, h, lit=5.2):
    """A round low cushion of thyme: dark foot, grey green underneath, purple flower heads lit from the left."""
    cx, cy = x + w / 2, foot + .6
    r = np.hypot((XX + .5 - cx) / (w / 2), (YY + .5 - cy) / (h + .1))
    if w > 5:                                                                 # the larger ones have a second, lower hump
        side = 1 if (x + foot) % 2 else -1
        r = np.minimum(r, np.hypot((XX + .5 - cx - side * w * .38) / (w * .32), (YY + .5 - cy) / (h * .66)))
    on = (r <= 1) & (YY <= foot)
    speck = _hash(XX, YY, 3)
    s = lit + 1.1 * np.clip((cx - XX - .5) / w + (cy - YY) / h * .5 - .2, -1, .8) + np.where(speck > .8, .9, np.where(speck < .16, -1.4, 0))
    T.put(on, THYME, whole(s, 2))
    T.put(on & (YY >= foot - (h > 4)) & (speck < .62), THYME, 1.6)
    T.put(on & (YY == foot), THYME, np.where(speck < .3, 2.6, 1.2))


def hive(T, x, foot, w, h):
    """A box on short legs with a flat pale lid, a stone on it and a dark slot at the bottom."""
    X = (XX >= x) & (XX < x + w)
    top = foot - h + 1
    T.put(X & (YY >= top) & (YY < foot), HIVE, 6.0)
    T.put(X & (XX >= x + w - max(1, w // 5)) & (YY >= top) & (YY < foot), HIVE, 4.2)
    T.put((XX >= x - (w > 5)) & (XX < x + w + (w > 5)) & (YY == top - 1), 'gr_steel', 9.2)
    if w > 5:
        T.put(X & (YY == top), HIVE, 3.6)
    T.put((XX >= x + 1) & (XX < x + w - 1 - (w > 6)) & (YY == foot - 1), HIVE, .6)
    T.put(((XX == x) | (XX == x + w - 1)) & (YY == foot), 'gr_honeywood', 1.6)
    T.put((XX > x) & (XX < x + w - 1) & (YY == foot), EARTH, 2.4)
    if w > 4:
        a = x + w // 3
        T.put((XX >= a) & (XX < a + 1 + (w > 5)) & (YY == top - 2), 'gr_steel', 5.4)


HIVES = {True: ((1, 24, 4, 3), (8, 25, 4, 3), (15, 28, 4, 3), (1, 35, 6, 5), (11, 36, 6, 5), (21, 38, 6, 5), (2, 49, 8, 7), (15, 50, 8, 7)),
         False: ((2, 37, 4, 3), (9, 38, 4, 3), (16, 39, 4, 3), (2, 49, 7, 6), (13, 50, 7, 6))}
PLANTS = {True: ((4, 20, 6, 3), (11, 21, 5, 3), (-1, 28, 5, 3), (5, 29, 7, 4), (12, 30, 7, 3), (20, 32, 5, 3), (18, 24, 4, 2), (7, 40, 5, 4), (17, 41, 5, 4), (27, 42, 6, 4), (-2, 41, 4, 4), (10, 45, 6, 3), (22, 47, 7, 5), (56, 51, 9, 6)),
          False: ((0, 33, 5, 2), (6, 33, 5, 3), (12, 34, 5, 3), (19, 36, 5, 3), (6, 41, 4, 3), (12, 43, 7, 3), (20, 43, 7, 4), (-2, 43, 6, 4), (27, 41, 4, 2), (21, 48, 6, 4), (56, 51, 9, 6)),
          }
FRONT = ((9, 54, 6, 4), (21, 54, 6, 4), (-4, 57, 10, 6), (10, 58, 8, 5), (-2, 64, 11, 6), (56, 64, 11, 9))


def land(T, art):
    level = 17 if art else 28
    if art:
        T.put(YY < level, 'gr_fountainnoon', whole(np.interp(YY, (0, 8, 16), (.6, 2.2, 4.6)), 4))
    else:
        T.put(YY < level, 'gr_fountainnoon', whole(np.interp(YY, (0, 12, 25, 27), (0, 0, .2, .6)), 4))
    d = YY - level
    T.put(d >= 0, 'gr_noonsea', whole(np.clip(4.6 - d * .1, 3.2, 5), 2))
    T.put((d >= 0) & (_hash(XX // 5, YY, 6) > .88) & (d > 1), 'gr_noonsea', 4.4)
    T.put(d == 0, 'gr_noonsea', 6.4)
    c = crest(art)
    hill = YY >= np.floor(c)
    T.put(hill, EARTH, whole(5.1 + .8 * (vn(XX, YY * 2, 7, 2) - .5) + .02 * (YY - 40), 2))
    T.put(hill & (YY < np.floor(c) + 1), EARTH, 7.4)
    T.put(hill & (_hash(XX, YY, 9) > .965), EARTH, 4.0)
    for q in PLANTS[art]:
        cushion(T, *q)
    for q in HIVES[art]:
        hive(T, *q)
    for q in FRONT:
        cushion(T, *q)


# ---- the beekeeper, facing left. Her head is drawn on a grid whose column 0 is the front edge of the brim
SKIN = 'gr_skinwheat'
LOOK = {'h': ('gr_straw', 7.6), 'H': ('gr_straw', 8.8), 'b': ('gr_straw', 2.4), 'o': ('gr_straw', 6.0), 'u': ('gr_straw', 3.4),
        's': (SKIN, 4.6), 'S': (SKIN, 3.6), 'm': (SKIN, 3.0), 'e': ('gr_hair', .4), 'g': ('gr_steel', 8.0), 'G': ('gr_steel', 6.6)}
CROWN = ['.....HHHhhh......', '....HHhhhhho.....', '....bbbbbbbb.....']
BRIM = {0: ['HHHHhhhhhhhhhhooo'], -1: ['HHHH.............', '....hhhhhhhhhhooo'], 1: ['HHHHhhhhhhhhhhooo']}
FACE = ['....sssSggggG....',
        '....sssssgggGG...',
        '....s?sssSgggG...',
        '...sssssssSggG...',
        '....sssssSgGGG...',
        '....msssssSgGg...',
        '....ssssS..GG....',
        '.....sssS........',
        '......sSS........']
#      the veil's front edge, from under the brim to the collar: its tip stands at the height of the nose
EDGE = ((0, 4), (-1, 5), (-1, 6), (-2, 7), (-1, 8), (0, 9), (0, 10), (1, 11), (2, 12), (3, 13))
BACK = ((15, 4), (15, 5), (15, 6), (15, 7), (15, 8), (14, 9), (14, 10), (14, 11), (13, 12), (13, 13))
HX, HY = 41, 29
NET = 'gr_steel'


def head_at(p, lean):
    """Column and row of the head's grid, and where her eye goes."""
    dx, dy, eye = at_pose(HEAD, p)
    return HX + dx + lean[0], HY + dy + lean[1], eye


def head(T, p, lean):
    x, y, eye = head_at(p, lean)
    dy = at_pose(HEAD, p)[1]
    for (a, r), (b, _) in zip(EDGE, BACK):
        T.lift((YY == y + r) & (XX > x + a) & (XX < x + b), -1.6)
    T.sprite(FACE, x, y + 12, LOOK)
    if dy < 0:
        T.sprite(FACE[-1:], x, y + 13, LOOK)
    #      the pupil and the white beside it: at the front for the bee, at the back when she looks ahead, a row lower for the frame
    pupil, white = {'bee': ((5, 6), (6, 6)), 'ahead': ((6, 6), (5, 6)), 'down': ((5, 7), (6, 6)), 'shut': (None, None)}[eye]
    for i in (5, 6):
        T.dot(x + i, y + 6, SKIN, {'shut': 3.0, 'down': 3.8}.get(eye, 4.6))
    if eye in ('bee', 'ahead'):
        T.dot(x + white[0], y + white[1], NET, 8.4)
    if pupil:
        T.dot(x + pupil[0], y + pupil[1], *LOOK['e'])
    for a, r in EDGE + BACK:
        T.dot(x + a, y + r, NET, .6)
    T.sprite(CROWN, x, y + 2, LOOK)
    T.sprite(BRIM[dy], x, y + 3, LOOK)
    return x - 2, y + 7


CREAM = 'gr_fencewhite'
BONE = 7.5
GLOVE = 'gr_livewoods'


def elbow(a, c, side, bone=BONE):
    """The elbow between shoulder a and hand c, both bones of one length, on the given side; stops the build when the hand is out of reach."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = np.hypot(dx, dy)
    if d > 2 * bone + .01:
        raise ValueError(f'hand {c} is {d:.1f} from shoulder {a}, the arm is {2 * bone}')
    h = np.sqrt(max(0, bone * bone - d * d / 4))
    return (a[0] + dx / 2 - side * dy / d * h, a[1] + dy / 2 + side * dx / d * h)


def arm(T, a, c, side, tone):
    """The near sleeve, 3 px thick from the shoulder over the elbow to a cuff of 2, with a dark line round it where it lies on the trunk."""
    e = elbow(a, c, side)
    wrist = (e[0] + .72 * (c[0] - e[0]), e[1] + .72 * (c[1] - e[1]))
    upper, fore = seg(a, e, 1.5), seg(e, wrist, 1.45) | seg(e, c, 1.0)
    T.index(CREAM)
    for on, s in ((upper, tone - .4), (fore, tone + .4)):
        n = sum(np.roll(on, q, k).astype(int) for q in (1, -1) for k in (0, 1))
        on = on & (n > 1)
        T.put((np.roll(on, 1, 0) | np.roll(on, 1, 1)) & (T.name == T.index(CREAM)) & (YY > 43), CREAM, 4.8)
        T.put(on, CREAM, s)


SLEEVE = 'gr_sycamore'


def far_arm(T, a, c, net):
    """The arm behind the frame, in shade: upper arm and forearm 3 px thick to the glove, the elbow a corner, a dark lower edge. A row stays free under the veil's edge (net)."""
    e = elbow(a, c, 1)
    x = XX + .5
    middle = np.interp(x, (c[0], e[0], a[0]), (c[1], e[1], a[1]))
    middle = np.maximum(middle, np.interp(e[0] + np.array((-1.2, 1.2)), (c[0], e[0], a[0]), (c[1], e[1], a[1])).min())
    fore = x < e[0]
    thick = np.where(fore, np.round(3 * np.hypot(1, (c[1] - e[1]) / (c[0] - e[0]))), 3)
    top = np.maximum(np.round(middle - thick / 2), np.round(middle.min() - 1.5))
    on = (x > c[0]) & (x < a[0]) & (YY >= top) & (YY < top + thick)
    for q, r in net:
        on &= ~((XX == q) & (YY <= r + 1))
    T.put(on, SLEEVE, np.where(fore, 6.6, 6.0))
    T.put(on & (YY == top + thick - 1), SLEEVE, 3.0)


def hand(T, c, tone):
    """A gloved fist of 3 by 3 over the bar, one corner off, the fingers a step darker below."""
    T.sprite(['ggg', 'ggg', 'dd.'], np.floor(c[0]) - 1, np.floor(c[1]) + 1, {'g': (GLOVE, tone), 'd': (GLOVE, tone - 1.4)})


SHOULDER, FAR = (48.5, 45.4), (45.5, 45.2)
LEFT, RIGHT = 28, 42
HAND = 31.2


def comb(T, p):
    """The frame: top bar, side bars, bottom bar, and honeycomb between them, capped cells lighter along the top."""
    l, r = at_pose(FRAME, p)
    top = np.round(np.interp(XX, (LEFT, RIGHT), (l, r)))
    d = YY - top
    X = (XX >= LEFT) & (XX <= RIGHT) & (YY < 56)
    T.put(X & (d >= 0) & (d <= 8), 'gr_honeywood', 3.4)
    T.put(X & (d == 0), 'gr_honeywood', 4.4)
    inn = X & (XX > LEFT) & (XX < RIGHT) & (d >= 1) & (d <= 7)
    k = (XX + d) % 2
    T.put(inn, 'gr_brass', whole(5.8 + .5 * k + np.where(d < 3 + (XX % 5 == 0), 1.4, 0) - np.where(_hash(XX // 2, d // 2, 5) > .7, 1.0, 0), 2))


def keeper(T, lx, ly):
    """Her trunk in the cream overall: shaded back, a pocket, the line between the legs."""
    T.put(poly([(44.2 + lx, 44.6 + ly), (47 + lx, 43 + ly), (53.6 + lx, 43 + ly), (56 + lx, 46 + ly), (56.4, 57), (56.8, 64), (44.6, 64), (44, 52)]), CREAM, 6.8)
    T.put(poly([(53 + lx, 43 + ly), (56 + lx, 46 + ly), (56.4, 57), (56.8, 64), (54, 64), (53 + lx, 48 + ly)]), CREAM, 5.0)
    T.put((XX == 50) & (YY > 58) | (XX >= 50) & (XX <= 52) & (YY == 53), CREAM, 4.6)
    T.put((XX >= 47 + lx) & (XX <= 52 + lx) & (YY == 42 + ly), CREAM, 5.0)


def box(T, back):
    """The open hive in front, larger than the others and seen a little from above. Its far rim and the dark inside are behind the frame, the front, the slot and the legs before it."""
    X = (XX >= 25) & (XX <= 45)
    if back:
        T.put(X & (YY == 54), HIVE, 7.4)
        T.put(X & (YY == 55), HIVE, .6)
        T.put((XX >= 26) & (XX <= 44) & (XX % 2 == 0) & (YY == 55), 'gr_honeywood', 2.4)
        return
    T.put(X & (YY >= 56) & (YY <= 62), HIVE, 5.8)
    T.put(X & (XX >= 42) & (YY >= 56) & (YY <= 62), HIVE, 4.2)
    T.put(X & (YY == 56), HIVE, 8.0)
    T.put((XX >= 28) & (XX <= 37) & (YY == 61), HIVE, .4)
    T.put(X & (YY == 63), EARTH, 2.2)
    T.put(((XX == 26) | (XX == 27) | (XX == 43) | (XX == 44)) & (YY == 63), 'gr_honeywood', 1.6)
    # its lid beside it, flat on the ground, with the stone that held it down
    T.put((XX >= 11) & (XX <= 22) & (YY == 62), 'gr_steel', 8.8)
    T.put((XX >= 11) & (XX <= 22) & (YY == 63), 'gr_steel', 5.0)
    T.put((XX >= 19) & (XX <= 21) & (YY == 61) | (XX >= 19) & (XX <= 20) & (YY == 60), 'gr_steel', 5.4)


BUG = {'g': ('gr_honeywood', 6.4), 'G': ('gr_honeywood', 7.8), 'd': ('gr_hair', 1.6), 'h': ('gr_honeywood', 4.6), 'e': ('gr_hair', .2), 'w': ('gr_steel', 9.6), 'v': ('gr_steel', 8.0), 'l': ('gr_hair', 2)}
BEES = {'sit': ['.ww..l', '.wwvl.', 'dgdghe', 'dgdghh', '.gdg.l', '..l.l.'], 'wipe': ['.ww...', '.wwvll', 'dgdghe', 'dgdghl', '.gdg..', '..l.l.'],
        'up': ['.wv...', '..wv..', 'dgdghe', 'dgdghh', '.gdg..', '......'], 'down': ['......', 'ww....', 'dvwghe', 'dgdghh', '.gdg..', '......']}


def bee(T, p, tip):
    at = at_pose(BEE, p)
    if not at:
        return
    how, x, foot = at
    if how in ('sit', 'wipe'):
        x, foot = tip[0] - 6, tip[1] + 2
    T.sprite(BEES['sit' if how == 'feed' else how], x, foot, BUG, flip=13 <= p <= 19)


#      single bees at the thyme, as points: middle, width and height of their round. They stay over thyme and dry earth, off every box and off the water, three columns clear of her
HUM = ((5, 53, 3, 1.2), (18, 55, 4, 1.2), (61, 52, 1.4, 1.2))


def hum_at(p):
    turn = [2 * np.pi * ((p // 2) / 16 + i * .29) for i in range(len(HUM))]
    return [(int(round(x + w * np.cos(t))), int(round(y + h * np.sin(2 * t)))) for (x, y, w, h), t in zip(HUM, turn)]


def scene(p, art):
    p = p % BEATS
    T = Tones()
    land(T, art)
    box(T, True)
    l, r = at_pose(FRAME, p)
    slope = (r - l) / (RIGHT - LEFT)
    a, b = (HAND, l + (HAND - LEFT) * slope), (41.5, r - .5 * slope)
    lx, ly = at_pose(LEAN, p)
    x, y, _ = head_at(p, (lx, ly))
    far_arm(T, (FAR[0] + lx, FAR[1] + ly), a, [(x + q, y + r) for q, r in EDGE])
    keeper(T, lx, ly)
    comb(T, p)
    tip = head(T, p, (lx, ly))
    arm(T, (SHOULDER[0] + lx, SHOULDER[1] + ly), b, -1, 8.0)
    hand(T, a, 7.6)
    hand(T, b, 8.6)
    box(T, False)
    for x, y in hum_at(p):
        T.dot(x, y, 'gr_hair', 2.0)
    bee(T, p, tip)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'purple hill')


if __name__ == '__main__':
    skies = {'the high blue': [(y, pk.shade('gr_fountainnoon', s)) for y, s in ((0, 0), (24, .2))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
