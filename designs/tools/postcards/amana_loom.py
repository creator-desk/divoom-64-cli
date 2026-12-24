"""amana-loom: a big old loom clatters in a brick mill in the Amana villages and stops for one thread; Iowa, for 7 February 2029, on a 64x64 LED panel.

The picture. A power loom of dark iron and worn wood, seen from the front, fills most of the panel and is wider than its weaver is tall. Behind and above it stand tall windows with arched heads, dust in their corners and snowy roofs outside; the winter sun falls through them in slanting shafts. The warp comes out of the dark under the arch, through two heddle frames and the reed, and a blanket striped in teal, gold and oat wool grows toward us, goes over the beam and down to the roll. A red shuttle flies from box to box. At the right stands the weaver in a knitted jumper, an apron and plum trousers, hair tied up, head bent to the thread.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). Each beat is one pass: the shuttle flies, the reed beats the new row home, the frames change places, the blanket moves on by a row. The weaver nods along. One pale thread stands up out of the warp. The weaver looks up, lifts a finger, puts the stop lever over, and the loom stands still; the dust hangs in the sun and shines. A careful hand tucks the thread in. A smile, a nod, the lever goes back, and the loom goes on.

How the loop closes. The loom runs for twelve of the sixteen beats and stands for four. Twelve rows are one repeat of the stripes, so the pattern has moved by exactly one repeat and the blanket really has grown. Twelve is even, so the shuttle, the frames and the wheel are back in their places too, and each mote has drifted into the place of the next.

The face. The loom is lower, one window stands at each side, and clock and date stand on plain brick with the light text pair; nothing changes at x 10-54 above row 28. The tale is the same in both versions.

Facts. The National Park Service's page on the Amana Woolen Mill says that building began in 1859 and went on until 1943, that looms were brought from Germany, and that by 1890 the mill made 3,000 yards of woolen goods a day. The Amana Society calls it Iowa's only remaining working woolen mill, still making blankets. An encyclopedia's article on the power loom gives the order of its work (open the shed, throw the shuttle, beat up, take up) and says that a loom stops when a warp thread breaks. Canada's museums of science and technology list a woolen loom of about 1950 at 355 cm long and 200 cm high, as stored.

Sizes. By those figures the loom is drawn at about 26 px to the metre in height and 15 in width, so it is narrower than a real one. The weaver, nearer to us, is 49 rows in the art, about 30 px to the metre. The shuttle is 10 px long. How long a real one is, and which looms and windows the mill at Amana has, was not looked up in a source: this is a loom and a mill of the kind, not a portrait.

Where it departs from them. A row of the blanket stands for many threads, and the loom makes one pass in 0.6 seconds; the encyclopedia gives 150 to 200 a minute for a common shuttle loom. A mill loom usually stops by itself when a thread breaks; here the weaver sees it first. The thread is far thicker than life. There are no guards and no maker's name.

Set here for the series: the ramps ia_dustbrick, ia_loomiron, ia_tealwool, ia_goldwool; the light text pair on ia_dustbrick; `wall`, `window`, `sun` with `SHAFTS`, `arch`, `heddles`, `lay`, `shuttle`, `cloth` with `REPEAT`, `front`, `wheel`, `lever`, `weaver`, `thread`, `motes`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'amana-loom'
FRAMES, SPEED = 48, 200
META = {"title": "The Loom", "category": "creative",
        "description": "A big old loom clatters in a brick mill in the Amana villages of Iowa, winter sun slanting through tall dusty windows, and a striped wool blanket grows row by row. Then one thread stands up. The weaver lifts a finger, and the whole machine waits for a nod. "
                       "#iowa #weaving #pixelart"}
# the series' text pairs: dark for clear mornings, pale and pink skies; light for dusk, moonrise, night and lamplight
TEXT = ('#0A1844', '#4A0C28')
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'ia_millsun': pk.make_ramp(['#30283E', '#6A5650', '#A88E68', '#DCC288', '#F8E6B4', '#FFFBE6']),
    'ia_dustbrick': pk.make_ramp(['#2A1A30', '#53303A', '#834840', '#B06A52', '#DCA07A', '#F8DCB4']),
    'ia_loomiron': pk.make_ramp(['#121624', '#24323E', '#3E5456', '#6C827C', '#A8B6A4', '#ECEAD0']),
    'ia_tealwool': pk.make_ramp(['#1A2A48', '#23505F', '#3A7C80', '#6FA8A0', '#B0CFBC', '#E9F0DC']),
    'ia_goldwool': pk.make_ramp(['#4A2E38', '#8A5C3A', '#C08E44', '#DDB668', '#F0D898', '#FFF4D0']),
    # ---- from Wisconsin (wi_*) and through it from earlier series, unchanged
    'ia_varnish': pk.make_ramp(['#2E1626', '#6A3226', '#AE622C', '#DC9640', '#F6CC7C', '#FFF2CC']),
    'ia_barnred': pk.make_ramp(['#2C0E24', '#641A2C', '#A82A30', '#D84C40', '#F28E74', '#FCD2BC']),
    'ia_iron': pk.make_ramp(['#1C1626', '#3C2A34', '#6A4238', '#9E6444', '#D09468', '#F6D2A2']),
    'ia_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'ia_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'ia_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'ia_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'ia_wool': pk.make_ramp(['#2E2A3E', '#5A5058', '#8E7E74', '#BEAC94', '#E4D6BC', '#FCF6E4']),
    'ia_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'ia_floorboard': pk.make_ramp(['#20142A', '#44282C', '#6C4234', '#966446', '#C2926C', '#EACCA6']),
    'ia_drift': pk.make_ramp(['#4A5C90', '#7288B4', '#A2B4D0', '#CED6E0', '#F0EAE0', '#FFF9EA']),
})
# drawn in quarter steps
FINE = ('ia_drift',)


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


# ---- the plan of each version, in rows
# arch: top of the loom's iron arch; bars: the two heddle frames when raised; warp: where the warp shows below them; cap: top of the reed's wooden cap when it swings back; race: the shuttle's upper row; fell: the first row of cloth; beam: where the cloth turns down; roll: top of the cloth roll; head: the weaver's top row; sill: under the windows; floor
PLAN = {
    True: dict(arch=12, bars=(17, 21), warp=26, cap=29, race=34, fell=38, beam=50, roll=57, head=15, floor=55),
    False: dict(arch=28, bars=(31, 34), warp=37, cap=38, race=42, fell=46, beam=54, roll=59, head=28, floor=61),
}
# windows: left and right column of the glass, top row, the ledge under it
PANES = {True: [(-5, 5, 1, 33), (14, 24, 1, 33), (33, 43, 1, 33)], False: [(0, 8, 2, 33), (55, 63, 2, 26)]}
L0, R0 = 9, 42                                                                # the reed's columns
BRICK, IRON, WOOD = 'ia_dustbrick', 'ia_loomiron', 'ia_varnish'
MID = 25.5                                                                    # the loom's middle


def at_pose(table, p):
    """The last entry at or before a pose."""
    return table[max(q for q in table if q <= p)]


def thick(a, b, ra, rb):
    """The pixels of a limb from a to b, half widths ra and rb."""
    (x0, y0), (x1, y1) = a, b
    dx, dy = x1 - x0, y1 - y0
    t = np.clip(((XX - x0) * dx + (YY - y0) * dy) / max(dx * dx + dy * dy, 1e-6), 0, 1)
    return np.hypot(XX - x0 - t * dx, YY - y0 - t * dy) <= ra + (rb - ra) * t


def edges(on):
    """Upper, lower, left and right edge of a mask."""
    return on & ~shifted(on, 0, 1), on & ~shifted(on, 0, -1), on & ~shifted(on, 1, 0), on & ~shifted(on, -1, 0)


# ---- the mill
def wall(T, art):
    """Old brick in running bond, its joints half a step darker, and the tall windows in it."""
    T.put(YY < 64, BRICK, 3.4 if art else 3.2)
    course = np.floor(YY / 4)
    joint = np.mod(YY, 4) == 3
    head = (np.mod(XX + 4 * np.mod(course, 2), 8) == 7) & ~joint
    tone = np.round(2 * (_hash(np.floor((XX + 4 * np.mod(course, 2)) / 8), course, 3) - .5)) * .5
    calm = (XX >= 10) & (XX <= 54) & (YY < 28) if not art else np.zeros((N, N), bool)
    T.lift(~joint & ~head & ~calm, tone)
    T.lift((joint | head), np.where(calm, -.5, -1.0))
    for x0, x1, y0, sill in PANES[art]:
        window(T, art, x0, x1, y0, sill)


def window(T, art, x0, x1, y0, sill):
    """A tall mill window: a round-headed opening, one upright bar, dust in the lower corners and snow on the ledge outside."""
    c, r = (x0 + x1) / 2, (x1 - x0) / 2
    x0_, x1_ = x0, x1
    if not art:                                                                # cut by the panel's edge
        c, r = (x0 - .5, 9.0) if x0 == 0 else (x1 + .5, 9.0)
        x0_, x1_ = c - r, c + r
    spring = y0 + (2 if art else 4)
    arch = np.hypot((XX - c) / (r + .4), (YY - spring) / (spring - y0 + .5)) <= 1
    glass = (XX >= x0_) & (XX <= x1_) & (YY < sill) & ((YY >= spring) | arch)
    rim = np.hypot((XX - c) / (r + 1.6), (YY - spring) / (spring - y0 + 2.0)) <= 1
    low = spring + 2                                                            # the bar under the arched light; the upright begins below it
    T.put((XX >= x0_ - 1) & (XX <= x1_ + 1) & (YY < sill) & ((YY >= spring) | rim) & ~glass, BRICK, 2.0)
    T.put(glass, 'ia_millsun', whole(8.4 - .045 * (YY - y0), 2))
    edge = np.minimum(XX - x0_, x1_ - XX)
    dust = glass & (YY > sill - 7) & (edge + .45 * (sill - 1 - YY) < 2.6 + 1.4 * vn(XX, YY, 2.0, 4))
    T.lift(dust, -1.2)
    roofs = sill - 6 + np.abs(np.mod(XX - x0 + 3, 9) - 4) * .8                  # snowy roofs outside, pale in the haze
    T.put(glass & (YY >= np.round(roofs)), 'ia_drift', 7.0)
    T.put(glass & (YY >= np.round(roofs) + 2), 'ia_drift', 5.0)
    T.put(glass & (YY >= sill - 1), 'ia_drift', 9.0)
    if art:
        T.put(glass & (XX == round(c)) & (YY >= low) | glass & (YY == low), 'ia_millsun', 4.8)
    else:
        bar = 4 if x0 == 0 else 59
        T.put(glass & (XX == bar) & (YY >= low) | glass & (YY == low), 'ia_millsun', 4.8)
    T.put((XX >= x0_ - 2) & (XX <= x1_ + 2) & (YY == sill), BRICK, 6.0)


def floor(T, art):
    F = PLAN[art]['floor']
    T.put(YY >= F, 'ia_floorboard', whole(3.6 + .06 * (YY - F), 2))
    T.lift((YY >= F) & (np.mod(np.round((XX - 30) / (1 + .035 * (YY - F))), 7) == 0), -.8)


# slanting sun: column on row 0 where each shaft's left and right side begin, its strength; one column to the right for two rows down
SHAFTS = {True: [(-7, 4, 1.0), (12, 23, 1.0), (31, 42, .7)], False: [(-13, -3, 1.0)]}
SLANT = .62


def sun(art):
    """How much sun falls through the dusty air at each pixel, in quarter steps."""
    u = XX - SLANT * YY
    out = np.zeros((N, N))
    for a, b, k in SHAFTS[art]:
        out = np.maximum(out, k * np.clip(np.minimum(u - a, b - u) / 2.6, 0, 1))
    fade = np.clip((YY - (1 if art else 27)) / 4.0, 0, 1)
    return np.round(out * fade * (XX > 1) * 6) / 6                              # not on the belt, which hangs nearer to us


# ---- the loom
def arch(T, art):
    """The iron arch over the heddle frames, on its two side frames, with the straps' pulleys."""
    y = PLAN[art]['arch']
    f = PLAN[art]['fell']
    d = 3 if art else 2
    q = np.abs(XX - MID)
    top = y + np.maximum(0, q - 15.5) ** 2 / (4.6 if art else 6.0)
    on = (YY >= np.round(top)) & (YY < np.round(top) + d) & (q <= 20) | (q >= 17) & (q <= 20) & (YY >= np.round(top)) & (YY < f + 2)
    T.put(on, IRON, 3.2)
    up, low, a, b = edges(on)
    T.lift(up, 2.0)
    T.lift(a & ~up, .8)
    T.lift(low & ~up, -1.0)


