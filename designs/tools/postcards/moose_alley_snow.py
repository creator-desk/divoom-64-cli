"""moose-alley-snow: a moose cow licks the salt off a snowy way at dusk while a small red car waits for her, and when she moves on her calf takes the free place; New Hampshire on a 64x64 LED panel.

The picture. The far north of New Hampshire, a clear blue dusk with the last pale light low in the sky and a little snow blown about in it. We stand on a snowbank beside a ploughed way that comes out of the spruces at the left and widens towards us. A cow stands broadside across it, dark against lit snow: a high shoulder, a long drooping nose, big ears,
a flap of skin under the chin and long pale legs. Well back from her stands a small red car, an invented one, with snow on its roof and its lamps turned down. Their light lies on the snow and on her legs, and her legs throw thin shadows towards us. In front of the lamps lies a dark spot where she has licked the way bare.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). She looks at the car, spreads her forelegs, bends down and licks. The driver drums on the wheel, the wiper goes, and after a while the lamps are turned down, politely. She looks up with a lump of snow on her nose and walks on, one length of her own legs. The lamps come up and the car begins to roll. Then
a calf comes out from behind the near spruce and bends to the stretch she has just left. The car stops, the lamps go down again. The cow looks round, thinks better of it and walks backwards to her salt, and her rump moves the calf back to the trees, in two hops. The car backs up too.

How the loop closes. Everybody goes back in view, by the way they came: the cow on the same hooves in the other order, the calf behind the same spruce, the car on its own ruts. The lump of snow falls on her own back and slides off behind. So nobody has gained anything, and it starts again. What repeats is only this: the car never gets past, and the calf never gets its turn for longer than two licks.
The bare spot is there from the first frame, for she has done this before. The flakes sink a whole number of their repeats.

The face. The spruces in the middle are young ones and stay under the date; the tall ones stand at the edges. The clock and date stand on plain dusk sky with the light text pair, and nothing changes at x 10-54 above row 28. The art has taller woods, more pale sky and snow falling across all of it.

Facts, from written sources (New Hampshire Fish and Game's pages on moose and on where to see them, its moose assessment of 2024, New York's moose leaflet, the Yukon government's moose booklet, Parks Canada's warnings of 2024 in the press). Grown moose stand about 1.8 m at the shoulder, cows somewhat less, and measure between 2.4 and 3.1 m from nose to tail. North of Pittsburg the main
way to the border is known by this name. Moose came to the wet licks beside it, which form where winter's road salt runs off, mostly at dusk and dawn from spring to September; the state has since filled many of them, and moose are fewer there now. In winter moose elsewhere lick salt from the highways and even from cars. A calf stays with its mother for about a year. Cows carry no antlers, and many bulls have dropped theirs
between December and February: neither animal here has any.

Sizes. The cow is 25 rows high at the shoulder and 38 columns from nose to tail, 13 to 14 px to the metre. The calf is 17 rows at the shoulder, about two thirds of her. The car is 11 rows high with its snow and 13 columns across the front, about 7 px to the metre, so it stands about twice as far from us as she does: if she is 20 m away, some 18 m lie between them.

Where it departs from them. A winter calf is about as dark as its mother; this one is lighter, to be told apart. Her legs are paler than real ones, because the lamps light them. The bare spot is larger than a tongue would leave. The mounds of the ploughed bank are smooth. Parks Canada asks drivers not to stop for moose that lick salt but to drive round them slowly; here she fills the way, and there is no room.

New here: `moose` with COW and CALF bodies, heads and legs that bend at the hock, WALK (her steps, forwards and backwards), `spruce`, `near_spruce`, `car`, `beam` (lamps on snow, mixed in softly), `ground` (a ploughed way between banks).
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'moose-alley-snow'
FRAMES, SPEED = 48, 200
META = {"title": "Moose Alley", "category": "nature",
        "description": "Dusk on a snowy road in the far north of New Hampshire: a moose cow licks the salt off it, a small red car waits with dipped lights, and just as she moves on, her calf fills the gap. "
                       "#newhampshire #moose #pixelart"}
# the series' text pairs: light for hard blue, dusk, night, slate cloud and lamplit walls; dark for morning, late and overcast skies
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'nh_spruce': pk.make_ramp(['#08121E', '#10262E', '#1E3E42', '#3E6264', '#809CA6', '#DAE4EA']),
    'nh_moose': pk.make_ramp(['#120E16', '#2A1E22', '#48342C', '#705440', '#A28668', '#D8C2A2']),
    'nh_headlight': pk.make_ramp(['#382E42', '#78594C', '#BC8C54', '#EEC67C', '#FEE6B4', '#FFFAEA']),
    'nh_farwood': pk.make_ramp(['#18243E', '#26385A', '#3A5270', '#58748A', '#8AA2AC', '#C4D2CE']),
    # ==== from Illinois (il_*), unchanged but for the name
    'nh_night': pk.make_ramp(['#0A1028', '#142044', '#243862', '#41587E', '#7C8EA6', '#CCD2D6']),
    'nh_bluehour': pk.make_ramp(['#0E1C4E', '#1C3678', '#325E9E', '#6490B4', '#AEC0B8', '#F6DCA8']),
    'nh_snow': pk.make_ramp(['#48628E', '#7A96BA', '#AEC2D6', '#D8E0E2', '#F2EEE2', '#FFFAEE']),
    'nh_snowshade': pk.make_ramp(['#26345A', '#42557E', '#6A7BA2', '#979FBE', '#C6BECE', '#F0DCDA']),
    'nh_nightsnow': pk.make_ramp(['#101A3C', '#20305A', '#384E7C', '#5C76A0', '#92A6C2', '#D4DCE4']),
    'nh_asphalt': pk.make_ramp(['#12182C', '#262E44', '#444C5E', '#6E747E', '#A4A4A2', '#DCD6C6']),
    'nh_paint_red': pk.make_ramp(['#340E2C', '#6E1A32', '#B02E34', '#DE523E', '#F6966E', '#FFDAB8']),
    'nh_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
    'nh_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'nh_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'nh_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
})
FINE = ('nh_night', 'nh_bluehour', 'nh_snow', 'nh_snowshade', 'nh_nightsnow',)   # quarter steps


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


def sky_steps(stops, rows):
    """The sky's step at each row, from (row, step) stops."""
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])


