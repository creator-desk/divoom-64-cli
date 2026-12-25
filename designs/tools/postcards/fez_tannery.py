"""fez-tannery: visitors with mint at their noses above the old tanneries of Fez, and one small nose without; the held week of the Morocco series, 12 May 2029, on a 64x64 LED panel.

The picture. We stand behind four visitors on a shaded terrace and look down into the yard: one mass of pale stone with round vats let into it, unlike in size, red, yellow, brown and white, one of them empty. Beyond it flat-roofed houses, some in the sun and some in shade, with hides drying on the roofs and over their edges, and somebody up there who smooths one out. The visitors: a woman with short black curls and a yellow top, a man with grey hair and a light-blue shirt, a child with dark curls and an orange jumper, a woman with a teal headscarf and a white blouse.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). A worker in a blue shirt, with a sprig of mint behind one ear, lets a pale hide down into the red vat and lifts it out red. The mint leaves up on the terrace stir, and from left to right one visitor after another puts the sprig to the nose, shuts the eyes and leans back a little. The child has none, and pinches. The worker looks up at the terrace with a hand over the eyes, takes the sprig from behind the ear and throws it; the child reaches, stands on tiptoe and has it. Four green noses in a row: that is frame 0.

How the loop closes. The air clears. The child throws the sprig back, the others lower theirs one after another, the worker catches it and puts it behind the ear again. The red hide has not vanished either: a second worker came along the rim with a pale one over the arm, laid it down by the red vat, took the red one and walked back out of the picture with it. The pale one is picked up, the second worker comes in with another, and it begins again.

The face. The light text pair stands on the wall of a tall house in shade, with one small window and two hides on a rail beside the text, all of it still. Yard, workers and visitors are the same pixels as on the art version, which shows the farther vats and the roofs in place of the wall.

Facts, each from a page that was read. Barceló's guide to Fez: visitors look down from the roof terraces of the shops round the yard, sellers hand them a sprig of mint at the entrance, the white vats come first and the brown ones after them, and leather is hung round the tannery to dry in the sun. Le360: hides lie in lime and pigeon droppings for up to two weeks, are stirred, taken out of the dye and laid out in the areas round the tannery; red comes from roses, brown from cedar wood, yellow from saffron. Slate with Atlas Obscura: skins hang from rails on the balconies to dry, visitors get a small sprig of mint to hold under the nose, and poppies, saffron, henna and pomegranate are among the dyes. Qantara: hides dry in the open air and on the walls of the houses. Hespéris-Tamuda (2024), on the tanners of Marrakech: liming in rectangular vats, tanning in round ones, and skins laid on the flat surfaces between the vats.

Sizes. No page read gives a measure for the vats of Fez. The fifteen round tanning pits of the Roman tannery in Pompeii are given, on the site Pompeii in Pictures, as 1.25 to 1.6 m across and 1.4 to 1.5 m deep. At 6.5 px to the metre, where a worker is 11 px high, the front vats of 12 to 17 px are 1.9 to 2.6 m, larger than life by a third to two thirds, so that the dye is seen as a pool; those behind are 9 to 14 px. The hides are 4 by 5 px, 60 by 75 cm, a goat's. Visitors are at 40 px to the metre, a head of 9 to 10 px. A sprig is 5 by 7 px, 12 by 17 cm; in the worker's hand and in the air it is 3 by 4 px, about four times too large, or nobody would see it fly.

Where it departs from them. A hide stays in the dye for days, here for a second. The pages show workers with bare feet; these wear rubber boots. The throw is ours.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'fez-tannery'
FRAMES, SPEED = 48, 200
META = {"title": "The Colour Pits", "category": "creative",
        "description": "A terrace above the old tanneries of Fez, in the forenoon. Far below, somebody lifts a hide out of the red vat, and up here one nose after another goes into a sprig of mint. The smallest visitor has none and pinches. The worker looks up, takes the sprig from behind an ear, and throws. "
                       "#morocco #fez #mint #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'ma_donkeygrey': pk.make_ramp(['#181A28', '#3A3C4E', '#6A6A78', '#9C9A9E', '#D0CAC2', '#F8F2E6']),
    'ma_jutesack': pk.make_ramp(['#3E2C3A', '#745648', '#B08E68', '#DABE90', '#F4E2BC', '#FFF8E2']),
    'ma_mosswool': pk.make_ramp(['#1C2A20', '#3A4E30', '#607A42', '#92A45E', '#C8CE96', '#F2F0D4']),
    'ma_skinolive': pk.make_ramp(['#3A2430', '#80543E', '#C48E64', '#EABE8E', '#FBDDB6', '#FFF4E0']),
    'ma_skinwheat': pk.make_ramp(['#321E28', '#6C4430', '#AC7648', '#D8A470', '#F2CC9C', '#FFEED4']),
    'ma_skinchestnut': pk.make_ramp(['#241620', '#503226', '#855836', '#B4855A', '#DCB488', '#FAE2C2']),
    'ma_skincoffee': pk.make_ramp(['#1A1018', '#3A241E', '#64422C', '#94694A', '#C89C76', '#F2D6B4']),
    'ma_lateshade': pk.make_ramp(['#1E1C3E', '#3C345E', '#6A5076', '#A07C8A', '#D6B09E', '#FAE4C8']),
    'ma_mintsprig': pk.make_ramp(['#0C3A30', '#18684A', '#3A9C64', '#80C88C', '#C4E8BC', '#F4FEEC']),
    'ma_boatblue': pk.make_ramp(['#0A1E5C', '#1440A0', '#2470D8', '#62A6F0', '#B0D6FA', '#F2FAFE']),
    'ma_seawall': pk.make_ramp(['#54443E', '#8E7050', '#C4A070', '#E4C898', '#F8E8C6', '#FFFCEE']),
    'ma_limewhite': pk.make_ramp(['#5A6E90', '#90A2B8', '#C4CED4', '#E6E8E0', '#F8F6EA', '#FFFFFA']),
    'ma_oilskin': pk.make_ramp(['#5A1C14', '#A63C10', '#E86818', '#FC9A44', '#FFCE92', '#FFF4E2']),
    'ma_fossilpale': pk.make_ramp(['#544840', '#8C7A66', '#C2AE8E', '#E4D6B6', '#F8F0DA', '#FFFEF6']),
    'ma_tannerystone': pk.make_ramp(['#443C4A', '#746664', '#A8947E', '#D4C0A0', '#F2E4C8', '#FFFBF0']),
    'ma_vatred': pk.make_ramp(['#3C0C1C', '#7A1A22', '#B83428', '#E2624A', '#F8A48A', '#FFE4D6']),
    'ma_vatsaffron': pk.make_ramp(['#5C3408', '#A06808', '#DCA010', '#F8CC3C', '#FFE88C', '#FFFCE0']),
    'ma_vatbark': pk.make_ramp(['#241410', '#4C2C1C', '#7E4E2E', '#B07C50', '#DCB088', '#F8E4CA']),
    'ma_atlasnoon': pk.make_ramp(['#10347C', '#2058A6', '#4C8ECC', '#90C0E2', '#D0E4EA', '#FAFCF6']),
    'ma_shirtblue': pk.make_ramp(['#1C2C5C', '#38609C', '#6C9CD0', '#A6CAE8', '#D8EAF2', '#FAFEFC']),
    # ---- carried over through North Carolina's opener from earlier series, colours unchanged
    'ma_darkwood': pk.make_ramp(['#1A1426', '#3A2A32', '#66483C', '#967050', '#C8A074', '#F0D6A8']),
    'ma_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'ma_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'ma_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'ma_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'ma_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'ma_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
})
# drawn in quarter steps
FINE = ('ma_lateshade', 'ma_tannerystone', 'ma_atlasnoon',)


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

    def sprite(self, rows, x0, foot, legend):
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}. Returns its mask."""
        on = np.zeros((N, N), bool)
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch in legend:
                    x, y = int(round(x0 + i)), int(round(foot - len(rows) + 1 + j))
                    self.dot(x, y, legend[ch][0], legend[ch][1])
                    if 0 <= x < N and 0 <= y < N:
                        on[y, x] = True
        return on

    def lay(self, im):
        """Colour it over im."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]

    def copy(self):
        out = Tones()
        out.step, out.name, out.names = self.step.copy(), self.name.copy(), list(self.names)
        return out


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


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


def along(a, b, r):
    """The pixels within r of the line from a to b."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = np.clip(((XX - a[0]) * dx + (YY - a[1]) * dy) / (dx * dx + dy * dy or 1), 0, 1)
    return np.hypot(XX - a[0] - t * dx, YY - a[1] - t * dy) <= r


