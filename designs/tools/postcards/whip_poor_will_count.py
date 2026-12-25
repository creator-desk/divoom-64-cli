"""whip-poor-will-count: an eastern whip-poor-will that calls from a fence post in a moonlit Missouri wood, and a camper in the one lit tent with a pillow over both ears; the seventh design of the Missouri series, for 23 April 2028, on a 64x64 LED panel.

The picture. A clearing in the woods of the Mark Twain forest, blue with moonlight, the shadows of the trunks lying across the grass to the right and toward us. In front at the left, large, the sawn top of a wide fence post with one broken rail sloping to the ground behind it. On it sits a brown and grey nightjar, lengthwise and nearly level: a big flat head without tufts, a dark eye with one glint, a tiny bill, a pale line under the throat, long mottled wings and a tail with white corners. Beyond it stands one low dome tent, lit from inside, its door open and the flaps tied back. In it a camper with tousled brown hair and a grey sleeping shirt sits up in a teal sleeping bag, and looks across at the bird.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The bird calls: its head goes up, its bill opens and its throat swells, once in nine tenths of a second, which is about its real pace. At every call the camper screws both eyes shut, pulls up the shoulders and presses the pillow down over crown and ears; between calls it rises again. Then the bird stops. The pillow's ends are held away from the head, both ears out; the camper listens, does not trust it, lets the pillow slide down one side, hugs it, lays a cheek on it and is asleep at last. It is quite still. One eye opens; then both, wide: it is much too quiet, and nobody can sleep in that. The two look at each other across the clearing, and the bird, which has not stirred since its last call, does nothing at all.

How the loop closes. The bird calls again, the pillow goes back over the ears by the way it came down, and the first pose is the next call. Nothing has to be put back: bird, post, tent and lamp have not moved.

The count. The title is a number nobody could check, and none is drawn. The highest count that is commonly published is 1,088 calls without a break: Mass Audubon's Breeding Bird Atlas gives it with the naturalist who counted them, the National Audubon Society's field guide gives it to a patient observer. The Missouri Department of Conservation writes that calls often come 50 to 100 in a row and sometimes over 1,000. So 401 is a middling night.

The face. The light text pair stands on the dark upper wood, a plain gradient down to row 25; the trunks grow out of it only where the haze turns pale below. Bird, post, tent and camper lie below row 27 and are as large as in the art version, which lies two rows higher and opens the sky: the moon, a few stars and the tops of the pines. On the face the moon is left out, because a round disc beside the clock would be one more digit; its light is there.

Facts, each from a page that was read. Missouri Department of Conservation: the bird is here from April to September, about 25 cm long, grey, brown and black like dry leaves on a forest floor, with a white band below the chin and white near the tips of the outer tail feathers in the male; it builds no nest and lays two eggs on leaf litter on the ground; it perches on the ground, logs and branches; it sings before sunrise and after sunset, and through the night when there is enough moonlight; its numbers fell by 69 percent in 50 years by the Breeding Bird Survey. The department's statewide study sets its recorders to the seven nights before and after a full moon. National Audubon Society: 22 to 26 cm. University of California, Irvine, ornithology pages: it usually perches lengthwise. Mass Audubon: about one call a second. Natural Resources Conservation Service: fences for horses and cattle at least 48 inches high, wooden posts at least 4 inches across.

The moon. On 23 April 2028 it is a thin waning crescent, about 3 percent lit, one day before new moon (computed). So this is another night of the same month: full moon is on 9 April.

Sizes. Tent and camper share one scale, 19 px to the metre: the tent 24 px high, 1.25 m, and 35 px wide, 1.8 m; the camper 15 px from the floor to the hair, 0.8 m, and one tuft more, with a head that is larger than life so that the eyes can be seen. The bird is near to us and drawn larger than that scale: 25 px for 0.25 m, 100 px to the metre, about five times as large as it would be beside the tent, and the post under it 10 px wide, 0.1 m, at the same nearness. The post is meant to be about 1.2 m high; only its top is in the picture. Our eye is a little above the post, so the near bird and the far tent stand on one ground.

Where it departs from life. The call is shown by head, bill and throat only. The white line of the throat and the white tail corners are brighter than by moonlight.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'whip-poor-will-count'
FRAMES, SPEED = 48, 200
META = {"title": "Four Hundred and One", "category": "nature",
        "description": "Deep in Missouri's Mark Twain forest, a small brown bird calls from a fence post in the moonlight, again and again and again. In the one lit tent a camper sits up with a pillow over both ears. Then the whip-poor-will stops. The pillow slips down, the camper is asleep at last, and wakes at once, because it is much too quiet. "
                       "#missouri #whippoorwill #camping #moonlight #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'mo_moonwood': pk.make_ramp(['#0A1430', '#14284C', '#28486A', '#527C90', '#98BCBC', '#E4F2E4']),
    'mo_fencewhite': pk.make_ramp(['#30547C', '#668EB0', '#A2C2D0', '#DCE8E0', '#FEF8DC', '#FFFFF2']),
    'mo_nightjar': pk.make_ramp(['#141026', '#403850', '#766660', '#AC947C', '#D4CCBE', '#FAF8EC']),
    'mo_lampgrass': pk.make_ramp(['#345456', '#5C7A70', '#8E8C60', '#C2A050', '#E6C47C', '#FFF2C4']),
    # ---- carried over through Morocco's opener from earlier series, colours unchanged
    'mo_shirtblue': pk.make_ramp(['#1C2C5C', '#38609C', '#6C9CD0', '#A6CAE8', '#D8EAF2', '#FAFEFC']),
    'mo_skinlight': pk.make_ramp(['#44262E', '#8A5848', '#CC8E6E', '#F0BC98', '#FFDEC2', '#FFF6EA']),
    'mo_nightpine': pk.make_ramp(['#0C1A2A', '#1C3440', '#345456', '#628078', '#A2B49C', '#E2E8CE']),
    'mo_elmbark': pk.make_ramp(['#1A1826', '#38323E', '#625A58', '#94897A', '#C8BCA0', '#F0E8CC']),
    'mo_lampamber': pk.make_ramp(['#241026', '#5A2A2A', '#A05A2A', '#DC9438', '#FACA74', '#FFF4CC']),
    'mo_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'mo_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'mo_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
})
# drawn in quarter steps
FINE = ('mo_moonwood', 'mo_lampamber',)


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


# ---- the plan of each version: the row of the tent's foot, of the far trees' feet and of the post's top
PLAN = {False: dict(base=55, wood=44, post=49), True: dict(base=53, wood=42, post=47)}
CX = 45                                                                      # the middle of the tent and of the camper
MOON = (11.5, 9.5, 4.6)                                                      # in the art version only: beside the clock it would be one more digit


# ---- the wood: moonlit haze, trunks before it, each darker the nearer it stands, with a moonlit edge at the left
#        left column, width, rows its foot lies below the edge of the wood, step
TRUNKS = ((3, 3, 2, 1.8), (13, 1, 0, 3.2), (19, 2, 0, 2.8), (25, 2, 1, 2.2), (34, 1, 0, 3.2), (39, 2, 0, 2.8), (50, 2, 0, 2.6), (56, 1, 0, 3.2), (60, 3, 3, 1.8))


def pine(top, half, x):
    """The outline of a pine: a ragged spire that widens in steps, as a mask."""
    v = YY - top
    w = .7 + np.clip(v, 0, 60) * .36
    w = np.minimum(w, half) - 1.3 * (v > 3) * ((v + x) % 4 < 1.5) + .9 * (vn(XX + 9 * x, YY, 2.0, 7) - .5)
    return (v >= 0) & (np.abs(XX - x) <= np.maximum(w, .4))


#        far and near rows of pines in the art version: column of the middle, row of the tip, half the width
FAR = ((2, 20, 4), (9, 23, 4), (17, 17, 5), (24, 22, 4), (31, 15, 5), (38, 20, 4), (45, 16, 5), (52, 21, 4), (59, 17, 5))
NEAR = ((5, 19, 5), (21, 25, 5), (34, 26, 4), (49, 23, 5))


def wood(T, art):
    foot = PLAN[art]['wood']
    if art:
        d = np.hypot(XX + .5 - MOON[0], YY + .5 - MOON[1])
        T.put(YY >= 0, 'mo_moonwood', whole(np.interp(YY, (0, 14, 28), (3.0, 3.6, 4.6)) + np.interp(d, (4, 9, 20), (1.8, .8, 0)), 4))
        for x, y in ((26, 4), (37, 9), (45, 3), (54, 7)):
            T.dot(x, y, 'mo_moonwood', 7.0)
        T.put(d <= MOON[2], 'mo_moonwood', 9.6)
        for x, y in ((9, 7), (10, 7), (9, 8), (13, 11), (13, 12)):            # a few pale seas, set so that they make no face
            T.dot(x, y, 'mo_moonwood', 8.8)
        for x, t, h in FAR:
            T.put(pine(t, h, x), 'mo_moonwood', whole(np.interp(YY, (15, 26, 34, 42), (2.2, 2.8, 4.4, 5.8)), 4))
        T.put(YY >= 30, 'mo_moonwood', whole(np.interp(YY, (30, 36, 42), (4.0, 5.0, 5.8)), 4))
        for x, t, h in NEAR:
            m = pine(t, h, x) & (YY < 36)
            T.put(m, 'mo_moonwood', whole(np.interp(YY, (22, 36), (2.0, 2.8)), 2))
            T.put(m & ~shifted(m, 1, 0), 'mo_moonwood', 3.6)
    else:
        T.put(YY >= 0, 'mo_moonwood', whole(np.interp(YY, (0, 12, 25, 31, 37, 44), (.4, 1.2, 2.6, 4.0, 5.4, 6.0)), 4))
    for x, w, d, s in TRUNKS:
        top = 31 if art and x not in (3, 60) else 0
        on = (XX >= x) & (XX < x + w) & (YY >= top) & (YY <= foot + d)
        if art and x == 3:
            on = on & (YY >= 34)
        T.put(on, 'mo_moonwood', np.minimum(T.step, s))
        if w > 1:
            T.put(on & (XX == x) & (YY > 30), 'mo_moonwood', s + 1.6)
    if art:                                                                    # the boughs of the near pine at the right
        for y, l in ((3, 8), (9, 6), (15, 9), (21, 6), (26, 7)):
            e = (63 - XX) / l
            m = (e < 1) & (YY >= y + 1.6 * e - 1.4 * (1 - e)) & (YY <= y + 2.4 * e + 1.2 + 1.5 * (_hash(XX, 0 * YY, y) - .4))
            T.put(m, 'mo_moonwood', 1.8)
            T.put(m & ~shifted(m, 0, 1), 'mo_moonwood', 3.2)


# ---- the clearing: moonlight in patches between the shadows of the trunks, which all fall to the right and toward us
def ground(T, art):
    foot, base = PLAN[art]['wood'], PLAN[art]['base']
    edge = foot + 1.2 * (vn(XX / 3.0, 0 * XX, 1.0, 4) - .5)
    on = YY >= edge
    T.put(on, 'mo_nightpine', np.interp(YY, (foot, base, 63), (5.8, 5.6, 5.2)) + .8 * (vn(XX / 8.0, YY / 2.4, 1.0, 11) - .5))
    for x, w, d, s in TRUNKS:
        v = YY - foot - d
        c = x + w / 2 + 1.7 * v
        T.lift(on & (v > 0) & (np.abs(XX + .5 - c) <= .5 * w + .5 + .1 * v), -1.5)
    v = YY - base                                                              # the tent's own shadow
    T.lift(on & (v > 0) & (v < 5) & (XX > CX + 9 + 1.15 * v) & (XX < CX + 19 + 1.15 * v), -1.6)
    for j, y in enumerate(range(foot + 3, 63, 3)):                             # tufts of short grass, larger toward us
        for i in range(12):
            x = i * 6 + (j * 5) % 6 + int(3 * _hash(i, j, 33))
            for a, b, k in ((0, 0, .8), (1, 1, -.8), (2, 0, .6)) if y > foot + 9 else ((0, 0, .7), (1, 0, -.5)):
                T.lift(on & (XX == x + a) & (YY == y + b) & (np.abs(XX - 12.5) > 7), k)
    T.step[on] = whole(T.step, 2)[on]


def spill(T, art):
    """The lamp's light on the ground before the open tent."""
    base = PLAN[art]['base']
    v = YY - base
    e = np.hypot((XX + .5 - CX + .3 * v) / (12.0 + .9 * v), v / 9.0) + .2 * (vn(XX / 3.0, YY / 2.0, 1.0, 17) - .5)
    m = (v > 0) & (e < 1)
    blades = T.step - 5.2                                                      # tufts and shadows stay under the light
    T.put(m, 'mo_lampgrass', whole(np.interp(e, (0, .3, 1), (6.8, 5.2, 2.0)) + .7 * np.clip(blades, -1, 1), 2))