# ---- the moose: all look left. k eye, d shade, b coat, h light along the back, g the greyer hump, n muzzle, m its underside, o nostril, e ear, i inside the ear
COW_BODY = """
.....gggg...............
...gggggggg.............
..gggbbbbbbbhhh.........
.gbbbbbbbbbbbbbhhhh.....
bbbbbbbbbbbbbbbbbbbhhh..
bbbbbbbbbbbbbbbbbbbbbbh.
bbbbbbbbbbbbbbbbbbbbbbbh
bbbbbbbbbbbbbbbbbbbbbbbe
bbbbbbbbbbbbbbbbbbbbbbbe
.bbbbbbbbbdddbbbbbbbbbb.
..bbbbbddd...ddbbbbbbbb.
...bbbd.........bbbbbb..
"""
# head and neck: the column of the sprite that lies on the body's column 0, the body's row its first row lies on
COW_HEAD = {
    'look': (14, -5, """
........ee...ee..
.......eiee.eiee.
........eeebeee..
.......bbbbbbbb..
......bbbbbbbbbb.
....bbbkbbbbbbbbb
...bbbbbbbbbbbbbb
..nbbbbbbbbbbbbbb
.nnnbbbbbdbbbbbbb
nnnnbbb..dbbbbbbb
onnn......dbbbbbb
nnnn......dd.bbbb
.mm.......d...bbb
"""),
    'chew': (14, -5, """
........ee.......
.......eiee......
........eeebeeee.
.......bbbbbbbiee
......bbbbbbbbbb.
....bbbkbbbbbbbbb
...bbbbbbbbbbbbbb
..nbbbbbbbbbbbbbb
.nnnbbbbbdbbbbbbb
nnnnbbb..dbbbbbbb
onnn......dbbbbbb
nnnnm.....dd.bbbb
.mmm......d...bbb
"""),
    'walk': (13, -3, """
.......eee.ee...
........eieeiee.
.........ebeee..
......bbbbbbbbbb
.....bbbbbbbbbbb
....bbkbbbbbbbbb
...bbbbbbbbbbbbb
..nnbbbbbbbbbbbb
.nnnbbbbdbbbbbbb
nnnnbb..dbbbbbbb
onnn.....dbbbbbb
nnnn.....d.bbbbb
.mm......d..bbbb
"""),
    'mid': (11, 2, """
..........bbbbb
.......ee.bbbbb
......eiebbbbbb
......ebbbbbbbb
.....bbbbbbbbbb
....bbkbbbbbbbb
....bbbbbbbbbbb
...bbbbbdbbbbbb
..nnbbb.dd.bbbb
.nnnbb..d...bbb
nnnnb...d......
nnnn...........
onnm...........
.mm............
"""),
    'low': (9, 4, """
........bbbbb
.......bbbbbb
......bbbbbbb
.eeeebbbbbbbb
..eiebbbbbbbb
....bbbbbbbbb
...bbbbbbdbbb
...bbkbb.dd..
..bbbbb..d...
..bbbbb..d...
..nbbb.......
.nnnb........
.nnnn........
nnnn.........
onnn.........
"""),
    'back': (3, -7, """
..ee....ee........
..eiee.eiee.......
...eeebbbbb.......
...bbbbbkbbbbnn...
..bbbbbbbbbbbnnnn.
..bbbbbbbbbbnnnnno
.bbbbbbdbb...nnnnn
.bbbbbbd......mmm.
bbbbbbbb..........
bbbbbbbbb.........
.bbbbbbbbb........
.bbbbbbbbb........
..bbbbbb..........
..bbbbbb..........
"""),
}
CALF_BODY = """
...gggg......
.ggbbbbhhh...
bbbbbbbbbbhh.
bbbbbbbbbbbbh
bbbbbbbbbbbbe
.bbbbdddbbbb.
..bbd...dbbb.
"""
CALF_HEAD = {
    'up': (8, -5, """
....ee..ee.
....eie.eie
.....eebee.
....bbbbb..
...bkbbbbb.
..bbbbbbbbb
.nnbbbbbbbb
nnnb..bbbbb
onn....bbbb
.m......bbb
"""),
    'low': (6, 2, """
.....bbbb
.....bbbb
.ee.bbbbb
..eebbbbb
...bbbbb.
..bkbbb..
..bbbb...
.bbbb....
.nnb.....
nnnn.....
onn......
"""),
}
# hips on the body's columns, and where the hoof stands from there at rest: near fore, near hind, far fore, far hind; hinds have their hock behind
COW_LEGS = [('f', 3, 0), ('h', 19, 1), ('f', 6, 2), ('h', 16, 0)]
CALF_LEGS = [('f', 2, 0), ('h', 10, 0), ('f', 4, 1), ('h', 8, 0)]


