"""whitby-harbour: red pantile roofs climb from the harbour to the ruined abbey on the cliff at Whitby, lamps coming on at dusk, gulls after a returning coble; United Kingdom, on a 64x64 LED panel.

The picture. Seen from low over the water on the west side: the east cliff at dusk, its grass top level against a last band of apricot, its end falling steeply to the sea at the harbour's mouth. On the
top, plum against the light, the roofless ruin of the abbey: a tall gabled end wall with narrow windows open to the sky, and broken walls stepping down from it. Under it three terraces of small old
houses (two on the face) step down to a stone quay, each row's ridges standing before a dark yard; red pantile roofs of one pitch, brick stacks, walls of limewash, brick, sandstone and colour in blue
evening shade. Five lamps on the quay (four on the face) lie doubled in the water as broken level dashes. A coble, blue with a yellow top strake and a dark red foot, comes home with one at the tiller and
one coiling a line.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat: 32 poses). The coble crosses from the harbour's mouth and goes out past the near mole, where someone in red, lower than her rail, puts an arm
up as she comes; her wake throws the lamps' dashes about. Two gulls follow; one drops to the water, sits (poses 3-12) and goes up after her; both climb over the one on the mole. One or two more wheel over the sea all the while. Nine of the
lights go out and come on again one at a time, the lowest first (`LIGHTS`); the others stay lit, so the town is never dark. After a short quiet the boat comes in again from the left (pose 21) to frame 0.

The face. The clock and the date stand on plain slate and violet sky (uk_whitby_sky steps 0.9-3.0). The scene is set low, the cliff top on row 36, and the ruin lies along it: the gable in columns 54-62 with sky beyond it, the only thing to rise
over row 28, then the broken wall with three open arches, a gap and a stump.

The place. The abbey church's presbytery and north transept stand almost to their full height, with tiers of three lancets under a high gable; the nave is far more broken (English Heritage's description).
The old town's houses are packed at the foot of the slope and up it, under pantiles. The picture is an invented arrangement in that manner, not a survey. The parish church and its yard, which stand between
the town and the abbey, are left out. The end wall here has one tier of three lancets, the middle one taller. The glow is the evening's, warmer in the east than it would be.

The coble: clinker built, sharp and high in the bow with a deep forefoot, low and flat aft with a square stern. No name, no number, no mast.

Scale. Eye 5.5 m over the water; horizon on row 39 (art), 45 (face). Art: the coble 28 px for 8 m (3.5 px a metre), her crew drawn a fifth larger so that they read; the one on the mole 8 rows (4.7 px a
metre, nearer); the quay houses 1.25 px a metre, two storeys and a roof in 10-11 rows; the abbey 16 rows for its 30 m or so (about 0.5 px a metre); a gull's wings 1.3 m, 5 px, drawn 7. Face: the
coble 20 px, quay houses 8-9 rows, the abbey's gable 14 rows.

From the series' opener (cotswold_frost.py): the uk_* ramps, the light text pair, beat, vn, ease, whole, colours, Tones, box, shifted. Its own: three ramps, `house`, `town`, `bank`, `quay`, `water`,
`coble`, `wake`, `wheel`, `diver`, `moored`, `mole`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'whitby-harbour'
FRAMES, SPEED = 48, 200
META = {"title": "Whitby Harbour", "category": "creative",
        "description": "Dusk in Whitby: red pantile roofs climb from the harbour to the ruined abbey on the cliff, lamps come on one by one and gulls follow a coble home. "
                       "#whitby #yorkshire #pixelart"}
# the series' light text pair, for dusk, sunset and lamplight
TEXT_LIGHT = ('#FFF6EA', '#FFD482')

pk.register_ramps({
    'uk_moor': pk.make_ramp(['#22202E', '#443A46', '#6C5648', '#9A7848', '#CCA460', '#F2D89C']),
    'uk_sea': pk.make_ramp(['#101C34', '#203654', '#3A5674', '#627E94', '#9CB0B8', '#DCE0DA']),
    'uk_foam': pk.make_ramp(['#33486A', '#647E9C', '#98AEC0', '#C8D4D6', '#ECEAE0', '#FFFAEC']),
    'uk_granite': pk.make_ramp(['#22242E', '#444854', '#70727A', '#A09C98', '#CEC4B4', '#F4EAD6']),
    'uk_pantile': pk.make_ramp(['#2A1A2E', '#5A2C3A', '#94423A', '#C46444', '#E69260', '#FACC9C']),
    'uk_brick': pk.make_ramp(['#28182A', '#522A38', '#80423E', '#AC6450', '#D29272', '#F2C8A4']),
    'uk_twig': pk.make_ramp(['#1E1A2C', '#3A3244', '#5E5058', '#8A7468', '#BCA488', '#EEDCB8']),
    'uk_reed': pk.make_ramp(['#262436', '#4C4648', '#7C6A4C', '#AE9054', '#DCC07A', '#F8E8B8']),
    'uk_iron': pk.make_ramp(['#0A0C18', '#1A1E2E', '#303646', '#50545E', '#848078', '#C8B898']),
    'uk_white': pk.make_ramp(['#34405E', '#66769A', '#98A6BE', '#CACED2', '#EEE6D6', '#FFFAEA']),
    'uk_wood': pk.make_ramp(['#181420', '#342A34', '#584640', '#84684E', '#B69468', '#E8CE9C']),
    'uk_lamp': pk.make_ramp(['#3A2230', '#824630', '#CE7E30', '#FCB848', '#FFDE90', '#FFF8E0']),
    'uk_paint_red': pk.make_ramp(['#2A1230', '#661C34', '#A4302E', '#D25440', '#F08E68', '#FFCCA8']),
    'uk_paint_yellow': pk.make_ramp(['#3A3048', '#7A6048', '#BC9038', '#E8BC48', '#FADC84', '#FFF4C8']),
    'uk_paint_blue': pk.make_ramp(['#141E48', '#243E7A', '#3E68A8', '#6E98C4', '#AACADC', '#E8F0EA']),
    'uk_paint_green': pk.make_ramp(['#10242E', '#1E4844', '#357058', '#669A70', '#A6C69A', '#E4EECC']),
    'uk_paint_rose': pk.make_ramp(['#34223E', '#6A425E', '#A66A7C', '#D49894', '#F2C4B0', '#FFE8D4']),
    'uk_gull': pk.make_ramp(['#1E2436', '#4A566C', '#7E8CA0', '#B4BEC6', '#E4E2D8', '#FFFAEE']),
    'uk_bill': pk.make_ramp(['#3A2A2A', '#7A5628', '#B88A2C', '#E0B840', '#F4DA7C', '#FFF2C0']),
    'uk_jackdaw': pk.make_ramp(['#06080E', '#141824', '#282E3C', '#484E5E', '#7C828E', '#BEBEBC']),
    'uk_skin': pk.make_ramp(['#30142A', '#683230', '#A25C3C', '#DA9464', '#F8C49C', '#FFEAD6']),
    'uk_hair': pk.make_ramp(['#120C14', '#2C1C20', '#583426', '#8A5A36', '#C2905A', '#EED6A8']),
    'uk_cloth_red': pk.make_ramp(['#34102E', '#701632', '#AE2632', '#DC4C3C', '#F88E6C', '#FFD8BE']),
    'uk_cloth_yellow': pk.make_ramp(['#4E2E3C', '#966034', '#D89A30', '#FAC84C', '#FFE692', '#FFF8D6']),
    'uk_cloth_teal': pk.make_ramp(['#0E2A4E', '#145A78', '#208E94', '#58BEB0', '#A6E0CC', '#ECF8EA']),
    'uk_cloth_navy': pk.make_ramp(['#0C1230', '#1A2650', '#304476', '#5C74A2', '#9CB0CC', '#E4EAEE']),
    # this dusk: slate blue and violet overhead (0-4), rose (5-6), a low band of apricot (7-9)
    'uk_whitby_sky': pk.make_ramp(['#1E2850', '#3A4478', '#6A5E90', '#B47A8A', '#EEA278', '#FFD8A0']),
    # the abbey's sandstone against the light: plum shade (0-3), rose brown and honey where the last light touches it
    'uk_whitby_stone': pk.make_ramp(['#241C3A', '#3E3050', '#5E4A62', '#907070', '#C8A084', '#F2D2A4']),
    # rough turf on the steep bank, olive to straw
    'uk_whitby_bank': pk.make_ramp(['#1C2032', '#30383E', '#4A5442', '#6A7248', '#96945A', '#CCBE80']),
})
FINE = ('uk_whitby_sky', 'uk_sea')   # quarter steps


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


# ---- the plan of each version

CREAM, BRICK, STONE, ROSE, OCHRE = ('uk_white', 4.4), ('uk_brick', 3.4), ('uk_granite', 4.2), ('uk_paint_rose', 4.0), ('uk_paint_yellow', 3.4)
# The abbey: s stone, d stone in shade, l the edge that takes the last light; every opening is left out, so the sky stands in it.
ABBEY = ['.........................ls.....',
         '........................lss.....',
         '.......................lssss....',
         '...................l..lssssss...',
         '...................l.lssssssss.l',
         '...................lsssssssssssd',
         '...............ls..lsssss.sssssd',
         '..............lss..lsssss.sssssd',
         '..............lsss.lssss...ssssd',
         '.......ls....lssssssssss...ssssd',
         '.......lsss..ls.sssss.ss...ss.sd',
         '.......lssssss...ssss.ss...ss.sd',
         '......lss.ssss...ssss.ss...ss.sd',
         '.l....ls...sss...ssss.ss...ss.sd',
         '.ls..lss...sss...ssss.ss...ss.sd',
         'lssssssssssssssssssssssssssssssd']
ABBEY_FACE = ['...............................',
              '..........................l....',
              '.........................lss...',
              '........................lssss..',
              '........................ls.ss..',
              '.......................lssssss.',
              '.......................lssssss.',
              '...................l...lss.sss.',
              '..............l....lssssss.sssd',
              '.............lss..lsssssss.sssd',
              '.......lss..lsssssssssss.s.s.sd',
              '.......lsss.ls.sss.sssss.s.s.sd',
              '.l....lss.sss...ss.sssss.s.s.sd',
              '.ls...ls...ss...ss.sssss.s.s.sd',
              'lss...lsssssssssssssssssssssssd']

# A house: (kind, column of its front's left edge, eave row, front width, wall rows, depth, roof rows, wall, chimney, windows). Kind 'E' stands with its eave to us, its left gable end just seen; kind
# 'G' with its gable to us, its left roof slope seen. A window: (dx, dy, w, h, light): light is a letter of `LIGHTS`, '+' one that is always lit, '-' a dark one. All of one pitch.
PLAN = {
    True: dict(
        horizon=39, quay=46, water=49, sky=[(0, 1.6), (5, 2.9), (11, 4.8), (17, 6.5), (27, 7.6), (39, 8.2)], glow=(40, 17, 0.6),
        cliff=[(3, 47), (4, 43), (5, 38), (7, 35), (8, 30), (10, 27), (11, 24), (14, 22), (16, 20.4), (24, 19), (32, 18), (63, 17.6)],
        abbey=(ABBEY, 25, 17),
        houses=[
            [('E', 33, 25, 6, 4, 3, 3, BRICK, 4, [(3, 1, 1, 1, '-')]), ('G', 44, 25, 5, 4, 3, 3, CREAM, -3, [(2, 0, 1, 2, 'f')]), ('E', 53, 24, 6, 4, 4, 3, STONE, 1, [(3, 1, 1, 2, '-')]), ('E', 63, 25, 6, 4, 4, 3, CREAM, 1, [])],
            [('E', 21, 32, 6, 5, 4, 3, ROSE, 5, [(1, 1, 1, 2, 'c'), (4, 2, 1, 1, '-')]), ('G', 32, 32, 7, 5, 4, 4, CREAM, -3, [(3, -1, 1, 2, '+')]), ('E', 43, 31, 6, 5, 4, 3, OCHRE, 1, [(3, 1, 1, 2, 'e')]),
             ('E', 53, 32, 7, 5, 4, 3, STONE, 6, [(2, 1, 1, 1, '-'), (4, 1, 1, 2, '+')]), ('E', 64, 31, 6, 5, 4, 3, BRICK, 1, [])],
            [('E', 14, 40, 6, 6, 4, 4, STONE, 1, [(1, 1, 1, 1, '-'), (3, 3, 2, 2, 'a')]), ('G', 24, 40, 7, 6, 4, 4, CREAM, -3, [(3, -1, 1, 2, '-'), (1, 3, 2, 2, '+'), (5, 3, 1, 3, 'D')]),
             ('E', 35, 39, 7, 7, 4, 4, BRICK, 6, [(2, 1, 1, 2, 'b'), (5, 1, 1, 1, '-'), (4, 4, 1, 3, 'D')]), ('E', 46, 40, 6, 6, 4, 4, CREAM, 2, [(1, 1, 1, 1, '-'), (3, 3, 2, 2, '+')]),
             ('G', 55, 39, 7, 7, 3, 4, ROSE, -3, [(3, -1, 1, 2, 'd'), (2, 4, 1, 3, 'D')]), ('E', 66, 40, 6, 6, 4, 4, STONE, 1, [])],
        ],
        lamps=[(9, 'q', 4), (22, 'r', 4), (33, '+', 4), (44, 's', 4), (54, '+', 4)],
        boats=[(0, 52, 0), (45, 52, 1)],
        coble=dict(at=16, foot=58), gulls=[(-10, -4, 0)], trail=(-16, 0), dive=(8, 57), wheel=(12, 12, 8.5, 4.5, (0.12, 0.42)),
        mole=(55, 62), hand=(57, 61), clear=47),
    False: dict(
        horizon=45, quay=51, water=53, sky=[(0, 0.9), (12, 1.7), (25, 2.8), (28, 3.7), (35, 6.2), (45, 8.4)], glow=(62, 32, 1.6),
        cliff=[(1, 51), (3, 48), (4, 45), (6, 42), (7, 40), (10, 38.4), (12, 37.6), (22, 37), (34, 36.2), (63, 36)],
        abbey=(ABBEY_FACE, 32, 35),
        houses=[
            [('E', 26, 42, 6, 4, 3, 3, CREAM, 4, [(2, 1, 1, 1, 'c')]), ('G', 36, 42, 5, 4, 3, 3, BRICK, -3, [(2, 0, 1, 1, '-')]), ('E', 45, 41, 6, 4, 3, 3, STONE, 1, [(3, 1, 1, 1, 'e')]),
             ('E', 55, 42, 6, 4, 3, 3, OCHRE, 4, [(2, 1, 1, 1, '-')]), ('E', 65, 41, 6, 4, 3, 3, CREAM, 1, [])],
            [('E', 12, 47, 5, 5, 3, 3, STONE, 1, [(1, 1, 1, 1, '-'), (3, 1, 1, 2, 'a')]), ('G', 21, 47, 5, 5, 3, 3, CREAM, -3, [(2, 0, 1, 2, '+')]), ('E', 30, 46, 6, 6, 3, 3, BRICK, 5, [(1, 1, 1, 2, 'b'), (4, 3, 1, 1, '-')]),
             ('E', 40, 47, 6, 5, 3, 3, CREAM, 2, [(3, 1, 2, 2, '+')]), ('G', 50, 46, 7, 6, 3, 4, ROSE, -3, [(3, 0, 1, 2, 'd')]), ('E', 62, 47, 6, 5, 3, 3, STONE, 1, [])],
        ],
        lamps=[(8, 'q', 3), (19, 'r', 3), (38, '+', 3), (49, 's', 3)],
        boats=[(46, 54, 1)],
        coble=dict(at=18, foot=59), gulls=[(-9, -4, 0)], trail=(-16, 0), dive=(11, 58), wheel=(9, 33.2, 6.5, 2.0, (0.05,)),
        mole=(57, 62), hand=(58, 61), clear=51),
}
# When each light that changes goes out and comes on again (poses). The others stay lit, so the town is never dark; frame 0 has them all.
LIGHTS = dict(a=(2, 9), q=(4, 11), r=(6, 14), b=(8, 17), s=(10, 20), c=(13, 22), d=(15, 25), e=(18, 27), f=(21, 29))
FADE = 3.0


def light(name, p):
    """How bright a window or lamp is at pose p, 0 to 1: each fades over three poses, at its own moment."""
    if name == '+':
        return 1.0
    if name == '-':
        return 0.0
    off, on = LIGHTS[name]
    return float(1 - ease((p - off) / FADE) + ease((p - on) / FADE))


def sky_steps(stops, rows):
    """The sky's step at each row, from (row, step) stops."""
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])


