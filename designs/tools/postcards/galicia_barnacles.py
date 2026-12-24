"""galicia-barnacles: two barnacle gatherers on ropes, a swell that breaks where one of them knelt, and a net bag that was left behind; Spain, for 12 February 2029, on a 64x64 LED panel.

The picture. A black rock on Galicia's Coast of Death (Costa da Morte) in cold green sea light. Two gatherers stand near: the lower one in an orange jacket and a turquoise hat, the upper one in a yellow jacket and a red hat, both over black wetsuits. Each has a rope from the belt to the top of the rock, one blue, one cream. The lower one has a scraper on a cord at the belt. A green net bag of barnacles hangs on a cord of its own, a red one. Goose barnacles grow in low clumps on the wet foot of the rock. Gulls hang on the wind.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The sea draws back. The lower one climbs down with the bag, sets it down, kneels and works at one last clump. The upper one leans out, looks to sea, calls, and tugs the rope twice. The lower one hears it and goes up at once, without the bag. The green swell comes in, turns over and breaks white where that one knelt, well below both pairs of boots.
A hand goes to the belt, and the bag is not there. But the upper one had it on a cord all the time, and pulls it up out of the foam hand over hand, with a quiet face. Frame 0 is that moment: the wave at its highest, the bag dripping on its cord, the lower one with an open mouth.

How the loop closes. The lower one takes the bag, eyes shut with laughing, the sea draws back, and down they go again, bag and all. The clump stays on the rock: it is never won inside the loop.

The face. Clock and date stand on the plain pale sky, which never changes; the sea lies lower, the rock is cut lower and one gull flies at the left edge. Nothing changes at x 10-54 above row 28. The tale is the same in both.

Facts, from written sources (reports in Roads & Kingdoms and Vice, the tourist pages of A Coruña, Wikipedia on Pollicipes pollicipes, Spanish travel guides). Goose barnacles grow only where waves beat the rock; O Roncudo on the Costa da Morte is the best known place. Gatherers wear thin wetsuits, carry a net bag tied to their clothes, and lever the clumps off with the raspa, a thick wooden pole with an iron blade. They go down while the water is back and are out before the next swell. One watches the sea while others work with their heads down, and warns them. Ropes are tied to the rock. Nobody turns their back on the sea for long.

Where it departs from them. The bright jackets and woollen hats over the wetsuits are chosen so that both people show on black rock; many work in the bare wetsuit. The bag hangs on a cord of its own to the watcher, not at the gatherer's belt. The swell comes every ten seconds here, and it is small. The rock is no named place. The sea is greener than it is under most February skies.

Sizes. A head with its hat is 10 rows, larger than life against a body of 22, as in the other designs of the series. A clump is five pixels wide, about a hand; single barnacles are not drawn. The gulls are too large for their distance.

Set here: the ramps sp_pearlsky, sp_wetrock, sp_neoprene, sp_goldlichen, sp_barnacle; `rock`, `clumps`, `person`, `limb`, `raspa`, `far_sea`, `swell_in`, `foam_top`, `jets`, `white`, `runoff`, `gulls`; and `thirds`, a mean over three poses that lets spray come and go as a veil, so that no pixel leaps from black to white.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'galicia-barnacles'
FRAMES, SPEED = 48, 200
META = {"title": "Barnacle Gatherers", "category": "creative",
        "description": "Two barnacle gatherers work on ropes on a black rock on Galicia's Coast of Death. One watches the sea; the other gets up in time and leaves the full net bag behind, and somebody has thought of that. "
                       "#galicia #sea #pixelart"}
# the series' dark text pair, for a bright cold sky
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
    # ---- new in this design
    'sp_pearlsky': pk.make_ramp(['#3C5868', '#5E808A', '#88A8A8', '#B0C8BE', '#D4DED0', '#F4F0E0']),      # a thin bright overcast over a cold sea: slate green (0-2), grey green (3-5), pearl green (6-8), warm pearl (10)
    'sp_wetrock': pk.make_ramp(['#0A0E1A', '#1A2432', '#30404C', '#54686E', '#8CA09C', '#D6E2D8']),      # black sea rock: blue black (0-2), dark slate green (3-5), wet sheen (7-10)
    'sp_neoprene': pk.make_ramp(['#060812', '#101626', '#1E283A', '#384858', '#687884', '#B0BABC']),      # wetsuits: blue black (0-4), wet sheen (6-8)
    'sp_goldlichen': pk.make_ramp(['#2C2026', '#5A4028', '#90682C', '#C49A3C', '#E8CC70', '#FCF2C0']),      # gold lichen above the reach of the waves: brown (0-3), ochre (5), gold (7-8)
    'sp_barnacle': pk.make_ramp(['#1E1620', '#43303A', '#75646A', '#A9A4A4', '#D4D6CE', '#F4F4EA']),      # goose barnacles: dark leathery stalks (0-3), grey plates (5-6), pale plates (8-10)
    # ---- the series' own, unchanged
    'sp_orange': pk.make_ramp(['#5A1E24', '#A63E1E', '#E0681C', '#F89028', '#FFBE5C', '#FFECB8']),
    'sp_greenswell': pk.make_ramp(['#08222C', '#104044', '#1E6862', '#46967E', '#90C8AA', '#E6F6E6']),
    'sp_foam': pk.make_ramp(['#4C6080', '#7C92AA', '#ACBCC8', '#D2DADA', '#ECEEE8', '#FEFCF4']),
    'sp_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'sp_darkwood': pk.make_ramp(['#1A1426', '#3A2A32', '#66483C', '#967050', '#C8A074', '#F0D6A8']),
    'sp_paint_red': pk.make_ramp(['#340E2C', '#6E1A32', '#B02E34', '#DE523E', '#F6966E', '#FFDAB8']),
    'sp_paint_blue': pk.make_ramp(['#121C4A', '#20407C', '#3A6CAE', '#6C9CC8', '#AACADC', '#ECF2E8']),
    'sp_paint_green': pk.make_ramp(['#0E2430', '#1A4A3E', '#32744E', '#649E62', '#AACA8C', '#EAF2CE']),
    'sp_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'sp_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'sp_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'sp_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'sp_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'sp_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'sp_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'sp_cloth_rust': pk.make_ramp(['#30162E', '#6A2C32', '#A84E32', '#D67C48', '#F4B07C', '#FFE2BE']),
})
# drawn in quarter steps
FINE = ('sp_greenswell', 'sp_foam', 'sp_pearlsky')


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


def shifted(mask, dx, dy):
    """A mask moved by whole pixels (dx right, dy down), nothing wrapping round."""
    out = np.zeros_like(mask)
    h, w = mask.shape
    ys, xs = slice(max(0, dy), min(h, h + dy)), slice(max(0, dx), min(w, w + dx))
    yo, xo = slice(max(0, -dy), min(h, h - dy)), slice(max(0, -dx), min(w, w - dx))
    out[ys, xs] = mask[yo, xo]
    return out


def curve(pts, x):
    """A line through (x, row) points, straight between them (in any order of x)."""
    pts = sorted(pts)
    return np.interp(x, [p[0] for p in pts], [p[1] for p in pts])


def pvn(x, y, period, seed=0):
    """Smooth value noise that repeats every `period` cells in x, so that what drifts by whole periods closes its loop."""
    x0, y0 = np.floor(x), np.floor(y)
    tx, ty = x - x0, y - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    a, b = _hash(x0 % period, y0, seed), _hash((x0 + 1) % period, y0, seed)
    c, d = _hash(x0 % period, y0 + 1, seed), _hash((x0 + 1) % period, y0 + 1, seed)
    return (a + (b - a) * tx) * (1 - ty) + (c + (d - c) * tx) * ty


# ---- the plan of each version

# hor: the row of the horizon; low, mid, top: the rows of the soles on the low ledge, on the middle one and on the upper one
PLAN = {
    True: dict(hor=24, low=60, mid=48, top=37, horn=(60, 8)),
    False: dict(hor=37, low=62, mid=57, top=51, horn=(60, 18)),
}
SKY = {True: [(0, 2.0), (8, 2.8), (16, 4.2), (24, 6.8)], False: [(0, 3.0), (12, 3.0), (25, 3.4), (31, 3.6), (37, 4.8)]}
AX, BX = 21, 49                 # the columns of the two people
BAGX = 39                       # the column under the upper one's hands


def at_pose(table, p):
    return table[max(q for q in table if q <= p)]


def thick(a, b, ra, rb):
    """The pixels of a limb from a to b, half widths ra and rb."""
    (x0, y0), (x1, y1) = a, b
    dx, dy = x1 - x0, y1 - y0
    t = np.clip(((XX - x0) * dx + (YY - y0) * dy) / max(dx * dx + dy * dy, 1e-6), 0, 1)
    return np.hypot(XX - x0 - t * dx, YY - y0 - t * dy) <= ra + (rb - ra) * t


def line(T, pts, name, step, sag=0.0):
    """A cord one pixel thick through the points; sag: how many rows each piece hangs through."""
    last = None
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = int(max(abs(x1 - x0), abs(y1 - y0), 1) * 2)
        for i in range(n + 1):
            t = i / n
            q = (int(round(x0 + (x1 - x0) * t)), int(round(y0 + (y1 - y0) * t + sag * 4 * t * (1 - t))))
            if q != last:
                T.dot(q[0], q[1], name, step(q) if callable(step) else step)
            last = q


# ---- the rock

def crest(art):
    """The rock's outline: (column, row of its upper edge)."""
    P = PLAN[art]
    a, m, t = P['low'] + 1, P['mid'] + 1, P['top'] + 1
    return [(-1, 70), (3, a + 5), (5, a + 1), (8, a), (12, a), (12.6, (a + m) / 2 + 1), (14, m + 1), (15, m), (28, m), (30, m - 1.5), (32, (m + t) / 2 + .5), (35, t + 1.6), (37, t + .4), (41, t), (56, t), (56.6, t - 4),
            (57.4, t - 11), (58.4, t - 15 if art else 26), (59.4, 13 if art else 20), (60.4, 8 if art else 17), (62, 6 if art else 14), (64, 7 if art else 15)]


