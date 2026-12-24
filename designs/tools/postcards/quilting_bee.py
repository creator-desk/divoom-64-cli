"""quilting-bee: a bump runs along under a quilt while five neighbours are stitching it, and each lifts both hands to let it by; Iowa, for 10 February 2029, on a 64x64 LED panel.

The picture. A snowy afternoon in a village hall: a duck-egg wall, snow light in the windows, a few yellow bulbs. A bright patchwork of plain squares and leaning triangles lies stretched on a long frame, seen across at table height. Three neighbours sit behind it and one at either end, of several ages and skin tones, in jumpers and a cardigan of today. Under the frame, in a warm shadow like a tent, a child on its knees pushes a toy truck with a scrap of yellow cloth in the bed.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). Hands go up one after another along the row, and at each a needle shows as one soft light pixel. The child gets up on its knees, and its head lifts the quilt. The bump goes along with the truck; the neighbours watch it and lift their hands as it passes. The old woman at the right end gives it a gentle pat. The bump goes flat, the scrap hops out of the truck, and the child looks out with the scrap for a hat. Everybody laughs.

How the loop closes. The scrap drops back into the truck's bed, and the child, head low, backs the truck up the whole way to where it began, in full view, while the stitching starts again at the left end.

The face. The wall behind the clock and date is plain, in the dark text pair, and nothing changes at x 10-54 above row 28. The window and one bulb stand in the side columns; the neighbours and the quilt are lower, and the quilt lifts by two rows instead of three.

Facts. Quilting bees with neighbours round a frame, and with young children beside it, are recorded in Iowa, among others near North Liberty in 1951 (photograph captions in Iowa Heritage Illustrated, State Historical Society of Iowa, read in search extracts only). The Iowa Quilt Museum in Winterset keeps the craft on show. The frame's size here is an estimate: about table height and as long as a bed quilt is wide. No real hall, group or quilt pattern is meant.

Sizes. The near rail is 61 px for about 2.5 m, 24 px to the metre, and stands 15 px, 0.6 m, above the floor where the child kneels, a little low. The child kneels 15 rows high, 0.6 m. The heads are 11 rows, about twice life size beside the frame, so that the faces read. The truck is 10 px, a large toy of 0.4 m.

Where it departs from them. A bee would have more people, also along the near side, which is left open here to show the quilt and the child. A quilt under tension would lift less, and nobody should sew with a child below the needles: here each neighbour lifts both hands only while the bump is in front of them, and the stitching goes on above the child when it is down low. The patches are far larger than most, and no seam makes a cross, a star or a whirl.

Set here for the series: the ramps ia_hallwall and ia_undershade; `patchwork` and `quilt` (a cloth in whole patches that lifts row by row over a bump), `behind` with `HEADS`, `at_end` with `SIDE`, `hands`, `child` with `CRAWL`, `KNEEL` and `OUT`, `truck`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'quilting-bee'
FRAMES, SPEED = 48, 200
META = {"title": "Quilting Bee", "category": "creative",
        "description": "A snowy afternoon in a village hall in Iowa: neighbours sit round a long frame and stitch a bright patchwork quilt. Something bumps along underneath, and every hand lifts to let it by, until the last one gives it a pat. Out looks a child with a toy truck and a scrap of cloth for a hat. "
                       "#iowa #quilting #pixelart"}
# the series' text pairs: dark for clear mornings, pale walls and pink skies; light for dusk, moonrise, night and lamplight
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
    # ---- new in this series
    'ia_corngold': pk.make_ramp(['#3A1E2E', '#784426', '#B67A24', '#E2AA34', '#F8D670', '#FFF4C4']),
    'ia_raspberry': pk.make_ramp(['#300A30', '#6E1846', '#B02A5E', '#DA5A84', '#F29CB0', '#FFDCE0']),
    'ia_hallwall': pk.make_ramp(['#38445E', '#5C7884', '#8CA8A2', '#B8CCB8', '#DEE2C8', '#FBF6E2']),
    'ia_undershade': pk.make_ramp(['#24142E', '#4E2836', '#8A4A40', '#C07E50', '#E6B474', '#FCE6B4']),
    # ---- from Wisconsin (wi_*) and through it from earlier series, unchanged
    'ia_varnish': pk.make_ramp(['#2E1626', '#6A3226', '#AE622C', '#DC9640', '#F6CC7C', '#FFF2CC']),
    'ia_barnred': pk.make_ramp(['#2C0E24', '#641A2C', '#A82A30', '#D84C40', '#F28E74', '#FCD2BC']),
    'ia_trim': pk.make_ramp(['#444A6E', '#7C82A0', '#B0B2BE', '#D8D4CC', '#F2EAD8', '#FFFAEC']),
    'ia_iron': pk.make_ramp(['#1C1626', '#3C2A34', '#6A4238', '#9E6444', '#D09468', '#F6D2A2']),
    'ia_lamp': pk.make_ramp(['#44243C', '#8C4838', '#D48436', '#F8BA54', '#FFE092', '#FFF9DE']),
    'ia_paint_red': pk.make_ramp(['#340E2C', '#6E1A32', '#B02E34', '#DE523E', '#F6966E', '#FFDAB8']),
    'ia_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
    'ia_paint_blue': pk.make_ramp(['#121C4A', '#20407C', '#3A6CAE', '#6C9CC8', '#AACADC', '#ECF2E8']),
    'ia_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'ia_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'ia_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'ia_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'ia_wool': pk.make_ramp(['#2E2A3E', '#5A5058', '#8E7E74', '#BEAC94', '#E4D6BC', '#FCF6E4']),
    'ia_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'ia_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'ia_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'ia_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'ia_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'ia_copper': pk.make_ramp(['#2A1420', '#64281E', '#A44C28', '#D67C40', '#F4B478', '#FFECCC']),
    'ia_drift': pk.make_ramp(['#4A5C90', '#7288B4', '#A2B4D0', '#CED6E0', '#F0EAE0', '#FFF9EA']),
})
# drawn in quarter steps
FINE = ('ia_hallwall', 'ia_drift',)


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
# head: top row of the three heads behind the quilt; far, near: first and last row of the quilt; ends: top row of the two heads at its ends; foot: the row the child kneels on; floor: where the floor begins
PLAN = {
    True: dict(head=6, far=24, near=45, ends=12, foot=61, floor=52, wide=(25.5, 28.5)),
    False: dict(head=28, far=42, near=52, ends=23, foot=63, floor=57, wide=(25.0, 27.5)),
}
CX = 31.5                                                                     # the quilt's middle
SEATS = (18, 32, 46)                                                          # the middle columns of the three behind it
WALL, UNDER = 'ia_hallwall', 'ia_undershade'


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


# ---- the hall
WINDOWS = {True: [(10, 26, -1, 14), (38, 54, -1, 14)], False: [(-6, 7, 1, 18)]}
BULBS = {True: [(5, 4), (28, 1), (59, 4)], False: [(59, 6)]}


def hall(T, art):
    P = PLAN[art]
    T.put(YY < 64, WALL, whole(3.45 - .35 * np.clip((YY - 8) / 40.0, 0, 1), 4))
    rail = P['far'] - (9 if art else 6)                                       # painted boards below a rail
    T.put(YY >= rail, WALL, 2.4)
    T.put(YY == rail, WALL, 5.6)
    T.lift((YY > rail) & (np.mod(XX, 5) == 2), -.6)
    for x0, x1, y0, y1 in WINDOWS[art]:
        T.put(box(x0, y0, x1, y1), 'ia_trim', 7.4)
        T.put(box(x0, y1 + 1, x1, y1 + 1), WALL, 2.4)
        pane = box(x0 + 1, y0 + 1, x1 - 1, y1 - 1)
        T.put(pane, 'ia_drift', whole(3.6 + .5 * (YY - y0) / 12.0, 4))
        hill = np.round(y1 - 4.4 + 1.2 * np.sin(XX / 5.0 + x0))
        T.put(pane & (YY >= hill), 'ia_drift', 6.4)
        wood = hill - np.round(1.0 + 2.2 * vn(XX / 1.6, 0 * XX, 1.0, 3))
        T.put(pane & (YY >= wood) & (YY < hill), 'ia_drift', 2.2)
        T.put(box(x0, y1, x1, y1), 'ia_trim', 8.6)
    for x, y in BULBS[art]:
        T.put(box(x, 0, x, y - 1), 'ia_iron', 1.6)
        T.put(box(x - 1, y - 1, x + 1, y - 1), 'ia_copper', 4.0)
        T.put(box(x - 1, y, x + 1, y + 2), 'ia_lamp', 8.6)
        T.dot(x, y + 1, 'ia_lamp', 10)


def lamplight(im, art):
    """The bulbs' warm glow on the wall round them."""
    for x, y in BULBS[art]:
        d = np.hypot(XX - x, YY - y - 1)
        k = .5 * np.clip(1 - d / (10.0 if art else 5.0), 0, 1) ** 1.3 * (d > 1.9)
        if not art:
            k = k * (XX > 54)
        im += (np.array([255, 208, 120.]) - im) * k[..., None]