# ---- the yard: one mass of pale stone with round vats let into it. Rows 27 to 43 are the same in both versions; the art version shows more of the yard behind
STONE, SHADE = 'ma_tannerystone', 'ma_lateshade'
RED, YELLOW, BROWN, WHITE = ('ma_vatred', 4.6), ('ma_vatsaffron', 4.6), ('ma_vatbark', 3.6), ('ma_limewhite', 5.4)
#        middle, row, half width, half height, what is in it (None: empty)
VATS = ((2.5, 31.0, 6.6, 2.9, WHITE), (20.5, 30.5, 6.4, 2.3, BROWN), (35.5, 30.5, 4.6, 1.9, None), (59.0, 30.5, 7.0, 2.3, YELLOW),
        (12.5, 40.0, 8.6, 3.3, YELLOW), (31.0, 40.0, 6.2, 3.3, WHITE), (56.0, 39.0, 8.0, 3.7, RED))
FAR = ((8.0, 24.0, 5.2, 1.8, RED), (24.0, 23.5, 4.6, 1.5, YELLOW), (38.0, 24.5, 5.4, 1.6, BROWN), (52.0, 23.5, 4.4, 1.5, WHITE), (64.0, 24.5, 4.0, 1.6, BROWN))


def oval(cx, cy, rx, ry):
    return ((XX + .5 - cx) / rx) ** 2 + ((YY + .5 - cy) / ry) ** 2 <= 1


