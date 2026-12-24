"""peeper-pond: tiny frogs call in turn round a night pond, a child's torch finds one and the whole pond falls silent; the smallest starts again beside the boots. Mississippi, for 26 February 2029, on a 64x64 LED panel.

The picture. A mild blue-violet night, seen from just above the water of a roadside pond. In front sit spring peepers on fallen oak leaves and a broken cattail stalk, big because they are near; on a low bank across the water stand a child in a yellow coat and red boots with a torch, an electric one, and a grown-up who holds the other hand; far behind them a small farmhouse has one lit window, and its light lies in broken dashes on the pond.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The frogs call one after another, each throat swelling in three steps into a pale bubble and sending a ring over the water. The child lifts the torch and its patch of light comes over the pond to the frog on the leaf. One by one all fall silent, throats flat, and the two on the bank stand still. The child lets the light sink to the grass again. Right beside the boots the smallest frog begins, then a neighbour, then all.

How the loop closes. The torch goes back the way it came and points at the same grass; the frogs that stopped are the frogs that start again. The chorus runs over the seam, some throats full and some flat, until the child cannot help looking once more.

The face. The far bank with house and people begins at row 28, the pond and five frogs lie below it, and clock and date stand on plain sky with the light text pair. The art version has more water, more stars and a sixth frog.

Facts, each from a page that was read. North Carolina Wildlife Resources Commission: peepers call on warm rainy nights and overcast days, most often from November to April; 0.75 to 1.5 inches long. Missouri Department of Conservation: they become active at dusk; males call from the water's edge or from dead leaves or branches sticking out of the water. Minnesota Department of Natural Resources: males call from the bases of shrubs and grasses along the edge; a sac at the throat inflates and deflates like a balloon. Animal Diversity Web: only males call. National Phenology Network: calling males sit among plants beside or in water or perched low, and call about once a second. A dataset on Dryad about calling from perches: it becomes more common with humidity and air temperature. Earth.com: a passing flashlight can end a chorus in seconds. A paper in the proceedings of the southeastern fish and wildlife agencies: its observers waited one minute for frogs to recover from disturbance. United States Department of Agriculture plant guide: broadleaf cattail 15 to 30 dm tall. The health statistics centre of the CDC: women 63.5 inches on average, a child of five and a half about 1.12 m. Wikipedia on dogtrot houses: one storey, rooms 18 to 20 feet wide.

Sizes. The frogs on the leaf and the stalk are 16 px from snout to rump, 3 cm at about 5 px to the centimetre; those behind them 11 px; a full throat 6 px, about 1.1 cm. The grown-up is 17 px with the hat, 1.6 m at about 10 px to the metre, the child 12 px, 1.1 m. The farmhouse is 18 px wide, 11 to 12 m at about 1.5 px to the metre, and 9 px high without the chimney. The tall cattail is 42 px, 2 m at about 21 px to the metre.

Where it departs from them. The frog beside the boots is 5 px long, some fifteen times larger than life, or it could not be seen. The oak leaves are small ones, hardly longer than the frogs. Six frogs stand for hundreds. The silence lasts a little over three seconds, not a minute. A call takes about two seconds, about twice as long as in nature, so that no throat blinks. Peepers have a darker X on the back; it is left out. Heads of the two people are larger than life.

Set here for the series: the ramp ms_peepernight; `FROG`, `frog`, `perch`, `ring`, `limb`, `bent`, `cattail`, and a patch of torchlight blended over the finished colours in `scene`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'peeper-pond'
FRAMES, SPEED = 48, 200
META = {"title": "Peeper Pond", "category": "nature",
        "description": "A mild February night by a roadside pond in Mississippi. Tiny tan frogs call in turn, each throat swelling into a pale bubble. A child's torch comes over the water to find one, and the whole pond falls silent. Only when the light goes back down does the smallest frog start again, right beside the boots. "
                       "#frogs #mississippi #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

# the ramps this picture uses
pk.register_ramps({
    'ms_carngold': pk.make_ramp(['#3C1C30', '#80481E', '#C8861C', '#F2B830', '#FFE07C', '#FFF8D0']),
    'ms_coral': pk.make_ramp(['#3E1034', '#84264A', '#CC4C56', '#F2806C', '#FCBE9C', '#FFEAD2']),
    'ms_darkpine': pk.make_ramp(['#0A1A26', '#14323A', '#28504A', '#4E7658', '#92A270', '#E2DCA6']),
    'ms_wetbrick': pk.make_ramp(['#2A1430', '#582A3A', '#8E4840', '#BC7660', '#DCAE98', '#F6E6DC']),
    'ms_husk': pk.make_ramp(['#402A30', '#78583C', '#B28E54', '#DCBE7C', '#F4E2AE', '#FFFAE0']),
    'ms_bank': pk.make_ramp(['#241A2C', '#4C3838', '#7E6248', '#B49266', '#E0C48E', '#FCEEC4']),
    'ms_seaglaze': pk.make_ramp(['#0E3240', '#1E5E60', '#3E9484', '#7CC0A4', '#C0E2C4', '#F8FAE4']),
    'ms_wetevening': pk.make_ramp(['#10162E', '#232E50', '#42527A', '#7A7C9A', '#C8A894', '#FFE2AC']),
    'ms_pondnight': pk.make_ramp(['#061420', '#0C2A34', '#1C4848', '#42705C', '#96A878', '#F0EAB0']),
    'ms_peeper': pk.make_ramp(['#2E1C24', '#5E4030', '#967046', '#C8A064', '#ECD096', '#FFF4CE']),
    'ms_peepernight': pk.make_ramp(['#12123A', '#242A62', '#3E4A8A', '#6A74B0', '#A6A6CE', '#E6DCE6']),
    'ms_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'ms_lamp': pk.make_ramp(['#44243C', '#8C4838', '#D48436', '#F8BA54', '#FFE092', '#FFF9DE']),
    'ms_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'ms_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'ms_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'ms_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'ms_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
})
# drawn in quarter steps
FINE = ('ms_wetevening', 'ms_pondnight', 'ms_peepernight')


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


# ---- the plan of each version
# sky: (row, step) stops; far: row of the far shore; spit: outline of the near bank the two stand on; feet: the row of their boots; kid, adult: middle columns; house: left column and row of its foot;
# frogs: name, size, column of the hind foot, row of the feet, the way it faces; torch: the way of the light over the water, (column, row, half width, half height)
PLAN = {
    False: dict(sky=[(0, 1.8), (12, 2.2), (25, 3.0), (33, 4.2), (40, 5.4)], far=40, feet=44, kid=46, adult=52, house=(12, 40),
                spit=[(32, 46), (36, 44.6), (47, 43.6), (64, 42.6), (64, 48), (54, 47.6), (45, 47.4), (38, 47.2)],
                frogs=[('reed', 'mid', 3, 50, 1), ('leaf', 'big', 10, 59, 1), ('stalk', 'big', 48, 58, -1), ('raft', 'mid', 32, 54, -1), ('boots', 'tiny', 33, 45, 1)],
                torch=[(42.4, 45, 3.2, 1.4), (37, 47.5, 5, 2.2), (31, 50.5, 8, 3.4), (26, 53.5, 10.5, 4.8), (20, 55.6, 13, 6)]),
    True: dict(sky=[(0, 1.6), (12, 2.4), (22, 3.8), (30, 5.4)], far=30, feet=35, kid=43, adult=49, house=(11, 30),
               spit=[(29, 37), (33, 35.6), (44, 34.6), (64, 33.4), (64, 40), (54, 39.4), (43, 38.6), (35, 38.2)],
               frogs=[('reed', 'mid', 3, 43, 1), ('leaf', 'big', 12, 53, 1), ('stalk', 'big', 46, 54, -1), ('raft', 'mid', 32, 46, -1), ('root', 'mid', 25, 61, 1), ('boots', 'tiny', 30, 36, 1)],
               torch=[(39.4, 36, 3.2, 1.4), (34, 39.4, 5, 2.4), (29, 42.8, 8, 3.6), (24.5, 46.4, 10.5, 5), (21, 49.6, 13, 6.4)]),
}


def at_pose(table, p):
    return table[max(q for q in table if q <= p)]


def disc(x, y, a, b):
    return ((XX + .5 - x) / a) ** 2 + ((YY + .5 - y) / b) ** 2 <= 1


def bent(T, pts, name, step):
    """A stalk or blade one pixel wide through a few points, broken where they turn."""
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = int(max(abs(x1 - x0), abs(y1 - y0), 1))
        for i in range(n + 1):
            T.dot(x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n, name, step)


# ---- sky, far shore, house
STARS = {True: [(6, 5, 6.4), (14, 11, 5.4), (24, 4, 6.8), (31, 12, 6.0), (41, 6, 5.0), (52, 9, 7.0), (57, 3, 5.4), (36, 17, 5.6), (19, 16, 5.2), (46, 15, 5.4), (11, 2, 4.6), (34, 2, 5.0), (56, 18, 5.6)], False: [(6, 4, 6.6), (11, 14, 5.6), (52, 11, 6.2), (57, 3, 5.4), (56, 19, 5.4)]}


def water_step(art):
    """The pond carries the sky's light: pale under the far shore, deep blue close by."""
    f = PLAN[art]['far']
    return np.interp(YY, [f, f + 5, f + 14, 63], [5.0, 4.2, 3.2, 2.2])