# the faces of the rock: (column, rows below the upper ledge, tone); each pixel belongs to the nearest one
FACES = [(8, 24, 3.2), (15, 13, 4.4), (22, 12, 3.4), (28, 13, 4.6), (18, 19, 2.6), (25, 21, 3.4), (31, 3, 4.8), (33, 11, 3.2), (31, 20, 2.6), (36, 5, 4.2), (39, 13, 3.6), (37, 21, 3.4), (43, 4, 4.8), (45, 11, 3.0),
         (44, 19, 4.0), (50, 5, 3.6), (52, 13, 4.4), (50, 21, 2.8), (57, 4, 3.0), (58, 12, 3.4), (57, 20, 4.0), (62, 7, 2.4), (63, 16, 3.0), (58, -9, 4.4), (62, -4, 2.8), (61, -18, 4.6), (63, -14, 3.2), (59, -30, 5.0), (63, -28, 3.4)]


def rock(T, art):
    """Black rock in tall broken faces, lit from the sea at the left; gold lichen above the reach of the waves."""
    P = PLAN[art]
    top = curve(crest(art), XX[0] + .5)
    on = YY + .5 >= top
    wx = XX + 3.4 * (vn(XX, YY, 4.6, 11) - .5) - .22 * (YY - P['top'])
    wy = YY - P['top'] + 4.0 * (vn(XX, YY, 5.2, 12) - .5)
    d = np.stack([np.hypot((wx - (a - .22 * b)) * 1.5, (wy - b) * .8) for a, b, c in FACES])
    k = d.argmin(0)
    tone = np.array([c for _, _, c in FACES])[k]
    grain = vn(XX * 1.0, YY * .55, 1.7, 14) - .5
    T.put(on, 'sp_wetrock', whole(tone + 1.3 * grain, 2))
    side = on & (shifted_i(k, 1, 0) != k)
    T.lift(side & (grain > -.2), 1.5)                                        # a left edge takes the light
    T.lift(on & (shifted_i(k, -1, 0) != k), -1.6)                             # and its neighbour a crack
    T.lift(on & (shifted_i(k, 0, -1) != k) & ~side, -1.0)
    up = on & ~shifted(on, 0, 1)
    T.put(up, 'sp_wetrock', whole(6.8 + 1.6 * (vn(XX, YY, 2.4, 15) - .5), 2))
    T.lift(shifted(up, 0, 1) & on, .8)
    T.lift(on & ~shifted(on, 1, 0), 1.0)
    g = on & (YY < P['top'] + 3) & (XX > 55) & (vn(XX, YY * 1.3, 2.2, 16) > .7)
    T.put(g, 'sp_goldlichen', whole(5.0 + 3 * (vn(XX, YY, 1.4, 17) - .5), 2))
    return on