def vat(T, cx, cy, rx, ry, dye):
    """A round vat seen from above and in front: a worn lip, the far wall inside in shade, then the liquid with one soft sheen."""
    hole = oval(cx, cy, rx, ry)
    wide = 1.5 if ry > 2.4 else 1.2
    lip = oval(cx, cy, rx + wide, ry + wide * .72)
    worn = vn(XX / 2.0, YY / 1.3, 1.0, int(cx * 7))
    T.put(lip, STONE, whole(6.6 - 1.2 * (worn > .72), 4))
    T.put(shifted(lip, 0, 1) & ~lip & (YY > cy), STONE, 3.2)
    T.put(hole, STONE, 2.2)
    if dye is None:
        T.put(hole & shifted(hole, 0, 2), STONE, 3.4)
        return
    name, step = dye
    deep = 2 if ry > 3 else 1
    wet = hole & shifted(hole, 0, deep)
    T.put(wet, name, step)
    T.put(wet & ~shifted(hole, 0, deep + 1), name, step - 1.2)
    y = np.floor(cy + .4) + (ry > 3)
    T.put(wet & (YY == y) & (XX > cx - rx * .62) & (XX < cx - rx * .1), name, step + 1.4)
    if ry > 3:
        T.put(wet & (YY == y + 1) & (XX > cx - rx * .4) & (XX < cx + rx * .25), name, step + .8)


HIDES = {'y': ('ma_vatsaffron', 4.4), 'r': ('ma_vatred', 5.6), 'b': ('ma_vatbark', 4.4), 'p': ('ma_fossilpale', 6.4), 't': ('ma_vatbark', 6.2)}


def laid(T, x, y, w, colour, h=2):
    """A hide laid out flat on a roof: soft corners, a shaded near edge."""
    n, s = HIDES[colour]
    T.put(box(x, y, x + w - 1, y + h - 1), n, s)
    T.put(box(x, y + h - 1, x + w - 1, y + h - 1), n, s - 1.0)
    if h > 3:                                                                 # over the edge of the roof
        T.put(box(x, y + 3, x + w - 1, y + h - 1), n, s - 1.2)


def house(T, x0, x1, roof, deep, foot, lit, hides=(), window=()):
    """A flat-roofed house from above and in front: its roof, deep rows of it, then the front wall down to row foot."""
    n, a, b = (('ma_seawall', 4.6, 3.2) if lit else (SHADE, 5.0, 3.6))
    T.put(box(x0, roof, x1, foot), n, whole(b - .03 * (YY - roof) + .5 * (vn(XX / 3.0, YY / 2.0, 1.0, x0 + 50) - .5), 4))
    T.put(box(x0, roof, x1, roof + deep - 1), n, a)
    T.put(box(x0, roof + deep, x1, roof + deep), n, a + 1.4)
    T.put(box(x1, roof + deep + 1, x1, foot), n, b - 1.2)
    for x, dy, w, c, h in hides:
        laid(T, x, roof + dy, w, c, h)
    for x, y in window:
        T.put(box(x, y, x, y + 1), SHADE, 1.2)


