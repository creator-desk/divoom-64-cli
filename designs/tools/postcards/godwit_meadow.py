"""godwit-meadow: a black-tailed godwit on a leaning gate calls and puts up one wing like somebody who directs the traffic, and a farmer steers the tractor wide round a marked nest; a wet meadow in the Netherlands, for 26 April 2028, on a 64x64 LED panel.

The picture. Early, the sun low and pale over a far row of trees and a farm. Mist lies in thin level veils over a dewy meadow with buttercups and cuckoo flowers. A small old tractor crosses it. In the middle a godwit sits low between two short sticks with pale tips: the nest. A ditch shines in front, with the sun's gold in it. On the near bank stand sorrel, buttercups and cuckoo flowers, and at the left the top of an old field gate, which has sunk to one side. The other godwit stands on its top rail. Two lapwings tumble at the sides of the sky.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The tractor comes in at the right, straight along its line, toward the nest. The godwit on the gate calls, then puts up one wing. The farmer pulls the wheel round and the tractor swings away behind the nest; its wheels leave two dark lines in the dew. The wing goes down, the farmer lifts a hand to the bird, and the bird looks round after the tractor. Then it shakes its feathers out, shuts its eyes and tucks in its bill, as if it had directed the traffic. The one on the nest never gets up.

How the loop closes. The tractor drives out of the picture at the left, whole and in view until the frame cuts it off. The two lines in the dew grow paler in three steps while nobody is there, and the next round begins with the tractor coming in at the right again. The lapwings each fly a closed round: up with slow beats, over at the top, down in a drop, and up again. Nothing vanishes in the air. Frame 0 shows the bend.

The face. The same picture, nine rows lower. The clock and the date stand on the open sky with the dark text pair, and nothing changes at columns 10-54 above row 28: there the lapwings keep to columns 0-9 and 55-63. The art version shows more of the gate and the near bank, and the lapwings use the whole sky.

Facts, each from a page or report that was read. Vogelbescherming Nederland on the godwit: 37 to 42 cm long, eggs from the end of March to the end of May with the peak in the second half of April, moist grassland rich in herbs, and it keeps watch over its hidden nest from a post. Wikipedia on the black-tailed godwit: 42 cm from bill to tail, the bill 7.5 to 12 cm with an orange or pink base and a dark tip, dark legs, both parents sit. The Australian Bird Study Association's sheet: tarsus 60 to 67 mm, bill 72 to 89 mm; its plate shows the barred pale belly, the white and black tail and the pale underwing. Wikipedia on the northern lapwing: 28 to 33 cm long, 67 to 87 cm across rounded wings, a crest, a tumbling display flight. NOS on the Eempolder: volunteers mark nests with sticks so that the farmer knows where they are. Sovon, research report 2004/06: marker sticks shorter and longer than 80 cm, set nearer or farther than 150 cm from the nest; the nearer ones served the nest better. TractorData on two small tractors of the 1950s and 1960s: 2.91 and 2.95 m long, 1.39 and 1.42 m high, wheels 1.85 and 1.89 m apart, tyres 11-28 behind and 5.50-16 in front. Jacksons Fencing and Sure Green on field gates: 1.27 and 1.2 m high, a heavy top rail of 100 by 75 mm.

Sizes. The gate and its bird, at about 38 px to the metre: the godwit is 16 px from bill to tail and 15 rows high, its bill 5 px. A gate of 1.2 m would be 46 px, so only its top is in the picture: 6 rows on the face, 15 on the art version. The tractor, at about 5.8 px to the metre: 17 px long, the bonnet 8 rows, the rear wheels 8 px and the front ones 4. The sticks are 4 and 5 px, 0.7 to 0.9 m, and stand 7 and 8 px, 1.2 to 1.4 m, from the middle of the nest. The lapwings fly nearer than the tractor: 9 px across.

Where it departs from them. The godwit on the nest is 10 px long, about four times life, or it would be two pixels. The farmer's head is 5 rows, more than three times life, and the farmer about half as large again as the tractor allows. The bend is tighter than a farmer would drive it and the whole passage takes ten seconds. The tractor is of no make and pulls nothing.

New for the series here: `mist` (level veils laid over a finished ground), `wheel`, `tractor`, `track` (wheel lines in dew that fade), `flaps` and five hand-drawn views of a lapwing, seven poses of a godwit.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'godwit-meadow'
FRAMES, SPEED = 48, 200
META = {"title": "Meadow Birds", "category": "nature",
        "description": "Early on a wet Dutch meadow in late April, dew on the grass and mist over the ditches. A black-tailed godwit on a leaning gate calls and puts up one wing, and a farmer swings the tractor wide round a marked nest where its mate sits tight. The farmer lifts a hand, the godwit folds its wing: traffic directed. Lapwings tumble behind. #godwit #lapwing #pixelart"}
# the series' text pair for this light
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
    # ---- new in this series
    'nl_tangerine': pk.make_ramp(['#4A1024', '#98300E', '#DA560A', '#FF8214', '#FFB65C', '#FFEAC8']),
    'nl_elmbark': pk.make_ramp(['#1A1826', '#38323E', '#625A58', '#94897A', '#C8BCA0', '#F0E8CC']),
    'nl_hullwhite': pk.make_ramp(['#3E4468', '#707898', '#A6ACB8', '#D8D6CC', '#F6F0DE', '#FFFDF2']),
    'nl_tulipyellow': pk.make_ramp(['#4A3A12', '#947214', '#E0B41A', '#FFDC38', '#FFEE92', '#FFFBE0']),
    'nl_tulipleaf': pk.make_ramp(['#0C2632', '#1C4E48', '#3A7E5C', '#7AAE7E', '#BCD8A8', '#F0F6DA']),
    'nl_dewsky': pk.make_ramp(['#4C587C', '#7A88A2', '#AAB6BC', '#D2D4C4', '#F0E4C0', '#FFF8E0']),
    'nl_wetmeadow': pk.make_ramp(['#142C30', '#2C5440', '#5A8248', '#98AE64', '#D4CC94', '#F8F0CC']),
    'nl_godwit': pk.make_ramp(['#2E1624', '#66302A', '#A8562E', '#D88C50', '#F2C492', '#FFF0D8']),
    # ---- carried over through Mississippi's opener from earlier series, colours unchanged
    'nl_jacaranda': pk.make_ramp(['#2A1E5C', '#583C96', '#8C66C8', '#B694E2', '#DAC4F2', '#F8EEFC']),
    'nl_haywood': pk.make_ramp(['#241C2E', '#483A46', '#766260', '#A28C7C', '#CEB89A', '#F6E4C0']),
    'nl_iron': pk.make_ramp(['#1C1626', '#3C2A34', '#6A4238', '#9E6444', '#D09468', '#F6D2A2']),
    'nl_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'nl_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'nl_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'nl_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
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


def sky_steps(stops, rows):
    """The sky's step at each row, from (row, step) stops."""
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])