def backdrop(T, art):
    P = PLAN[art]
    f = P['far']
    T.put(YY < f, 'ms_peepernight', whole(sky_steps(P['sky'], YY), 4))
    for x, y, s in STARS[art]:
        T.dot(x, y, 'ms_peepernight', s)
    # woods far off: a soft uneven line, rounded crowns and a few pines
    top = f - 4.2 - 2.6 * vn(XX[0] / 6, 0 * XX[0], 1.0, 3) - 1.2 * vn(XX[0] / 2, 0 * XX[0], 1.0, 9)
    T.put((YY >= np.round(top)) & (YY < f), 'ms_peepernight', 1.6)
    T.put((YY >= np.round(top + 2.4 + vn(XX[0] / 3, 0 * XX[0], 1.0, 5))) & (YY < f), 'ms_pondnight', 1.6)
    house(T, *P['house'])
    T.put(box(9, f - 1, 57, f - 1), 'ms_pondnight', 2.8)                      # the verge of the road behind the pond
    # the pond
    T.put(YY >= f, 'ms_peepernight', whole(water_step(art), 4))
    n = vn(XX / 7, YY / .9, 1.0, 21)
    T.lift((YY > f + 1) & (n > .70), whole(np.clip((n - .70) * 5, .5, 1.1), 2))
    T.lift((YY > f + 1) & (n < .24), -.6)
    T.put(YY == f, 'ms_pondnight', 1.4)
    T.put((YY == f + 1) & (vn(XX / 3, YY, 1.0, 8) > .42), 'ms_pondnight', 1.8)