def glass(T, on, v):
    """A window: dark glass with a little sky in it, through a dark rose to lamplight."""
    if v <= 0.02:
        T.put(on, 'uk_iron', 1.6)
    else:
        T.put(on, 'uk_lamp', 0.4 + 5.8 * v)


def chimney(T, x, ridge):
    """A brick stack on the ridge, two wide, with a paler pot."""
    T.put(box(x, ridge - 1, x + 1, ridge), 'uk_brick', 2.6)
    T.put(box(x, ridge - 1, x, ridge), 'uk_brick', 3.8)
    T.put(box(x, ridge - 2, x, ridge - 2), 'uk_pantile', 5.0)


def house(T, spec, warm, p):
    """One old house: walls in evening shade, a pantile roof with a clear ridge and a level eave, a chimney, unequal windows. `warm`: how much of the last light reaches it."""
    kind, x, e, w, wh, g, rh, (wall, tone), ch, windows = spec
    own = np.zeros((N, N), bool)
    roof = 4.6 + warm + 0.9 * (vn(XX / 1.6, YY * 1.1, 1.0, 17) - 0.5)          # old tiles, none quite alike
    tone = tone + 0.5 * warm
    if kind == 'E':
        ridge = e - rh
        top = e - rh * (1 - np.abs(XX - (x - g / 2 - 0.5)) / (g / 2 + 0.5))
        end = (XX >= x - g) & (XX < x) & (YY >= np.round(top)) & (YY <= e + wh - 1)
        front = box(x, e, x + w - 1, e + wh - 1)
        T.put(end, wall, tone - 1.5)
        T.put(front, wall, tone)
        T.put(box(x, e, x + w - 1, e), wall, tone - 1.4)
        own |= end | front
        for j in range(rh):
            a = int(np.floor(x - g / 2 * (1 - (j + 1) / rh) + 0.001))
            r = box(a, ridge + j, a + w - 1 + (j == rh - 1), ridge + j)
            T.put(r, 'uk_pantile', roof + (1.5 if j == 0 else 0.0 if j < rh - 1 else -0.7))
            own |= r
        if ch >= 0:
            chimney(T, int(x - g / 2) + ch, ridge - 1)
    else:
        ridge = e - rh
        ax = x + w // 2
        side = box(x - g, e, x - 1, e + wh - 1)
        T.put(side, wall, tone - 1.5)
        front = (XX >= x) & (XX < x + w) & (YY <= e + wh - 1) & (YY >= ridge + np.abs(XX - ax))
        T.put(front, wall, tone)
        own |= side | front
        for j in range(rh):
            T.put(box(ax - j - g, ridge + j, ax - j - 1, ridge + j), 'uk_pantile', roof + (1.2 if j == 0 else 0.0 if j < rh - 1 else -0.7))
            own |= box(ax - j - g, ridge + j, ax - j - 1, ridge + j)
        T.put((np.abs(XX - ax) == YY - ridge) & (YY <= e), 'uk_pantile', roof + 0.8)
        if ch > -9:
            chimney(T, ax + ch, ridge - 1)
    for dx, dy, ww, hh, name in windows:
        if name == 'D':
            T.put(box(x + dx, e + dy, x + dx + ww - 1, e + dy + hh - 1), 'uk_wood', 2.4)
            continue
        glass(T, box(x + dx, e + dy, x + dx + ww - 1, e + dy + hh - 1), light(name, p))
    return own