def shifted_i(k, dx, dy):
    """An array of numbers moved by one pixel, its own border repeated."""
    out = np.roll(k, (dy, dx), (0, 1))
    if dx:
        out[:, 0 if dx > 0 else -1] = k[:, 0 if dx > 0 else -1]
    if dy:
        out[0 if dy > 0 else -1] = k[0 if dy > 0 else -1]
    return out


# clumps of goose barnacles in the cracks of the wet rock, drawn by hand: b, B stalks; g, p, P plates
CLUMPS = [['.p.g..', 'gPbpg.', 'bBpbPb', '.bbBb.'], ['..g.', 'pbPg', 'bBbb'], ['g..p.', 'Pgbbp', 'bbPBb', '.bb..']]
CLUMPINK = dict(b=('sp_barnacle', 1.6), B=('sp_barnacle', 2.8), g=('sp_barnacle', 5.4), p=('sp_barnacle', 6.8), P=('sp_barnacle', 8.4))


def clumps(T, art):
    f = PLAN[art]['low']
    for i, x, y in ((1, 30, f - 2), (0, 43, f + (1 if art else 0)), (2, 54, f + 1), (1, 47, f - 5)):
        T.sprite(CLUMPS[i], x, y, CLUMPINK)
    T.sprite(CLUMPS[2], 7, f, CLUMPINK)                                       # the one that is worked at, and stays


# ---- the people, drawn looking left
def skin(v):
    return dict(s=('sp_skin', v), l=('sp_skin', v + .8), S=('sp_skin', v - .8), n=('sp_skin', v + 1.0), m=('sp_skin', v - 1.7), d=('sp_skin', v - 1.6), e=('sp_hair', 0))


INK = {'a': dict(skin(6.4), k=('sp_cloth_teal', 5.0), K=('sp_cloth_teal', 6.6), q=('sp_cloth_teal', 3.4), c=('sp_paint_cream', 7.2), C=('sp_paint_cream', 5.0), h=('sp_cloth_rust', 3.0), H=('sp_cloth_rust', 4.2)),
       'b': dict(skin(3.2), k=('sp_cloth_red', 4.4), K=('sp_cloth_red', 6.0), q=('sp_cloth_red', 3.0), c=('sp_cloth_plum', 7.2), C=('sp_cloth_plum', 5.0), h=('sp_hair', .6), H=('sp_hair', 2.2))}
HEAD = ['...kkkkk..',
        '..Kkkkkkq.',
        '..KkkkkKq.',
        '..cccccCC.',
        '..lsssshh.',
        '..lessSHh.',
        '.nsssssSh.',
        '..sssssS..',
        '..msssS...',
        '...sSS....']
COAT = {'a': 'sp_orange', 'b': 'sp_cloth_yellow'}
TONE = {'a': 5.2, 'b': 5.6}
HAND = {'a': 6.4, 'b': 3.4}
CUFFS = {'a': ('sp_paint_cream', 7.0), 'b': ('sp_cloth_plum', 6.4)}
BOOT = {'a': ('sp_steel', 6.6), 'b': ('sp_cloth_teal', 4.6)}