def house(T, x, foot):
    """A plain one-storey farmhouse, small with distance: tin roof, porch in shade, one lit window."""
    T.put(box(x + 1, foot - 5, x + 16, foot - 2), 'ms_wetevening', 3.0)
    T.put(box(x + 11, foot - 5, x + 16, foot - 2), 'ms_wetevening', 2.0)
    for j, (a, b) in enumerate(((4, 14), (3, 15), (1, 16), (0, 17))):
        T.put(box(x + a, foot - 9 + j, x + b, foot - 9 + j), 'ms_steel', 4.8 - .5 * j)
    T.put(box(x + 13, foot - 11, x + 14, foot - 9), 'ms_wetbrick', 3.4)
    T.put(box(x + 5, foot - 4, x + 7, foot - 3), 'ms_lamp', 8.0)
    T.put(box(x + 6, foot - 4, x + 6, foot - 3), 'ms_lamp', 9.0)


def window_light(T, art):
    """The window's gold on the water, a streak broken into level dashes of unlike width."""
    x, f = PLAN[art]['house'][0] + 6, PLAN[art]['far']
    for dy, a, b, s in ((2, -1, 1, 7.4), (3, -1, 0, 6.6), (5, -2, 1, 6.6), (7, 0, 2, 5.8), (8, -1, 1, 5.4), (11, -2, 0, 4.8)):
        T.put(box(x + a, f + dy, x + b, f + dy), 'ms_lamp', s)