def ground(T, art):
    T.put(YY >= 0, 'ma_atlasnoon', whole(3.0 + .08 * YY, 4))
    if art:
        house(T, 0, 13, 5, 4, 20, True, ((0, 1, 4, 'y', 2), (5, 1, 4, 'b', 6), (10, 1, 3, 'r', 2)), ((3, 13),))
        house(T, 41, 63, 3, 4, 20, True, ((42, 1, 4, 'b', 2), (48, 1, 4, 'y', 7)), ((45, 11), (58, 13)))
        house(T, 12, 28, 2, 4, 20, False, ((14, 1, 5, 'p', 6), (20, 1, 4, 't', 2), (25, 1, 3, 'y', 2)), ((16, 11), (24, 12)))
        house(T, 27, 42, 8, 5, 20, True, ((28, 1, 5, 'r', 2), (34, 1, 3, 'y', 2), (38, 1, 4, 't', 7)), ((32, 16),))
        house(T, 50, 63, 10, 5, 20, False, ((59, 3, 5, 'r', 2),), ((54, 18),))
        yard = YY >= 20
    else:
        house(T, 0, 10, 15, 5, 27, True, ((0, 1, 3, 'r', 2), (4, 1, 4, 'b', 7)), ((1, 23),))
        house(T, 53, 63, 17, 6, 27, True, ((61, 4, 3, 'r', 2),))
        T.put(box(9, 0, 53, 27), SHADE, whole(np.interp(YY, (0, 12, 25, 27), (.4, 1.0, 2.2, 2.6)), 4))
        T.put(box(53, 0, 53, 27), 'ma_seawall', 3.4)                          # the corner of the house, just in the sun
        T.put(box(12, 3, 15, 3), SHADE, 3.4)                                  # one small window, and a rail with hides hung out to dry
        T.put(box(12, 4, 15, 8), SHADE, 0)
        T.put(box(11, 9, 16, 9), SHADE, 3.0)
        T.put(box(47, 17, 53, 17), 'ma_darkwood', 4.0)
        for x, w, h, c in ((47, 3, 6, 'y'), (51, 2, 5, 'p')):
            T.put(box(x, 17, x + w - 1, 17 + h), HIDES[c][0], HIDES[c][1] - 1.6)
            T.put(box(x, 17, x + w - 1, 17), HIDES[c][0], HIDES[c][1] - .4)
        yard = YY >= 27
    T.put(yard, STONE, whole(4.1 + .7 * (vn(XX / 3.5, YY / 1.6, 1.0, 4) - .5), 4))
    T.put(yard & ~shifted(yard, 0, 1), STONE, 2.6)
    for v in (FAR if art else ()) + VATS:
        vat(T, *v)
    # our own terrace: its shaded side of the yard, then the plain top of the parapet
    T.put(YY >= 44, SHADE, whole(3.0 - .02 * (YY - 44), 4))
    T.put(YY == 44, SHADE, 5.0)
    T.put(YY >= 61, SHADE, 4.25)
    T.put(YY == 61, SHADE, 5.5)


# ---- the visitors. s skin, n nose, m mouth, q ear, e eye, r hair, R lit hair, c cloth, d its shade, a its light
def ink(ramp, skin, hair, h, cloth, step):
    return dict(s=(ramp, skin), n=(ramp, skin + .5), m=(ramp, skin - .7), q=(ramp, skin - .6), e=('ma_hair', 0), r=(hair, h), R=(hair, h + 1.4), f=(hair, h - 1.6), c=(cloth, step), d=(cloth, step - 1.4), a=(cloth, step + 1.6))


WHO = {'ann': ink('ma_skincoffee', 5.4, 'ma_hair', 1.0, 'ma_cloth_yellow', 4.6),
       'ben': ink('ma_skinolive', 5.4, 'ma_donkeygrey', 7.0, 'ma_shirtblue', 4.4),
       'kid': ink('ma_skinchestnut', 5.6, 'ma_hair', .6, 'ma_oilskin', 4.0),
       'cat': ink('ma_skinwheat', 5.8, 'ma_cloth_teal', 5.0, 'ma_cloth_white', 6.6)}