# ---- the tent: a low dome, lit from inside, its door open and the flaps tied back
def tent(T, art):
    base = PLAN[art]['base']
    u, v = (XX + .5 - CX) / 17.5, (base + .5 - YY) / 24.0
    up = np.clip(v, 0, 9)
    dome = (v > 0) & (np.abs(u) ** 1.9 + up ** 1.55 <= 1)
    T.put(dome, 'mo_lampamber', whole(5.9 - 1.1 * np.abs(u) ** 1.5 - 1.0 * up + .8 * np.exp(-((np.abs(u) - .7) / .16) ** 2), 2))
    T.put(dome & ~shifted(dome, 1, 0) & (u < 0), 'mo_moonwood', 7.4)          # the moon on the left edge
    T.put(dome & ~shifted(dome, -1, 0) & (u > 0), 'mo_lampamber', 3.2)
    door = (v > 0) & ((np.abs(u) / .69) ** 2.4 + (up / .86) ** 2.2 <= 1)
    glow = np.hypot(XX + .5 - CX + 8.5, 1.2 * (YY - base + 4))
    T.put(door, 'mo_lampamber', whole(np.interp(glow, (0, 4, 9, 20), (8.4, 7.2, 6.0, 5.2)), 2))
    T.put((shifted(door, 0, -1) | shifted(door, 1, 0) | shifted(door, -1, 0)) & ~door & (YY < base - 12), 'mo_lampamber', 2.8)                   # the hem over the door, in its own shade
    for side in (-1, 1):                                                       # the flaps, gathered to the sides like curtains and tied
        for j, wd in enumerate((2, 2, 2, 2, 1, 2, 2, 3, 3, 3, 3)):
            for i in range(wd):
                T.dot(CX + side * (12 - i) - (side < 0), base - 12 + j, 'mo_lampamber', 3.4 if wd == 1 else 7.6 if i == wd - 1 else 6.8)
    T.put(door & (YY >= base - 1), 'mo_lampamber', 3.2)                       # the groundsheet and its sill