# the threads of the warp as a few soft bands of unlike width, never one dark and one light
BANDS = np.repeat([.3, -.3, 0, .4, -.2, .2, -.4, .1, .4, -.1, -.4, .3, 0, -.3], [2, 3, 2, 3, 2, 3, 2, 2, 3, 2, 3, 2, 3, 2])
THREADS = BANDS[np.clip(XX - L0, 0, R0 - L0).astype(int)]


def heddles(T, art, shed):
    """Two heddle frames that change places: wooden bars on leather straps, each with its curtain of steel heddles, and the warp that comes through them. shed: which is up."""
    P = PLAN[art]
    inside = (XX >= L0) & (XX <= R0)
    y0, y1 = P['bars']
    d = 2 if art else 1
    rear, front = (y0, y1 + d) if shed else (y0 + d, y1)
    T.put(inside & (YY >= P['arch'] + 2) & (YY < P['warp']), IRON, 1.6)
    for x in (15, 25, 36):
        T.put((XX >= x) & (XX <= x + 1) & (YY >= P['arch'] + 2) & (YY < rear), 'ia_iron', 4.0)
    T.put(inside & (YY >= rear) & (YY < P['warp']), 'ia_steel', whole(2.8 + THREADS * 1.2, 2))
    T.put(inside & (YY == rear), WOOD, 3.0)
    T.put(inside & (YY >= front) & (YY < P['warp']), 'ia_steel', whole(4.2 + THREADS * 1.4, 2))
    T.put(inside & (YY == front), WOOD, 5.0)
    if art:
        T.put(inside & (YY == front + 1), WOOD, 3.8)
    T.put(inside & (YY >= P['warp']) & (YY < P['fell']), 'ia_wool', whole(5.6 + THREADS * 1.6 + .12 * (YY - P['warp']), 2))