_M = 'nh_moose'
COW_INK = dict(k=(_M, 0.0), d=(_M, 1.2), b=(_M, 2.6), h=(_M, 4.2), g=(_M, 3.6), n=(_M, 4.4), m=(_M, 3.2), o=(_M, 2.0), e=(_M, 3.6), i=(_M, 6.4))
CALF_INK = dict(k=(_M, 0.0), d=(_M, 2.0), b=(_M, 4.2), h=(_M, 5.8), g=(_M, 5.0), n=(_M, 5.4), m=(_M, 4.2), o=(_M, 2.8), e=(_M, 5.0), i=(_M, 7.0))
KIND = {'cow': (COW_BODY, COW_HEAD, COW_LEGS, 13, COW_INK), 'calf': (CALF_BODY, CALF_HEAD, CALF_LEGS, 10, CALF_INK)}


def rows_of(text):
    return text.strip('\n').split('\n')


def leg(T, kind, hip, hoof, top, foot, up, pale, coat, lit):
    """One leg, coat above and pale below; hinds bend back at the hock. up: rows the hoof is lifted. lit: how far the car's light has reached it."""
    foot = foot - up
    for r in range(top, foot + 1):
        t = (r - top) / max(1, foot - top)
        x = hip + (hoof - hip) * t + (1.6 * np.sin(min(1, t * 1.15) * np.pi) if kind == 'h' else -1.4 * (up > 0) * np.sin(t * np.pi))
        for a in range(3 if t < 0.2 else 2):
            if t < 0.42:
                T.dot(round(x) + a, r, _M, coat)
            elif a == 0 and lit > 0.3:
                T.dot(round(x) + a, r, 'nh_headlight', 3.6 + 3.0 * lit * pale / 7.6)
            else:
                T.dot(round(x) + a, r, _M, pale)