# ---- reeds
def cattail(T, x, foot, top, lean, tone):
    """A winter cattail: a tan stalk that leans, a brown head with its bare tip."""
    bent(T, [(x, foot), (x + lean * .3, (foot + top) / 2), (x + lean, top)], 'ms_husk', tone)
    T.put(box(round(x + lean), top + 2, round(x + lean) + 1, top + 6), 'ms_bank', 3.2)
    T.put(box(round(x + lean) + 1, top + 2, round(x + lean) + 1, top + 5), 'ms_bank', 4.4)


def reeds(T, art):
    P = PLAN[art]
    f = P['far']
    for x, foot, top, lean, tone in ((1, f + 15, f - 27, 1, 3.2), (4, f + 12, f - 17, 4, 4.0), (63, f + 16, f - 23, -1, 3.2)):
        cattail(T, x, foot, top, lean, tone)
    bent(T, [(61, f + 12), (61, f - 1), (60, f - 7), (57, f - 10)], 'ms_husk', 3.8)      # one bent over
    for x, foot, top, dx in ((2, f + 14, f + 4, 1), (7, f + 13, f + 2, 2), (4, f + 13, f + 6, -2), (60, f + 15, f + 6, -2), (62, f + 15, f + 1, 1)):      # this year's green
        bent(T, [(x, foot), (x + dx * .4, (foot + top) / 2), (x + dx, top)], 'ms_darkpine', 5.4)


def bank(T, art):
    P = PLAN[art]
    on = poly(P['spit'])
    T.put(on, 'ms_pondnight', 3.0)
    T.lift(on & (vn(XX / 2, YY / 1.2, 1.0, 13) > .62), .8)
    T.lift(on & ~shifted(on, 0, 1), 1.0)
    T.put(shifted(on, 0, 1) & ~on, 'ms_pondnight', .8)
    for x, h in ((60, 5), (63, 4)):
        y = np.argmax(on[:, min(63, x)])
        bent(T, [(x, y), (x + (1 if x % 2 else -1), y - h)], 'ms_husk', 3.6)


# ---- frogs, facing right. B lit back, b body, d shade, h folded leg, H its lit edge, k the dark stripe through the eye, E eye ring, e pupil, t throat, f foot
FROG = {
    'big': ['...........EE...',
            '..........BEeBB.',
            '.......BBBBBBBBB',
            '.....BBBbbbbkkkb',
            '....BbbbbbbbbBtt',
            '..HHHHdbbbbbbttt',
            '.HhhhhHdbbbbttt.',
            'HhddhhHdbbdbbt..',
            'HdHHHHddbd.bb...',
            '.ffffffd..ffff..'],
    'mid': ['.......EE..',
            '......BEeB.',
            '....BBBBBkb',
            '..HHbbbbbtt',
            '.HhhHdbbtt.',
            'HdHHddbdb..',
            '.ffff..fff.'],
    'tiny': ['..Ee.',
             '.BBbb',
             'Hhdbt'],
}
CHIN = {'big': (14.4, 6.2), 'mid': (9.8, 4.2), 'tiny': (5.0, 2.0)}            # middle of the throat when full
BUBBLE = {'big': (1.6, 2.3, 3.0), 'mid': (1.1, 1.6, 2.1), 'tiny': (.7, 1.0, 1.4)}


def frog(T, how, x, foot, face, call, lit=0.0):
    """One peeper: call is 0 for a flat throat to 3 for a full one."""
    rows = FROG[how]
    w = len(rows[0])
    s = .3 * lit
    ink = dict(B=('ms_peeper', 6.4 + s), b=('ms_peeper', 4.4 + s), d=('ms_peeper', 2.0 + s), h=('ms_peeper', 5.2 + s), H=('ms_peeper', 7.0 + s), k=('ms_peeper', 2.2 + s),
               E=('ms_carngold', 6.6), e=('ms_hair', 0), t=('ms_peeper', 7.4 + s), f=('ms_peeper', 6.6 + s))
    T.sprite(rows, x, foot, ink, face < 0)
    if call:
        cx, cy = CHIN[how]
        r = BUBBLE[how][call - 1]
        cx = cx + (r - BUBBLE[how][0]) * .7
        X = x + cx if face > 0 else x + w - cx
        Y = foot - len(rows) + 1 + cy
        on = disc(X, Y, r, r)
        T.put(on, 'ms_peeper', 8.2 + s)                                       # a soft edge
        T.put(on & disc(X, Y - .3, max(r - .7, .6), max(r - .7, .6)), 'ms_paint_cream', 7.6 + s)