def lantern(T, art):
    base = PLAN[art]['base']
    T.sprite(['.h.', 'h.h', 'ddd', 'www', 'wWw', 'www', 'ddd'], CX - 12, base - 1, {'d': ('mo_steel', 2.4), 'h': ('mo_steel', 4.2), 'w': ('mo_lampamber', 9.2), 'W': ('mo_fencewhite', 10)})


# ---- the camper, 15 px from the floor to the hair; every place is counted from the middle of the face, on the row of the eyes
WHO = {'h': ('mo_hair', 3.4), 'H': ('mo_hair', 5.0), 's': ('mo_skinlight', 6.2), 'n': ('mo_skinlight', 5.4), 'm': ('mo_skinlight', 4.4), 'e': ('mo_hair', .4), 'E': ('mo_skinlight', 3.0), 'g': ('mo_steel', 4.4), 'G': ('mo_steel', 5.6), 'D': ('mo_steel', 3.4),
       'z': ('mo_cloth_teal', 3.4), 'Z': ('mo_cloth_teal', 4.8), 'y': ('mo_cloth_teal', 1.8), 'W': ('mo_fencewhite', 7.0)}
FACE = {'tired': ['hHhhHhh', 'hssssss', 'sessess', 'ssnssss', 'ssmmsss', '.sssss.'],
        'shut': ['hHhhHhh', 'hssssss', 'EEssEEs', 'ssnssss', 'ssmmsss', '.sssss.'],
        'half': ['hHhhHhh', 'hssssss', 'sEssEss', 'ssnssss', 'ssmmsss', '.sssss.'],
        'wide': ['EEsEEss', 'sessess', 'sssssss', 'ssnssss', 'sssEsss', '.sssss.'],
        'peek': ['hHhhHhh', 'hssssss', 'sessEEs', 'ssnssss', 'ssmmsss', '.sssss.'],
        'sleep': ['hHhhHhh', 'hsshhhh', 'sEEssss', 'ssssEEs', 'ssnssss', '.smmss.']}