def round_(col, row, tall):
    """The body's roundness: lighter along the back, darker under the belly; the edge between them follows the back's slope."""
    r = (row - 0.17 * col + 1.6 * (float(vn(col, 0.0, 2.6, 41)) - 0.5)) / tall
    return 0.6 if r < 0.26 else -0.4 if r > 0.62 else 0.0


def moose(T, who, x, foot, head, hooves, up=(0, 0, 0, 0), bow=0, lit=1.0, slip=0):
    """A moose from the side, looking left. x: the column of its chest; hooves: the columns of near fore, near hind, far fore, far hind; bow: rows the forehand is lowered. Returns the head's origin."""
    body, heads, legs, tall, ink = KIND[who]
    B = rows_of(body)
    top = foot - tall - len(B) + 1
    for i in (3, 2, 1, 0):
        k, hip, _ = legs[i]
        leg(T, k, x + hip, hooves[i], top + len(B) - 3 + (bow if k == 'f' else 0), foot - (i > 1), up[i], (7.4, 7.4, 5.4, 5.4)[i], ink['b'][1] - 0.6 * (i > 1), lit * (1.0 if i < 2 else 0.5))
    n = len(B[0])
    for i in range(n):
        low = int(bow * max(0.0, 1 - i / (n * 0.75)) + 0.45)
        for j, row in enumerate(B):
            if row[i] in ink:
                name, v = ink[row[i]]
                T.dot(x + i, top + j + low, name, v + round_(i, j, len(B)) * (row[i] == 'b'))
    a, dy, text = heads[head]
    ox, oy = x - a + slip, top + dy + bow
    for j, row in enumerate(rows_of(text)):
        for i, ch in enumerate(row):
            if ch in ink:
                name, v = ink[ch]
                T.dot(ox + i, oy + j, name, v + round_(i - a, dy + j, len(B)) * (ch == 'b'))
    return ox, oy


# ---- the car, seen from the front and a little from its side: S s snow on it, R r l red paint, G glass, D dark inside, H lamp, K tyre, B bumper, w its wheel arch
CAR = """
...SSSSSSSSS....
..sSSSSSSSSSS...
.DrGGGGGGGGGR...
.DrGGGGGGGGGGR..
rDrGGGGGGGGGGR..
rrrlllllllllllR.
rRrRRRRRRRRRRRRr
rwrHHRRRRRRRHHRr
wwwHHrrrrrrrHHrr
wKwBBBBBBBBBBBB.
KK.KKK.....KKK..
"""
CAR_INK = dict(S=('nh_snowshade', 5.6), s=('nh_snowshade', 3.6), R=('nh_paint_red', 4.6), r=('nh_paint_red', 2.6), l=('nh_paint_red', 5.6), G=('nh_night', 3.4), D=('nh_night', 1.4), H=('nh_headlight', 9.4), K=('nh_asphalt', 0.4), B=('nh_asphalt', 3.0), w=('nh_asphalt', 0.8))


def car(T, x, foot, p, level):
    top = foot - 10
    ink = dict(CAR_INK, H=('nh_headlight', 6.6 + 2.8 * level))
    T.sprite(rows_of(CAR), x, foot, ink)
    # the driver: a hat, a face, a hand that drums on the wheel's rim
    hx, hy = x + 8, top + 2
    T.sprite(['hhh', 'ffk', 'ccc'], hx, hy + 2, dict(h=('nh_paint_yellow', 5.0), f=('nh_skin', 6.0), k=('nh_skin', 4.4), c=('nh_cloth_teal', 4.0)))
    T.dot(hx + 3, hy + 2 - DRUM[p], 'nh_skin', 6.0)
    # one wiper sweeps the glass
    a = WIPE[p % 4]
    for r in range(3):
        T.dot(x + 4 + a * r, top + 4 - r, 'nh_asphalt', 0.6)


WIPE = (0, 0, 1, 1)
DRUM = [1 if 3 <= p <= 16 and p % 4 < 2 else 0 for p in range(BEATS)]