def bank(T, P):
    """The cliff: a grass top that holds a little light, then steep turf and bare brown earth in slanting runs."""
    xs = np.arange(N)
    top = np.round(np.interp(xs, [a for a, _ in P['cliff']], [b for _, b in P['cliff']], left=99))
    line = np.broadcast_to(top, (N, N))
    on = (YY >= line) & (YY < P['water'])
    dep = YY - line
    n = vn(XX + 0.7 * YY, YY * 0.45, 2.6, 5) - 0.5
    T.put(on, 'uk_whitby_bank', 3.3 + 2.4 * n - 0.05 * dep)
    face = on & (dep > 1) & (XX < P['cliff'][-4][0] + 1.5 * (vn(YY, 0 * XX, 2.0, 9) - 0.5) - 0.25 * dep)      # the bare face at the harbour's mouth, gullied
    T.put(face, 'uk_moor', 2.6 + 2.6 * (vn(XX + 0.5 * YY, 0.25 * YY, 1.5, 12) - 0.5))
    T.put(on & (dep == 0), 'uk_whitby_bank', 5.6)


def town(T, P, p):
    """The terraces, farthest first, each house's foot in the dark yard behind the next row's ridges."""
    n = len(P['houses'])
    for i, row in enumerate(P['houses']):
        warm = 0.9 * (n - 1 - i) / (n - 1)
        for spec in row[::-1]:
            t = Tones()
            own = house(t, spec, warm, p)
            rim = (shifted(own, 0, -1) | shifted(own, 1, 0) | shifted(own, -1, 0)) & ~own
            T.lift(rim, -1.6)
            e, wh = spec[2], spec[4]
            foot = box(spec[1] - spec[5] - 1, e + wh, spec[1] + spec[3], e + wh + 2)
            T.put(foot & (YY < P['quay']), 'uk_twig', 0.9)
            house(T, spec, warm, p)