def lay(T, art, fwd, where, hue):
    """The swinging lay: the reed under its wooden cap, the race, a shuttle box at either end. fwd: rows it has swung toward the cloth. where: the shuttle's left column."""
    P = PLAN[art]
    c = P['cap'] + fwd
    e = P['race'] + fwd
    T.put((XX >= L0 - 1) & (XX <= R0 + 1) & (YY >= c + 2) & (YY < min(e, P['fell'])), 'ia_steel', whole(5.0 + THREADS * 1.2, 2))
    T.put((XX >= L0 - 2) & (XX <= R0 + 2) & (YY == c), WOOD, 6.4)
    T.put((XX >= L0 - 2) & (XX <= R0 + 2) & (YY == c + 1), WOOD, 4.6)
    if not fwd:
        T.put((XX >= L0) & (XX <= R0) & (YY >= e) & (YY < P['fell']), 'ia_wool', whole(5.0 + THREADS * 1.6, 2))
    for x0, x1 in ((-1, L0 - 1), (R0 + 1, R0 + 11)):
        T.put(box(x0, e - 1, x1, e + 3), WOOD, 1.6)
        T.put(box(x0, e - 2, min(x1, 50), e - 2), WOOD, 4.4)                       # its rail ends short of the weaver's chin
        T.put(box(x0, e + 3, x1, e + 3), WOOD, 3.4)
    if where is not None:
        shuttle(T, where, e, hue)


