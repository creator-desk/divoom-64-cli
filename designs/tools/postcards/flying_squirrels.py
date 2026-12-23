"""flying-squirrels: four flying squirrels, a porch rail with room for two, and a feeder nobody means to land on; Wisconsin, held for 28 January 2029, on a 64x64 LED panel.

The picture. A January night in the north woods. At the left a tall red pine, out at the top, with the stub of a broken bough. At the right the corner of a log cabin, one lamp under its eave and a porch rail deep in snow. In front of the rail stands a wooden feeder on a stump: a tray of seeds, one board at the back and a lean-to roof under snow. Behind them dark blue spruces and a few stars. The lamp's warm cone reaches the rail and the feeder; the pine's upper part stays in the blue of the night.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). One squirrel leaps off the pine, opens its skin, glides down in a long line, swings up and lands on the rail: puff. The rail has room for two and is full. Everyone budges up, and the one at the end tips off backwards, falls with all four paws out, opens its skin in fright, sails low along the front of the porch, swings up and lands, puff, on the feeder's roof, right above the seeds.
It sits there with its eyes shut and its chest out, as if that had been the plan. The two on the rail look down at it; the one that was eating looks up, takes a seed and runs up the pine.

How the loop closes. Nothing is put back. The four are alike and each has moved on one place: pine to rail, rail to the rail's end, end of the rail to feeder, feeder to pine. In four loops every one of them has done everything, and every step of the way is in view. The powder comes down again where it was thrown up. A flying squirrel cannot gain height in the air, so the pine's trunk is the only way back to the start.

The face. The rail stands ten rows lower, the pine's stub 22 and the feeder five or six, so that both glides stay below row 28; clock and date stand on plain night sky with the light text pair, and nothing changes at x 10-54 above row 28. The tale is the same in both versions.

Facts, from the natural resources pages of Wisconsin, Minnesota and Connecticut on flying squirrels. The northern flying squirrel lives in the northern third of the state, in conifer and mixed woods, and is listed there as of special concern; it is about 28 cm long, tail and all, and the tail is wide and flat. It moves at night, and in harsh weather flying squirrels feed and den together. Most glides are 6 to 9 m; before landing it flips its tail up and holds its body back to brake. Flying squirrels are frequent visitors at bird feeders, and some people light theirs to watch them (Minnesota); Wisconsin's page says that of the southern species, so a northern one at a feeder is the freedom taken here.

Sizes. A squirrel is 14 px long in the air and 9 px high when it sits: about 50 px to the metre.

Where it departs from them. At that scale the rail would be 54 cm long, the pine 12 cm thick and the logs 8 cm: rail, pine, cabin and spruces are drawn far smaller than the animals. The glides are a metre long instead of many. On the second one the swing up at the end is higher than a real glide allows.

Set here for the series: the light text pair on `wi_squirrelnight` on a built face; `lamplight` and `lit` (a painting in its own colours shown by moonlight and one lamp), `puff` with `POWDER`, `spruce`, `pine`, `cabin`, `porch`, `feeder`, and the squirrel in fourteen hand-drawn views.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'flying-squirrels'
FRAMES, SPEED = 48, 200
META = {"title": "Night Visitors", "category": "nature",
        "description": "Flying squirrels glide one after another from a pine to the lamplit porch of a cabin in Wisconsin's north woods, big dark eyes, snow puffing off the rail. There is only room for two: whoever is pushed off sails round to the bird feeder. "
                       "#flyingsquirrel #wisconsin #pixelart"}
# the series' text pair for dusk, night and lamplight: clock, date
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this design
    'wi_squirrelnight': pk.make_ramp(['#071022', '#0C2140', '#164066', '#37708F', '#7DAEBE', '#DCEFEA']),   # a northwoods night with moonlight in the frost: ink teal (0-1), deep blue (2-4), frost blue (6-8)
    'wi_flyer': pk.make_ramp(['#20141E', '#4E3C44', '#7E675C', '#AE9478', '#E4CDA8', '#FFF6E4']),   # northern flying squirrel: plum shade (0-1), grey brown (3-5), sand (6-7), cream belly (9-10)
    'wi_cabinlog': pk.make_ramp(['#2A1A1C', '#573A30', '#8A6044', '#B98A5E', '#E0BC8A', '#F8E6C4']),   # peeled logs, a neutral wood to be lit: dark chink (0-1), brown (3-5), pale end grain (8-10)
    # ---- from the opener of the series, unchanged
    'wi_sailcloth': pk.make_ramp(['#46588E', '#7E94BE', '#B4C6DC', '#E2E6E6', '#F8F2E2', '#FFFEF6']),
    'wi_bark': pk.make_ramp(['#1E1626', '#3C2C38', '#62484A', '#8E6C60', '#BC9A80', '#EACDA8']),
    'wi_corkbark': pk.make_ramp(['#2A1626', '#562C2E', '#8A4A38', '#B87454', '#D8A684', '#F2DAC0']),
    'wi_flesh': pk.make_ramp(['#3A1428', '#7A2C3C', '#B85C62', '#DE9490', '#F4C2B4', '#FFE8DC']),
    'wi_iron': pk.make_ramp(['#1C1626', '#3C2A34', '#6A4238', '#9E6444', '#D09468', '#F6D2A2']),
    'wi_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
    'wi_globelamp': pk.make_ramp(['#3C1C34', '#8A4430', '#D88A3C', '#F8C466', '#FFE8A8', '#FFFBE8']),
    'wi_hemlock': pk.make_ramp(['#0A1A28', '#14302E', '#26503E', '#4A7654', '#86A47C', '#D6E0BE']),
})
# drawn in quarter steps
FINE = ('wi_squirrelnight')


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


# ---- the squirrels, drawn by hand looking right (the climbing one: belly to a trunk on its left); letters are tones of INK
SIT = ['....aa.a..',
       '....blll..',
       '....bbgkb.',
       '.uu.bbkkb.',
       'uttdbbbccn',
       'dttdbbblw.',
       'dttdbbblwp',
       '.dtdbbbww.',
       '..ddbbwpp.']
EAT = SIT[:5] + ['dttdbbblpy',
                 'dttdbbblpy',
                 '.dtdbbbww.',
                 '..ddbbwpp.']
CHEW = SIT[:4] + ['uttdbbbccy',
                  'dttdbbblpy',
                  'dttdbbblw.',
                  '.dtdbbbww.',
                  '..ddbbwpp.']
LOOKUP = ['...aa.a...',
          '....blgkbn',
          '....bbkkc.',
          '.uu.bbbcc.'] + SIT[4:]
LOOKUP[4] = 'uttdbbblw.'
PROUD = ['....a.a...',
         '....blllb.',
         '.uu.bbbbbn',
         'uttubkkbc.',
         'uttdbbccc.',
         'dttdbblwww',
         'dttdbblwwp',
         '.dddbbbww.',
         '...dbbwpp.']
WATCH = ['..........',
         '.....aa.a.',
         '.....blll.',
         '.uu.bbbgkb',
         'uttdbbbkkb',
         'dttdbbbccn',
         'dttdbbblw.',
         '.dtdbbbww.',
         '..ddbbwpp.']
GLIDE = ['........a.a...',
         '.......blllb..',
         'uuut.bbbbbgkb.',
         'dtttbbbbbbkkb.',
         '...mwwwwwwsccn',
         '..mswwwwwwwwm.',
         '.mswwwwwwwwwm.',
         '.pmmmmmmmmmmpp']
DIVE = ['uu............',
        'dtt...........',
        '.dttbb........',
        '...bbbbb.a.a..',
        '..mwwbbbblll..',
        '..mwwwwbbbgkb.',
        '.mswwwwwbbkkb.',
        '.pmmwwwwwwsccn',
        '....mmmwwwwm..',
        '.......mmmpp..']
FLARE = ['.......a.a..',
         '......blllb.',
         '.....bbbgkb.',
         '....bbbbkkb.',
         '...bbbwwsccn',
         '..bbbwwwwwpp',
         '..bbwwwwwm..',
         '.tbbwwwwm...',
         'tt.mmwwpp...',
         'ut..........']
LEAP = ['........a.a...',
        'uut...bbllll..',
        'dttttbbbbbgkb.',
        '..ddbbbbbbkkb.',
        '...bbwwwwwsccn',
        '.pp........pp.']
LAND = ['.......a.a..',
        'uu.....blll.',
        'dtt..bbbgkb.',
        '.dttbbbbkkb.',
        '..dbbbbbbccn',
        '..dbbbbwww..',
        '..ddbbwwwwp.',
        '..dppwwwwpp.']
TIP = ['......aa.a..',
       '.......bllb.',
       '......bbgkb.',
       '.....bbbkkb.',
       '....bbbbcccn',
       '...bbbbwww.p',
       '.ttbbbbwwwp.',
       'uttdbbwwp...',
       'ttdd....pp..']
FALL = ['..ttu........',
        '..tt....a.a..',
        '..ttd...blll.',
        '..ttbbbbbgkb.',
        '...bbbbbbkkb.',
        '...bbwwwwwccn',
        '..pbwwwwwwwp.',
        'pp...p..p..pp']
CLIMB = ['..nb..',
         '.cbkb.',
         '.ckkb.',
         '.cgkba',
         '.cbbb.',
         'pwbbba',
         'pwbbb.',
         '.wbbbb',
         '.wbbbb',
         'pwbbb.',
         'p.btt.',
         '...dtu',
         '....tt']
CLIMB[1:4] = ['.cbbb.', '.ckgb.', '.ckkba']
CLIMB2 = CLIMB[:6] + ['pwbbbb', 'pwbbb.', '..btt.', '...dtu', '...dtu']
# the same with a seed held at the mouth
SEEDLEAP = LEAP[:5] + ['.pp........ppy']
SEEDUP, SEEDUP2 = (['.ynb..'] + c[1:] for c in (CLIMB, CLIMB2))


# ---- the plan of each version
# sky: steps by row; tree: rows the far trees' tops lie lower than in the art; lamp: the middle of the lamp's glass; rail: the row under the feet on the porch rail; roof: the row under the feet on the
# feeder's roof; tray: the row under the feet in its tray; perch: the row under the feet on the broken bough of the pine; eave: the lower edge of the cabin's eave
PLAN = {
    True: dict(sky=[(0, 1.6), (14, 2.6), (30, 4.4), (46, 5.4)], tree=0, lamp=(54, 21), rail=33, roof=41, tray=56, perch=14, eave=13),
    False: dict(sky=[(0, 1.2), (14, 1.8), (26, 2.7), (36, 4.2), (50, 5.2)], tree=15, lamp=(58, 31), rail=43, roof=47, tray=61, perch=36, eave=25),
}
MOON, LAMP = np.array([.35, .46, .72]), np.array([1.05, .76, .42])              # what the night and the lamp give to a white thing


def at_pose(table, p):
    return table[max(q for q in table if q <= p)]


def lamplight(art):
    """How strongly the lamp falls on every pixel, 0 to 1 in twelfths: a wide cone under its hood, fading with distance."""
    x, y = PLAN[art]['lamp']
    dx, dy = XX - x, YY - y
    d = np.hypot(dx, dy * 1.05)
    down = np.clip((dy + .30 * np.abs(dx) + 5.0) / (.46 * d + 5), 0, 1)
    w = np.clip(1.12 - d / 98, 0, 1) ** 1.3 * down
    return np.round(np.clip(w, 0, 1) * 12) / 12


def lit(T, im, W, night=1.0):
    """Lay a painting made in its own colours over im as moonlight and lamplight show it."""
    own = np.zeros((N, N, 3))
    T.lay(own)
    on = T.step >= 0
    light = MOON * (1 - .72 * W[..., None]) * night + LAMP * W[..., None]
    im[on] = np.clip(own * light, 0, 255)[on]


# ---- the wood
STARS = [(17, 4, 6.6), (27, 9, 5.6), (36, 3, 7.0), (44, 6, 5.6), (22, 15, 5.4), (13, 9, 5.6)]
FACE_STARS = [(8, 5, 6.0), (57, 6, 6.6), (61, 14, 5.6), (10, 19, 5.4)]
# far spruces: column, row of the tip, half their width at the foot, step
FAR = [(12, 19, 4.6, 3.4), (21, 23, 4.0, 3.6), (29, 16, 5.0, 3.4), (38, 21, 4.4, 3.6), (45, 15, 4.8, 3.4), (52, 19, 4.6, 3.6)]
NEAR = [(17, 11, 5.6, 2.3), (33, 25, 4.4, 2.5), (41, 9, 5.8, 2.2)]


def spruce(T, x, top, wide, step, foot, seed):
    """A narrow spruce: boughs on alternate sides, each hanging a little, a line of snow on some."""
    for y in range(int(top), foot + 1):
        t = (y - top) / max(1, foot - top)
        for side in (-1, 1):
            k = (y - top + (2 if side > 0 else 0) + seed) % 4
            r = (.6 + wide * t ** .8) * (.55 + .15 * k)
            r = int(round(r)) if y > top + 1 else 0
            for i in range(r + 1):
                tone = step - .3 * (k == 0) + .3 * (i == r)
                T.dot(x + side * i, y, 'wi_squirrelnight', tone)
            if k == 0 and r >= 2 and y > top + 2 and (y // 4 * 7 + (side > 0) * 3 + seed) % 5 < 3:
                for i in range(r - 1, r + 1):
                    T.dot(x + side * i, y, 'wi_squirrelnight', step + 1.7)


def wood(T, art):
    P = PLAN[art]
    T.put(np.ones((N, N), bool), 'wi_squirrelnight', whole(sky_steps(P['sky'], YY), 4))
    for x, y, v in (STARS if art else FACE_STARS):
        T.dot(x, y, 'wi_squirrelnight', v)
    for i, (x, y, w, s) in enumerate(FAR):
        spruce(T, x, y + P['tree'], w, s, 50, i)
    for i, (x, y, w, s) in enumerate(NEAR):
        spruce(T, x, y + (P['tree'] if y > 20 else 19 if not art else 0), w * (1 if art else .8), s, 54, i + 1)


# ---- pine, cabin, porch, ground: painted in their own colours, lit afterwards
def ground(T, art):
    r = PLAN[art]['rail']
    top = r + (22 if art else 20) - (4 if art else 7) * np.clip((31 - XX) / 7, 0, 1) + np.round(1.4 * np.sin(XX / 9.0 + 1.0) + .6 * np.sin(XX / 4.1)) 
    d = YY - top
    T.put(d >= 0, 'wi_sailcloth', whole(7.2 - .8 * (d == 0) * 0 - .9 * (vn(XX / 2.4, YY, 4.0, 3) > .58) - .25 * np.clip(d - 3, 0, 6), 2))


def pine(T, art):
    """The near pine at the left border, out at the top, with one short broken bough that carries snow."""
    x1 = 5.0 + .9 * (YY > 52) + .8 * (YY > 58)
    on = XX <= x1
    plate = vn(XX / 1.5, YY / 4.6, 1.0, 21)
    T.put(on, 'wi_corkbark', whole(4.0 + 1.3 * (plate > .52) - 1.9 * (vn(XX / 1.1, YY / 5.2, 1.0, 9) > .66) + .9 * (XX > x1 - 1), 2))
    T.put(on & (XX < 1) & (vn(0 * XX, YY / 5, 1.0, 4) > .35), 'wi_sailcloth', 6.6)
    y = PLAN[art]['perch'] + 1
    T.put(box(6, y + 1, 10, y + 2) | box(6, y + 3, 7, y + 3), 'wi_bark', 4.0)
    T.put(box(6, y, 11, y), 'wi_sailcloth', 8.6)
    T.put(box(8, y + 1, 11, y + 1), 'wi_sailcloth', 6.4)


def bough(T):
    """The end of a bough of the pine, hanging in from the top: long needles in tufts, snow on the upper side."""
    for x, y, n in ((5, 0, 3), (8, 0, 4), (11, 1, 4), (14, 1, 3), (16, 2, 2)):
        for i in range(-1, 2):
            for k in range(n - abs(i)):
                T.dot(x + i + (k > 1) * (1 if i > 0 else -1 if i < 0 else 0), y + k, 'wi_hemlock', 5.0 - .7 * (k > 1) - .8 * (i == 0))
    for x, y in ((6, 0), (7, 0), (10, 0), (11, 0), (12, 0), (14, 0), (15, 1)):
        T.dot(x, y, 'wi_sailcloth', 7.0)


def cabin(T, art):
    """The corner of the cabin: stacked logs, their round ends in one row, a roof edge deep in snow."""
    P = PLAN[art]
    e, foot, x0 = P['eave'], P['rail'] + 13, 57 if art else 60
    for y in range(e, foot + 1):
        k = (y - e) % 4
        T.put(box(x0, y, 63, y), 'wi_cabinlog', (3.6, 3.1, 2.4, .7)[k])
    for j, y in enumerate(range(e, foot, 4)):                                   # log ends, unlike in width
        a = x0 - 3 + (j % 3 == 1)
        T.put(box(a, y, x0, y + 2), 'wi_cabinlog', 5.4)
        T.put(box(a + 1, y + 1, x0 - 1, y + 1), 'wi_cabinlog', 6.6)
        T.put(box(a, y + 3, x0, y + 3), 'wi_cabinlog', .8)
    # the eave: board, snow with a rounded lip
    a = x0 - 9
    T.put(box(a, e - 2, 63, e - 1), 'wi_cabinlog', 3.0)
    T.put(box(a, e - 2, 63, e - 2), 'wi_cabinlog', 4.6)
    lip = e - 3 - np.round(np.clip((XX - a) * .42 + 2, 0, 9))
    T.put((XX >= a - 1) & (YY <= e - 3) & (YY >= lip), 'wi_sailcloth', whole(8.4 - .55 * (YY - lip), 2))
    T.put(box(a - 1, e - 2, a - 1, e - 2), 'wi_sailcloth', 6.0)


def lantern(T, art):
    x, y = PLAN[art]['lamp']
    T.put(box(x - 1, y - 4, x + 3, y - 4), 'wi_iron', 2.0)                     # an arm from the wall
    T.put(box(x - 2, y - 3, x + 2, y - 3) | box(x - 1, y - 4, x + 1, y - 4), 'wi_iron', 3.0)


def porch(T, art):
    """The deck, its dark foot, and the rail: a log under a deep cushion of snow, its right end free above the steps."""
    r = PLAN[art]['rail']
    a, b = 28, 54
    deck = r + 13
    T.put(box(a - 2, deck, 63, deck + 1), 'wi_sailcloth', 7.6)
    T.put(box(a - 2, deck + 2, 63, deck + 2), 'wi_cabinlog', 4.0)
    T.put(box(a - 1, deck + 3, 63, 63), 'wi_cabinlog', 1.0)
    for x in range(a + 4, b - 3, 4):
        T.put(box(x, r + 7, x, deck - 1), 'wi_cabinlog', 4.0)
    T.put(box(a, r + 7, a + 1, deck), 'wi_cabinlog', 5.0)
    T.put(box(b - 2, r + 7, b, deck), 'wi_cabinlog', 5.6)
    T.put(box(a, r + 4, b, r + 6), 'wi_cabinlog', 4.6)
    T.put(box(a, r + 4, b, r + 4), 'wi_cabinlog', 3.0)
    T.put(box(a, r + 6, b, r + 6), 'wi_cabinlog', 3.0)
    top = r + 1 + (XX <= a) + (XX >= b)
    T.put((XX >= a - 1) & (XX <= b + 1) & (YY >= top) & (YY <= r + 4 - ((XX < a) | (XX > b))), 'wi_sailcloth', whole(8.8 - .9 * (YY - top), 2))
    T.put(box(a + 3, r + 5, a + 7, r + 5) | box(a + 13, r + 5, a + 15, r + 5), 'wi_sailcloth', 6.0)


def feeder(T, art):
    """A tray on a stump, one wide board at its back right corner and a lean-to roof under snow; open in front and at the left."""
    P = PLAN[art]
    t, r = P['tray'], P['roof']
    T.put(box(15, t + 3, 23, 63), 'wi_bark', 4.4)
    T.put(box(15, t + 3, 16, 63) | box(19, t + 4, 19, 63), 'wi_bark', 3.0)
    T.put(box(23, r + 4, 25, t), 'wi_cabinlog', 4.6)
    T.put(box(25, r + 4, 25, t), 'wi_cabinlog', 6.0)
    T.put(box(11, t + 1, 26, t + 2), 'wi_cabinlog', 5.6)
    T.put(box(11, t + 2, 26, t + 2), 'wi_cabinlog', 3.6)
    under = r + 4 - np.round((XX - 10) * .16)
    T.put((XX >= 9) & (XX <= 26) & (YY >= under) & (YY <= under + 1), 'wi_cabinlog', 5.0)
    T.put((XX >= 9) & (XX <= 26) & (YY == under + 1), 'wi_cabinlog', 2.6)
    top = r + 1 - np.round((XX - 14) * .12) + (XX <= 9) + (XX >= 26)
    T.put((XX >= 9) & (XX <= 26) & (YY >= top) & (YY < under), 'wi_sailcloth', whole(9.0 - .8 * (YY - top), 2))
    # seeds: a low heap on the tray
    for x, h in ((13, 1), (14, 1), (15, 2), (16, 2), (17, 3), (18, 2), (19, 3), (20, 3), (21, 2), (22, 1)):
        T.put(box(x, t + 1 - h, x, t), 'wi_paint_yellow', 5.8)
    for x, y in ((14, 0), (16, -1), (17, 0), (19, -1), (21, 0)):
        T.dot(x, t + y, 'wi_paint_yellow', 2.6)


# ---- the squirrels at work
INK = {'a': ('wi_flyer', 3.4), 'b': ('wi_flyer', 4.4), 'l': ('wi_flyer', 6.0), 'd': ('wi_flyer', 2.4), 't': ('wi_flyer', 4.8), 'u': ('wi_flyer', 6.0), 'm': ('wi_flyer', 2.6), 'w': ('wi_flyer', 9.4),
       's': ('wi_flyer', 8.0), 'k': ('wi_flyer', .2), 'g': ('wi_flyer', 10), 'n': ('wi_flyer', 1.4), 'c': ('wi_flyer', 8.4), 'p': ('wi_flesh', 7.4), 'y': ('wi_paint_yellow', 5.6)}
DOWN = CLIMB2[::-1]


def tale(art):
    """What each of the four does, by pose: drawing, left column, row under the feet, looking left or not."""
    P = PLAN[art]
    q, r, f, t = P['perch'], P['rail'], P['roof'], P['tray']
    A = {0: (SIT, 1, q, 0), 1: (LEAP, 6, q + 1, 0)}
    way = [(DIVE, 10, .22), (DIVE, 14, .55), (GLIDE, 18, .80), (GLIDE, 22, .98), (FLARE, 25, 1.02)] if art else [(DIVE, 10, .55), (GLIDE, 14, .75), (GLIDE, 18, .95), (GLIDE, 22, 1.05), (FLARE, 25, 1.0)]
    for i, (s, x, u) in enumerate(way):
        A[2 + i] = (s, x, round(q + (r - q) * u), 0)
    A.update({7: (LAND, 24, r, 0), 8: (LAND, 26, r, 0), 9: (LAND, 29, r, 0), 10: (LAND, 31, r, 0), 12: (SIT, 33, r, 0), 15: (SIT, 36, r, 1), 16: (WATCH, 36, r, 1), 22: (SIT, 36, r, 1)})
    B = {0: (SIT, 36, r, 1), 8: (SIT, 38, r, 1), 9: (SIT, 41, r, 1), 10: (SIT, 44, r, 1), 14: (WATCH, 45, r, 1), 21: (SIT, 45, r, 1)}
    C = {0: (SIT, 45, r, 1), 9: (SIT, 47, r, 1), 10: (TIP, 49, r + 1, 1), 11: (TIP, 52, r + 4, 1), 12: (FALL, 51, r + 10, 1), 13: (DIVE, 46, r + 17, 1), 14: (GLIDE, 41, r + 18 + art, 1), 15: (GLIDE, 36, r + 18 + 2 * art, 1), 16: (GLIDE, 31, r + 17 + art, 1),
         17: (GLIDE, 26, r + 13 - art, 1), 18: (FLARE, 20, f + 2, 1), 19: (LAND, 16, f, 1), 21: (PROUD, 14, f, 1), 28: (WATCH, 10, f + 1, 1), 29: (DOWN, 9, f + 10, 0), 30: (SIT, 11, t, 1), 31: (EAT, 12, t, 0)}
    D = {0: (EAT, 12, t, 0), 2: (CHEW, 12, t, 0), 4: (EAT, 12, t, 0), 6: (CHEW, 12, t, 0), 8: (SIT, 12, t, 0), 19: (LOOKUP, 12, t, 0), 21: (SIT, 11, t, 1), 22: (SEEDLEAP, 6, t - 1, 1)}
    top = q + 13
    for i, u in enumerate((0, .3, .6, .85)):
        D[23 + i] = (SEEDUP if i % 2 == 0 else SEEDUP2, 6, round(t + 1 + (top - t - 1) * u), 0)
    D.update({27: (SEEDUP, 6, top - 2, 0), 28: (EAT, 1, q, 0), 29: (CHEW, 1, q, 0), 30: (EAT, 1, q, 0), 31: (SIT, 1, q, 0)})
    return A, B, C, D


def squirrel(T, pose):
    rows, x, foot, left = pose
    return T.sprite(rows, x, foot, INK, flip=bool(left))


# powder thrown up where feet come down, by age: h thick, v thin, o a last breath of it
POWDER = [['......................',
           '......................',
           '...hh............hh...',
           '..vhhh.........hhhhv..',
           '.vhhhhhh......hhhhhhv.'],
          ['....v...........v.....',
           '..h...hh......v..hv...',
           '.hhh.hhhh....hhh..hh..',
           'vhhhhhhhv....vhhhhhhh.',
           '..vhhhhv......vhhhhv..',
           '...vvv..........vv....'],
          ['...v...v........v..v..',
           '.v...vv........vv.....',
           'vhv...hhv.....vhv..hv.',
           '.vv..vhv.......v..vhv.',
           '...v...............v..',
           '......................'],
          ['......................',
           'o...o............o....',
           '..oo...oo......o...oo.',
           '.o...oo..........oo..o',
           '......................']]


def puff(im, W, x, foot, age, cols=(0, 22)):
    """Powder snow round a landing: it opens to both sides, thins, and settles where it came from. cols: which columns of it to paint."""
    if not 0 <= age <= 3:
        return
    for j, row in enumerate(POWDER[age]):
        for i, ch in enumerate(row):
            a, b = x + i, foot - len(POWDER[age]) + 1 + j
            if ch != '.' and cols[0] <= i < cols[1] and 0 <= a < N and 0 <= b < N:
                own = np.array([255, 246, 232.]) * np.clip(MOON * 1.25 + LAMP * W[b, a], 0, 1)
                k = {'h': 1.0, 'v': .6, 'o': .35}[ch]
                im[b, a] = im[b, a] * (1 - k) + own * k


START = 4                                                                      # the pose of the tale that is frame 0


def scene(p, art):
    p = (p + START) % BEATS
    P = PLAN[art]
    W = lamplight(art)
    im = np.zeros((N, N, 3))
    T = Tones()
    wood(T, art)
    T.lay(im)
    # the lamp's veil in the frosty air
    x, y = P['lamp']
    a = np.degrees(np.arctan2(x + 1 - XX, YY - y + 3))                          # 0 straight down, 90 level to the left
    beam = np.clip((86 - np.abs(a - 14)) / 26, 0, 1) * np.clip(1.05 - np.hypot(XX - x, YY - y) / 46, 0, 1) ** 1.5
    veil = np.round(beam * 10) / 10 * .40
    im[:] = im * (1 - veil[..., None]) + np.array([236, 160, 84.]) * veil[..., None]
    T = Tones()
    cabin(T, art)
    porch(T, art)
    ground(T, art)
    pine(T, art)
    bough(T)
    lit(T, im, W)
    T = Tones()
    lantern(T, art)
    T.put(box(x - 1, y - 2, x + 1, y), 'wi_globelamp', 9.0)
    T.put(box(x, y - 1, x, y), 'wi_globelamp', 10)
    T.put(box(x - 1, y + 1, x + 1, y + 1), 'wi_iron', 3.4)
    T.lay(im)
    A, B, C, D = (at_pose(t, p) for t in tale(art))
    puff(im, W, 22, P['rail'], p - 7, (11, 22))
    T = Tones()
    for s in (B, C, A) if p < 11 else (B, A):
        squirrel(T, s)
    lit(T, im, W, 1.35)
    puff(im, W, 23, P['rail'], p - 7, (0, 11))
    T = Tones()
    feeder(T, art)
    lit(T, im, W)
    puff(im, W, 11, P['roof'], p - 19)
    T = Tones()
    squirrel(T, D)
    if p >= 11:
        squirrel(T, C)
    lit(T, im, np.maximum(W, .3), 1.4)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'flying squirrels at a feeder')


if __name__ == '__main__':
    skies = {'night in the wood': [(y, pk.shade('wi_squirrelnight', s)) for y, s in PLAN[False]['sky'] if y < 27]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