HAIR = ['..h.hh...', '.hhhhhhh.', 'hhHhhhhhh']
BONE = 4.2
ARMS = []


def joint(a, c, side):
    """The elbow between shoulder a and wrist c for two bones of one length, on the given side (-1 left, 1 right)."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = float(np.hypot(dx, dy))
    if d > 2 * BONE + 1e-6:
        raise ValueError(f'the hand at {c} is out of reach of {a}: {d:.2f} px for two bones of {BONE}')
    h = float(np.sqrt(max(0, BONE ** 2 - d * d / 4)))
    n = (-dy / (d or 1), dx / (d or 1))
    if n[0] * side < 0:
        n = (-n[0], -n[1])
    return (a[0] + c[0]) / 2 + n[0] * h, (a[1] + c[1]) / 2 + n[1] * h


# the pillow: one fat rectangle of one colour, bent over crown and ears while it is held, its last row counted from the eyes
CASE = {'c': ('mo_shirtblue', 4.4), 'l': ('mo_shirtblue', 7.6), 'm': ('mo_shirtblue', 6.2), 'd': ('mo_shirtblue', 5.0)}
BENT = {'up': (['.....lllllllll.....', 'cmlllllllllllllllmc', '.mmlllllllllllllmm.', '.mmmmmmmmmmmmmmmmm.', '.mmmmd.......dmmmm.', '.mmmmd.......dmmmm.', '.mmmmd.......dmmmm.', 'cdddd.........ddddc'], 1),
        'loose': (['.....lllllllll.....', 'cmlllllllllllllllmc', '.mmlllllllllllllmm.', '.mmmmmmmmmmmmmmmmm.', '.mmmdd.......ddmmm.', '.mmmd.........dmmm.', '.mmd...........dmm.', 'cddd...........dddc'], 1),
        'press': (['...lllllllllllll...', 'cmlllllllllllllllmc', '.mmmmmmmmmmmmmmmmm.', '.mmmmd.......dmmmm.', '.mmmmd.......dmmmm.', '.mmmmd.......dmmmm.', '.mmmmd.......dmmmm.', 'cdddd.........ddddc'], 2)}      # squeezed: its belly a row flatter, its ends a row lower
#        lying free: its middle, half its length and width, and the lean of its long side in degrees
FREE = {'slip': (4.9, -2.4, 6.4, 3.5, 48), 'hug': (6.9, 1.4, 6.0, 3.5, 72)}
#        wrists of the arm on our left and on our right, and the side of each elbow
HANDS = {'press': ((-7.6, 2.4, -1), (7.6, 2.4, 1)), 'up': ((-7.6, 1.4, -1), (7.6, 1.4, 1)), 'loose': ((-8.0, 1.4, -1), (8.0, 1.4, 1)), 'slip': ((2.6, 6.4, -1), (8.2, 2.4, 1)), 'hug': ((4.4, 5.8, -1), (7.6, 2.8, 1))}


def pillow(S, state, cx, cy):
    if state in BENT:
        rows, foot = BENT[state]
        S.sprite(rows, cx - 9, cy + foot, CASE)
        return
    x, y, a, b, lean = FREE[state]
    c, s = np.cos(np.radians(lean)), np.sin(np.radians(lean))
    u, v = ((XX - cx - x) * c + (YY - cy - y) * s) / a, ((YY - cy - y) * c - (XX - cx - x) * s) / b
    on = (np.abs(u) <= np.minimum(1.01, .92 + .12 * v * v)) & (np.abs(v) <= np.minimum(1.01, .88 + .15 * u * u))    # its sides drawn in a little, so that the four corners stand out
    S.put(on, 'mo_shirtblue', 6.2)
    S.put(on & (v < -.15), 'mo_shirtblue', 7.6)
    S.put(on & ~(shifted(on, 1, 0) & shifted(on, -1, 0) & shifted(on, 0, 1) & shifted(on, 0, -1)), 'mo_shirtblue', 4.4)


def camper(T, art, state, face, dx=0, dy=0):
    base = PLAN[art]['base']
    cx, ey = CX, base - 11
    up = state == 'press'                                                      # the shoulders come up when the pillow is pressed down
    T.sprite(['..ggggg..', '.gggGggg.', 'ggggGgggg', 'gggGggggg', 'ggggggggg', '.ggggggg.'], cx - 4, base - 2 - up, WHO)
    T.sprite(HAIR, cx - 4 + dx + (face == 'sleep'), ey - 3 + dy, WHO)
    for i in (-4, 4):
        if state not in ('up', 'press') and not (state == 'slip' and i == 4):
            T.dot(cx + i + dx, ey + dy, *WHO['n'])
    if state == 'hug':
        pillow(T, state, cx, ey)
        for x, y in ((4, -1), (5, 0), (5, 1), (4, 2)):                         # the dent that the cheek makes
            T.dot(cx + x, ey + y, *CASE['d'])
    T.sprite(FACE[face], cx - 3 + dx, ey + 3 + dy, WHO)
    if state != 'hug':
        pillow(T, state, cx, ey)
    for side, (hx, hy, bend) in list(zip((-1, 1), HANDS[state]))[::-1 if state == 'hug' else 1]:      # hugging, the hand under the pillow's corner lies in front
        a = (cx + 3.6 * side, ey + 5.2 - up)
        c = (cx + hx, ey + hy)
        e = joint(a, c, bend)
        ARMS.append(('left' if side < 0 else 'right', state, a, e, c))
        T.put(along(a, e, .8), *WHO['D' if side > 0 else 'g'])
        T.put(along(e, c, .75), *WHO['g' if side > 0 else 'G'])
        x, y = int(round(c[0])), int(round(c[1]))
        o = -1 if hx > 0 else 1                                                # the hand lies over the pillow, toward its middle
        for i, j in ((0, 0), (0, -1), (o, -1), (o, 0)):
            T.dot(x + i, y + j, *WHO['s'])
    T.sprite(['..zzzzzzzzz..', '.zZZZZZZZZZz.', 'zZZZZZzZZZZZz', 'zZZZZZzZZZZzy', 'yzzzzzzzzzzyy'], cx - 6, base, WHO)      # the sleeping bag


# ---- the bird, near to us and so far larger than the scale of the tent: 25 px, facing the tent
COAT = {'k': ('mo_nightjar', 1.0), 'd': ('mo_nightjar', 2.4), 'm': ('mo_nightjar', 3.8), 'g': ('mo_nightjar', 5.2), 'l': ('mo_nightjar', 7.0), 'w': ('mo_nightjar', 8.4), 'W': ('mo_nightjar', 9.6), 'R': ('mo_lampamber', 5.6), 'e': ('mo_nightjar', 0), 'o': ('mo_moonwood', 9.6)}
BIRDS = {'still': ['................lllll....', '..............llkkkkgg...', '.............lgmmmmmmgg..', '...........llgmmmmggggmg.', '.........llgmgmmmgeeogmg.', '.......llllgmdgmmgeeegmkk', '.....lggggllgmdgmmeeegdk.', '...lgmmdkmgllgmmdddddddg.', '..ldkkdmmdkkmlgwwwmmmmg..', '.lmdkddkkmddkdmmwwwwww...', 'WWddmmdkddmkkddmdmmmm....', '.WWW.....ddmdmdmdmdm.....', '.............ddddd.......'],
         'call': ['................lllll....', '..............llkkkkgg...', '.............lgmmmmmmgg..', '............lgmmmmggggmg.', '...........lmgmmmgeeogmg.', '.........llgmdgmmgeeegmkk', '.......llllggmdgmmeeegdRk', '.....lgggglllgmmdddddddg.', '...lgmmdkmgllglggggggggl.', '..ldkkdmmdkkmlgwwwwwwwww.', '.lmdkddkkmddkdmWWWWWWWWW.', 'WWddmmdkddmkkddWWWWWWWw..', '.WWW.....ddmdmdmwwwww....', '.............ddddd.......']}


def bird(T, art, pose):
    T.sprite(BIRDS[pose], 0, PLAN[art]['post'] - 1, COAT)


def post(T, art):
    top = PLAN[art]['post']
    for k in range(9):                                                         # a broken rail, sunk to the ground behind
        T.put((XX == 8 - k) & (np.abs(YY - (top + 6 + .75 * k)) <= 1.4), 'mo_elmbark', whole(np.where(YY < top + 5.4 + .75 * k, 5.6, 3.0), 2))
    on = (XX >= 8) & (XX <= 17) & (YY >= top)
    s = np.interp(XX, (8, 9, 13, 17), (6.4, 5.2, 4.0, 2.4)) + 1.0 * (vn(XX * 1.7, YY / 7.0, 1.0, 23) - .5)
    T.put(on, 'mo_elmbark', whole(s, 2))
    T.put(on & (YY == top), 'mo_elmbark', whole(np.interp(XX, (8, 17), (7.4, 5.4)), 2))


#        first pose: pillow, face, how far the head has sunk (columns, rows)
CAMPER = {0: ('press', 'shut', 0, 0), 2: ('up', 'tired', 0, 0), 3: ('press', 'shut', 0, 0), 5: ('up', 'tired', 0, 0), 6: ('press', 'shut', 0, 0), 8: ('up', 'tired', 0, 0), 11: ('loose', 'tired', 0, 0), 13: ('slip', 'tired', 0, 0),
          14: ('hug', 'half', 0, 0), 16: ('hug', 'sleep', 0, 1), 22: ('hug', 'peek', 0, 0), 23: ('hug', 'wide', -1, 0), 29: ('slip', 'shut', 0, 0), 30: ('loose', 'shut', 0, 0), 31: ('up', 'tired', 0, 0)}
BIRD = {0: 'call', 2: 'still', 3: 'call', 5: 'still', 6: 'call', 8: 'still', 28: 'call', 30: 'still'}


def scene(p, art):
    p %= BEATS
    T = Tones()
    wood(T, art)
    ground(T, art)
    spill(T, art)
    tent(T, art)
    lantern(T, art)
    camper(T, art, *at_pose(CAMPER, p))
    post(T, art)
    bird(T, art, at_pose(BIRD, p))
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the whip-poor-will')


if __name__ == '__main__':
    skies = {'moonlit wood': [(y, pk.shade('mo_moonwood', s)) for y, s in ((0, .4), (12, 1.2), (25, 2.6))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