def perch(T, how, name, x, foot, face):
    """What the frog sits on: it tells how small the frog is."""
    leaf = dict(o=('ms_wetbrick', 3.4), O=('ms_wetbrick', 4.4), v=('ms_wetbrick', 6.0), d=('ms_peepernight', 1.0))
    if name == 'leaf':                                                        # a fallen oak leaf afloat, with lobes, a middle vein and a stem
        T.sprite(['....ooo....oo..oo...', '..ooOOOooooOOooOOoo.', 'vvvvvvvvvvvvvvvvvvoo', '..oOOOooOOOooOOoooo.', '...dooo.doooddood...', '.....ddddddd.dd.....'], x - 2, foot + 4, leaf, face < 0)
    elif name == 'stalk':                                                     # a broken cattail stalk lying over the water
        for d, s in ((0, 6.2), (1, 4.6), (2, 2.8)):
            bent(T, [(x - 6, foot + 4 + d), (x + 6, foot + 1 + d), (63, foot - 1 + d)], 'ms_husk', s)
    elif name in ('raft', 'root'):
        T.sprite(['..oo..ooo.oo.', 'vvvvvvvvvvvvo', '.oOOooOOooOo.', '..ddd.dddd...'], x - 1, foot + 2, leaf, face < 0)
    elif name == 'reed':                                                      # a bent stalk
        for d, s in ((0, 5.2), (1, 3.2)):
            bent(T, [(0, foot + 3 + d), (x + 4, foot + 1 + d), (x + 11, foot + 2 + d)], 'ms_husk', s)


# ---- the two on the bank, facing left. s skin, n nose, e eye, h hair
ADULT = ['..ww...',
         '.wwww..',
         '.WWWW..',
         '.sesh..',
         'nsssh..',
         '.sss...',
         '.CCCCC.',
         '.cccccc',
         '.cccccc',
         '.cccccc',
         '.cccccc',
         '.ccccc.',
         '.jj.jj.',
         '.jj.jj.',
         '.jj.jj.',
         '.bb.bb.',
         'bbbbbb.']
KID = ['..tt..',
       '.tttt.',
       '.sesh.',
       'nsssh.',
       '.sss..',
       '.YYYY.',
       '.yyyyy',
       '.yyyyy',
       '.yyyyy',
       '.j.jj.',
       '.r.rr.',
       'rr.rr.']
ARMS = {}                                                                     # the length of every arm drawn, shoulder to hand


def limb(T, who, long, a, e, c, cloth, skin):
    """An arm one pixel wide in two straight parts, shoulder a, elbow e, hand c; the build stops when it is not as long as in the other poses."""
    n = float(np.hypot(e[0] - a[0], e[1] - a[1]) + np.hypot(c[0] - e[0], c[1] - e[1]))
    assert abs(n - long) < .3, (who, round(n, 2))
    ARMS.setdefault(who, set()).add(round(n, 1))
    bent(T, [a, e, c], *cloth)
    T.dot(*c, 'ms_skin', skin)


HAND = {0: (-3, -3), 1: (-3, -4), 2: (-3, -5)}                                # the child's hand from its own middle, the light pointing down, forward and down, forward
LENS = {0: [(-4, -2), (-5, -1)], 1: [(-4, -4), (-5, -3), (-6, -3)], 2: [(-4, -5), (-5, -5), (-6, -5)]}