# joints from the middle of the soles, ahead is to the left: near foot, near knee, far foot, far knee, hip, shoulders, the head's place
BODY = {
    'stand': ((-1.6, 0), (-2.0, -4), (3.2, 0), (2.6, -4), (.6, -7.6), (.2, -12.6), (0, 0)),
    'brace': ((-4.2, 0), (-4.4, -4), (4.4, 0), (3.4, -4), (.8, -7.2), (1.6, -12.2), (1, 0)),
    'peer': ((-2.6, 0), (-3.4, -4), (3.2, 0), (2.4, -4), (1.0, -7.4), (-1.0, -12.0), (-2, 1)),
    'climb': ((-4.4, -4), (-4.6, -7.6), (3.2, 0), (1.6, -4), (1.2, -8), (-.6, -12.8), (-1, 0)),
    'kneel': ((-3.8, 0), (-5.0, -4.8), (7.4, -.4), (2.8, -.6), (2.8, -6.2), (-.4, -11.2), (-2, 2)),
}


def limb(T, a, b, c, name, v, cuff, hand):
    """An arm from shoulder a over elbow b to wrist c, a cuff and a hand of two by two."""
    on = thick(a, b, 1.25, 1.1) | thick(b, c, 1.1, 1.0)
    T.put(on, name, v)
    T.lift(on & ~shifted(on, 0, 1), .9)
    d = np.array(c, float) - np.array(b, float)
    d = d / max(1e-6, np.hypot(*d))
    T.put(thick(np.array(c) - d * .2, np.array(c) + d * .2, .9, .9), *cuff)
    h = np.array(c) + d * 1.7
    x, y = int(np.floor(h[0])), int(np.floor(h[1]))
    for i in (0, 1):
        for j in (0, 1):
            T.dot(x + i, y + j, 'sp_skin', hand + (.6 if j == 0 else -.2))
    return h


def person(T, who, x, y, pose, arms, eye='', mouth='', turn=False, look=None, dy=0):
    """One gatherer with the soles' middle at (x, y). arms: far and near, each (elbow, wrist) from the shoulders, or None; turn: looks right; look: the head alone turned the other way."""
    s = -1 if turn else 1
    nf, nk, ff, fk, hip, sh, hd = BODY[pose]

    def at(q, o=(0, 0)):
        return (x + s * (q[0] + o[0]), y + q[1] + o[1])
    F = Tones()
    shade = 'sp_neoprene'
    far, near = arms
    name = COAT[who]
    if far:
        limb(F, at(sh, (-1.4, .6)), at(sh, far[0]), at(sh, far[1]), name, TONE[who] - 1.6, CUFFS[who], HAND[who] - .4)
    for f, k, v in ((ff, fk, 2.0), (nf, nk, 3.8)):
        on = thick(at(hip, (0 if f is nf else .8, 0)), at(k), 2.0, 1.6) | thick(at(k), at(f, (0, -1.2)), 1.5, 1.2)
        F.put(on, shade, v)
        F.lift(on & ~shifted(on, 1, 0), 3.0)
        a = at(f)
        for i in range(-2, 2):
            F.dot(np.floor(a[0]) - s * -i, a[1], *BOOT[who])
        for i in range(-1, 2):
            F.dot(np.floor(a[0]) - s * -i, a[1] - 1, BOOT[who][0], BOOT[who][1] - 1.4)
    a, b = at(sh), at(hip)
    on = thick(a, b, 3.1, 3.2)
    F.put(on, name, TONE[who])
    F.lift(on & ~shifted(on, 1, 0), 1.4)
    F.lift(on & ~shifted(on, -1, 0), -1.4)
    belt = on & (np.abs(YY - round(b[1] - .6)) < .5)
    F.put(belt, 'sp_paint_blue', 2.4)
    r = [list(q) for q in HEAD]
    if eye == 'shut':
        r[5][3] = 'd'
    elif eye == 'down':
        r[5][3], r[6][3] = 's', 'e'
    if mouth == 'open':
        r[8][2], r[8][3] = 'd', 'd'
    elif mouth == 'smile':
        r[8][2], r[8][3], r[7][4] = 'm', 'm', 'S'
    elif mouth == 'laugh':
        r[8][2], r[8][3], r[8][4], r[7][5] = 'd', 'd', 'm', 'S'
    flip = turn if look is None else look
    X = int(round(at(sh)[0] + s * hd[0]))
    F.sprite([''.join(q) for q in r], X - (4 if not flip else 5), int(y + sh[1] - 1 + hd[1] + dy), INK[who], flip)
    if near:
        limb(F, at(sh, (.8, 1.0)), at(sh, near[0]), at(sh, near[1]), name, TONE[who] + .5, CUFFS[who], HAND[who])
    on = F.step >= 0
    for i, n in enumerate(F.names):
        T.put(on & (F.name == i), n, F.step)
    return at(hip)


# ---- the net bag, full: green mesh over dark stalks and pale plates
BAG = {'hang': ['...G....',
                '...GG...',
                '..GGG...',
                '.GgPbG..',
                'GPbbgPG.',
                'GbbPgbbG',
                'GgPbbbgH',
                'HbbbPgbH',
                '.HgbbbH.',
                '..HHHH..'],
       'lie': ['..........',
               '...GGG..G.',
               '.GGbgbGGG.',
               'GbPgbbPbgH',
               'GgbbGPgbbH',
               '.HHHHHHHH.']}
BAGINK = dict(H=('sp_paint_green', 4.4), G=('sp_paint_green', 6.2), t=('sp_paint_red', 4.4), b=('sp_barnacle', 1.6), g=('sp_barnacle', 5.4), p=('sp_barnacle', 6.4), P=('sp_barnacle', 7.6))