# ---- the plan of each version

# The picture is laid out once, in rows of the face; the art version stands `up` rows higher and shows more of the near bank.
UP = {True: 9, False: 0}
SKY = {True: [(0, 2.2), (8, 3.6), (18, 7.4)], False: [(0, 2.8), (10, 3.4), (18, 4.6), (23, 5.8), (27, 7.2)]}
HORIZON = 27
FAR_TREES = [(2, 3.4, 3), (7, 2.6, 4.2), (26, 3, 3.2), (30, 2.2, 2.2), (34, 2.8, 2), (38, 3.6, 3.0), (43, 2.2, 1.8), (59, 3.4, 2.6), (63, 3, 3.6)]
FARM = ['...r........', '..rrrrrrrr..', '.RRrrrrrrrr.', 'RRRRrrrrrrrr', '.wwwwwwwwww.', '.wwwwwwwwww.']
SUN = {True: (47.5, 21.5), False: (50.5, 22.5)}

LOW_FARM = ['..rrrrrrr..', '.RRrrrrrrr.', '.wwwwwwwww.']            # on the face it stays clear of the date
DRIFTS = [(21, 36, 22, 10, 'y'), (54, 44, 17, 7, 'y'), (46, 42, 14, 5, 'c'), (56, 50, 14, 5, 'y')]


def at_pose(table, p):
    return table[max(q for q in table if q <= p)]