def people(T, art, aim):
    """A child with an electric torch and a grown-up who holds the other hand."""
    P = PLAN[art]
    f, k, a = P['feet'], P['kid'], P['adult']
    big = dict(w=('ms_steel', 6.6), W=('ms_steel', 5.0), e=('ms_hair', 0), s=('ms_skin', 4.0), n=('ms_skin', 4.6), h=('ms_hair', .6), c=('ms_seaglaze', 3.8), C=('ms_seaglaze', 5.6), j=('ms_denim', 2.8), b=('ms_hair', 1.8))
    small = dict(t=('ms_coral', 5.2), e=('ms_hair', 0), s=('ms_skin', 4.4), n=('ms_skin', 5.0), h=('ms_hair', .6), y=('ms_carngold', 4.8), Y=('ms_carngold', 6.4), j=('ms_denim', 3.4), r=('ms_cloth_red', 4.4))
    pose = min(aim, 2)
    T.sprite(ADULT, a - 3, f, big)
    limb(T, 'adult far', 5.4, (a - 2, f - 10), (a - 1, f - 7), (a - 2, f - 5), ('ms_seaglaze', 5.4), 4.8)
    limb(T, 'adult near', 5.4, (a + 2, f - 10), (a + 3, f - 7), (a + 2, f - 5), ('ms_seaglaze', 5.4), 4.8)
    T.sprite(KID, k - 3, f, small)
    limb(T, 'child near', 4.2, (k + 1, f - 6), (k + 1, f - 4), (k + 3, f - 5), ('ms_carngold', 7.0), 5.4)
    x, y = HAND[pose]
    limb(T, 'child torch', 4.2, (k - 1, f - 6), (k - 1, f - 4), (k + x, f + y), ('ms_carngold', 7.0), 4.4)
    L = LENS[pose]
    for i, (x, y) in enumerate(L):
        T.dot(k + x, f + y, *(('ms_lamp', 10) if i == len(L) - 1 else ('ms_steel', 6.4)))


TORCH = {0: 0, 8: 1, 9: 2, 10: 3, 11: 4, 18: 3, 19: 2, 20: 1, 21: 0}
# the poses in which each frog begins a call; a call takes six
CALLS = {'boots': (22, 28, 2), 'reed': (25, 31, 5), 'leaf': (27, 1), 'stalk': (29, 3), 'raft': (24, 30, 4), 'root': (26, 0)}
SWELL = (1, 2, 3, 3, 2, 1)


def call_of(name, p):
    for a in CALLS[name]:
        k = (p - a) % BEATS
        if k < 6:
            return SWELL[k], k
    return 0, None


WARM = np.array([240., 190, 74])


def ring(T, art, x, y, k, small):
    """One ring over the water: a flat broken ellipse that widens and fades."""
    a = (6, 9, 12.5, 16)[k] * (.65 if small else 1)
    d = np.hypot((XX + .5 - x) / a, (YY + .5 - y) / (a * .34))
    on = (np.abs(d - 1) < .1 + .55 / a) & T.isa('ms_peepernight') & (YY > PLAN[art]['far'] + 1)
    T.lift(on, (2.2, 2.0, 1.5, .8)[k])


def scene(p, art):
    p %= BEATS
    P = PLAN[art]
    T = still(art)
    for name, how, x, foot, face in P['frogs']:
        for a in CALLS[name]:
            k = (p - a) % BEATS - 2
            if 0 <= k < 4 and how != 'tiny':
                ring(T, art, x + len(FROG[how][0]) / 2, foot + 2, k, how == 'mid')
    aim = at_pose(TORCH, p)
    x, y, a, b = P['torch'][aim]
    d = np.hypot((XX + .5 - x) / a, (YY + .5 - y) / b)
    glow = np.where(YY > P['far'], np.clip(1.6 - 1.4 * d, 0, 1), 0)
    order = sorted(P['frogs'], key=lambda q: q[3])
    people(T, art, aim)
    for name, how, x0, foot, face in order:
        perch(T, how, name, x0, foot, face)
        frog(T, how, x0, foot, face, call_of(name, p)[0])
    T.lift(glow > 0, whole(1.7 * glow, 2))
    im = np.zeros((N, N, 3))
    T.lay(im)
    w = (whole(glow, 6) * np.where(T.isa('ms_peepernight'), .56, np.where(T.isa('ms_pondnight'), .42, .14)))[..., None]
    im = im * (1 - w) + w * WARM                                # electric light on dark water: warm, soft, no edge
    return im


_STILL = {}


def still(art):
    if art not in _STILL:
        T = Tones()
        backdrop(T, art)
        window_light(T, art)
        bank(T, art)
        reeds(T, art)
        _STILL[art] = T
    return _STILL[art].copy()


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'peeper pond')


if __name__ == '__main__':
    skies = {'night': [(r, pk.shade('ms_peepernight', s)) for r, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
