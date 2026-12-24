"""dutch-letters: a child in the queue sighs at the golden pastries until its own breath hides them, and by the time the pane is wiped the tray is gone; Iowa, for 8 February 2029, on a 64x64 LED panel.

The picture. A bright winter morning in a bakery in Pella. Two bakers with rolled sleeves stand at a long floured table, one bending a rope of raw dough into a long curl, one sifting sugar over a tray of golden curls. The wide window behind them is steamed, with the soft shapes of a queue in winter coats. In one round peephole, wiped clear, a small face under a yellow hat.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The child gazes at the sugared tray and sighs, "oh". The breath mists the peephole over. Behind the mist the baker at the right pushes the tray out of the picture. A raspberry mitten wipes the glass, and there is only the bare table. The bakers look up and smile. The next tray slides in from the oven side, still plain; the child smiles, and pulls its scarf up over its mouth so as not to breathe on the glass again. Meanwhile a sheet of dough with a stripe of almond paste is laid down, folded, rolled and bent.

How the loop closes. The bent curl leaves at the left and the next sheet comes in there; the sugared tray leaves at the right and the plain one comes in there, and is sugared where it lies. The scarf slips down, the child gazes, and sighs.

The face. The pane fills the upper half and is plain steam behind the clock and date, in the dark text pair. Nothing changes at x 10-54 above row 28. The table is lower, and the child's hat has lost its bobble.

Facts. Dutch letters are made of puff pastry filled with almond paste and dusted with sugar, are usually shaped as an S or another letter, and are sold all year in Pella (Wikipedia, Dutch letter). In a bakery there the dough is filled with almond paste on a line, and a worker gives the pastry its shape by hand at the end (The Gazette, Iowa, on Dutch treats in Pella). No bakery is meant here.

Sizes. The bakers' heads are about 13 rows. Beside them the curls, 20 px long, are about twice their true 0.12-0.15 m, and the tray, 41 px, is larger than its 0.45 by 0.65 m, so that both can be read on the panel.

Where it departs from them. Everything is done by hand at one table, and one tray holds four curls. The curls lie flat as long open waves, so that they spell nothing. A pastry takes far longer than ten seconds from dough to sugar. The sugar falls as separate grains, slower than true. The bakers wear ordinary shirts and aprons. There are no signs, prices or lit words.

Set here for the series: the ramps ia_steampane, ia_goldpastry, ia_almond, ia_beech, ia_apricotwall and ia_raspberry; `outside`, `blur`, `clear` and `pane` (a queue behind steam, with a peephole), `rope` and `coil` (dough or pastry along a line), `tray`, `baker` with `TOPKNOT` and `CAPPED`, `arm`, `sieve`, `sugar_fall`, `dough`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'dutch-letters'
FRAMES, SPEED = 48, 200
META = {"title": "Almond Pastries", "category": "creative",
        "description": "A bright winter morning in a bakery in Pella, Iowa: almond paste is rolled into flaky dough, the dough is bent into long curls, and sugar falls on the golden ones like snow. Outside the steamed window a child in the queue sighs so hard that the peephole mists over. "
                       "#iowa #bakery #pixelart"}
# the series' text pairs: dark for clear mornings, pale and pink skies; light for dusk, moonrise, night and lamplight
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
    # ---- new in this series
    'ia_corngold': pk.make_ramp(['#3A1E2E', '#784426', '#B67A24', '#E2AA34', '#F8D670', '#FFF4C4']),
    'ia_flour': pk.make_ramp(['#6A6284', '#A296A8', '#D2C4BE', '#ECE2D0', '#FAF4E4', '#FFFEF8']),
    'ia_steampane': pk.make_ramp(['#4E6E92', '#7C99AC', '#B0C6CC', '#D0DAD6', '#ECE8D8', '#FFFAEE']),
    'ia_goldpastry': pk.make_ramp(['#4A1E1C', '#95481E', '#CF8228', '#EFB24C', '#FBDA8C', '#FFF4D0']),
    'ia_almond': pk.make_ramp(['#6A4030', '#A87444', '#D2A262', '#E8C488', '#F6E0B4', '#FFF6DC']),
    'ia_beech': pk.make_ramp(['#4A2630', '#96603C', '#C48E54', '#E0B67C', '#F0D6A8', '#FCEED2']),
    'ia_apricotwall': pk.make_ramp(['#5E2E44', '#B0604C', '#DC9058', '#F0B87C', '#FAD8A4', '#FFF2D2']),
    'ia_raspberry': pk.make_ramp(['#300A30', '#6E1846', '#B02A5E', '#DA5A84', '#F29CB0', '#FFDCE0']),
    # ---- from Wisconsin (wi_*) and through it from earlier series, unchanged
    'ia_barnred': pk.make_ramp(['#2C0E24', '#641A2C', '#A82A30', '#D84C40', '#F28E74', '#FCD2BC']),
    'ia_paleday': pk.make_ramp(['#4E6E9C', '#6F90B8', '#98B2CE', '#C0CEDA', '#E2E2DC', '#FAF0DC']),
    'ia_dough': pk.make_ramp(['#80664E', '#B09272', '#D8BE98', '#EEDCBC', '#FAF0DA', '#FFFCF2']),
    'ia_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'ia_darkwood': pk.make_ramp(['#1A1426', '#3A2A32', '#66483C', '#967050', '#C8A074', '#F0D6A8']),
    'ia_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
    'ia_paint_blue': pk.make_ramp(['#121C4A', '#20407C', '#3A6CAE', '#6C9CC8', '#AACADC', '#ECF2E8']),
    'ia_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'ia_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'ia_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'ia_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'ia_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'ia_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'ia_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'ia_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
})
# drawn in quarter steps
FINE = ('ia_steampane', 'ia_paleday',)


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
# glass: the window's pane (columns and rows); sill: its ledge; back: the table's far edge; heads: the bakers' left columns and top row; peep: middle of the peephole; tray: its top row
PLAN = {
    True: dict(glass=(4, 3, 59, 31), sill=32, back=40, left=4, right=50, head=8, peep=(31, 23), tray=50, dough=(15, 44)),
    False: dict(glass=(0, 0, 63, 38), sill=39, back=46, left=0, right=54, head=17, peep=(31, 32), tray=51, dough=(15, 49)),
}
PANE = 'ia_steampane'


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


# ---- outside: the queue. s skin, e eye, n nose, m mouth, h hair, t hat, w its band, b its bobble
def skin(v):
    return dict(s=('ia_skin', v), l=('ia_skin', v + .6), S=('ia_skin', v - .8), n=('ia_skin', v + .9), c=('ia_skin', v - .9), d=('ia_skin', v - 1.7), m=('ia_skin', max(v - 3.2, .3)), e=('ia_hair', 0))


CHILD = ['...bb...',
         '..tttt..',
         '.tttttt.',
         'tttttttt',
         'wwwwwwww',
         'hssssssh',
         'hssssssh',
         'hssssssh',
         'ssssssss',
         'ssssssss',
         '.ssssss.']
KID = dict(skin(5.0), h=('ia_hair', 1.6), t=('ia_paint_yellow', 5.8), w=('ia_cloth_plum', 4.0), b=('ia_cloth_plum', 6.0))
# the grown-ups: middle column, top row under the peephole's middle, hat, coat, skin
QUEUE = [(20, -10, ('ia_corngold', 5.0), ('ia_cloth_red', 3.6), 6.8), (43, -12, ('ia_cloth_teal', 3.4), ('ia_cloth_plum', 3.4), 3.0), (54, -9, ('ia_barnred', 4.4), ('ia_cloth_green', 3.6), 7.4), (9, -8, ('ia_cloth_plum', 5.0), ('ia_paint_blue', 3.0), 5.0)]


def outside(art, look, mouth, mitten):
    """The street and the queue as they would be seen through clear glass; colours, not tones."""
    T = Tones()
    cx, cy = PLAN[art]['peep']
    T.put(YY < 64, 'ia_paleday', 2.2)
    T.put(YY > cy + 4, 'ia_paleday', 2.6)
    for x, dy, hat, coat, sk in QUEUE:
        y = cy + (dy if art else round(dy * .55))
        T.put(thick((x, y + 11), (x, 64), 6.0, 6.6), *coat)
        T.put(thick((x, y + 4), (x, y + 6), 3.4, 2.8), 'ia_skin', sk)
        T.put(box(x - 3, y - 1, x + 3, y + 2) | box(x - 2, y - 2, x + 2, y - 2), *hat)
    # the child, nose at the glass
    x0, y0 = cx - 4, cy - 5
    T.put(thick((cx - .5, y0 + 16), (cx - .5, 64), 5.6, 6.2), 'ia_cloth_plum', 5.4)
    T.sprite(CHILD if art else CHILD[:2] + CHILD[3:], x0, y0 + 9, KID)            # on the face the hat is a row lower, clear of the date
    ink = lambda x, y, k: T.dot(x0 + x, y0 + y, *KID[k])
    ex, ey = look
    for x in (2, 5):
        if look == (0, 9):
            ink(x, 6, 'd')
        else:
            ink(x + ex, 5 + ey, 'e')
    if ex:                                                                     # skin between the eye and the hair
        ink(7, 4, 's'), ink(7, 5, 's'), ink(7, 6, 's')
    ink(3, 7, 'n'), ink(4, 7, 'n')
    if mouth == 'oh':
        ink(3, 8, 'm'), ink(4, 8, 'm')
    elif mouth == 'smile':
        ink(3, 8, 'd'), ink(4, 8, 'd'), ink(2, 8, 'c'), ink(5, 8, 'c')
    elif mouth == 'flat':
        ink(3, 8, 'd'), ink(4, 8, 'd')
    up = mitten in ('tug', 'hush')                                             # the scarf: under the chin, or pulled up over the mouth so that no breath gets out
    T.put(box(x0 - (not up), y0 + 10 - 2 * up, x0 + 7 + (not up), y0 + 11), 'ia_cloth_teal', 5.0)
    T.put(box(x0 + 1, y0 + 10 - 2 * up, x0 + 6, y0 + 10 - 2 * up), 'ia_cloth_teal', 6.4)
    if up:
        T.put(box(x0 - 1, y0 + 9, x0 + 8, y0 + 11), 'ia_cloth_teal', 4.4)
        T.put(box(x0 + 1, y0 + 9, x0 + 6, y0 + 9), 'ia_cloth_teal', 5.2)
    if mitten == 'tug':
        T.put(box(x0 + 7, y0 + 8, x0 + 9, y0 + 10), 'ia_raspberry', 4.8)
        T.put(box(x0 + 7, y0 + 11, x0 + 9, y0 + 11), 'ia_paint_cream', 6.0)
    elif mitten and mitten != 'hush':                                                               # flat on the glass, rubbing
        mx, my = cx + mitten[0], cy + mitten[1]
        T.put(thick((mx + 1, my + 4), (cx + 6, cy + 14), 1.6, 2.4), 'ia_cloth_plum', 6.4)
        T.put(box(mx - 1, my + 3, mx + 2, my + 3), 'ia_paint_cream', 7.0)
        T.put(box(mx - 1, my - 1, mx + 2, my + 2) | box(mx - 2, my + 1, mx - 2, my + 2), 'ia_raspberry', 4.6)
        T.put(box(mx - 1, my - 1, mx + 1, my - 1), 'ia_raspberry', 5.8)
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


def blur(im):
    k = np.pad(im, ((1, 1), (1, 1), (0, 0)), 'edge')
    return (4 * k[1:-1, 1:-1] + 2 * (k[:-2, 1:-1] + k[2:, 1:-1] + k[1:-1, :-2] + k[1:-1, 2:]) + k[:-2, :-2] + k[2:, 2:] + k[:-2, 2:] + k[2:, :-2]) / 16


def clear(p, art):
    """How clear the pane is at the peephole, 0 to 1 in quarters."""
    cx, cy = PLAN[art]['peep']
    u, v = XX - cx + .5, YY - cy
    way = at_pose(PEEP, p)
    edge = np.hypot(u / 6.9, (v + .3) / (6.6 if art else 5.0)) + .22 * (vn(XX / 2.1, YY / 2.1, 1.0, 3) - .5)
    k = np.clip((1.12 - edge) / .2, 0, 1) * (YY >= (0 if art else 28))
    if way == 'half':                                                          # the mitten has rubbed the left side
        k = k * (u < .5 + 1.6 * np.sin(v / 1.7 + 1))
    elif way == 'breath':                                                      # mist from the mouth upward
        k = k * np.clip((np.hypot(u / 1.5, v - 3) - 3.4) / 2.0, .25, 1)
    elif way == 'gone':
        k = k * .25 * (edge < .9)
    elif way == 'shut':
        k = k * 0
    return np.round(k * 4) / 4


# drops that have run down the glass: column, from which row to which
RUNS = [(17, 4, 12), (26, 3, 8), (36, 4, 10), (47, 3, 14)]


def pane(p, art):
    """The window: the street behind steam, and the peephole in it."""
    P = PLAN[art]
    cy = P['peep'][1]
    look, mouth = at_pose(CHILDS, p)
    im = outside(art, look, mouth, 'tug' if p in HUSH else 'hush' if HUSH[0] < p < HUSH[1] else at_pose(WIPE, p))
    T = Tones()
    T.put(YY < 64, PANE, whole(np.interp(YY, [0, 14, 30, 40], [2.0, 2.4, 2.6, 2.2] if art else [1.7, 1.8, 2.0, 1.8]) + .9 * (vn(XX / 9.0, YY / 7.0, 1.0, 5) - .5) * (YY > (0 if art else 27)), 4))
    for x, y0, y1 in (RUNS if art else [(a, max(b, 28), c + 4) for a, b, c in RUNS]):
        T.put((np.abs(XX - np.round(x + .8 * np.sin(YY / 3.0 + x))) < .5) & (YY >= y0) & (YY <= y1), PANE, 1.7 if art else 1.8)
    mist = np.zeros((N, N, 3))
    T.lay(mist)
    top = cy - 15 if art else 25                                               # the soft shapes start here
    much = .5 * np.clip((YY - top) / 2.0, 0, 1)
    soft = mist + (blur(blur(im)) - mist) * much[..., None]
    k = clear(p, art)
    ring = (YY >= (0 if art else 28)) & ((k > 0) | shifted(k > 0, 1, 0) | shifted(k > 0, -1, 0) | shifted(k > 0, 0, 1) | shifted(k > 0, 0, -1))
    near = sum(shifted(k > 0, a, b).astype(int) for a in (-1, 0, 1) for b in (-1, 0, 1))
    ring &= near >= 2                                                          # no loose points on the wet rim
    soft[ring & (k == 0)] += (255 - soft[ring & (k == 0)]) * .25
    return np.round(soft + (im - soft) * k[..., None])


# ---- the room
def room(T, art):
    P = PLAN[art]
    x0, y0, x1, y1 = P['glass']
    S, B = P['sill'], P['back']
    glass = box(x0, y0, x1, y1)
    T.put(~glass & (YY < B), 'ia_apricotwall', whole(2.0 - .1 * np.abs(XX - 32) / 8))
    if art:
        T.put(box(x0 - 1, y0 - 1, x1 + 1, y1 + 1) & ~glass, 'ia_paint_cream', 4.9)
        T.put(box(x0 - 1, y0 - 1, x1 + 1, y0 - 1), 'ia_paint_cream', 3.8)
    T.put(box(0, S, 63, S), 'ia_paint_cream', 4.9)
    T.put(box(0, S + 1, 63, S + 1), 'ia_paint_cream', 3.6)
    T.put(box(0, S + 2, 63, S + 2), 'ia_apricotwall', 2.0)


def table(T, art):
    B = PLAN[art]['back']
    T.put(YY >= B, 'ia_beech', whole(1.75 + .3 * (vn(XX / 9.0, YY / 1.2, 1.0, 9) - .5) * 2))
    dust = vn(XX / 7.0, YY / 2.4, 1.0, 14)
    T.put((YY > B + 1) & (dust > .66), 'ia_beech', whole(2.3 + 3.0 * (dust - .62)))
    T.put(box(0, B, 63, B), 'ia_beech', 4.4)


# ---- the dough and the pastries: a rope as a line on the table, seen at a slant
def rope(cx, cy, size, bend, lean=0.0, more=0.0, flat=.5):
    """The line of a rope of length `size` whose two halves are bent opposite ways by `bend` radians at the ends, `more` for the right end; lying on the table."""
    s = np.linspace(-1, 1, 61)
    a = (bend + more * (s > 0)) * (np.abs(s) ** 1.2 - .42) + lean
    x, y = np.cumsum(np.cos(a)) * size / 61, np.cumsum(np.sin(a)) * size / 61
    x, y = x - (x.min() + x.max()) / 2, y - (y.min() + y.max()) / 2
    return cx + x, cy + y * flat


def coil(T, line, r, name, lit, glaze=False, sugar=0, seed=0):
    """A rope of dough or a baked curl along a line: lit above, shaded below, a shadow on what it lies on."""
    x, y = line
    d = np.hypot(XX[..., None] - x, (YY[..., None] - y) * 1.12)
    i = d.argmin(-1)
    near = d.min(-1)
    on = near <= r
    on &= sum(shifted(on, a, b).astype(int) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))) > 1     # no nubs
    T.lift(shifted(on, 1, 1) & ~on, -1.6)
    up = (YY - y[i]) / r
    T.put(on, name, whole(lit - 1.35 * up, 2))
    if glaze:
        grain = vn(XX * 1.0 + seed * 7, YY * 1.0, 1.0, 40 + seed)
        T.lift(on & (np.abs(up + .45) < .32) & (np.sin(i / 3.4 + seed) > -.2), 1.8)        # the glaze
        if sugar:
            T.put(on & (up < .3) & (grain > 1 - .22 * sugar), 'ia_flour', 5.0)
    return on


CURLS = [(10.8, 3.4, 20, 2.2, .0, .3), (29.8, 3.8, 20, 2.3, .22, -.4),
         (10.2, 9.0, 20, 2.5, .2, -.3), (29.6, 9.0, 20, 2.1, .05, .3)]


TRAYTONE = 5.0


def tray(T, x0, y0, sugar):
    """A baking tray with four golden curls."""
    x0 = int(x0)
    T.lift(box(x0 + 1, y0 + 13, x0 + 41, y0 + 13), -1.6)
    T.put(box(x0, y0, x0 + 40, y0 + 12), 'ia_steel', TRAYTONE)
    T.put(box(x0, y0, x0 + 40, y0) | box(x0, y0, x0, y0 + 12), 'ia_steel', 6.6)
    T.put(box(x0, y0 + 12, x0 + 40, y0 + 12), 'ia_steel', 6.6)
    T.put(box(x0 + 40, y0, x0 + 40, y0 + 12), 'ia_steel', 3.0)
    for i, (x, y, size, bend, lean, more) in enumerate(CURLS):
        coil(T, rope(x0 + x, y0 + y, size, bend, lean, more, .62), 1.8, 'ia_goldpastry', 4.4, True, sugar, i)


# ---- the bakers, in profile, facing left; the one at the left is mirrored
TOPKNOT = ['.....hhh..',
           '.....hHh..',
           '..hhhhh...',
           '.hhHHhhhh.',
           '.hhhhhhhhh',
           '.ssshhhhhh',
           '.sssshhhhh',
           '.sesssShhh',
           'nssssssSh.',
           '.ssssssss.',
           '.ddsssss..',
           '.sssssss..',
           '..sssss...']
CAPPED = ['..........',
          '...uUUu...',
          '..uUUuuuu.',
          '.uuuuuuuu.',
          '.uuuuuuuu.',
          '.vvvvvvvv.',
          '.sssssShh.',
          '.sesssShh.',
          'nssssssSh.',
          '.ssssssss.',
          '.ddsssss..',
          '.sssssss..',
          '..sssss...']
RIGHT = dict(skin(6.6), h=('ia_hair', .8), H=('ia_hair', 2.4))
LEFT = dict(skin(3.6), h=('ia_hair', .6), u=('ia_cloth_green', 5.2), U=('ia_cloth_green', 6.8), v=('ia_cloth_green', 3.6))


def baker(T, art, who, up):
    """who 0: at the left, soft raspberry cap, blue shirt, white apron; 1: at the right, black topknot, white shirt, green apron. up: looks up from the work."""
    P = PLAN[art]
    y, B = P['head'], P['back']
    s = (1, -1)[who]                                                           # the way they face
    x0 = P['left'] if who == 0 else P['right']
    c = x0 + 4.5 + (0 if who == 0 else .5)
    n = y + 13
    shirt, apron = ((('ia_paint_blue', 4.0), ('ia_cloth_white', 5.0)), (('ia_cloth_white', 4.6), ('ia_raspberry', 4.0)))[who]
    body = poly([(c + s * 6.0, B), (c + s * 5.0, n + 5), (c + s * 2.5, n), (c - s * 3, n), (c - s * 6, n + 3), (c - s * 7, B)])
    T.put(body, *shirt)
    u, low, a, b = edges(body)
    T.lift(u | (a if s < 0 else b), .8)
    T.lift(b if s < 0 else a, -1.0)
    T.put(body & ((XX - c) * s > (-3.0, -4.0)[who]) & (YY > n + 3), *apron)
    T.put(body & (np.abs((XX - c) * s - 2) < .6) & (YY <= n + 5), *apron)
    ink = (LEFT, RIGHT)[who]
    T.put(box(c - 2, n - 1, c + 1, n), ink['S'][0], ink['S'][1])
    rows = [list(r) for r in (CAPPED, TOPKNOT)[who]]
    if up:                                                                     # a smile, the eye one row higher
        if who:                                                                # not under the cap's edge: there it would be a mask
            rows[7][2], rows[6][2] = 's', 'e'
        rows[9][3] = 'c'
    T.sprite([''.join(r) for r in rows], x0, y + 12, ink, flip=(who == 0))


def arm(T, who, sh, el, hand, near=True):
    """A rolled sleeve from the shoulder to the elbow with its cuff, the bare forearm and the hand."""
    shirt = (('ia_paint_blue', 4.4), ('ia_cloth_white', 5.0))[who]
    ink = (LEFT, RIGHT)[who]
    v = ink['s'][1] - (0 if near else .7)
    fore = thick(el, hand, 1.7, 1.4)
    T.put(fore, 'ia_skin', v)
    T.lift(edges(fore)[1], -.7)
    on = thick(sh, el, 2.4, 2.1)
    T.put(on, shirt[0], shirt[1] - (0 if near else 1.0))
    u, low, a, b = edges(on)
    T.lift((b if who == 0 else a) & ~low, .8)
    T.lift((a if who == 0 else b) | low, -1.1)
    e, h = np.array(el, float), np.array(hand, float)
    d = (h - e) / max(1e-6, np.hypot(*(h - e)))
    T.put(thick(e + d * .9, e + d * 1.3, 1.8, 1.8), shirt[0], shirt[1] + 1.2)
    x, y = np.round(hand)
    T.put(box(x - 1, y - 1, x + 1, y + 1), 'ia_skin', v + .3)
    T.put(box(x - 1, y + 1, x + 1, y + 1), 'ia_skin', v - .6)


def sieve(T, x, y):
    """A round sieve seen from the side: a steel hoop, the mesh a little lower in the middle, a handle to the right."""
    T.put(box(x - 6, y - 1, x + 6, y), 'ia_steel', 6.0)
    T.put(box(x - 6, y - 1, x + 6, y - 1), 'ia_steel', 8.4)
    T.put(box(x - 4, y + 1, x + 4, y + 1), 'ia_steel', 4.6)
    T.put(box(x - 5, y - 2, x + 5, y - 2), 'ia_flour', 7.0)
    T.put(box(x - 3, y - 3, x + 2, y - 3), 'ia_flour', 7.6)
    T.put(box(x + 7, y - 1, x + 9, y - 1), 'ia_darkwood', 4.0)


# each grain: its column beside the sieve's middle and where in the fall it starts
GRAINS = [(-5, 0), (-4, 9), (-3, 4), (-2, 12), (-1, 7), (0, 1), (1, 10), (2, 5), (3, 13), (4, 2), (5, 8), (-5, 11), (-2, 3), (1, 14), (4, 6), (-4, 14), (2, 0), (-1, 10)]


def sugar_fall(T, art, p, x, y, last):
    """Sugar like snow: each grain sinks one row a pose and drifts a little."""
    deep = 16
    for i, (dx, at) in enumerate(GRAINS):
        r = (at + p) % deep
        yy = y + 2 + r
        age = p if last is None else last
        if yy <= PLAN[art]['tray'] + 7 and age is not False:
            T.dot(x + dx + round(.8 * np.sin(r / 2.5 + i)), yy, 'ia_flour', 5.0)


# ---- the tale by pose
PEEP = {0: 'open', 5: 'breath', 6: 'gone', 7: 'shut', 11: 'half', 12: 'open'}
CHILDS = {0: ((0, 1), 'flat'), 4: ((0, 1), 'oh'), 7: ((0, 0), 'flat'), 13: ((1, 1), 'flat'), 14: ((0, 0), 'oh'), 18: ((1, 1), 'oh'), 19: ((1, 1), 'smile'), 22: ((0, 1), 'smile'), 31: ((0, 1), 'flat')}
WIPE = {0: None, 10: (-4, 2), 11: (0, -1), 12: (4, 1), 13: None}
HUSH = (22, 30)                                                               # from this pose to that one the scarf covers the mouth
TRAY = {True: {0: 22, 7: 25, 8: 29, 9: 34, 10: 39, 11: 44, 12: 50, 13: 57, 14: 70, 17: 61, 18: 53, 19: 46, 20: 40, 21: 35, 22: 30, 23: 25, 24: 22}}
TRAY[False] = TRAY[True]
PUSHED = (range(6, 14), range(17, 25))
SUGARED = {0: 1.0, 14: 0, 27: .35, 29: .7}
LOOKS_UP = [{0: False, 15: True, 18: False}, {0: False, 14: True, 17: False}]
# the dough: ('rope', length, bend, columns away from its place, hands), ('sheet', columns away), ('fold', ...)
DOUGH = {0: ('rope', 27, 2.6, 0), 1: ('rope', 27, 2.8, 0), 3: ('rope', 27, 2.8, -5), 4: ('rope', 27, 2.8, -14), 5: ('rope', 27, 2.8, -24), 6: ('none',), 14: ('sheet', -22), 15: ('sheet', -15), 16: ('sheet', -8), 17: ('sheet', -2), 18: ('sheet', 0),
         19: ('fold',), 21: ('rope', 21, 0, 0), 22: ('rope', 22, 0, 0), 23: ('rope', 23, 0, 0), 24: ('rope', 25, 0, 0), 25: ('rope', 26, 0, 1), 26: ('rope', 27, 0, -1), 27: ('rope', 27, .6, 0), 28: ('rope', 27, 1.1, 0), 29: ('rope', 27, 1.6, 0), 30: ('rope', 27, 2.0, 0), 31: ('rope', 27, 2.35, 0)}


def dough(T, art, p):
    """What lies before the baker at the left; returns where the two hands are."""
    cx, cy = PLAN[art]['dough']
    d = at_pose(DOUGH, p)
    if d[0] == 'none':
        o = 0 if p < 13 else -10                                               # flat on the table; then they fetch the next piece
        return (cx - 5 + o, cy), (cx + 5 + o, cy)
    if d[0] in ('sheet', 'fold'):
        o = d[1] if d[0] == 'sheet' else 0
        up, low = (3, 3) if d[0] == 'sheet' else (2, 2)                         # flat, or folded over once
        T.lift(box(cx - 10 + o, cy + low + 1, cx + 12 + o, cy + low + 1), -1.4)
        T.put(box(cx - 11 + o, cy - up, cx + 11 + o, cy + low), 'ia_dough', 5.8)
        T.put(box(cx - 11 + o, cy + low, cx + 11 + o, cy + low), 'ia_dough', 4.4)
        if d[0] == 'sheet':
            T.put(box(cx - 10 + o, cy, cx + 10 + o, cy + 1), 'ia_almond', 3.6)
            T.put(box(cx - 10 + o, cy, cx + 10 + o, cy), 'ia_almond', 4.8)
        else:
            T.put(box(cx - 11, cy - 2, cx + 11, cy - 1), 'ia_dough', 6.6)
            T.put(box(cx - 10, cy + 1, cx + 10, cy + 1), 'ia_almond', 4.6)
        return (cx - 7 + o, cy - 2), (cx + 6 + o + 3 * (o < -15), cy - 2)
    _, size, bend, o = d
    line = rope(cx + o * (abs(o) > 1), cy + (o if abs(o) == 1 else 0) * .5, size, bend, 0, 0, .56)
    coil(T, line, 1.75 if size > 24 else 2.3, 'ia_dough', 5.3)
    i = 20 if bend else 11
    return (line[0][i], line[1][i] - 1), (line[0][60 - i], line[1][60 - i] - 1)


_STILL = {}


def still(art):
    if art not in _STILL:
        T = Tones()
        room(T, art)
        _STILL[art] = T
    return _STILL[art].copy()


def scene(p, art):
    p %= BEATS
    P = PLAN[art]
    T = still(art)
    for who in (0, 1):
        baker(T, art, who, at_pose(LOOKS_UP[who], p))
    table(T, art)
    x, y = (10, 57) if art else (10, 58)                                        # one that is bent and waits for the oven
    coil(T, rope(x, y, 21, 2.4, .15, -.2, .62), 1.75, 'ia_dough', 4.4)
    n = P['head'] + 13
    a, b = dough(T, art, p)
    c = P['left'] + 4.5
    arm(T, 0, (c + 4, n + 4), (c + 9, n + 11), b, False)
    arm(T, 0, (c - 2, n + 5), (c + 1, n + 13), a)
    tx = at_pose(TRAY[art], p)
    if tx < 64:
        tray(T, tx, P['tray'], at_pose(SUGARED, p))
    c = P['right'] + 5
    pushing = p in PUSHED[0] or p in PUSHED[1]
    busy = 6 <= p <= 24
    sx, sy = (46 if busy else 43), P['back'] - 3
    if not busy:
        sugar_fall(T, art, p, sx, sy, None)
    hand = (min(tx + 18, 62), P['tray'] - 1) if pushing else (c - 6, P['back'] + 3)
    arm(T, 1, (c - 4, n + 4), (c - 6, n + 9), (sx + 8, sy - 1), False)
    sieve(T, sx, sy)
    if pushing:                                                                # a folded cloth between hand and hot rim
        T.put(box(hand[0] - 3, hand[1], hand[0] + 2, hand[1] + 2), 'ia_cloth_teal', 5.4)
        T.put(box(hand[0] - 3, hand[1] + 2, hand[0] + 2, hand[1] + 2), 'ia_cloth_teal', 4.0)
    arm(T, 1, (c + 1, n + 5), (c - 3 + 4 * np.clip((hand[0] - 46) / 16, 0, 1) * pushing, n + 14), hand)
    im = pane(p, art)
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'almond pastries')


if __name__ == '__main__':
    skies = {'steam': [(y, pk.shade(PANE, s)) for y, s in ((0, 1.7), (14, 1.8), (25, 2.0))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