def along(a, b, r):
    """The pixels within r of the line from a to b."""
    ax, ay = a
    dx, dy = b[0] - ax, b[1] - ay
    t = np.clip(((XX + .5 - ax) * dx + (YY + .5 - ay) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
    return np.hypot(XX + .5 - ax - t * dx, YY + .5 - ay - t * dy) <= r


def disc(x, y, r):
    return np.hypot(XX + .5 - x, YY + .5 - y) <= r


def elbow(a, b, bone, side=1):
    """The elbow of an arm of two equal bones between shoulder and hand; the build stops when the hand is out of reach."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    far = max(np.hypot(dx, dy), .1)
    assert far <= 2 * bone + .05, ('out of reach', a, b, round(float(far), 1))
    out = side * np.sqrt(max(bone ** 2 - far ** 2 / 4, 0)) / far
    return (a[0] + b[0]) / 2 - dy * out, (a[1] + b[1]) / 2 + dx * out


# ---- sky, land and water
def ditch(x):
    """The upper and the lower edge of the ditch, by column, in rows of the face."""
    top = 52.2 + 1.3 * np.sin(x / 11.0 + .6) - .035 * (x - 30)
    return top, top + 3.4 + .045 * (x - 20)


def backdrop(T, art):
    up = UP[art]
    v = YY + up                                                               # the row in the plan of the face
    T.put(YY >= 0, 'nl_dewsky', whole(sky_steps(SKY[art], YY), 4))
    sx, sy = SUN[art][0], SUN[art][1] - up
    d = np.hypot(XX + .5 - sx, YY + .5 - sy)
    T.lift(d < 8.5, whole(np.clip((8.5 - d) / 5.5, 0, 1) * 1.6, 4))
    T.put(d <= 3.4, 'nl_dewsky', 10)
    # a far row of round trees and one farm under its high roof, blue with distance
    for x, a, b in FAR_TREES:
        T.put((v < HORIZON) & (((XX + .5 - x) / a) ** 2 + ((v + .5 - 27) / b) ** 2 <= 1), 'nl_dewsky', whole(3.0 + .25 * (v - 23), 4))
    T.put((v == 26) & (np.abs(XX - SUN[art][0]) > 6), 'nl_dewsky', 3.6)
    T.sprite(FARM if art else LOW_FARM, 13 if art else 22, HORIZON - 1 - up, dict(r=('nl_dewsky', 1.6), R=('nl_dewsky', 2.2), w=('nl_dewsky', 3.2)))
    # the meadow: pale with dew far off, deep green near by, sorrel gold in patches
    s = 3.7 - .045 * (v - HORIZON)
    s = s + 1.5 * (vn(XX / 5.0, v * 1.15, 1.0, 21) - .5) + .7 * (vn(XX / 1.6, v * 1.5, 1.0, 22) - .5)
    near = np.clip((v - 53) / 12, 0, 1)
    s = s - .9 * near
    T.put(v >= HORIZON, 'nl_wetmeadow', whole(np.clip(s, 1.6, 5.4), 2))
    # far ditches: three thin level gleams, each shorter than the frame
    for y, x0, x1 in ((30, 33, 56), (31, 0, 21)):
        T.put((v == y) & (XX >= x0) & (XX <= x1), 'nl_dewsky', 5.6)
    # flowers of the field: level drifts of buttercups and of cuckoo flowers
    grown = set()
    for i, (cx, cy, wide, n, kind) in enumerate(DRIFTS):
        for j in range(n):
            x = int(cx + wide * (_hash(i, j, 41) - .5))
            y = int(cy + 3.4 * (_hash(i, j, 43) - .5))
            if (x, y - 1) in grown or (x, y + 1) in grown:                     # none stands on another: that makes a cross
                continue
            grown.add((x, y))
            T.dot(x, y - up, *(('nl_tulipyellow', 5.2) if kind == 'y' else ('nl_jacaranda', 7.0)))
    # the ditch, the sky in it and the sun's gold under the sun
    a, b = ditch(XX)
    wet = (v >= np.round(a)) & (v < np.round(b))
    gold = np.clip(1 - np.abs(XX + .5 - sx - 1.5 * np.sin(v * 2.1)) / 4.5, 0, 1)
    T.put(wet, 'nl_dewsky', whole(3.1 + .4 * (v - a) + 4.4 * gold + .8 * (vn(XX / 7.0, v * 1.7, 1.0, 9) - .5), 2))
    T.put((v == np.round(a) - 1), 'nl_wetmeadow', 1.4)                          # the bank's dark edge over the water
    T.put((v == np.round(b)), 'nl_wetmeadow', 4.6)


def foreground(T, art):
    """Grass, sorrel, buttercups and cuckoo flowers of the near bank."""
    up = UP[art]
    v = YY + up
    _, b = ditch(XX)
    for i in range(64):
        x = 24 + 40 * _hash(i, 1, 61)
        long = 2.5 + 4 * _hash(i, 2, 61)
        foot = ditch(x)[1] + 4 + 17 * i / 64
        lean = 2.4 * (_hash(i, 3, 61) - .5)
        T.put(along((x, foot - up), (x + lean, foot - long - up), .55) & (v >= np.round(b) - 1), 'nl_wetmeadow', whole(1.8 + 2.8 * _hash(i, 4, 61), 2))
    for x, y, kind in BLOOM:
        y -= up
        if kind == 'y':
            T.put(box(x, y + 2, x, y + 5), 'nl_wetmeadow', 4.6)
            T.sprite(['.aa.', 'aaba', '.ab.'], x - 1, y + 1, dict(a=('nl_tulipyellow', 6.4), b=('nl_tulipyellow', 3.4)))
        elif kind == 'c':
            T.put(box(x, y + 1, x, y + 6), 'nl_wetmeadow', 4.6)
            T.sprite(['.a..', 'aab.', '.baa'], x - 1, y + 1, dict(a=('nl_jacaranda', 8.4), b=('nl_jacaranda', 6.4)))
        else:
            T.put(box(x, y + 2, x, y + 7), 'nl_wetmeadow', 4.0)
            T.sprite(['a.', 'a.', 'ab', 'ba'], x, y + 2, dict(a=('nl_godwit', 5.4), b=('nl_godwit', 3.8)))


BLOOM = [(28, 60, 'y'), (33, 57, 'c'), (39, 61, 's'), (43, 58, 'y'), (49, 60, 'c'), (54, 57, 's'), (57, 60, 'y'), (62, 57, 'c'),
         (30, 66, 'c'), (36, 69, 'y'), (42, 67, 'c'), (47, 69, 's'), (52, 67, 'y'), (59, 69, 'c'), (62, 65, 's')]
BANDS = [(29, 1.4, -30, 90, 5, .62), (32, 1.3, 26, 58, 6, .5), (34.5, 1.2, -12, 27, 6, .42), (37.5, 1.2, 38, 74, 5, .32), (40.5, 1.1, 2, 30, 7, .24)]      # mist: middle row, half height, ends, how far it drifts, how dense


def mist(im, art, t):
    """Thin level veils over the far field; their soft ends move by one column at a time."""
    veil = np.zeros((N, N))
    v = YY + UP[art]
    for i, (y, h, x0, x1, far, much) in enumerate(BANDS):
        d = round(far * .5 * (1 - np.cos(2 * np.pi * (t + 7 * i) / BEATS)))
        side = np.clip(np.minimum(XX - x0 - d, x1 + d - XX) / 9, 0, 1)
        veil = np.maximum(veil, much * side * np.clip(1.6 - np.abs(v - y) / h, 0, 1) * (.7 + .3 * vn(XX - d, v * 0 + i, 5.0, 77)))
    veil = (np.round(veil * 10) / 10 * (v >= 28))[..., None]
    im[:] = im * (1 - veil) + np.array(rgb(pk.shade('nl_dewsky', 6.6)), float) * veil


# ---- the farmer and the tractor. X: the front, R: the row under the rear wheel; the timeline starts with the tractor's nose at the right edge
WAY = [(61, 48, 0), (58, 48, 0), (55, 48, 0), (52, 48, 0), (50, 48, 0), (48, 48, 0), (46, 47, 2), (44, 46, 3), (42, 44, 3), (39, 43, 3), (36, 42, 2),
       (33, 41, 1), (30, 41, 0), (27, 41, 0), (24, 41, 0), (21, 41, 0), (18, 41, 0), (15, 41, 0), (12, 41, 0), (9, 41, 0), (6, 41, 0), (3, 41, 0), (0,
       41, 0), (-3, 41, 0), (-6, 41, 0), (-9, 41, 0), (-12, 41, 0), (-15, 41, 0), (-18, 41, 0)]
BONE = 3.3
ARMS = {}
JACKET, SKIN = ('nl_hullwhite', 5.4), ('nl_skin', 5.4)
PAINT = ('nl_cloth_teal', 4.6)


def arm(T, who, a, c, side, cloth, dim=0.0):
    """An arm of two bones of 3.3 px: a sleeve and a hand of two pixels by two."""
    e = elbow(a, c, BONE, side)
    ARMS.setdefault(who, set()).add(round(float(np.hypot(e[0] - a[0], e[1] - a[1]) + np.hypot(c[0] - e[0], c[1] - e[1])), 1))
    near = max(np.hypot(c[0] - e[0], c[1] - e[1]), .1)
    wrist = (c[0] - .7 * (c[0] - e[0]) / near, c[1] - .7 * (c[1] - e[1]) / near)
    T.put(along(a, e, .72) | along(e, wrist, .62), cloth[0], cloth[1] - dim)
    x, y = int(np.floor(c[0])), int(np.floor(c[1]))
    T.put(box(x, y, x + 1, y + (1 if dim == 0 else 0)), SKIN[0], SKIN[1] + .4 - dim)


HEAD = ['.CCC.', 'CCCCC', '.sesh', 'nsssh', '.sss.']


def wheel(T, x, y, r, turn, hub):
    """A tyre with a lighter rim and one mark that shows it turn."""
    T.put(disc(x, y, r), 'nl_iron', 2.4)
    T.put(disc(x, y, r) & ~disc(x, y, r - 1.0) & (YY + .5 < y), 'nl_iron', 3.4)
    T.put(disc(x, y, r * .48 + .3), hub[0], hub[1] - 1.4)                     # the corners half dark: round, no plus sign
    T.put(disc(x, y, r * .48), *hub)
    if r > 3:
        T.dot(x - .5 + 1.2 * np.cos(turn), y - .5 + 1.2 * np.sin(turn), hub[0], hub[1] - 2.0)


def tractor(T, art, t):
    if t >= len(WAY) - 1:
        return
    x, r, tilt = WAY[t]
    r -= UP[art]
    how = at_pose(HANDS, t)
    turn = x / 4.0
    hub = ('nl_haywood', 5.6)
    if tilt > 1:                                                              # turning away: the far wheels come into view
        T.put(disc(x + 16.6, r - 4.6, 3.0), 'nl_iron', 1.6)
    lift = lambda c: -int(round(tilt * (1 - (c - x) / 14.0)))                  # noqa: E731
    # bonnet, grille, step
    for c in range(x + 1, x + 10):
        k = lift(c)
        T.put(box(c, r - 7 + k, c, r - 4 + k), PAINT[0], PAINT[1] - (1.6 if c == x + 1 else 0))
        T.put(box(c, r - 7 + k, c, r - 7 + k), PAINT[0], PAINT[1] + 1.4)
        T.put(box(c, r - 4 + k, c, r - 3 + k), 'nl_iron', 3.2)
    wheel(T, x + 3.0, r - 1.0 - tilt, 2.1, turn, hub)
    k = lift(x + 3)
    T.put(box(x + 3, r - 9 + k, x + 3, r - 8 + k), 'nl_iron', 2.6)
    # the driver: far arm, trunk, leg, head, wheel, near arm
    k = lift(x + 10)
    fx, fy = x + 9, r - 8 + k                                                  # left column of the trunk, its top row
    sh = (fx + 1.9, fy + 1.0)
    grip = {'wheel': (x + 7.4, fy + 1.6), 'pull': (x + 7.4, fy + 2.6), 'wave': (x + 7.4, fy + 1.6)}[how]
    arm(T, 'farmer far', (sh[0] - .6, sh[1]), (grip[0] - .6, grip[1] - (1.0 if how == 'pull' else .4)), -1, JACKET, 1.4)
    T.put(along((x + 7.2, fy + .6), (x + 8.6, fy + 4.0), .55), 'nl_iron', 1.0)
    T.put(box(fx, fy, fx + 3, fy + 4), *JACKET)
    T.put(box(fx, fy, fx + 3, fy), JACKET[0], JACKET[1] + 1.0)
    T.put(box(fx, fy + 2, fx + 3, fy + 4), 'nl_denim', 3.0)
    T.put(box(fx - 1, fy + 4, fx + 1, fy + 5), 'nl_denim', 2.6)
    T.sprite(HEAD, fx - 1, fy - 1, dict(C=('nl_denim', 2.2), h=('nl_hair', 1.0), s=SKIN, n=(SKIN[0], SKIN[1] + .6), e=('nl_hair', .2)))
    # rear wheel under a mudguard
    wheel(T, x + 14.0, r - 3.0, 4.0, turn, hub)
    T.put(box(x + 11, r - 8, x + 16, r - 7) & ~disc(x + 14.0, r - 3.0, 4.0) & (YY >= r - 8 + (np.abs(XX - x - 13.5) > 2.4)), PAINT[0], PAINT[1] - .8)
    if how == 'wave':
        arm(T, 'farmer near', (fx + .9, fy + 1.0), (x + 5.8 - .8 * at_pose(SHAKE, t), fy - 3.6 + at_pose(SHAKE, t)), -1, (JACKET[0], JACKET[1] + 1.8))
    else:
        arm(T, 'farmer near', sh, grip, -1, (JACKET[0], JACKET[1] + 1.8))


def track(T, art, t):
    """The tractor wipes the dew off: two darker lines behind it, which grey over again once it is gone."""
    up = UP[art]
    pts = [(x + 14, r) for x, r, _ in WAY]
    fade = at_pose(FADE, t)
    if not fade:
        return
    xs = np.arange(64)
    path = np.interp(xs + .5, [a for a, _ in pts][::-1], [b for _, b in pts][::-1])
    path = np.where(xs + .5 > pts[0][0], pts[0][1], path)
    head = pts[min(t, len(pts) - 1)][0]
    low = np.round(path)
    span = np.maximum(low, np.roll(low, -1))                                  # on the bend each line closes up between two columns
    for off in (0, 3):
        on = (YY + up >= low - off) & (YY + up <= span - off) & (XX >= head) & T.isa('nl_wetmeadow')
        T.lift(on, -fade)


# ---- the nest: the mate sits low between two short sticks
NEST = 33.5, 49                                                               # middle column and foot row
SITTER = {'left': ['...RR.....',
                   'ttORrr....',
                   '...rrdbb..',
                   '..grrbbdbk',
                   'gGgrrdbbGg',
                   'GggGggGggG'],
          'up': ['tt.RR.....',
                 '..ORr.....',
                 '...rrdbb..',
                 '..grrbbdbk',
                 'gGgrrdbbGg',
                 'GggGggGggG']}
PLUME = dict(r=('nl_godwit', 4.4), R=('nl_godwit', 5.4), b=('nl_godwit', 3.0), d=('nl_godwit', 1.2), k=('nl_hair', .6), w=('nl_hullwhite', 7.6), p=('nl_hullwhite', 6.0), q=('nl_godwit', 2.6),
             l=('nl_hair', .8), O=('nl_tangerine', 5.6), t=('nl_hair', 1.0), e=('nl_hair', 0), y=('nl_godwit', 7.6), g=('nl_wetmeadow', 2.0), G=('nl_wetmeadow', 4.4), W=('nl_hullwhite', 9.0), s=('nl_hair', 1.4))


def nest(T, art, t):
    x, foot = NEST
    up = UP[art]
    T.put(box(x - 6.5, foot - up, x + 6.5, foot - up), 'nl_wetmeadow', 1.8)
    T.sprite(SITTER[at_pose(SITS, t)], int(x - 5), foot - up, PLUME)
    for dx, tall, lean in ((-7.5, 4, 0), (7.5, 5, 1)):
        for j in range(tall):
            T.dot(x + dx + (lean if j > 2 else 0), foot - up - j, *(('nl_hullwhite', 9.4) if j > tall - 3 else ('nl_elmbark', 2.0)))


# ---- the gate and its keeper
def gate(T, art):
    """The top of an old field gate that leans to the right: a heavy top rail, thin bars at unequal gaps, one brace, an end post that stands over it."""
    up = UP[art]
    v = YY + up
    fall = np.floor((XX + 1) / 7.0) + 1                                           # one row lower every seven columns
    top = 57 + fall
    wood = lambda on, s, seed: T.put(on, 'nl_elmbark', whole(s + 1.0 * (vn(XX / 4.0, v * 1.3, 1.0, seed) - .5), 2))          # noqa: E731
    T.put(along((-3, 76 - up), (23, 61.5 - up), 1.0) & (v > top + 1), 'nl_elmbark', 3.0)
    for off, thick in ((6, 2), (13, 2)):
        on = (v >= top + off) & (v < top + off + thick) & (XX < 23)
        wood(on, 4.0, 3)
        T.put(on & (v == top + off), 'nl_elmbark', 5.8)
    stile = (XX >= 22 + np.floor((v - 54) / 9)) & (XX <= 23 + np.floor((v - 54) / 9)) & (v >= 55)
    wood(stile, 3.6, 6)
    T.put(stile & (XX == 23 + np.floor((v - 54) / 9)), 'nl_elmbark', 6.0)
    T.put(stile & (v == 55), 'nl_elmbark', 7.0)
    on = (v >= top) & (v < top + 3) & (XX < 22)
    wood(on, 4.2, 4)
    T.put(on & (v == top), 'nl_elmbark', 7.0)
    T.put(on & (v == top + 2), 'nl_elmbark', 2.6)


BODY = ['.......rrr.....',
        '...bbdRrrr.....',
        '..bdbbdRrrr....',
        '.bbdbdbrrrr....',
        'kbbbdbbbrrr....',
        'kkdwwqpqrr.....',
        '....wpqpq......',
        '.....l..l......',
        '.....l..l......',
        '.....l..l......',
        '.....ll.ll.....']
FLUFF = ['.......rrr.....',
         '..bbbbRrrrr....',
         '.bdbbbdRrrr....',
         'bbbdbdbrrrr....',
         'kbbbdbbbrrr....',
         'kkdwwqpqrr.....',
         '...wwpqpqp.....'] + BODY[7:]
GODWIT = {
    'calm': ['........RRr.....',
             '.......RRerOOttt',
             '........rrr.....',
             '........rr......'] + BODY,
    'call': ['.............tt.',
             '........RRrOO...',
             '.......RRerr....',
             '........rrrOOttt'] + BODY,
    'back': ['........rRR.....',
             '.tttOOOreRR.....',
             '........rrr.....',
             '........rr......'] + BODY,
    'fluff': ['................',
              '........RRr.....',
              '.......RRerOOttt',
              '.......rrrr.....'] + FLUFF,
    'content': ['................',
                '........RRr.....',
                '.......RRqrO....',
                '.......rrrrOttt.'] + FLUFF,
}
WING = ['.k.....',
        '.kk....',
        '.kwk...',
        '.kwwk..',
        '.kwwwk.',
        '..kwwwk',
        '..kwwwk',
        '...kwwb',
        '....bbb']


def godwit(T, art, t):
    up = UP[art]
    T.sprite(GODWIT[at_pose(KEEPER, t)], 4, 58 - up, PLUME)
    if at_pose(FLAG, t):
        T.sprite(WING, 3, 50 - up, PLUME)


# ---- the lapwings
LAPWING = {
    'up': ['kk...kkk.',
           'kkk.kkkk.',
           '.wwkkkk..',
           '.wwwkk..c',
           'kwwwwkkkk',
           '..wwwkk..'],
    'down': ['.......c.',
             'kwkggkkkk',
             '.wwwwwkk.',
             '..kkkkw..',
             '.kkkkk...',
             '.kkkk....',
             '..kk.....'],
    'bank': ['.......kk',
             '......kkk',
             'kk...kggk',
             'kggkkgkk.',
             '.kkggkk..',
             '..kkwk...',
             '...ww....',
             '...k.....'],
    'dive': ['.kk..kk..',
             'kkkk.kkk.',
             '.kkkwkkk.',
             '..kwwkkk.',
             '..wwwkkk.',
             '..wwkkk..',
             '....kkk..',
             '....ckk..',
             '.....k...'],
    'roll': ['kkk......',
             '.kkkw.kk.',
             '..kwwwkkk',
             '..wwwwwkk',
             '..wwwwkk.',
             '.kkwwk...',
             'ckkk.....',
             '.k.......'],
}
LAP = dict(g=('nl_tulipleaf', 1.6), k=('nl_hair', .8), w=('nl_hullwhite', 9.4), c=('nl_hair', .8))


def lapwings(T, art, t):
    """Two lapwings: each beats its way up, rolls over at the top, drops and pulls out again, half a loop apart."""
    for path, shapes in LOOPS[art]:
        ts = [a for a, _, _ in path]
        x, y = (int(round(np.interp(t, ts, [q[k] for q in path]))) for k in (1, 2))
        how, left = at_pose(shapes, t)
        rows = LAPWING[how]
        T.sprite(rows, x, y + len(rows) - 1, LAP, left)


def flaps(a, b, left):
    """Slow wingbeats from pose a to pose b: two poses up, two poses down."""
    return {q: ('up' if (q - a) % 4 < 2 else 'down', left) for q in range(a, b, 2)}


# (pose, left column, top row) stops and the shape at each pose with the side it heads for
LOOPS = {False: [([(0, 55, 11), (10, 55, 1), (13, 55, 1), (17, 55, 19), (20, 55, 20), (31, 55, 12)], {**flaps(0, 10, True), 10: ('roll', True), 13: ('dive', True), 17: ('bank', False), 20: ('down', False), **flaps(22, 32, False)}),
                 ([(0, 0, 1), (2, 0, 18), (5, 1, 19), (27, 0, 2), (29, 0, 0), (31, 0, 1)], {0: ('dive', False), 2: ('bank', True), 4: ('down', True), **flaps(6, 16, True), **flaps(16, 28, False), 28: ('roll', False), 31: ('dive', False)})],
         True: [([(0, 48, 5), (10, 35, 0), (13, 33, 1), (17, 38, 15), (20, 45, 16), (24, 54, 11), (28, 54, 7), (31, 49, 5)], {**flaps(0, 10, True), 10: ('roll', False), 13: ('dive', False), 17: ('bank', False), 20: ('down', False), **flaps(22, 28, False), **flaps(28, 32, True)}),
                ([(0, 20, 2), (2, 14, 15), (5, 5, 17), (10, 0, 13), (16, 2, 8), (27, 22, 0), (29, 24, 0), (31, 22, 1)], {0: ('dive', True), 2: ('bank', True), 4: ('down', True), **flaps(6, 12, True), **flaps(12, 28, False), 28: ('roll', True), 31: ('dive', True)})]}


# ---- the tale, by pose of the timeline
START = 9                                                                     # frame 0 shows the bend
HANDS = {0: 'wheel', 5: 'pull', 11: 'wheel', 15: 'wave', 22: 'wheel'}
SHAKE = {0: 0, 17: 1, 19: 0}
FADE = {0: 0, 1: 1.5, 28: 1.0, 30: .5}
SITS = {0: 'left', 4: 'up', 12: 'left'}
KEEPER = {0: 'calm', 3: 'call', 5: 'calm', 6: 'call', 8: 'calm', 9: 'call', 11: 'calm', 12: 'calm', 17: 'back', 23: 'calm', 24: 'fluff', 26: 'calm', 27: 'content', 30: 'calm'}
FLAG = {0: 0, 5: 1, 13: 0}

_STILL = {}


def still(art):
    if art not in _STILL:
        T = Tones()
        backdrop(T, art)
        _STILL[art] = T
    return _STILL[art].copy()


def scene(p, art):
    t = (p + START) % BEATS
    T = still(art)
    track(T, art, t)
    im = np.zeros((N, N, 3))
    T.lay(im)
    mist(im, art, t)
    T = Tones()
    tractor(T, art, t)
    nest(T, art, t)
    foreground(T, art)
    lapwings(T, art, t)
    gate(T, art)
    godwit(T, art, t)
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'meadow birds')


if __name__ == '__main__':
    skies = {'dew and mist': [(y, pk.shade('nl_dewsky', s)) for y, s in SKY[False]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