SHUTTLE = ['..wWWWWw..', 'twWyyyyWwt', '..dwwwwd..']


def shuttle(T, x, y, hue):
    T.sprite(SHUTTLE, x, y + 2, dict(w=('ia_barnred', 4.6), W=('ia_barnred', 6.0), d=('ia_barnred', 3.4), t=('ia_steel', 7.0), y=hue))


# the blanket: one repeat of the stripes, twelve rows of weft, the row woven first at the end
TEAL, GOLD, OAT = ('ia_tealwool', 4.6), ('ia_goldwool', 4.6), ('ia_wool', 6.6)
REPEAT = [TEAL] * 4 + [GOLD] * 2 + [OAT] * 4 + [GOLD] * 2


def cloth(T, art, n):
    """The blanket after n passes: from the reed toward us, over the beam, down and round the roll."""
    P = PLAN[art]
    f, b, r = P['fell'], P['beam'], P['roll']
    half = np.where(YY <= b, 16 + 3 * (YY - f) / (b - f), 19)
    on = (YY >= f) & (np.abs(XX - MID) <= np.round(half) + .5)
    row = np.mod(YY - f - n, 12).astype(int)
    light = np.where(YY < b - 1, .0, np.where(YY <= b, .8, np.where(YY < r, -1.8 + .12 * (YY - b), 0)))
    light = np.where(YY >= r, np.interp(YY, [r, r + 1, r + 2, 63], [-.6, .5, .6, -1.8]), light)
    for k, (name, s) in enumerate(REPEAT):
        T.put(on & (row == k), name, whole(s + light, 2))
    side = on & (np.abs(XX - MID) > np.round(half) - .5)
    T.lift(side, -.6)
    return on