# ---- gulls that hang in the wind, looking left into it
GULL = {'level': ['.........kk',
                  '......gGGk.',
                  '..w..gGGg..',
                  'ywewwGGg...',
                  '..wwwwwwWG.',
                  '....WWW....'],
        'lift': ['.......kk..',
                 '......GGk..',
                 '..w..gGG...',
                 'ywewgGGg...',
                 '..wwwwwwWG.',
                 '....WWW....'],
        'far': ['.....kk', '...gGk.', 'yw.GG..', '.wwwwWG']}
GULLINK = dict(w=('sp_foam', 9.4), W=('sp_foam', 4.4), g=('sp_steel', 6.4), G=('sp_steel', 5.0), k=('sp_neoprene', 1), y=('sp_orange', 6.4), e=('sp_neoprene', 0))


# when each of them shifts to its next place, one at a time and while the water is quiet
TURNS = [{0: 0, 3: 1, 16: 2, 18: 3, 21: 4}, {0: 0, 2: 1, 15: 2, 19: 3, 22: 4}, {0: 0, 5: 1, 17: 2, 23: 3, 30: 4}]


def gulls(T, art, p):
    for i, (x, y, kind, t) in enumerate([(6, 8, 'level', 0), (27, 4, 'level', 2.1), (43, 6, 'far', 4.0)] if art else [(1, 29, 'level', 0)]):
        a = np.pi / 2 * at_pose(TURNS[i], p)
        dx, dy = np.round(1.6 * np.sin(a + t)), np.round(1.3 * np.cos(a * 2 + t))
        if kind == 'level' and np.sin(a * 2 + t) > .3:
            kind = 'lift'
        T.sprite(GULL[kind], x + dx, y + dy + 5, GULLINK)


# ---- the water

# the swell that comes in from the left: pose: (column of its crest, its height in rows)
SWELL = {0: (8, 7), 1: (7, 5), 2: (6, 3), 3: (-30, 0), 13: (-22, 5), 14: (-20, 7), 15: (-18, 9), 16: (-16, 11), 17: (-14, 13), 18: (-12, 15), 19: (-10, 17), 20: (-8, 19), 21: (-6, 20), 22: (-4, 21), 23: (-3, 22), 24: (-2, 22), 25: (-1, 22), 26: (0, 22), 27: (2, 21),
         28: (3, 20), 29: (4, 17), 30: (6, 14), 31: (7, 10)}
# how far the breaking water has come up the rock, 0 to 1, and how high the green water stands at its foot
BURST = {0: 1.0, 1: .90, 2: .78, 3: .65, 4: .52, 5: .40, 6: .29, 7: .19, 8: .11, 9: .04, 10: 0, 26: .05, 27: .14, 28: .30, 29: .46, 30: .67, 31: .87}
SURGE = {0: 3, 1: 3, 2: 3, 3: 3, 6: 2, 9: 1, 10: 0, 12: -1, 14: -2, 16: -3, 24: -2, 26: -1, 27: 0, 28: 1, 29: 2, 30: 2, 31: 3}


def far_sea(T, art, p):
    """Cold green water to the horizon, paler with distance, in long level strokes."""
    h = PLAN[art]['hor']
    on = YY >= h
    d = np.clip((YY - h) / 24, 0, 1)
    s = 4.4 - 1.9 * np.sqrt(d) + 1.4 * (pvn((XX + p * 2) / (3 + 5 * d), YY * 1.0, 64, 21) - .5)
    T.put(on, 'sp_greenswell', whole(s, 4))
    T.put(YY == h, 'sp_greenswell', 5.2)


def hump(art, p):
    """The swell in front of the far water: the row of its crest line, by column."""
    c, high = at_pose(SWELL, p)
    high = high * (1.0 if art else .8)
    x = XX[0] + .5 - c
    w = np.where(x < 0, 17.0, 8.5)
    return PLAN[art]['low'] + 1 - high * np.exp(-np.abs(x / w) ** 2.4) + 1.2 * (vn(XX[0] - c, 0 * XX[0], 3.4, 33) - .5) * (high > 8), high


def swell_in(T, art, p):
    """The green swell: dark at its foot, light shining through its upper part, the crest just tearing when it reaches the rock."""
    top, high = hump(art, p)
    if high <= 0:
        return
    c = at_pose(SWELL, p)[0]
    on = (YY + .5 >= top) & (XX < 34) & (top < PLAN[art]['low'])
    d = np.clip(YY - top, 0, 99)
    up = PLAN[art]['low'] + 1 - high                                          # the row of the crest
    streak = vn(XX * .45 - d * .35, YY * .35 + XX * .5, 1.5, 31) - .5
    s = 2.8 + 4.4 * np.exp(-(YY - up).clip(0, 99) / 6.0) + 1.5 * streak - 1.0 * np.clip((XX - c - 2) / 6, 0, 1)
    T.put(on, 'sp_greenswell', whole(np.clip(s, 1.6, 7.4), 2))
    T.put(on & (d < 1) & (XX < c + 6), 'sp_greenswell', 7.4)
    if high > 15 * (1.0 if art else .8) and 20 < p < 30:
        n = min(3, p - 20, 30 - p)                                                    # the lip: short white tongues that fall forward from the crest
        for i, (x, y, k) in enumerate(((-3, 0, 2), (-2, 0, 2), (-1, -1, 3), (0, -1, 3), (1, -1, 4), (2, 0, 4), (3, 0, 5), (4, 1, 4), (5, 2, 4), (6, 3, 2))):
            for j in range(min(k, n + (i + p) % 2)):
                T.dot(c + x, up + y + j, 'sp_foam', 7.4 - 1.1 * j)