HEAD = {'ann': ['..rRrrr...',
                '.rrrrRrrr.',
                'rRrrrrrss.',
                'rrrRrssss.',
                'rrrrssses.',
                'rrrqsssssn',
                '.rrssssss.',
                '..rsssmms.',
                '...ssssss.',
                '...sssss..'],
        'ben': ['...rrrrr..',
                '..rRRrrrr.',
                '.rRrrrsss.',
                '.rrrrssss.',
                '.rrrssses.',
                '.rrqsssssn',
                '..rssssss.',
                '...sssmms.',
                '...ssssss.',
                '...sssss..'],
        'cat': ['...rrrrr..',
                '..rrrrrrR.',
                '.rrrrrrRss',
                '.rrrrrRsss',
                '.rrrrrRses',
                '.rrrrrRsssn',
                '.rrrrrRsss',
                '..rrrrRmms',
                '..rrrrrRss',
                '.rrrrrrrR.',
                'rrrrffrRr.',
                'rrffrrrf..'],
        'kid': ['..rRrrR..',
                '.rrrrrrr.',
                'rRrrrrss.',
                'rrrrsses.',
                'rrrqssssn',
                '.rrsssss.',
                '..rssmms.',
                '...sssss.']}
#      column of the head, its first row, which way they look, column of the shoulder from the head's, bone of both arms
PLACE = {'ann': (0, 46, 1), 'ben': (16, 45, 1), 'kid': (32, 50, 1), 'cat': (63, 45, -1)}
BONE = {'ann': 5.2, 'ben': 5.2, 'kid': 4.6, 'cat': 5.2}
ARMS = []