def quay(T, P, p):
    """The quay: a level paved edge, its wall down to the water, and the lamps on plain posts."""
    q, w = P['quay'], P['water']
    a = int(P['cliff'][0][0]) + 2
    T.put(box(a, q, 63, w - 1), 'uk_granite', 2.4 + 0.8 * (vn(XX, YY * 2, 2.6, 3) - 0.5))
    T.put(box(a, q, 63, q), 'uk_granite', 4.4)
    T.put(box(a, w - 1, 63, w - 1), 'uk_granite', 1.4)
    for x, name, tall in P['lamps']:
        v = light(name, p)
        T.put(box(x, q - tall, x, q - 1), 'uk_iron', 1.2)
        T.put(box(x, q - tall - 1, x, q - tall), 'uk_iron', 5.0)                # a dark lamp still shows its pale glass
        T.lift((np.abs(XX - x) <= 2) & (YY == q), 2.0 * v)
        if v > 0.02:
            T.put(box(x, q - tall - 1, x, q - tall), 'uk_lamp', 0.6 + 7.4 * v)


def shore(art, p):
    """All that stands beyond the water, sky included."""
    P = PLAN[art]
    gx, gy, up = P['glow']
    halo = up * np.clip(1 - np.hypot((XX - gx) / (22 if art else 13), (YY - gy) / 12), 0, 1)
    im = colours('uk_whitby_sky', whole(sky_steps(P['sky'], YY) + halo, 4))
    T = Tones()
    h = P['horizon']
    sea = (YY >= h) & (YY < P['water'])
    im[sea] = (0.5 * colours('uk_sea', whole(4.8 - 0.1 * (YY - h), 4)) + 0.5 * colours('uk_whitby_sky', whole(6.4 - 0.2 * (YY - h), 4)))[sea]
    rows, x0, foot = P['abbey']
    T.sprite(rows, x0, foot, dict(s=('uk_whitby_stone', 3.0), d=('uk_whitby_stone', 1.6), l=('uk_whitby_stone', 6.0)))
    bank(T, P)
    town(T, P, p)
    quay(T, P, p)
    T.lay(im)
    for x, name, tall in P['lamps']:                                      # each lamp's own small pool of light on the walls near it
        v = light(name, p)
        far = np.hypot(XX - x, YY - (P['quay'] - tall - 0.5))
        k = (0.34 * v * np.clip(1 - far / 4.2, 0, 1) * (YY <= P['quay']))[..., None]
        k[far < 0.9] = 0
        im[:] = im * (1 - k) + colours('uk_lamp', np.array(5.4)) * k
    return im