FLAKES = [(12, 2), (24, 9), (25, 1), (40, 7), (52, 12), (53, 4), (2, 6), (5, 13)]


def snowfall(T, art, p):
    """A few flakes, clear of the heads."""
    for i, (x, y) in enumerate(FLAKES):
        for x0, x1, y0, y1 in WINDOWS[art]:
            if x0 < x < x1:
                yy = y0 + 1 + (y + p // 2) % 16
                if yy < y1 - 3 and yy >= 0:
                    T.dot(x, yy, 'ia_drift', 7.6)


# ---- the quilt: bands from the far edge to the near one, squares and leaning triangles by turns
HUES = {'r': ('ia_cloth_red', 5.4), 'y': ('ia_paint_yellow', 6.0), 't': ('ia_cloth_teal', 4.4), 'b': ('ia_paint_blue', 4.2), 'p': ('ia_cloth_plum', 4.6), 'g': ('ia_cloth_green', 6.0), 'k': ('ia_raspberry', 6.8), 'c': ('ia_cloth_white', 6.4)}
SQUARES = ('bykgprt', 'brykpgb')
SAWS = ('bgptry', 'ygbptk')
BANDS = {True: [('edge', 1), ('sq', 5, 0), ('saw', 4, 0), ('sq', 5, 1), ('saw', 5, 1), ('edge', 2)],
         False: [('sq', 4, 0), ('saw', 3, 0), ('sq', 3, 1), ('edge', 1)]}


def half(art, y):
    """Half the quilt's width at a row."""
    P = PLAN[art]
    a, b = P['wide']
    return a + (b - a) * (y - P['far']) / float(P['near'] - P['far'])


def patchwork(art):
    """The quilt lying flat."""
    T = Tones()
    y = PLAN[art]['far']
    for band in BANDS[art]:
        kind, n = band[:2]
        u = (XX - CX) / half(art, y + n / 2.0)                                 # -1 to 1 across; every band has upright seams
        for j in range(n):
            row = (YY == y) & (np.abs(u) <= 1)
            if kind == 'edge':
                T.put(row, 'ia_paint_blue', 3.0)
            else:
                k = band[2]
                many = 7 if kind == 'sq' else 8
                w = (u + 1) / 2 * many + (0 if kind == 'sq' else .5)
                i, f = np.floor(w).astype(int), w - np.floor(w)
                for q in range(many + 1):
                    if kind == 'sq':
                        T.put(row & (i == q), *HUES[SQUARES[k][q % 7]])
                    else:
                        hue, tone = HUES[SAWS[k][q % 6]]
                        T.put(row & (i == q), *HUES['c'])
                        T.put(row & (i == q) & (f < (j + 1.0) / n), hue, tone)
            y += 1
    return T


def quilt(T, art, c, high):
    """The quilt with a bump of `high` rows whose middle is at column c."""
    P = PLAN[art]
    flat = _FLAT.setdefault(art, patchwork(art))
    ids = [T.index(n) for n in flat.names]
    mid, rx, ry = (P['far'] + P['near']) / 2.0 - (.5 if art else 0), 8.5, (P['near'] - P['far']) / 2.0 - (1.2 if art else .3)
    def lift_at(y):
        r = 1 - ((XX[0] - c) / rx) ** 2 - ((y - mid) / ry) ** 2
        return high * np.clip(r, 0, 1) ** .7
    for y in range(P['far'], P['near'] + 1):
        h = np.round(lift_at(y)) if high else np.zeros(N)
        slope = lift_at(y + 1) - lift_at(y - 1) if high else np.zeros(N)
        for x in range(N):
            if flat.step[y, x] < 0:
                continue
            for q in range(int(y - h[x]), y + 1):
                T.name[q, x] = ids[flat.name[y, x]]
                T.step[q, x] = np.clip(flat.step[y, x] + (.9 if slope[x] > .35 else -1.1 if slope[x] < -.35 else 0), 0, 10)


_FLAT = {}


def frame(T, art):
    """The near rail and its two legs."""
    P = PLAN[art]
    y = P['near'] + 1
    x0, x1 = int(CX - P['wide'][1]) - 1, int(CX + P['wide'][1]) + 2
    for x in (x0 + 3, x1 - 4):
        T.put(box(x, y, x + 1, 63), 'ia_varnish', 3.6)
        T.put(box(x, y, x, 63), 'ia_varnish', 5.0)
    T.put(box(x0, y, x1, y), 'ia_varnish', 6.4)
    if art:
        T.put(box(x0, y + 1, x1, y + 1), 'ia_varnish', 3.6)


def below(T, art):
    """Under the frame: the shade, the floor, and the feet of those who sit behind."""
    P = PLAN[art]
    y = P['near'] + 1
    F = P['floor']
    T.put(YY >= y, UNDER, 1.4)
    T.put(YY >= F, UNDER, whole(2.3 + 1.3 * np.clip((YY - F) / 10.0, 0, 1) + .5 * np.exp(-((XX - 32) / 16.0) ** 2), 2))
    for q in (2, 5, 9):                                                        # wide boards
        T.lift(YY == F + q, -.6)
    if art:
        for c, hue, shoe in zip(SEATS, ('ia_denim', 'ia_cloth_plum', 'ia_cloth_green'), ('ia_iron', 'ia_barnred', 'ia_iron')):
            for s in (-3, 1):
                T.put(box(c + s, y + 1, c + s + 2, F + 0), hue, 1.7)
                T.put(box(c + s, F + 1, c + s + 2, F + 1), shoe, 1.8)


# ---- people. s skin, l its light, S its shade, n nose, e eye, h hair, H its light
def skin(v):
    return dict(s=('ia_skin', v), l=('ia_skin', v + .6), S=('ia_skin', v - .8), n=('ia_skin', v + .9), c=('ia_skin', v - .8), d=('ia_skin', max(v - 1.8, .3)), m=('ia_skin', max(v - 3.0, .2)), e=('ia_hair', 0))


HEADS = [
    # a bald man with a white fringe and a short white beard
    (['..lllll..', '.lllllls.', 'hslllsssh', 'hsssssssh', 'sssssssss', 'ssEsssEss', 'ssssnssss', 'sssssssss', 'sss123sss', '.sssssss.', '..sssss..'], dict(skin(7.2), h=('ia_hair', 7.4))),
    # a woman with short round black hair and a yellow band
    (['..hhhhh..', '.hhHHhhh.', 'hhhhhhhhh', 'yyyyyyyyy', 'sssssssss', 'ssEsssEss', 'ssssnssss', 'sssssssss', 'sss123sss', '.sssssss.', '..sssss..'], dict(skin(3.4), h=('ia_hair', .8), H=('ia_hair', 2.4), y=('ia_paint_yellow', 6.2))),
    # a young man with a black quiff
    (['..hhHhhh.', '.hhHhhhhh', 'hhhhhhhhh', 'hhhhssshh', 'sssssssss', 'ssEsssEss', 'ssssnssss', 'sssssssss', 'sss123sss', '.sssssss.', '..sssss..'], dict(skin(5.8), h=('ia_hair', .9), H=('ia_hair', 2.6))),
]
COATS = [('ia_paint_blue', 3.0), ('ia_corngold', 4.6), ('ia_raspberry', 4.2)]


def face_rows(rows, look, mood):
    """look: -1, 0, 1 to the sides, 'down', 'shut'; mood: flat, oh, soft, glad."""
    r = [list(q) for q in rows]
    k = next(j for j, q in enumerate(r) if 'E' in q)
    for i in [i for i, ch in enumerate(r[k]) if ch == 'E']:
        r[k][i] = 's'
        if look == 'shut':
            r[k][i] = 'd'
        elif look == 'down':
            r[k][i], r[k + 1][i] = 'c', 'e'
        else:
            r[k][i + look] = 'e'
    m = {'flat': 'cdc', 'oh': 'smm', 'glad': 'mmm', 'soft': 'ccc'}[mood]
    r = [''.join(q).replace('1', m[0]).replace('2', m[1]).replace('3', m[2]) for q in r]
    if mood in ('glad', 'soft'):
        q = list(r[k + 2])
        q[2] = q[6] = 'd' if mood == 'glad' else 'c'
        r[k + 2] = ''.join(q)
    return r


def behind(T, art, i, hop, look, mood):
    """One of the three behind the quilt, down to its far edge."""
    P = PLAN[art]
    y = P['head'] - hop
    c = SEATS[i]
    rows, ink = HEADS[i]
    coat, v = COATS[i]
    nk, B = y + 11, P['far'] + 3
    body = poly([(c - 6.6, B), (c - 6.2, nk + 3.4), (c - 4, nk + .6), (c - 1.5, nk), (c + 2.5, nk), (c + 5, nk + .6), (c + 7.2, nk + 3.4), (c + 7.6, B)])
    T.put(body, coat, v)
    up, low, a, b = edges(body)
    T.lift(up | a, .9)
    T.lift(b, -.9)
    if art:
        T.put(box(c - 2, nk, c + 2, nk), ink['S'][0], ink['S'][1])
        T.put(box(c - 2, nk + 1, c + 2, nk + 1) | box(c - 3, nk, c - 3, nk) | box(c + 3, nk, c + 3, nk), coat, v + 2.0)
    T.sprite(face_rows(rows, look, mood), c - 4, y + 10, ink)


def hands(T, art, i, hop, left, right, glint=False):
    """The forearms on the quilt. left, right: rows each hand is lifted."""
    P = PLAN[art]
    c = SEATS[i]
    coat, v = COATS[i]
    ink = HEADS[i][1]
    F = P['far']
    for s, up in ((-1, left), (1, right)):
        x = c + .5 + s * 5.5
        hx, hy = c + s * (4 if not up else 3) + (0 if s < 0 else 0), F + (3 if art else 2) - up
        on = thick((x, F - (4 if art else 1) - hop), (hx + s, hy - 2), 1.5, 1.2)
        T.put(on, coat, v + .3)
        u, low, a, b = edges(on)
        T.lift(b if s < 0 else a, -1.3)
        T.put(box(hx - 1, hy - 1, hx + 1, hy - 1), coat, v + 2.0)
        T.put(box(hx - 1, hy, hx + 1, hy + 1), *ink['s'])
        T.put(box(hx - 1, hy, hx + 1, hy), *ink['l'])
    if glint:                                                                  # the needle: one soft light pixel
        T.dot(hx - 2, hy, 'ia_cloth_white', 8.6)


# the two at the ends, drawn looking left
SIDE = [
    # a woman with a long brown plait
    ['...hhhhh..', '..hhHHhhh.', '.hhHhhhhhh', '.hhhhhhhhh', '.ssshhhhhh', '.sEsshhhhh', '.ssssShhh.', 'nssssshhh.', '.sssssshh.', '.12ssss.hh', '.sssss..hh', '..sss....h'],
    # an old woman with a silver bun
    ['......hhh.', '...hhhhHhh', '..hHHhhhh.', '.hhhhhhhh.', '.ssshhhhh.', '.sEssshhh.', '.sssssShh.', 'nsssssSh..', '.ssssss...', '.12ssss...', '.sssss....', '..sss.....'],
]
SINK = [dict(skin(6.2), h=('ia_hair', 3.6), H=('ia_hair', 5.2)), dict(skin(4.4), h=('ia_hair', 7.8), H=('ia_hair', 9.2))]
SCOAT = [('ia_cloth_green', 3.6), ('ia_cloth_plum', 4.6)]


def side_rows(rows, look, mood):
    r = [list(q) for q in rows]
    k = next(j for j, q in enumerate(r) if 'E' in q)
    i = r[k].index('E')
    r[k][i] = 's'
    if look == 'down':
        r[k][i], r[k + 1][i] = 'c', 'e'
    else:
        r[k][i] = 'd' if look == 'shut' else 'e'
    m = {'flat': 'ds', 'oh': 'mm', 'glad': 'dd', 'soft': 'dc'}[mood]
    r = [''.join(q).replace('1', m[0]).replace('2', m[1]) for q in r]
    if mood in ('glad', 'soft'):
        q = list(r[k + 3])
        q[3] = 'c'
        r[k + 3] = ''.join(q)
    return r


def at_end(T, art, i, hop, look, mood, hand):
    """i 0: at the left, looking right; 1: at the right. hand: column (from the edge) and row (from the quilt's far edge) of the hand."""
    P = PLAN[art]
    M = (lambda x: x) if i else (lambda x: 63 - x)
    s = 1 if i else -1
    y = P['ends'] - hop
    x0 = 54 if art else 55
    coat, v = SCOAT[i]
    ink = SINK[i]
    nk = y + 12
    pts = [(x0 + 1.5, P['near'] + 1), (x0 + .5, nk + 7), (x0 + 1.5, nk + 2), (x0 + 3, nk), (x0 + 7, nk), (x0 + 10, nk + 2), (x0 + 12, nk + 6), (x0 + 12, P['near'] + 1)]
    body = poly([(M(x) + (0 if i else 1), q) for x, q in pts])
    T.put(body, coat, v)
    u, low, a, b = edges(body)
    T.lift(u | (a if i else b), .8)
    T.put(box(min(M(x0 + 3), M(x0 + 6)), nk - 1, max(M(x0 + 3), M(x0 + 6)), nk), coat, v + 1.8)
    rows = side_rows(SIDE[i], look, mood)
    T.sprite(rows, x0 if i else 63 - x0 - 9, y + 11, ink, flip=(i == 0))
    hx, hy = M(63 - hand[0]), P['far'] + hand[1]
    sh, el = (M(x0 + 5), nk + 5), (M(x0 + 2.5), min(nk + 11, P['near'] - 1) if art else nk + 9)
    on = thick(sh, el, 2.1, 1.8) | thick(el, (hx + 2 * s, hy), 1.8, 1.3)
    T.put(on, coat, v + .5)
    u, low, a, b = edges(on)
    T.lift(low & ~u, -1.4)
    T.put(box(min(hx + s, hx + s), hy - 1, max(hx + s, hx + s), hy + 1), coat, v + 2.0)
    T.put(box(hx - 1 - (0 if i < 1 else 1), hy - 1, hx + (1 if i < 1 else 0), hy + 1) & (XX != hx + s), *ink['s'])
    T.put(box(hx - 1 - (0 if i < 1 else 1), hy - 1, hx + (1 if i < 1 else 0), hy - 1) & (XX != hx + s), *ink['l'])


def end_legs(T, art):
    P = PLAN[art]
    y = P['near'] + 1
    for i, hue in ((0, 'ia_denim'), (1, 'ia_cloth_teal')):
        M = (lambda x: x) if i else (lambda x: 63 - x)
        for x, v in ((60, 2.0), (57, 3.0)):
            T.put(box(min(M(x), M(x + 2)), y, max(M(x), M(x + 2)), 60 if art else 61), hue, v)
            T.put(box(min(M(x - 1), M(x + 2)), 61 if art else 62, max(M(x - 1), M(x + 2)), 62 if art else 63), 'ia_iron', v)


# ---- the child under the frame and the truck
KID = dict(skin(5.0), h=('ia_hair', .7), H=('ia_hair', 2.0), t=('ia_cloth_teal', 5.0), T=('ia_cloth_teal', 3.6), w=('ia_wool', 7.4), p=('ia_cloth_plum', 6.2), P=('ia_cloth_plum', 4.8), k=('ia_wool', 6.0))
CRAWL = ['.......hhhh.....',
         '......hhHhhh....',
         '.....hhhhhsss...',
         '.....hhhhssEs...',
         '.....hhhsssssn..',
         '..ttt.hhssccs...',
         '.wwwwww.sssss...',
         '.ttttttttss.....',
         'ppwwwwwwwtttt...',
         'ppptttttTTtttss.',
         '.ppppp......ss..',
         'kkpppppp........']
KNEEL = ['.......hhhh.....',
         '......hhHhhh....',
         '.....hhhhhsss...',
         '.....hhhhssEs...',
         '.....hhhsssssn..',
         '......hhssccs...',
         '....tttssssss...',
         '...wwwwwss......',
         '..tttttttttt....',
         '..wwwwwwwTtttt..',
         '..tttttt...ttss.',
         '..pppppp....ss..',
         '..pppppp........',
         '..PPPppp........',
         'kkpppppp........']
OUT = ['..hhhhh..',
       '.hhHhhhh.',
       'hhhssshhh',
       'hsssssssh',
       '.sEsssEs.',
       '.sssnsss.',
       '.ss123ss.',
       '..sssss..',
       '..ttttt..',
       '.wwwwwww.',
       'ttttttttt',
       'sppppppps',
       'kppPPPppk']
TRUCK = ['.....rrr..',
         '.....rggr.',
         'bbbbbrrrr.',
         'bbbbbrrrrr',
         '.kk...kk..',
         '.kk...kk..']
TINK = dict(r=('ia_paint_red', 5.2), g=('ia_paint_cream', 7.4), b=('ia_paint_blue', 5.4), k=('ia_iron', .6))
SCRAP = {'bed': ['.yyy.', 'yyyzz'], 'hat': ['..yyyy.', '.yyyyyz', 'yy...zz'], 'air': ['.yy..', 'yyyz.', '.yzz.']}
SCINK = dict(y=('ia_paint_yellow', 7.0), z=('ia_paint_yellow', 5.0))


def truck(T, x, foot, flip, load):
    T.sprite(TRUCK, x, foot, TINK, flip)
    if load:
        T.sprite(SCRAP['bed'], x + (5 if flip else 0), foot - 4, SCINK, flip)


def child(T, art, p, front):
    """front: only what has come out in front of the frame; otherwise only what is under it."""
    how, x, up = at_pose(CHILD, p)
    f = PLAN[art]['foot']
    if (how == 'out') != front:
        return
    if how == 'out':
        look, mood = at_pose(OUTLOOK, p)
        rows = list(OUT)
        rows[4] = rows[4].replace('E', {'on': 'e', 'shut': 'd'}[look])
        rows[6] = rows[6].replace('123', {'flat': 'cdc', 'glad': 'mmm'}[mood])
        if mood == 'glad':
            rows[5] = '.scsnscs.'
        if not art:
            rows = rows[:10]
        T.sprite(rows, x, f, KID)
        truck(T, x + 9, f, False, False)
        kind, dx, dy = SCRAPS[p]
        T.sprite(SCRAP[kind], x + 1 + dx, f - len(rows) + 2 + dy, SCINK)
    else:
        tall = up and art
        rows = [q.replace('E', 'e') for q in (KNEEL if tall else CRAWL)]
        if not art:                                                            # less room there
            rows = rows[1:8] + rows[9:]
        T.sprite(rows, x, f if tall or not up else f - 1, KID)
        if up and not art:
            T.put(box(x + 1, f, x + 6, f), *KID['P'])
        truck(T, x + 14, f, False, True)


# ---- the tale by pose
#   the child: under the frame or out in front of it, left column, up on the knees or not
CHILD = {0: ('go', 11, 0), 2: ('go', 12, 0), 4: ('go', 13, 1), 7: ('go', 15, 1), 8: ('go', 17, 1), 9: ('go', 19, 1), 10: ('go', 21, 1), 11: ('go', 23, 1), 12: ('go', 24, 1), 13: ('go', 26, 1), 14: ('go', 28, 1), 15: ('go', 30, 1), 16: ('go', 31, 1), 17: ('go', 32, 1),
         19: ('go', 32, 0), 21: ('out', 37, 0), 27: ('go', 31, 0), 28: ('go', 27, 0), 29: ('go', 22, 0), 30: ('go', 17, 0), 31: ('go', 13, 0)}
BUMP = {0: 0, 4: 1, 5: 2, 6: 3, 19: 1, 20: 0}
OUTLOOK = {0: ('on', 'flat'), 22: ('on', 'glad'), 24: ('shut', 'glad'), 26: ('on', 'glad')}
SCRAPS = {21: ('air', 5, 0), 22: ('hat', 0, 0), 23: ('hat', 0, 0), 24: ('hat', 0, 0), 25: ('hat', 0, 0), 26: ('air', 6, 1)}
SEWN = {27: 0, 28: 1, 29: 2, 30: 3, 31: 4, 0: 2, 1: 3, 2: 4, 3: 0}               # who has just drawn the thread up, from the left end to the right
def still(art):
    """Everything that never moves, painted once."""
    if art not in _STILL:
        T = Tones()
        hall(T, art)
        _STILL[art] = T
    return _STILL[art].copy()


_STILL = {}


def scene(p, art):
    p %= BEATS
    P = PLAN[art]
    T = still(art)
    snowfall(T, art, p)
    how, cx, up = at_pose(CHILD, p)
    high = at_pose(BUMP, p) if art else min(2, at_pose(BUMP, p))
    c = cx + 9
    laugh = 22 <= p <= 26
    mood = 'glad' if laugh else 'flat' if high or p in (20, 21) else 'soft'
    for i, seat in enumerate(SEATS):
        look = 'down' if not high else int(np.sign(np.round((c - seat) / 5.0)))
        behind(T, art, i, 0, 'shut' if laugh and (p // 2 + i) % 3 else look, mood)
    below(T, art)
    end_legs(T, art)
    child(T, art, p, False)
    quilt(T, art, c, high)
    sews = SEWN.get(p)
    for i, seat in enumerate(SEATS):
        by = (5 if art else 3) if high and abs(c - seat) < 8 else 0              # both hands up to let it by
        up = sews == i + 1
        hands(T, art, i, 0, by, by or (3 if art else 2) * up, up)
    for i in (0, 1):
        hand = (14, 9)
        if i == 0 and high and c < 26:
            hand = (13, 4)
        elif i and p in (16, 17, 18):
            hand = (15, 1)
        elif i and p in (19, 20):
            hand = (17, 7)
        elif sews == 4 * i:
            hand = (13, 6)
        if not art:
            hand = (hand[0] - 2, hand[1] // 2 + 1)
        at_end(T, art, i, 0, 'shut' if laugh and (p // 2 + i) % 3 else 'down' if not high else 'on', mood, hand)
        if sews == 4 * i:
            T.dot(hand[0] + 2 if i == 0 else 61 - hand[0], P['far'] + hand[1] - 1, 'ia_cloth_white', 8.6)
    frame(T, art)
    child(T, art, p, True)
    im = np.zeros((N, N, 3))
    T.lay(im)
    lamplight(im, art)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'quilting bee')


if __name__ == '__main__':
    skies = {'wall': [(y, pk.shade(WALL, 3.45 - .35 * max(0, y - 8) / 40.0)) for y in (0, 8, 25)]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