def foam_top(art, p):
    """The upper edge of the churned water along the rock's foot, by column."""
    P = PLAN[art]
    g = at_pose(BURST, p)
    rise = P['low'] - P['mid']
    x = XX[0]
    full = np.interp(x, [0, 4, 8, 12, 16, 22, 29, 35, 40, 46, 54, 63], [6, 8, 9, 8, rise - 3, rise - 5, rise - 3, 7, 6, 4, 3, 1])
    late = np.clip((x - 8) / 60, 0, 1) * .5
    t = np.clip((g - late) / (1 - late), 0, 1)
    lumps = 5.0 * (vn(x * 1.0, 0 * x + ((p + 6) % BEATS) * .08, 4.2, 42) - .5) + 1.6 * (vn(x * 1.0, 0 * x + ((p + 6) % BEATS) * .1, 1.7, 41) - .5)
    h = (full + lumps) * t
    return P['low'] + 1 - np.where(x >= 13, np.minimum(h, rise - 1), h), t


# the jets where the wave strikes the rock: (lean at the foot, how far it is carried aside, height, half width, pose it is late by)
JETS = [(-.10, -7.0, 15, 1.7, .10), (.02, -4.4, 24, 1.9, .0), (.16, -1.6, 29, 1.8, .04), (.22, 1.2, 21, 1.6, .10), (.34, 3.2, 13, 1.5, .16)]


def jets(art, p):
    """How thick the thrown water is at each pixel, 0 to 1, and how far up its jet each pixel lies."""
    P = PLAN[art]
    g = at_pose(BURST, p)
    rising = p >= 26
    age = 0 if rising else p + 1
    out, up = np.zeros((N, N)), np.zeros((N, N))
    for i, (lean, aside, high, wide, late) in enumerate(JETS):
        t = np.clip((g - late) / (1 - late), 0, 1)
        if t <= 0:
            continue
        high = high * (1.0 if art else .8) * t
        y0 = P['low'] - 1
        u = (y0 - YY) / max(high, 1)                                           # 0 at the foot, 1 at the tip
        mid = 8.5 + lean * (y0 - YY) * .4 + aside * np.clip(u, 0, 1) ** 2 * (.8 + .10 * age) + 1.2 * (vn(YY * .5 + .3 * ((p + 6) % BEATS), 0 * YY + i, 1.8, 51) - .5)
        w = wide * (1.25 - .75 * np.clip(u, 0, 1)) * (1 + .06 * age)
        q = np.clip(1.25 - np.abs(XX - mid) / w, 0, 1) * (u > -.2) * (u <= 1)
        torn = vn(XX * 1.1, YY * .8 + .25 * ((p + 6) % BEATS), 1.6, 52 + i)
        q = q * (torn > np.clip(u, 0, 1) ** 1.5 * .55 + .05 * age - .1)
        up = np.where(q > out, u, up)
        out = np.maximum(out, q)
    return out, up


def white(im, art, p):
    """White water: churned along the foot of the rock, thrown up in jets on its sea side, thinning as it falls back."""
    P = PLAN[art]
    top, t = foam_top(art, p)
    g = at_pose(BURST, p)
    x = XX[0]
    surge = P['low'] + 1 - at_pose(SURGE, p) + np.round(1.4 * (pvn((x + p * 2) / 2.0, 0 * x, 32, 44) - .5))
    W = Tones()
    wet = YY >= np.where(x < 6, np.minimum(surge, P['low'] + 1), surge)
    W.put(wet, 'sp_greenswell', whole(4.2 + 1.3 * np.clip(g * 2.4, 0, 1) + 1.6 * (pvn((XX + p * 2) / 4.0, YY * 1.0, 16, 45) - .5), 4))
    W.put(wet & ~shifted(wet, 0, 1) & (pvn((XX + p * 2) / 2.0, YY * 0, 32, 48) > .4), 'sp_greenswell', 6.2)
    W.lay(im)
    if g <= 0:
        return
    d = YY + .5 - top
    on = (d >= 0) & (t > 0)
    roll = .25 * ((p + 6) % BEATS)
    puff = vn(XX * 1.0 + roll * .5, YY * 1.4 - roll, 2.7, 46)
    edge = vn(XX * 1.0 + 1 + roll * .5, YY * 1.4 + 1 - roll, 2.7, 46)
    F = Tones()
    F.put(on, 'sp_greenswell', whole(5.6 + 1.6 * np.clip(g * 1.6, 0, 1) + 1.0 * (puff - .5), 2))
    heap = on & (puff > .54 - .20 * g * t + .10 * np.clip(d / 8, 0, 1))
    F.put(heap, 'sp_foam', whole(np.clip(5.6 + 5.0 * (puff - edge) + 1.2 * (d < 1.6) - .10 * d, 4.4, 6.6), 1))
    F.lay(im)
    q, up = jets(art, p)
    m = q > .12
    J = Tones()
    J.put(m, 'sp_foam', whole(np.clip(5.6 + 2.6 * q + 1.0 * up, 4.6, 8.6), 1))
    k = im.copy()
    J.lay(k)
    a = np.where(q > .5, .88, .45)[..., None] * m[..., None]
    im[:] = im * (1 - a) + k * a
    # single drops beyond the tips
    if g > .3:
        for i, (dx, r) in enumerate(((-7, 13), (-3, 21), (0, 25), (3, 28), (5, 20), (6, 13), (-5, 17))):
            y = int(round(P['low'] - r * g * (1 if art else .8) - 1 - (i * 2) % 3))
            if y > 0 and P['low'] - 40 < y:
                im[y, 8 + dx] = im[y, 8 + dx] * .3 + np.array(rgb('#E4EAE4')) * .7