def joint(who, a, c, side):
    """The elbow between shoulder a and wrist c, two bones of one length. side: 1 has it to the right of the way from a to c, -1 to the left."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d, bone = float(np.hypot(dx, dy)), BONE[who]
    if d > 2 * bone:
        raise ValueError(f'{who}: the wrist at {c} is out of reach of {a}: {d:.2f} px for two bones of {bone}')
    h = float(np.sqrt(bone ** 2 - d * d / 4)) * side
    b = (a[0] + c[0]) / 2 - dy / (d or 1) * h, (a[1] + c[1]) / 2 + dx / (d or 1) * h
    ARMS.append((who, a, b, c))
    return b


# one stem to the top and leaves on either side of it, never two sides on one row. fly1 to fly3: the same twig turning over in the air
SPRIG = {'big': ['...L.',
                 'L.d..',
                 '.Ld..',
                 '..dLL',
                 'lld..',
                 '..dl.',
                 '..d..'],
         'stir': ['.L...',
                  '..d.L',
                  '..dL.',
                  'LLd..',
                  '..dll',
                  '.ld..',
                  '..d..'],
         'fly1': ['..L',
                  'Ld.',
                  '.dL',
                  'd..'],
         'fly2': ['d.L.',
                  '.dd.',
                  '.L.L'],
         'fly3': ['..d',
                  'Ld.',
                  '.dL',
                  'L..']}
MINT = dict(L=('ma_mintsprig', 5.8), l=('ma_mintsprig', 4.4), d=('ma_mintsprig', 3.4))
DARK = dict(L=('ma_mintsprig', 3.6), d=('ma_mintsprig', 1.4))                 # before pale stone and yellow dye


def sprig(T, how, x, y, face=1):
    """A sprig of mint, its last row on row y, the foot of its stem at column x; in the air x is its first column."""
    rows = SPRIG[how]
    fly = how in ('fly2', 'fly3')
    rows = [r if face > 0 else r[::-1] for r in rows]
    T.sprite(rows, x - (0 if fly else rows[-1].index('d')), y, DARK if how.startswith('fly') else MINT)


def visitor(T, who, p):
    x0, top, face = PLACE[who]
    C, small = WHO[who], who == 'kid'
    how, held = at_pose(DO[who], p)
    back, nod = int(how == 'up'), int(how == 'pinch')                          # back from the smell, or down to the hand
    top -= how == 'catch'
    X = lambda i: x0 + face * i                                               # columns are counted from the back of the head
    H = HEAD[who]
    neck = top + (8 if small else 10)
    # shoulders and back, cut by the edge of the picture
    for j in range(64 - neck):
        a, b = ((2, 8), (1, 9), (0, 9))[min(j, 2)] if not small else ((1, 6), (0, 7), (0, 7))[min(j, 2)]
        for i in range(a, b + 1):
            T.dot(X(i), neck + j, *C['d' if i <= a + 1 else 'c'])
    for j, row in enumerate(H):
        for i, ch in enumerate(row):
            if ch in C:
                n = C[ch] if not (ch == 'e' and how in ('up', 'pinch')) else (C['s'][0], C['s'][1] - 2.4)
                T.dot(X(i - back - (held == 'stir' and j == 0 and who != 'cat')), top + nod + j, *n)
    s = (5.0, neck + 2.4) if not small else (4.6 + 1.8 * nod, neck + 1.6)
    nose = top + (5 if not small else 4)
    hand, side = {'down': ((10.6, 61.4), 1), 'up': (({'kid': 9.2, 'cat': 10.4}.get(who, 9.4), nose + 4.4), 1), 'pinch': ((9.2, nose + 3.2), 1), 'rest': ((8.6, 62.0), 1), 'ready': ((10.8, top + 3.6), 1),
                  'catch': ((10.8, top + 4.4), 1), 'fling': ((10.8, top + 4.4), 1)}[how]
    b = joint(who, s, hand, side)
    upper, fore = along((X(s[0]), s[1]), (X(b[0]), b[1]), 1.3), along((X(b[0]), b[1]), (X(hand[0]), hand[1]), .8 if nod else 1.1)
    arm = upper | fore
    T.put((shifted(arm, 0, 1) | shifted(arm, -face, 0)) & ~arm & (T.name == T.index(C['c'][0])), *C['d'])
    T.put(upper, *C['a'])
    T.put(fore, *C['a'])
    hx, hy = X(round(hand[0])), int(round(hand[1]))
    if held:
        sprig(T, held, hx + face * (2 if how == 'up' and not small else 1), hy - 2, face)
    fist = ['ss.', 'sss', 'sss'] if not small else ['ss', 'ss']
    if nod:                                                                   # finger and thumb closed on the tip of the nose
        T.dot(X(9), nose + 1, C['s'][0], C['s'][1] + 1.0)
        T.dot(X(8), nose + 2, C['s'][0], C['s'][1])
        return
    if how in ('ready', 'catch') and not held:
        fist = ['s.s', 'sss', '.s.']
    for j, row in enumerate(fist):
        for i, ch in enumerate(row):
            if ch == 's':
                T.dot(hx + face * i, hy - 1 + j, C['s'][0], C['s'][1])


# ---- the workers, 9 to 11 px tall. Their arms have two bones of one length as well
CREW = {'dyer': dict(r=('ma_hair', .6), s=('ma_skinchestnut', 4.6), c=('ma_boatblue', 3.6), d=('ma_boatblue', 2.4), t=('ma_denim', 2.6), k=('ma_hair', 1.0)),
        'mate': dict(r=('ma_hair', 1.0), s=('ma_skincoffee', 4.4), c=('ma_cloth_plum', 4.0), d=('ma_cloth_plum', 2.8), t=('ma_jutesack', 2.0), k=('ma_hair', 1.0)),
        'roof': dict(r=('ma_donkeygrey', 7.0), s=('ma_skinwheat', 4.0), c=('ma_mosswool', 4.4), d=('ma_mosswool', 3.0), t=('ma_denim', 2.0), k=('ma_hair', 1.0))}
BONE.update(dyer=2.6, mate=2.2, roof=2.2)


def small_arm(T, who, a, c, side):
    b = joint(who, a, c, side)
    C = CREW[who]
    n = 12
    for k in range(n + 1):
        f = k / n
        T.dot(a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f, *C['d'])
    for k in range(1, n + 1):
        f = k / n
        T.dot(b[0] + (c[0] - b[0]) * f, b[1] + (c[1] - b[1]) * f, *C['s' if who == 'dyer' or f > .8 else 'd'])


def sheet(T, x, y, w, h, colour):
    """A hide held up or hung over an arm: a plain sheet with soft lower corners."""
    n, s = HIDES[colour]
    T.put(box(x, y, x + w - 1, y + h - 1), n, s)
    T.put(box(x + w - 1, y + 1, x + w - 1, y + h - 1), n, s - 1.2)
    T.dot(x, y + h - 1, n, s - 1.2)


DYER = {'side': ['.rrr', '.rss', '.sss', '.cc.', 'ccc.', 'ccc.', 'ccc.', 'ttt.', 't.t.', 'k.k.', 'kkkk'],
        'bow': ['...rrr', '...rss', '...sss', '..ccc.', '.cccc.', 'cccc..', 'ttt...', 't.t...', 'k.k...', 'kkkk..'],
        'front': ['.rrr.', '.sss.', '.sss.', '.ccc.', 'ccccc', '.ccc.', '.ccc.', '.ttt.', '.t.t.', '.k.k.', '.k.k.']}
MATE = [['.rr.', '.ss.', '.cc.', 'cccc', '.cc.', '.tt.', '.tt.', '.ss.', '.kk.'], ['.rr.', '.ss.', '.cc.', 'cccc', '.cc.', '.tt.', '.tt.', 's..s', 'k..k']]


# ---- what happens
LAG = 21                                                                      # frame 0 shows all four with their noses in the mint
#       first pose: what the hand does, what is in it
DO = {'ann': {0: ('down', 'big'), 6: ('down', 'stir'), 7: ('up', 'big'), 26: ('down', 'big')},
      'ben': {0: ('down', 'big'), 6: ('down', 'stir'), 8: ('up', 'big'), 27: ('down', 'big')},
      'cat': {0: ('down', 'big'), 6: ('down', 'stir'), 9: ('up', 'big'), 28: ('down', 'big')},
      'kid': {0: ('rest', None), 10: ('pinch', None), 16: ('ready', None), 18: ('catch', 'big'), 19: ('up', 'big'), 25: ('fling', 'big'), 26: ('fling', None), 28: ('rest', None)}}
#       the sprig in the air: size, column, row
AIR = {15: ('fly1', 52, 31), 16: ('fly2', 51, 36), 17: ('fly3', 49, 43), 26: ('fly3', 49, 43), 27: ('fly2', 51, 36)}
#       the dyer: body, first column, hands (near, far), the hide in them
FOOT = 41
ACT = {0: 'hold', 1: 'dip', 2: 'stir', 3: 'press', 4: 'stir', 5: 'lift', 6: 'red', 8: 'give', 9: 'wait', 10: 'look', 13: 'ear', 14: 'swing', 15: 'thrown', 16: 'wait', 17: 'look', 27: 'reach', 29: 'ear', 30: 'pick', 31: 'hold'}
MATE_AT = {**{q: 36 - 4 * (6 - q) for q in range(0, 7)}, 7: 36, 8: 36, **{9 + i: 36 - 4 * i for i in range(12)}, 21: None, 28: -4, 29: 0, 30: 4, 31: 8}


def crew(T, q):
    act = at_pose(ACT, q)
    x = at_pose(MATE_AT, q)
    if 7 <= q <= 29:                                                          # the next pale hide, laid down on the rim
        T.put(box(39, FOOT - 1, 42, FOOT), HIDES['p'][0], 7.0)
        T.put(box(39, FOOT, 42, FOOT), HIDES['p'][0], 5.0)
    if x is not None:
        red = 9 <= q <= 20
        face = -1 if red else 1
        T.sprite(MATE[0 if q in (6, 7, 8) else q % 2], x, 36, CREW['mate'])
        a = (x + 1.5 + .5 * face, 31.0)
        c = (x + 1.5 + face * 3.6, 32.0 if q not in (7, 8) else 33.0)
        small_arm(T, 'mate', a, c, face)
        if q not in (7, 8):
            sheet(T, x + (3 if face > 0 else -2), 32, 3, 4, 'r' if red else 'p')
    C = CREW['dyer']
    X = 44
    if act in ('dip', 'stir', 'press', 'pick'):
        rows = DYER['bow'] if act != 'pick' else [r[::-1] for r in DYER['bow']]
        T.sprite(rows, X if act != 'pick' else X - 3, FOOT, C)
        T.dot(X + 3 if act != 'pick' else X, FOOT - 8, *MINT['L'])
        if act == 'pick':
            sheet(T, X - 6, 38, 4, 4, 'p')
            small_arm(T, 'dyer', (X, 35), (X - 3.2, 38.4), 1)
            return
        hx, hy = {'dip': (X + 7.4, 37), 'stir': (X + 7, 38), 'press': (X + 7.4, 38.6)}[act]
        if act == 'dip':
            sheet(T, X + 6, 37, 4, 4, 'p')
        T.put(box(X + 5, 41, X + 10, 41), 'ma_vatred', 5.6 if act != 'press' else 6.4)
        small_arm(T, 'dyer', (X + 3.5, 35.6), (hx, hy), 1)
        return
    if act in ('hold', 'lift', 'red'):
        T.sprite(DYER['side'], X, FOOT, C)
        T.dot(X + 1, FOOT - 9, *MINT['L'])
        T.dot(X, FOOT - 9, *MINT['l'])
        y = 35 if act == 'lift' else 32
        sheet(T, X + 5, y, 4, 5, 'p' if act == 'hold' else 'r')
        small_arm(T, 'dyer', (X + 2, 35), (X + 5.4, y), 1)
        return
    if act == 'give':
        T.sprite([r[::-1] for r in DYER['side']], X - 1, FOOT, C)
        T.dot(X + 1, FOOT - 9, *MINT['L'])
        T.dot(X + 2, FOOT - 9, *MINT['l'])
        sheet(T, X - 5, 34, 3, 5, 'r')
        small_arm(T, 'dyer', (X, 35), (X - 3, 34), -1)
        return
    T.sprite(DYER['front'], X - 1, FOOT, C)
    if q < 13 or q >= 30:
        T.dot(X + 3, FOOT - 9, *MINT['L'])
        T.dot(X + 3, FOOT - 10, *MINT['l'])
    if act == 'look':                                                         # up at the terrace, one hand over the eyes
        T.put(box(X, FOOT - 8, X + 2, FOOT - 8), C['s'][0], C['s'][1] - .8)
        small_arm(T, 'dyer', (X - .2, 35.6), (X - .1, 32), -1)
        T.put(box(X, FOOT - 9, X + 1, FOOT - 9), C['s'][0], C['s'][1] + 1.2)
    else:
        small_arm(T, 'dyer', (X - .55, 33.55), (X - .55, 38.45), 1)
    c = {'ear': (X + 3.6, 32), 'swing': (X + 4.6, 30.6), 'thrown': (X + 6.6, 32.0), 'reach': (X + 4.6, 30.6)}.get(act)
    if c is None:                                                             # hanging close to the side
        small_arm(T, 'dyer', (X + 2.55, 33.55), (X + 2.55, 38.45), -1)
        return
    small_arm(T, 'dyer', (X + 3, 35), c, 1 if act == 'thrown' else -1)
    if act in ('ear', 'swing') or q == 28:
        high = act != 'ear'
        sprig(T, 'fly1', int(round(c[0])) + high, int(round(c[1])) - 1 + high)


ROOFER = {'up': ['.rr..', '.ss..', '.ccc.', '.cc..', '.cc..', '.tt..', '.tt..', '.ss..', '.kk..'],
          'bow': ['..rr', '..ss', '.ccc', 'ccc.', 'cc..', 'tt..', 'ss..', 'kk..']}


def roofer(T, q, art):
    """Somebody on a roof by the yard, who smooths out a hide and straightens up now and then."""
    y, x = (13, 55) if art else (21, 57)
    how = at_pose({0: 'bow', 3: 'up', 11: 'bow', 22: 'up', 24: 'bow'}, q)
    T.sprite(ROOFER[how], x, y, CREW['roof'])
    if how == 'up':
        small_arm(T, 'roof', (x + 2.4, y - 5.4), (x + 3.4, y - 7.4), -1)
    else:
        small_arm(T, 'roof', (x + 2.6, y - 4.6), (x + 4.4, y - 1.0), 1)


def scene(p, art):
    q = (p + LAG) % BEATS
    if art not in _STILL:
        _STILL[art] = Tones()
        ground(_STILL[art], art)
    T = _STILL[art].copy()
    roofer(T, q, art)
    crew(T, q)
    for who in ('ann', 'ben', 'cat', 'kid'):
        visitor(T, who, q)
    if q in AIR:
        how, x, y = AIR[q]
        sprig(T, how, x, y)
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


_STILL = {}
_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the colour pits')


if __name__ == '__main__':
    skies = {'the wall in shade': [(y, pk.shade('ma_lateshade', s)) for y, s in ((0, .4), (12, 1.0), (25, 2.2))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