# ---- the story: for each pose the column of the cow's chest, her head, the hoof in the air, how low the forehand is; the calf likewise
HOME = 34
# her walk: columns done at each pose, forwards and then back; and the state of her hooves
GONE = {13: 2, 14: 4, 15: 6, 16: 8, 17: 10, 25: 10, 26: 10, 27: 7, 28: 7, 29: 4, 30: 2}
STATE = {13: 1, 14: 2, 15: 3, 16: 4, 17: 5, 25: 6, 26: 6, 27: 4, 28: 4, 29: 2, 30: 2, 31: 1}
# for near fore, near hind, far fore, far hind: how far the hoof has come, and how high it is lifted
WALK = [((0, 0, 0, 0), (0, 0, 0, 0)), ((-5, 0, 0, 0), (2, 0, 0, 0)), ((-8, -5, -5, 0), (0, 2, 2, 0)), ((-8, -12, -12, 0), (0, 0, 0, 0)),
        ((-8, -12, -12, -6), (0, 0, 0, 2)), ((-11, -12, -12, -12), (2, 0, 0, 0)), ((-12, -12, -12, -12), (0, 0, 0, 0))]
AWAY = range(18, 25)                                                   # the poses in which she stands a length further on
CALF_HOME = 70
CALF_X = {18: 66, 19: 62, 20: 58, 21: 55, 22: 53, 23: 53, 24: 53, 25: 53, 26: 57, 27: 57, 28: 65, 29: 65, 30: 68}


def cow_at(p):
    d = 12 if p in AWAY else GONE.get(p, 0)
    went, up = WALK[6 if p in AWAY else STATE.get(p, 0)]
    hooves = [HOME + hip + off + g for (_, hip, off), g in zip(KIND['cow'][2], went)]
    bow, slip = 0, 0
    if p in (3, 10):
        head, bow = 'mid', 1
    elif 4 <= p <= 9:
        head, bow = 'low', 4
        hooves[0] -= 3
        hooves[2] += 2
        slip = -1 if p in (6, 7) else 0
    elif 13 <= p <= 21:
        head = 'walk'
    elif 22 <= p <= 31:
        head = 'back'
    else:
        head = 'chew' if p in (1, 12) else 'look'
    return dict(x=HOME - d, head=head, hooves=hooves, up=list(up), bow=bow, slip=slip, tongue=p in (5, 6, 8, 9), clump=11 <= p <= 27)


def calf_at(p):
    x = CALF_X.get(p, CALF_HOME)
    hooves = [x + a + b for _, a, b in KIND['calf'][2]]
    up = {19: [2, 0, 0, 2], 20: [0, 2, 2, 0], 21: [2, 0, 0, 2], 26: [0, 2, 2, 0], 28: [2, 0, 0, 2], 30: [0, 2, 2, 0]}.get(p, [0, 0, 0, 0])
    low = 23 <= p <= 25
    if low:
        hooves[0] -= 2
        hooves[2] += 1
    return dict(x=x, head='low' if low else 'up', hooves=hooves, up=up, bow=2 if low else 0, tongue=p in (23, 25))


def level(p):
    """How bright the car's lamps are: the driver turns them down, brings them up when the way seems clear, and down again."""
    return float(np.interp(p, [6, 9, 14, 17, 20, 23, 28, 31], [1.0, 0.55, 0.55, 1.0, 1.0, 0.6, 0.6, 1.0]))


def rolled(p):
    """Rows and columns the car has crept forward."""
    return {19: 1, 20: 2, 21: 3, 22: 3}.get(p, 2 if 23 <= p <= 25 else 1 if p in (26, 27) else 0)


# where the snow lies on her muzzle, from the head's own corner
CLUMP = {'look': (0, 8), 'chew': (0, 8), 'walk': (0, 8), 'back': (13, 2)}


# ---- the place. sky: (row, step) on nh_bluehour; car: its left column and the row of its wheels; foot: the row the moose stand on
PLAN = {
    True: dict(sky=[(0, 2.0), (10, 3.4), (20, 5.4), (30, 8.0)], car=(1, 36), foot=60, crest=34),
    False: dict(sky=[(0, 1.6), (12, 2.6), (24, 3.9), (29, 5.6), (36, 7.8)], car=(1, 39), foot=61, crest=37),
}