def water(im, art, p):
    """The harbour: the shore mirrored in pairs of rows, darkened toward blue, and each quay lamp doubled as broken level dashes."""
    P = PLAN[art]
    w = P['water']
    ph = 2 * np.pi * (p // 2 * 2) / BEATS                                 # the lamps' dashes stir on every other pose, one wheeling gull on the ones between
    src = im.copy()
    for y in range(w, N):
        d = y - w
        pair = d // 2
        late = pair % 4                                                   # a quarter of the pairs of rows move at a time, each every fourth pose
        s = int(round(1.1 * np.sin(2 * np.pi * ((p + late) // 4 * 4 - late) / BEATS + 1.9 * pair) + 0.5 * np.sin(2.3 * pair)))
        r = w - 2 - int(d * (1.9 if art else 2.2))
        r = max(r, 2)
        line = 0.5 * src[r] + 0.25 * src[max(r - 1, 0)] + 0.25 * src[r + 1]
        line = np.roll(np.pad(line, ((4, 4), (0, 0)), mode='edge'), s, axis=0)[4:-4]
        line = 0.5 * line + 0.25 * np.roll(np.pad(line, ((1, 1), (0, 0)), mode='edge'), 1, axis=0)[1:-1] + 0.25 * np.roll(np.pad(line, ((1, 1), (0, 0)), mode='edge'), -1, axis=0)[1:-1]
        deep = colours('uk_sea', np.full(N, 2.6 - 0.05 * d) + 0.9 * (vn(np.arange(N) / 5.0, 0 * np.arange(N) + pair * 1.7, 1.0, 21) - 0.5))
        a = 0.50 + 0.012 * d
        im[y] = line * (1 - a) + deep * a
    for i, (x, name, _) in enumerate(P['lamps']):
        v = light(name, p)
        for j, (dy, half, off) in enumerate(((0, 1, 0), (2, 1.5, 0), (3, 0.5, 1), (5, 2, 0), (7, 1, -1), (9, 1.5, 0))):
            y = w + dy
            if y >= N or (not art and j > 3):
                continue
            off = off + int(round(0.8 * np.sin(ph + 1.3 * j + i)))
            gone = coble_x(art, p) + (14 if art else 10) - x                  # how far the boat has gone past this lamp: her wake throws its dashes about
            if 0 < gone < 44:
                off, half = off + int(round(2.4 * (1 - gone / 44) * (-1) ** j)), half * (0.5 + 0.5 * gone / 44)
            on = (YY == y) & (np.abs(XX - x - off) <= half)
            c = colours('uk_lamp', np.array(5.6 - 0.35 * j))
            k = v * (0.85 - 0.08 * j)
            im[on] = im[on] * (1 - k) + c * k


def coble(T, x0, foot, art):
    """A coble seen from her side, bound to the right: a deep curved bow, the sheer falling to a low square stern, three plain colours; the tiller in one hand, a line coiled in another's."""
    n, low, high = (28, 5, 10) if art else (20, 4, 7)
    for c in range(n):
        u = c / (n - 1)
        sheer = low + (high - low) * u ** 2.4 + 0.5 * (1 - u) ** 3
        top = foot + 1 - int(round(sheer))
        for y in range(top, foot + 1):
            below = (y - top) / max(1, foot - top)
            rake = (foot - y) / high
            if c > n - 1 - round((3.2 if art else 2.0) * (1 - rake) ** 2.2) or c < round(1.6 * below):
                continue
            if y == top:
                ink = ('uk_white', 7.0)
            elif y == top + 1:
                ink = ('uk_paint_yellow', 5.0)
            elif y == foot:
                ink = ('uk_paint_red', 2.2)
            else:
                ink = ('uk_paint_blue', 3.2 + 0.9 * u + (0.6 if y == top + 2 else 0.0))
            T.dot(x0 + c, y, *ink)
    return n


HELM = ['..rrr.',
        '..hss.',
        '..hss.',
        '.oooo.',
        'ooOoo.',
        's.ooo.',
        'TTooo.']
HAND = ['..kkk...',
        '..kSS...',
        '..kSS...',
        '.ttttSw.',
        '.tUttw.w',
        '.ttt.ww.',
        '.ttt....']
HELM_F = ['.rr', '.hs', 'ooo', 'oOo', 'Too']
HAND_F = ['.kk..', '.kS..', 'tttSw', 'tUt.w', 'tt...']
INK = dict(O=('uk_cloth_yellow', 3.4), U=('uk_cloth_teal', 3.0), T=('uk_wood', 6.0), r=('uk_cloth_red', 4.0), s=('uk_skin', 6.6), o=('uk_cloth_yellow', 4.4), k=('uk_hair', 0.8), t=('uk_cloth_teal', 4.2), w=('uk_reed', 8.6), S=('uk_skin', 3.4), n=('uk_cloth_navy', 1.4),
           c=('uk_cloth_red', 4.4), C=('uk_cloth_red', 3.0), h=('uk_hair', 1.0), g=('uk_gull', 3.6), W=('uk_gull', 8.6), G=('uk_gull', 5.4), b=('uk_jackdaw', 1.0), y=('uk_bill', 6.0))

# someone on the near mole: watching, then with an arm up to take the line
WAITING = {0: ['.hh..', '.Sh..', '.ccc.', '.cCc.', '.cCc.', '.cc..', '.nn..', '.nn..'],
           1: ['.hh..', '.Sh..', '.ccc.', 'SccC.', '.cCc.', '.cc..', '.nn..', '.nn..'],
           2: ['S....', 'chh..', 'cSh..', '.ccc.', '..Cc.', '..Cc.', '..cc.', '..nn.', '..nn.']}
WAITING_F = {0: ['.h.', '.S.', 'ccc', 'cCc', 'cc.', 'nn.'], 1: ['.h.', '.S.', 'ccc', 'ScC', 'cc.', 'nn.'], 2: ['S...', 'c.h.', '.cS.', '.cCc', '.cc.', '.nn.']}

# a gull flying right: wing up, level and down; and one sitting on the water
GULLS = [['bG...G.', '.GG.G..', '..GGG..', '..WWWWy'],
         ['bGGGG..', '..WWWWy'],
         ['..WWWWy', '..GG...', '.GG....', 'bG.....']]
GLIDE = [GULLS[0], GULLS[1]]
TURNS = ['bG..', '.GG.', '.WWy']
SITS = ['....W.', '.GGGWy', 'bWWWW.']
FLY = [0, 0, 1, 2, 2, 1, 1, 1]


def coble_x(art, p):
    """The coble's stern column at pose p: 4 px a pose, 128 columns a loop, so she comes in at the left edge, goes out behind the mole, and the harbour lies empty for a while."""
    a = PLAN[art]['coble']['at']
    return (a + 4 * p + 44) % 128 - 44


def wake(im, art, p):
    """A small wake: the water behind the stern broken into short pale and dark ripples that widen and fade."""
    P = PLAN[art]
    x0, foot = coble_x(art, p), P['coble']['foot']
    n = 28 if art else 20
    back = x0 - XX
    r = vn((XX - x0) / 4.0 + 0.4 * YY, YY * 1.0, 1.0, 31)
    sky = 0.5 * colours('uk_whitby_sky', np.array(7.0)) + 0.5 * colours('uk_foam', np.array(5.0))
    for reach, a in ((10, 0.75), (28, 0.50)):
        spread = 0.8 + 0.12 * np.maximum(back, 0)
        arm = np.abs(np.abs(YY - foot) - spread) < 0.6
        on = (back > -2) & (back < reach) & (arm if reach > 10 else np.abs(YY - foot) <= 1) & (r > 0.42) & (YY >= P['water'] + 1)
        k = (a * (1 - np.clip(back / reach, 0, 1)) * np.clip((r - 0.42) * 5, 0.4, 1))[..., None]
        im[on] = (im * (1 - k) + sky * k)[on]
    bow = (YY == foot) & (XX >= x0 + n - 4) & (XX <= x0 + n - 1) | (YY == foot + 1) & (XX >= x0 + n - 8) & (XX <= x0 + n - 3)
    im[bow] = 0.45 * im[bow] + 0.55 * colours('uk_foam', np.array(6.0))


def climb(art, x, y):
    """A low gull's row at column x: past the middle of the harbour it rises, to pass over the one on the mole."""
    return int(round(y + (min(y, PLAN[art]['clear']) - y) * ease((x - 26) / 18.0)))


def diver(T, art, p):
    """The gull that drops: it leaves the wake's other gull, settles on the water (poses 3 to 12), and goes up after the boat."""
    P = PLAN[art]
    x, y = P['dive']
    dx, dy = P['trail']
    s, air = coble_x(art, p) + dx, P['coble']['foot'] + dy
    if p < 3:
        u = p / 3.0
        T.sprite(GULLS[(0, 0, 1)[p]], round((P['coble']['at'] + dx) * (1 - u) + x * u), round(air * (1 - u) + (y - 1) * u) - (p == 1), INK)
    elif p < 13:
        T.sprite(SITS, x, y, INK)
    elif p < 25:
        T.sprite(GULLS[FLY[(p + 3) % 8]], x + 5 * (p - 12), climb(art, x + 5 * (p - 12), y - (2, 3, 3, 2)[p % 4]), INK)
    else:
        T.sprite(GULLS[FLY[p % 8]], s, air, INK)


def wheel(T, art, p):
    """The gulls that wheel in the open sky off the cliff: once round a flat ring in a loop, the head always leading, foreshortened at the turns."""
    cx, cy, rx, ry, starts = PLAN[art]['wheel']
    for i, s in enumerate(starts):                                        # the two move by turns, a pose each
        q = ((p + 1 - i) // 2 * 2 + i) % BEATS
        a = 2 * np.pi * (q / BEATS + s)
        x, y, way = cx + rx * np.cos(a), cy + ry * np.sin(a), -np.sin(a)
        f = TURNS if abs(way) < 0.38 else GLIDE[int(q + 9 * s) // 4 % 2]
        T.sprite(f, round(x - len(f[0]) / 2), round(y), INK, flip=way < 0)


def moored(im, spec):
    """A small open boat at her mooring, no mast."""
    x, foot, kind = spec
    T = Tones()
    rows = [['w.......ww', 'wwwwwwwww.', '.ggggggg..'], ['w......ww', 'wwwwwwww.', '.aaaaaa..']][kind]
    T.sprite(rows, x, foot, dict(w=('uk_white', 6.0), g=('uk_paint_green', 3.6), d=('uk_iron', 1.6), a=('uk_paint_rose', 5.6)))
    T.lay(im)
    under = box(x + 1, foot + 1, x + 8, foot + 1)
    im[under] *= 0.72


def mole(im, art):
    """The end of the near stone mole, with a bollard."""
    x, y = PLAN[art]['mole']
    T = Tones()
    on = (XX >= x) & (YY >= y)
    T.put(on, 'uk_granite', 2.4 + 1.1 * (vn(XX, YY * 1.6, 2.4, 13) - 0.5))
    T.put(on & (YY == y), 'uk_granite', 5.0)
    T.put(on & (XX == x) & (YY > y), 'uk_granite', 3.4)
    T.put(on & (YY == y + 3), 'uk_granite', 1.4)
    T.lay(im)


def scene(art, p=0):
    P = PLAN[art]
    im = shore(art, p)
    water(im, art, p)
    for b in P['boats']:
        moored(im, b)
    wake(im, art, p)
    x0, foot = coble_x(art, p), P['coble']['foot']
    n = 28 if art else 20
    under = box(x0 + 2, foot + 1, x0 + n - 5, foot + 2)
    im[under] = 0.55 * im[under] + 0.45 * colours('uk_sea', np.array(0.8))
    T = Tones()
    if art:
        T.sprite(HELM, x0 + 3, foot - 5, INK)
        T.sprite(HAND, x0 + 12, foot - 5, INK)
    else:
        T.sprite(HELM_F, x0 + 2, foot - 3, INK)
        T.sprite(HAND_F, x0 + 9, foot - 3, INK)
    coble(T, x0, foot, art)
    for i, (dx, dy, k) in enumerate(P['gulls']):
        f = GULLS[FLY[(p + k) % 8]]
        T.sprite(f, x0 + dx, climb(art, x0 + dx, foot + dy) + int(round(1.4 * np.sin(2 * np.pi * (p / 16 + 0.3 * i)))), INK)
    diver(T, art, p)
    wheel(T, art, p)
    T.lay(im)
    mole(im, art)
    d = x0 + n - P['hand'][0]                                             # how near her bow is to the one who waits
    pose = 2 if -9 <= d <= 14 else 1 if -15 <= d <= 20 else 0
    T = Tones()
    T.sprite((WAITING if art else WAITING_F)[pose], P['hand'][0] - (pose == 2), P['hand'][1], INK)
    T.lay(im)
    return im


def frame_at(p, art):
    return scene(art, p)


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'harbour')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('uk_whitby_sky', i / 10))) for t in TEXT_LIGHT for i in range(0, 30)) >= 4.55
    skies = {'whitby dusk': [(y, pk.shade('uk_whitby_sky', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