def front(T, art):
    """The iron side frames in front, the breast beam between them and the dark under the loom."""
    P = PLAN[art]
    f, b = P['fell'], P['beam']
    T.put((np.abs(XX - MID) <= 21) & (YY > f + 3), 'ia_loomiron', .8)
    for s in (-1, 1):
        u = (XX - MID) * s
        leg = (u >= 20) & (u <= 23) & (YY >= f + 4)
        leg |= (u >= 20) & (u <= 24.5) & (YY >= 62)
        T.put(leg, IRON, 3.0)
        T.lift(leg & ~shifted(leg, 1, 0), 1.6)
    T.put((np.abs(XX - MID) <= 23.5) & (YY >= b - 1) & (YY <= b + 1), WOOD, 5.0)
    T.put((np.abs(XX - MID) <= 23.5) & (YY == b - 1), WOOD, 6.6)
    T.put((np.abs(XX - MID) <= 23.5) & (YY == b + 1), WOOD, 3.2)


def wheel(T, art, turn):
    """The driving wheel at the loom's left end, seen at a slant, a belt from the ceiling on it; one bright bolt shows how it turns."""
    f = PLAN[art]['fell']
    cy, ry, rx = f + 13, 7.6, 5.4
    cx = -.8
    q = np.hypot((XX - cx) / rx, (YY - cy) / ry)
    T.put((XX <= 1) & (YY < cy - 5), 'ia_iron', 2.6)
    T.put((XX == 0) & (YY < cy - 5), 'ia_iron', 3.6)
    T.put(q <= 1, IRON, 2.4)
    T.put((q <= 1) & (q > .72), IRON, 5.0)
    a = turn * np.pi / 2 + .5
    T.dot(cx + 3.0 * np.sin(a), cy + 4.4 * np.cos(a), IRON, 6.4)