def spruce(T, x, top, foot, half, seed, tone=2.4, snow=5.0, keep=1.0, tip=0):
    """A spruce: one solid dark cone in uneven tiers, left and right out of step, with cushions of snow lying on the slope of the boughs. keep: the share of boughs that carry snow; tip: how many dark pixels stick out beyond it."""
    rnd = np.random.RandomState(seed)
    T.put(box(x, top, x, top + 1), 'nh_spruce', tone)
    for s in (-1, 1):
        y = top + (1 if s < 0 else 2)
        while y <= foot:
            t = (y - top) / (foot - top)
            deep = max(2, int(round((3.0 + 5.0 * t) * rnd.uniform(0.8, 1.2) * (foot - top) / 40.0)))
            a, b = half * t * 0.55, half * min(1.0, (y + deep - top) / (foot - top)) * rnd.uniform(0.9, 1.2)
            white = rnd.uniform() < keep
            for q in range(deep):
                r, f = y + q, (q + 1) / deep
                w = int(round(a + (b - a) * f))
                x0, x1 = (x - w, x) if s < 0 else (x, x + w)
                T.put(box(x0, r, x1, r), 'nh_spruce', whole(tone + (0.6 if s < 0 else 0.0) - 1.0 * (q == 0 and y > top + 3), 2))
                if white and w >= 2 + 2 * tip and (q < deep - (deep > 3) if not tip else 0 < q < deep - 1):
                    e = min(w, 2 + (w > 5) + (w > 8))
                    x0, x1 = (x - w + tip, x - w + tip + e - 1) if s < 0 else (x + w - tip - e + 1, x + w - tip)
                    T.put(box(x0, r, x1, r), 'nh_snowshade', snow + (0.6 if s < 0 else 0.0) - 0.9 * (q == deep - 1))
            y += deep


# the woods behind: column of the stem, its top row, half its width at the foot, seed, tone
FAR = {
    True: ((33, 27, 4, 6, 3.4), (40, 19, 5, 3, 3.0), (52, 17, 6, 9, 3.0), (46, 10, 7, 5, 2.4), (58, 6, 8, 8, 2.2), (13, 21, 5, 11, 3.0), (6, 3, 8, 12, 2.4), (-1, -4, 8, 13, 2.0)),
    False: ((33, 32, 4, 6, 3.4), (38, 28, 5, 3, 3.0), (51, 28, 5, 9, 3.0), (45, 27, 6, 5, 2.4), (58, 16, 6, 8, 2.2), (13, 30, 4, 11, 3.0), (5, 9, 7, 12, 2.4), (-1, 0, 8, 13, 2.0)),
}


def near_spruce(T, x, top):
    """The spruce that stands between us and the calf, only its left side in the picture: heavy boughs that droop, each with a cushion of snow on its back and dark needles hanging under it."""
    rnd = np.random.RandomState(31)
    T.put((YY >= top) & (XX >= x - 1 - 0.10 * (YY - top)), 'nh_spruce', 1.2)
    y = top + 3.0
    while y < 66:
        reach = 1.5 + 0.165 * (y - top) * rnd.uniform(0.85, 1.15)
        deep = 2.0 + 0.05 * (y - top)
        d = x - XX
        back = y + 0.45 * d + 0.03 * d ** 2
        on = (d >= 0) & (d <= reach)
        hang = back + deep * (1.15 - 0.5 * d / reach) + 1.2 * (_hash(XX, 0 * YY + round(y), 7) - 0.3)
        T.put(on & (YY >= np.round(back)) & (YY <= hang), 'nh_spruce', whole(2.6 - 0.3 * (YY - back), 2))
        if reach > 3:
            T.put(on & (d >= 0.25 * reach) & (d <= reach - 1) & (YY >= np.round(back) - 1) & (YY <= np.round(back)), 'nh_snowshade', whole(5.2 - 1.4 * (YY >= np.round(back)), 2))
        y += deep + 1.6