# columns where the water runs off the rock again, and how long each thread is
THREADS = [(15, 4), (24, 5), (34, 6), (36, 4), (45, 5)]


def runoff(T, art, p, on):
    """After the wave: threads of water that run down the rock."""
    P = PLAN[art]
    if not 2 <= p <= 11:
        return
    top = curve(crest(art), XX[0] + .5)
    for i, (x, n) in enumerate(THREADS):
        y0 = max(top[x] + 1, P['low'] - 11)
        for j in range(n):
            y = int(y0 + j)
            if y < N and on[y, x]:
                T.dot(x + (j > n // 2) * (i % 2), y, 'sp_wetrock', 9.0 - .55 * p - .4 * j)


# ---- the tale by pose

HANDS = {                                                                     # far arm, near arm: (elbow, wrist) from the shoulders, ahead to the left
    'haul1': (((-5.0, 1.2), (-9.2, -1.6)), ((-4.4, 5.0), (-8.9, 4.2))),
    'haul2': (((-4.6, 4.0), (-8.9, 4.2)), ((-5.2, 1.6), (-9.2, -1.2))),
    'keep': (((-3.2, 4.6), (-6.6, 4.6)), ((-1.8, 5.0), (-5.0, 6.2))),
    'point': (((-4.6, 0), (-8.8, -2.4)), ((-1.8, 5.0), (-5.0, 6.2))),
    'tug': (((-2.0, 4.6), (-4.6, 2.0)), ((.8, 5.2), (-2.4, 4.6))),
    'rest': (((-1.4, 4.6), (-2.6, 7.4)), ((.8, 4.8), (.2, 8.0))),
    'pat': (((-3.4, 3.8), (-6.8, 4.0)), ((4.6, 3.4), (3.9, 5.6))),
    'grip': (((-3.4, 3.8), (-6.8, 4.0)), ((-1.4, 5.2), (-4.4, 5.6))),
    'reach': (((-4.0, 2.4), (-8.0, 2.8)), ((-4.4, .8), (-8.8, .6))),
    'have': (((-3.8, 4.0), (-8.2, 3.0)), ((-4.0, 3.4), (-8.6, 1.6))),
    'lay': (((-3.4, 4.0), (-7.0, 6.4)), ((-2.0, 5.0), (-5.6, 7.6))),
    'pry1': (((-3.2, 2.6), (-6.0, 3.4)), ((-.6, 4.2), (-3.4, 1.8))),
    'pry2': (((-3.6, 2.8), (-6.8, 4.4)), ((-1.0, 4.4), (-4.2, 2.8))),
    'climb': (((-4.4, 1.6), (-7.0, -1.8)), ((-2.6, 4.6), (-5.2, 2.2))),
}
B_AT = {0: 'haul1', 1: 'haul2', 3: 'haul1', 5: 'paid', 9: 'slack', 14: 'watch', 15: 'call', 17: 'tug', 18: 'slack', 19: 'tug', 20: 'slack', 31: 'haul2'}
B_DO = {'paid': ('brace', 'keep', 'down', 'smile'), 'watch': ('peer', 'keep', '', ''), 'call': ('peer', 'point', '', 'open'), 'tug': ('brace', 'tug', 'down', 'open'), 'slack': ('brace', 'keep', 'down', ''),
        'haul1': ('brace', 'haul1', 'down', ''), 'haul2': ('brace', 'haul2', 'down', '')}
# the lower one: pose of the body, arms, eye, mouth, looks right, column, rows above the middle ledge (or 'low')
A_AT = {0: 'gape', 1: 'glad', 2: 'reach', 4: 'have', 6: 'down0', 7: 'down1', 8: 'down2', 9: 'down3', 10: 'down4', 11: 'down5', 12: 'put', 13: 'pry1', 14: 'pry2', 15: 'pry1', 16: 'pry2', 18: 'heed', 20: 'up0', 21: 'up1', 22: 'up2', 23: 'up3', 24: 'up4', 25: 'up5', 26: 'up6', 27: 'safe', 28: 'pat', 29: 'gape'}
A_DO = {'gape': ('peer', 'grip', 'down', 'open', True, 0, 0), 'glad': ('stand', 'grip', '', 'smile', True, 0, 0), 'reach': ('stand', 'reach', '', 'smile', True, 0, 0), 'have': ('stand', 'have', 'shut', 'laugh', True, 0, 0),
        **{f'down{i}': ('climb', 'have' if i < 5 else 'lay', 'down', '', True, 0, (0, 2, 4, 6, 8, 9)[i] / 12) for i in range(6)}, **{f'up{i}': ('climb', 'climb', '', '', True, 0, 1 - i / 6) for i in range(7)},
        'put': ('kneel', 'lay', 'down', '', True, 0, 1), 'pry1': ('kneel', 'pry1', 'down', '', False, 0, 1), 'pry2': ('kneel', 'pry2', 'down', '', False, 0, 1), 'heed': ('kneel', 'pry1', '', '', False, 0, 1),
        'safe': ('stand', 'grip', '', '', True, 0, 0), 'pat': ('stand', 'pat', 'down', '', True, 0, 0)}
# the row of the net's upper end below the upper one's shoulders while it hangs there
B_BAG = {0: 13, 1: 10, 2: 7, 3: 5, 31: 17}


def raspa(T, a, b):
    """The scraper: a short thick pole with a flat iron blade at the end b."""
    line(T, [a, b], 'sp_darkwood', 7.0)
    d = np.array(b, float) - np.array(a, float)
    d = d / np.hypot(*d)
    for i in (0, 1):
        T.dot(b[0] + d[0] * i, b[1] + d[1] * i, 'sp_steel', 8.4)


def people(T, art, p):
    P = PLAN[art]
    f, horn = P['top'], P['horn']
    ba, aa = at_pose(B_AT, p), at_pose(A_AT, p)
    body, arms, eye, mouth = B_DO[ba]
    pose, hands, aeye, amouth, turn, dx, down = A_DO[aa]
    ax, ay = AX + dx, round(P['mid'] + (P['low'] - P['mid']) * down)
    s = -1 if turn else 1
    ahip = (ax + s * BODY[pose][4][0] + 3, ay + BODY[pose][4][1] - 1)
    bsh = np.array((BX + BODY[body][5][0], f + BODY[body][5][1]))
    hand = bsh + np.array(HANDS[arms][0][1]) + (-1, 1)
    bhip = (BX + BODY[body][4][0], f + BODY[body][4][1] - 1)
    hauls = ba.startswith('haul')
    # the ropes: each from a belt to the horn at the top of the rock
    line(T, [(bhip[0] + 3, bhip[1]), (57, bhip[1] - 3), horn], 'sp_paint_cream', 7.0)
    if hauls or p == 30:                                                      # laid down before the cord is taken in both hands
        line(T, [ahip, (41, f), (54, f - 1), (59, f - 6), (horn[0] + 1, horn[1] + 1)], 'sp_paint_blue', 7.0)
    else:
        line(T, [(bhip[0] + 3, bhip[1] + 2), (59, bhip[1] - 1), (horn[0] + 1, horn[1] + 1)], 'sp_paint_blue', 7.0)
        if hands == 'climb':                                                  # through both hands
            q = np.array((ax - BODY[pose][5][0], ay + BODY[pose][5][1]))
            line(T, [ahip, tuple(q + (6.6, 1.2)), tuple(q + (8.4, -3.0)), tuple(hand)], 'sp_paint_blue', 4.9)
        else:
            line(T, [ahip, tuple(hand)], 'sp_paint_blue', 4.9, 0 if ba == 'tug' else 1.6)
    # the thin cord of the net
    if hauls and p != 4:
        y = bsh[1] + at_pose(B_BAG, p)
        line(T, [(BAGX, bsh[1] - 2), (BAGX, y)], 'sp_paint_red', 4.4)
        bag = ('hang', BAGX - 3, y)
    elif 4 <= p <= 10:
        sh = BODY[pose][5]
        q = (ax - (sh[0] - 10.4), ay + sh[1] + 2)
        bag = ('hang', int(q[0]) - 3, int(q[1]))
        line(T, [(BAGX, bsh[1] + 4) if hauls else (bhip[0] - 3, bhip[1] + 1), (BAGX, f - 2) if hauls else (41, f), (bag[1] + 3, bag[2])], 'sp_paint_red', 4.4)
    else:
        bag = ('lie', 29, P['low'] - 5)
        line(T, [(bhip[0] - 3, bhip[1] + 1), (41, f), (39, f + 5), (36, bag[2])], 'sp_paint_red', 4.4)
    person(T, 'b', BX, f, body, HANDS[arms], eye, mouth)
    if hands.startswith('pry'):
        q, i = np.array((ax + BODY[pose][5][0], ay + BODY[pose][5][1])), hands == 'pry1'
        raspa(T, tuple(q + (-3.6, 1.6 if i else 2.6)), (10, ay - (4 if i else 3)))      # through both hands down to the clump
    else:
        raspa(T, (ax + s * 2, ay + BODY[pose][4][1] - 2), (ax + s * 8, ay - 1))
    sprite = lambda: T.sprite(BAG[bag[0]], bag[1], bag[2] + len(BAG[bag[0]]) - 1, BAGINK)
    if bag[0] == 'lie':
        sprite()
    person(T, 'a', ax, ay, pose, HANDS[hands], aeye, amouth, turn, {'pat': False, 'heed': True}.get(aa))
    if bag[0] == 'hang':
        sprite()
        if p < 4 or p == 31:
            for i in range(2):
                T.dot(bag[1] + 2 + 2 * i, bag[2] + 11 + (p * 2 + i * 3) % 5, 'sp_foam', 8.0)


def behind(p, art):
    """Everything behind the people: sky, sea, swell, rock. Returns the picture and the rock's mask."""
    T = Tones()
    T.put(YY >= 0, 'sp_pearlsky', np.interp(YY, *zip(*SKY[art])))
    far_sea(T, art, p)
    swell_in(T, art, p)
    on = rock(T, art)
    clumps(T, art)
    runoff(T, art, p, on)
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


def thirds(paint, p):
    """Moving water is a mean over three poses, so that no pixel leaps from black to white at once: spray comes and goes as a veil."""
    return sum(w * paint(q % BEATS) for q, w in ((p - 1, .32), (p, .36), (p + 1, .32)))


def scene(p, art):
    p %= BEATS
    im = thirds(lambda q: behind(q, art), p)
    T = Tones()
    gulls(T, art, p)
    people(T, art, p)
    T.lay(im)

    def over(q):
        out = im.copy()
        white(out, art, q)
        return out
    return thirds(over, p)


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the barnacle gatherers')


if __name__ == '__main__':
    skies = {'bright overcast': [(y, pk.shade('sp_pearlsky', float(np.interp(y, *zip(*SKY[False]))))) for y in (4, 24)]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