def lever(T, art, on):
    """The handle that starts and stops the loom, at the end by the weaver; it leans toward the loom while it runs. Returns the knob."""
    b = PLAN[art]['beam']
    x = 47 if on else 50
    T.put(thick((48, b), (x, b - 6), .6, .6) & (YY < b - 1), 'ia_steel', 6.4)      # behind the beam, or the two make a cross
    T.put(box(x - 1, b - 9, x, b - 7), WOOD, 7.0)
    return x, b - 7


# ---- the weaver
def skin(v):
    return dict(s=('ia_skin', v), l=('ia_skin', v + .6), S=('ia_skin', v - .9), n=('ia_skin', v + 1.0), m=('ia_skin', max(v - 2.2, .3)), d=('ia_skin', v - 1.4), e=('ia_hair', 0))


INK = dict(skin(5.4), h=('ia_hair', 3.4), H=('ia_hair', 5.0), k=('ia_hair', 2.2), t=('ia_barnred', 6.4))
HEAD = ['...hHHhh.kk.',
        '..hHHhhhhhhk',
        '..hhhhhhthhk',
        '..lshhhhh.k.',
        '..lssshhh...',
        '..lEsssShh..',
        '.nsssssSh...',
        '..lssssS....',
        '..12sssS....',
        '..lsssS.....',
        '....SSS.....']


def head(T, x, y, eye, mouth):
    rows = [r.replace('E', {'on': 'e', 'shut': 'd', 'down': 'e', 'up': 's'}[eye]) for r in HEAD]
    if eye == 'up':
        rows[4] = '..lesshhh...'
    if eye == 'shut':
        rows[5] = '..lddssShh..'
    elif eye == 'down':                                                         # the lid lowered
        rows[4] = '..lssShhh...'
    a, b = {'flat': 'ds', 'open': 'mm', 'glad': 'dd'}[mouth]
    rows = [r.replace('1', a).replace('2', b) for r in rows]
    if mouth == 'glad':
        rows[7] = '..lsSssS....'
        rows[8] = '..ddsssS....'
    return T.sprite(rows, x, y + len(rows) - 1, INK)


KNIT, APRON = 'ia_wool', 'ia_denim'


def arm(T, sh, el, wr, v, hand='fist'):
    """A sleeve from the shoulder over the elbow to the wrist, its cuff and the hand."""
    on = thick(sh, el, 2.0, 1.8) | thick(el, wr, 1.8, 1.4)
    T.put(on, KNIT, v)
    up, low, a, b = edges(on)
    T.lift(up, .8)
    T.lift(low & ~up & (XX < 58), -1.4)                                       # no crease on the back
    d = np.array(wr, float) - np.array(el, float)
    d /= max(1e-6, np.hypot(*d))
    w = np.array(wr, float)
    T.put(thick(w + d * .2, w + d * .8, 1.3, 1.3), KNIT, v - 2.0)
    X, Y = np.round(w + d * 2.4)
    if hand == 'fist':
        T.put(box(X - 1, Y - 1, X, Y + 1), 'ia_skin', 5.6)
        T.put(box(X - 1, Y + 1, X, Y + 1), 'ia_skin', 4.6)
    elif hand == 'finger':
        T.put(box(X - 1, Y - 1, X + 1, Y + 1), 'ia_skin', 5.6)
        T.put(box(X - 1, Y + 1, X + 1, Y + 1), 'ia_skin', 4.6)
        T.put(box(X - 1, Y - 4, X - 1, Y - 2), 'ia_skin', 6.4)
    elif hand == 'pinch':
        T.put(box(X - 1, Y - 1, X + 1, Y), 'ia_skin', 5.6)
        T.put(box(X - 2, Y + 1, X - 1, Y + 1), 'ia_skin', 5.0)
    return X, Y