def forest(T, art):
    P = PLAN[art]
    c = P['crest']
    # far off, where the way comes from: one low hazy line of woods
    far = c - 2.6 - 2.4 * vn(XX / 2.0, 0 * XX, 1.0, 5) * vn(XX / 7.0, 0 * XX, 1.0, 6)
    T.put(YY >= np.round(far), 'nh_farwood', 4.4)
    for x, top, half, seed, tone in FAR[art]:
        spruce(T, x, top, c + 5, half, seed, tone, 4.4, 0.8, int(half > 5))


def ground(T, art):
    P = PLAN[art]
    c, cf = P['crest'], P['car'][1]
    crest = np.round(c + 1.3 * (vn(XX / 7.0, 0 * XX, 1.0, 21) - 0.5) * 2 + 1.5 * np.clip((XX - 40) / 24, 0, 1))
    T.put(YY >= crest, 'nh_snowshade', whole(4.6 - 0.05 * (YY - crest) + 0.9 * (YY == crest) + 0.7 * (vn(XX / 9.0 + YY / 12.0, YY / 5.0, 1.0, 22) - 0.5), 4))
    # the snow of the way itself, packed: from the car it widens towards us
    edge = cf - 1 + 0.42 * (XX - 17) + 0.8 * (vn(XX / 4.0, 0 * XX, 1.0, 23) - 0.5)
    on = (YY >= np.round(edge)) & (YY >= cf - 3)
    T.put(on, 'nh_snowshade', whole(3.5 + 0.02 * (YY - cf) + 0.5 * (vn(XX / 11.0 - YY / 9.0, YY / 6.0, 1.0, 24) - 0.5), 4))
    T.put(on & (YY == np.round(edge)), 'nh_snowshade', 2.4)
    heap = 52 + (0 if art else 1) + 0.075 * XX ** 2 + 1.2 * (vn(XX / 3.0, 0 * XX, 1.0, 26) - 0.5)        # the bank on our side, cut off by the corner
    for a, b, wide in ((4, 13, 1.2), (13, 44, 1.6)):                 # two ruts
        t = (YY - cf) / (64 - cf)
        d = abs(XX - (a + (b - a) * t + 0.8 * np.sin(YY / 5.0)))
        T.lift(on & (t > 0) & (d < 0.6 + wide * t), -0.7)
    on = YY >= np.round(heap)
    T.put(on, 'nh_snowshade', whole(4.8 - 0.10 * (YY - heap) + 0.8 * (YY == np.round(heap)), 4))


def beam(art, p):
    """How strongly the car's lamps light each pixel of the snow, 0 to 1: a soft patch that widens and fades towards us."""
    x, f = PLAN[art]['car']
    r = rolled(p)
    x0, y0, dx, dy = x + 7 + r, f - 2 + r, 0.80, 0.60
    u = (XX - x0) * dx + (YY - y0) * dy
    v = (XX - x0) * dy - (YY - y0) * dx
    w = 7.5 + 0.36 * np.maximum(u, 0)
    k = np.exp(-(v / w) ** 2) * np.clip((u + 3) / 5.0, 0, 1) * np.clip(1.10 - u / 62.0, 0, 1)
    return k * (YY >= PLAN[art]['crest'] + 1)


_STILL = {}


def still(art):
    if art not in _STILL:
        T = Tones()
        T.put(YY >= 0, 'nh_bluehour', whole(sky_steps(PLAN[art]['sky'], YY), 4))
        forest(T, art)
        ground(T, art)
        near = Tones()
        near_spruce(near, 65, 3 if not art else -7)
        x, f = HOME - 9, PLAN[art]['foot'] - 1
        for r, a, b in ((f - 1, 1, 4), (f, 0, 5), (f + 1, 1, 3)):          # where she has licked the way bare
            T.put(box(x + a, r, x + b, r), 'nh_asphalt', 3.0 if r < f + 1 else 3.8)
        _STILL[art] = T, near
    return _STILL[art]