def weaver(T, art, dx, dy, eye, mouth, near, far, knob):
    """Seen from the side, turned to the loom. near, far: what the arms do."""
    P = PLAN[art]
    y = P['head']
    # trousers and shoes
    T.put(box(54, y + 30, 61, 62), 'ia_cloth_plum', 2.6)
    T.put(box(58, y + 34, 58, 62), 'ia_cloth_plum', 1.4)
    if art:
        T.put(box(52, 61, 57, 63) | box(58, 61, 62, 63), 'ia_iron', 2.4)
        T.put(box(52, 63, 62, 63), 'ia_iron', 1.0)
    sh = (56 + dx * .5, y + 13.5)
    if far:
        arm(T, (sh[0] - 1, sh[1]), *far[:2], 5.6, far[2])
    body = poly([(53.4, y + 32), (53, y + 17), (54.4 + dx * .5, y + 11.4), (57 + dx * .5, y + 10), (61, y + 11), (63.4, y + 15), (63, y + 32)])
    T.put(body, KNIT, 6.2)
    up, low, a, b = edges(body)
    T.lift(up | a, .8)
    T.lift(b, -1.4)
    bib = body & (XX <= 57) & (YY >= y + 13) | body & (YY >= y + 22) | (YY >= y + 32) & (YY <= y + 37) & (XX >= 53) & (XX <= 61)
    T.put(bib, APRON, 4.0)
    T.lift(bib & ~shifted(bib, 1, 0), 1.0)
    T.lift(bib & ~shifted(bib, -1, 0) & (YY > y + 22), -1.0)
    T.put(box(61, y + 22, 63, y + 22), APRON, 6.0)
    T.put(box(55, y + 9, 60, y + 10), KNIT, 5.0)
    head(T, 50 + dx, y + dy, eye, mouth)
    T.put(thick((57, y + 14.6), (59.6, y + 10.8), .5, .5), APRON, 5.2)
    if near == 'lever':
        arm(T, (59, y + 14), (57.4, y + 21), (knob[0] + 3.4, knob[1] + .6), 6.4)


# ---- the tale by pose
RUN = [n < 9 or n > 12 for n in range(16)]                                     # which beats of the loop the loom runs
LOOSE = {0: 0, 11: 1, 12: 2, 13: 3, 14: 2, 15: 3, 21: 2, 22: 1, 23: 0}          # how far the loose thread stands up
FAR = {0: 'rest', 14: 'half', 15: 'finger', 19: 'half', 20: 'near', 21: 'tuck', 23: 'near', 24: 'rest'}
# the weaver's head: columns and rows from upright, the eye, the mouth
LOOK = {0: (-1, 1, 'down', 'flat'), 1: (-1, 2, 'down', 'flat'), 2: (-1, 1, 'down', 'flat'), 5: (-1, 2, 'down', 'flat'), 6: (-1, 1, 'down', 'flat'), 9: (-1, 2, 'down', 'flat'), 10: (-1, 1, 'down', 'flat'),
        13: (0, 0, 'on', 'flat'), 20: (-1, 1, 'down', 'flat'), 21: (-1, 2, 'down', 'flat'), 23: (-1, 1, 'down', 'flat'), 24: (0, 0, 'on', 'glad'), 25: (-1, 2, 'shut', 'glad'), 26: (-1, 1, 'down', 'glad'), 29: (-1, 2, 'down', 'flat'), 30: (-1, 1, 'down', 'flat')}


def passes(p):
    """How many passes are woven by pose p, and what the loom does: the lay's swing, the shed, the shuttle's place (0 left, 1 in flight, 2 right)."""
    n = p // 2
    done = sum(RUN[:n])
    if not RUN[n]:
        return done, 0, done % 2, 2 if done % 2 else 0
    if p % 2 == 0:
        return done, 0, done % 2, 1
    return done + 1, 2, (done + 1) % 2, 0 if done % 2 else 2


def hue_of(n):
    """The weft of the pass after n."""
    return REPEAT[(11 - n) % 12]


def thread(T, art, up):
    """The one thread that stands up."""
    f = PLAN[art]['fell']
    if up:
        pts = {1: [(38, -1), (37, -2), (36, -2)], 2: [(38, -1), (38, -2), (38, -3), (37, -4), (36, -5), (35, -5)], 3: [(38, -1), (38, -2), (38, -3), (38, -4), (37, -5), (37, -6), (36, -7), (35, -7)]}[up]
        for x, y in pts:
            T.dot(x, f + y, 'ia_wool', 9.6)


# dust: lanes of motes a dozen steps apart, so that each takes the next one's place in a loop; column and row at the start
LANES = {True: [(-6, 13), (-14, 19), (-3, 24), (-10, 30), (-18, 9)], False: [(-6, 31), (-13, 35), (-3, 39), (-17, 42)]}


def motes(im, T, art, n, running):
    """Motes that drift one step with every beat of the loom, seen only where the sun strikes them; when it stops they hang there and shine."""
    lit = sun(art)
    on = T.isa(BRICK, IRON, 'ia_steel', 'ia_wool', 'ia_iron') & (YY < PLAN[art]['fell'])
    for x0, y0 in LANES[art]:
        for j in range(7):
            u = j * 12 + n
            x, y = x0 + u, y0 + u // 4 - 2 * (j % 2)
            if 0 <= x < 45 and 0 <= y < N and on[y, x]:                       # none near the weaver's face
                im[y, x] += (np.array([255, 244, 214.]) - im[y, x]) * lit[y, x] * (.3 if running else .5)


def still(art):
    if art not in _STILL:
        T = Tones()
        wall(T, art)
        floor(T, art)
        arch(T, art)
        front(T, art)
        _STILL[art] = T
    return _STILL[art].copy()


_STILL = {}


def scene(p, art):
    p %= BEATS
    P = PLAN[art]
    T = still(art)
    n, fwd, shed, at = passes(p)
    heddles(T, art, shed)
    x = {0: 0, 2: 43}.get(at)
    if at == 1:
        x = 19 if n % 2 else 24
    lay(T, art, fwd if art else fwd // 2, x, hue_of(n))
    if at == 1:                                                                 # the weft it leaves behind
        e = P['race'] + 2
        T.put(box(x + 10, e, R0, e) if n % 2 else box(L0, e, x - 1, e), *hue_of(n))
    cloth(T, art, n)
    thread(T, art, at_pose(LOOSE, p))
    running = RUN[p // 2]
    wheel(T, art, n)
    knob = lever(T, art, running or p == 24)
    y = P['head']
    far = {'rest': ((52, y + 21), (47, P['beam'] - 3), 'fist'), 'half': ((51, y + 19), (47.5, y + 16), 'fist'), 'finger': ((50, y + 19), (47, y + 13.5), 'finger'),
           'near': ((51, y + 19), (46, P['fell'] - 2), 'pinch'), 'tuck': ((50, y + 18), (43.4, P['fell'] - 3), 'pinch')}[at_pose(FAR, p)]
    weaver(T, art, *at_pose(LOOK, p), 'lever', far, knob)
    im = np.zeros((N, N, 3))
    T.lay(im)
    k = sun(art) * .4
    k = k * np.select([T.isa('ia_millsun', 'ia_drift'), T.isa(BRICK), T.isa(KNIT, APRON, 'ia_skin', 'ia_hair')], [0, 1.0, .3], .38)
    im += (np.array([255, 226, 170.]) - im) * k[..., None]
    motes(im, T, art, n, running)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the loom')


if __name__ == '__main__':
    skies = {'brick': [(0, pk.shade(BRICK, 2.7)), (25, pk.shade(BRICK, 3.2))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