def scene(p, art):
    p %= BEATS
    P = PLAN[art]
    T, near = still(art)
    im = np.zeros((N, N, 3))
    T.lay(im)
    lev = level(p)
    cow, calf = cow_at(p), calf_at(p)
    foot = P['foot']
    k = beam(art, p) * lev
    for h, u in zip(cow['hooves'] + calf['hooves'], cow['up'] + calf['up']):       # each leg's shadow runs away from the lamps
        d = YY - foot
        k = np.where((d >= 0) & (abs(XX - h - 0.5 - 1.7 * d) < 1.3) & (u == 0), k * 0.35, k)
    k = (np.round(0.62 * k * 16) / 16)[..., None]
    im = im * (1 - k) + colours('nh_headlight', np.full((N, N), 7.6)) * k
    H = Tones()
    r = rolled(p)
    car(H, P['car'][0] + r, P['car'][1] + r, p, lev)
    H.lay(im)
    glow(im, P['car'][0] + r, P['car'][1] + r, lev)
    auto = H.step >= 0
    H = Tones()
    ox, oy = moose(H, 'calf', calf['x'], foot, calf['head'], calf['hooves'], calf['up'], calf['bow'], lev * 0.6)
    if calf['tongue']:
        H.dot(ox + 1, oy + 11, 'nh_cloth_red', 7.0)
    ox, oy = moose(H, 'cow', cow['x'], foot, cow['head'], cow['hooves'], cow['up'], cow['bow'], lev, cow['slip'])
    if cow['tongue']:
        H.dot(ox + 1, oy + 15, 'nh_cloth_red', 7.4)
        H.dot(ox + 2, oy + 15, 'nh_cloth_red', 6.6)
    if cow['clump']:
        a, b = CLUMP[cow['head']]
        H.sprite(['.ww', 'www'] if cow['head'] != 'back' else ['ww.', 'www'], ox + a, oy + b + 1, dict(w=('nh_snow', 6.0)))
    if p in FALL:
        x, y, text = FALL[p]
        H.sprite([text], cow['x'] + x, foot + y, dict(w=('nh_snow', 5.4)))
    H.lay(im)
    near.lay(im)
    snowfall(im, art, p, auto | (H.step >= 0) | (near.step >= 0) | T.isa('nh_asphalt'))
    return im


FALL = {28: (11, -22, 'www'), 29: (14, -21, 'ww')}                    # the clump drops on her own back and slides off behind


def glow(im, x, foot, lev):
    """The haze round the two lamps."""
    for cx in (x + 4, x + 13):
        d = np.hypot(XX - cx, YY - foot + 2.5)
        k = 0.45 * lev * np.clip(1 - d / 3.6, 0, 1) * (d > 1.2)
        k = (np.round(k * 10) / 10)[..., None]
        im[:] = im * (1 - k) + np.array(rgb(pk.shade('nh_headlight', 7.6)), float) * k


def lightness(im):
    c = im / 255.0
    v = np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4) @ [0.2126, 0.7152, 0.0722]
    return 116 * np.cbrt(np.maximum(v, 0.0089)) - 16


def flakes(p, art):
    """Snow in the air: (column, row, near). Near flakes sink two rows a pose, far ones one, so after 32 poses each is back; on the face none in the clock's space."""
    out = []
    for i in range(26):
        close = i % 5 == 0
        x, y = 64 * float(_hash(i, 1, 97)), 64 * float(_hash(i, 2, 97))
        r = (y + 2 * p) % 64 if close else (y + p) % 32 + 32 * (i % 2)
        c = (x + 1.3 * np.sin(2 * np.pi * (p / 32.0 + x))) % 64
        if art or r >= 29 or not 8 <= int(c) <= 56:
            out.append((int(c), int(r), close))
    return out


def snowfall(im, art, p, clear):
    """A far flake lies at most 14 L* over what is behind it, a near one 19.5; none in front of the animals, the car or the near spruce."""
    L = lightness(im)
    steps = np.arange(3.0, 9.1, 0.5)
    lit = lightness(np.array([rgb(pk.shade('nh_nightsnow', s)) for s in steps], float))
    for x, y, close in flakes(p, art):
        if clear[y, x] or not 22 < L[y, x] < 62:
            continue
        k = np.nonzero(lit <= L[y, x] + (19.5 if close else 14))[0]
        im[y, x] = rgb(pk.shade('nh_nightsnow', float(steps[k.max() if len(k) else 0])))


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'dusk')


if __name__ == '__main__':
    skies = {'dusk': [(y, pk.shade('nh_bluehour', s)) for y, s in PLAN[False]['sky'] if y < 26]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
