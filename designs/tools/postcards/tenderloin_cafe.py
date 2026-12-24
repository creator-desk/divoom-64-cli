"""tenderloin-cafe: a breaded pork tenderloin three times as wide as its bun lands on the counter of a small-town Iowa cafe, and the farmers turn round on their stools; Iowa, for 11 February 2028, on a 64x64 LED panel.

The picture. A cafe before sunrise in winter. Outside the wide window lies a blue snowfield with bare woods; thin frost lies on the pane, a closed layer with leaning fern leaves at the sill and a soft edge in the corners. Inside it is warm: honey wood, teal boards, bulbs on their cords. Two farmers sit at the window shelf on red stools, each a round seat on one post. In front runs a long pale counter with a steel edge, and on it lies a plate with a golden, crumbed, rough-edged cutlet and, in the middle of it, a very small bun.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The plate has just been set down; the server's hand lets go of it. The guest looks at the left end, then at the right end, and says oh; both farmers have turned to see. The guest takes hold of the bun, lifts the whole thing aside and starts where it starts, at the tip: nibble by nibble up to the bun, then the other side the same. The farmers, one after the other, go back to their window. At last the meat is as wide as the bun, and the guest beams at a sandwich like any other; the farmers look round again. A few bites and it is gone.

How the loop closes. While the guest finishes, the next plate slides in from the right and pushes the empty one, crumbs and all, out at the left. It comes to rest where the first one lay. Nothing appears or vanishes in view.

The face. The window fills the upper half and its glass is one plain blue for clock and date, with the light text pair; nothing changes at x 10-54 above row 28. The farmers sit in the side columns, one bulb hangs at the right, the guest sits lower. The tale is the same in both versions.

Facts. The state's pork producers' association has held a contest for the best breaded pork tenderloin since 2003; the sandwich must be hand-breaded or hand-battered and on the regular menu, and judges visit the restaurants. Its own recipe pounds the meat to about three eighths of an inch. An encyclopedia names Iowa among the states where the sandwich is most popular and says the meat overhangs the bun considerably; recipe pages say two to three times the bun, 6 to 12 inches across. An atmospheric optics site describes fern frost: it grows on a single pane with cold air outside and moist air inside, and starts at scratches, dust and edges. Worked out with the usual short formulas, the sun rises in the middle of Iowa on 11 February at about 7:17 and civil twilight begins at about 6:48: the sky is that of the time between.

Sizes. The cutlet is 41 px wide and the bun 13, a ratio of 3.2. The guest's head is 11 px wide with the hair, the farmers' 8 or 9, as they sit farther back. With a bun of 0.11 m the cutlet would be 0.35 m, a little more than the widest one read about.

Where it departs from them. The food is about one and a half times too large for the guest's head, partly because it lies nearer to us. That the edges are eaten first is a joke of this design, not a custom found in a source. A real one would take longer than ten seconds. Frost this thick needs a colder night than an average one in February.

Set here for the series: the ramps ia_formica, ia_beadboard, ia_frostfern, ia_bunglaze; the light text pair on ia_bluehour; `ferns` with `FERNS`, `window`, `bulbs`, `lamplight`, `counter`, `sandwich`, `plate`, `guest`, `arm`, `farmer`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'tenderloin-cafe'
FRAMES, SPEED = 48, 200
META = {"title": "Bigger than the Bun", "category": "creative",
        "description": "A breaded pork tenderloin three times as wide as its bun slides along the counter of a small-town Iowa cafe, and the farmers turn round on their stools. Where do you bite? At the edges, left and right, until it fits. Then the next plate comes. "
                       "#iowa #food #pixelart"}
# the series' text pairs: dark for clear mornings, pale and pink skies; light for dusk, moonrise, night and lamplight
TEXT = ('#0A1844', '#4A0C28')
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'ia_corngold': pk.make_ramp(['#3A1E2E', '#784426', '#B67A24', '#E2AA34', '#F8D670', '#FFF4C4']),
    'ia_crumb': pk.make_ramp(['#3E1E18', '#864A1E', '#C48430', '#E6AE50', '#F6D48C', '#FFF2CE']),
    'ia_formica': pk.make_ramp(['#2E4254', '#56707E', '#8AA4A6', '#B6C8C0', '#DDE4D4', '#FBF8E8']),
    'ia_beadboard': pk.make_ramp(['#12283A', '#1F4A56', '#3A7478', '#6CA29A', '#A9CCB8', '#E6F0DA']),
    'ia_frostfern': pk.make_ramp(['#28407C', '#4C70AC', '#86A8D2', '#B8D2E6', '#E0ECF0', '#FFFFFF']),
    'ia_bunglaze': pk.make_ramp(['#3A1420', '#7A2E1C', '#B85A24', '#DE8A3C', '#F6BC74', '#FFE9C0']),
    # ---- from Wisconsin (wi_*) and through it from earlier series, unchanged
    'ia_varnish': pk.make_ramp(['#2E1626', '#6A3226', '#AE622C', '#DC9640', '#F6CC7C', '#FFF2CC']),
    'ia_barnred': pk.make_ramp(['#2C0E24', '#641A2C', '#A82A30', '#D84C40', '#F28E74', '#FCD2BC']),
    'ia_dough': pk.make_ramp(['#80664E', '#B09272', '#D8BE98', '#EEDCBC', '#FAF0DA', '#FFFCF2']),
    'ia_bluehour': pk.make_ramp(['#0E1C4E', '#1C3678', '#325E9E', '#6490B4', '#AEC0B8', '#F6DCA8']),
    'ia_trim': pk.make_ramp(['#444A6E', '#7C82A0', '#B0B2BE', '#D8D4CC', '#F2EAD8', '#FFFAEC']),
    'ia_iron': pk.make_ramp(['#1C1626', '#3C2A34', '#6A4238', '#9E6444', '#D09468', '#F6D2A2']),
    'ia_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'ia_lamp': pk.make_ramp(['#44243C', '#8C4838', '#D48436', '#F8BA54', '#FFE092', '#FFF9DE']),
    'ia_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
    'ia_paint_blue': pk.make_ramp(['#121C4A', '#20407C', '#3A6CAE', '#6C9CC8', '#AACADC', '#ECF2E8']),
    'ia_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'ia_greens': pk.make_ramp(['#0C2428', '#1A4A30', '#388040', '#74B050', '#BCD880', '#F0F8CC']),
    'ia_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'ia_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'ia_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'ia_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'ia_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'ia_copper': pk.make_ramp(['#2A1420', '#64281E', '#A44C28', '#D67C40', '#F4B478', '#FFECCC']),
    'ia_drift': pk.make_ramp(['#4A5C90', '#7288B4', '#A2B4D0', '#CED6E0', '#F0EAE0', '#FFF9EA']),
})
# drawn in quarter steps
FINE = ('ia_frostfern', 'ia_bluehour', 'ia_drift',)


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
# sill: the ledge under the window; back: the counter's far edge; head: the guest's top row; plate: middle row of the plate; meat: row of the meat as it lies there; sit: top row of the farmers' heads; hor: the horizon outside
PLAN = {
    True: dict(sill=28, back=43, head=15, plate=54, meat=51, sit=10, hor=22, post=7,
               sky=[(0, 1.4), (8, 2.6), (15, 4.6), (21, 8.0)]),
    False: dict(sill=35, back=48, head=28, plate=58, meat=55, sit=17, hor=32, post=8,
                sky=[(0, 2.4), (12, 3.0), (25, 3.8), (28, 6.0), (31, 8.8)]),
}
CX = 32                                                                       # the guest's middle column
SKY, FROST = 'ia_bluehour', 'ia_frostfern'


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


# ---- the window and what stands under it
# frost: fern leaves that lie on the thin ice at the sill and lean toward the middle. s spine, b barbs
FROND = ['...b...b..',
         '...b.b.bss',
         '.b.b.bss..',
         '.b.bssbbbb',
         '.b.ss.....',
         '.bssbbbbbb',
         '.bs.......',
         '.s........']
SPRIG = ['..b.b..',
         '..b.bss',
         'b.bss..',
         'b.sbbbb',
         'bss....',
         'bs.....']
# which, left column, top row, mirrored
FERNS = {True: [(SPRIG, 13, 23, False), (FROND, 17, 23, False), (SPRIG, 24, 26, False), (SPRIG, 37, 25, True), (FROND, 42, 22, True), (SPRIG, 48, 25, True)],
         False: [(FROND, 9, 27, False), (SPRIG, 16, 29, False), (SPRIG, 22, 31, False), (SPRIG, 38, 30, True), (FROND, 42, 28, True), (SPRIG, 47, 27, True)]}


def ferns(T, art, glass):
    """The fronds, close in tone to the ice they lie on, fainter toward the tip."""
    for rows, x, y, flip in FERNS[art]:
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch != '.':
                    tip = 1 - j / len(rows)
                    T.put(glass & (XX == x + i) & (YY == y + j), FROST, whole((6.0 if ch == 's' else 4.4) - .8 * tip))


def window(T, art):
    P = PLAN[art]
    H, S = P['hor'], P['sill']
    T.put(YY < 64, SKY, whole(sky_steps(P['sky'], YY), 4))
    # snow outside, blue before the sun is on it, and a line of bare woods along a creek
    far = H - 1.4 * np.sin(XX / 11.0 + 1.0)
    wood = far - (1.2 if art else .2) - (1.6 if art else 1.0) * np.clip(np.sin((XX - 14) / 5.0), 0, 1) - .8 * vn(XX / 2.0, 0 * XX, 1.0, 7)
    T.put((YY >= np.round(wood)) & (YY < np.round(far)) & (XX > 8) & (XX < 58), SKY, 5.0)
    T.put(YY >= np.round(far), 'ia_drift', whole(2.6 - .15 * (YY - H), 2))
    T.put((YY >= np.round(far)) & (YY < np.round(far) + 1), 'ia_drift', 5.0)
    glass = (YY < S - 1)
    if art:
        glass &= (XX > 3) & (XX < 60) & (YY > 1)
    # thin ice: soft in the upper corners and down the sides, a closed layer with an uneven edge at the sill, plumes on it
    x0, x1, y0 = (4, 59, 2) if art else (0, 63, 0)
    side = np.minimum(XX - x0, x1 - XX)
    corner = 1 - np.hypot(side / (8.0 if art else 9.0), (YY - y0) / (8.5 if art else 10.5))
    haze = np.maximum(corner * 1.25, .55 - side / 3.2) + .62 * (vn(XX / 1.7, YY / 1.7, 1.0, 21) - .5)
    if not art:
        haze = haze * ((XX < 9) | (XX > 54))
    icy = haze > .12
    icy &= shifted(icy, 1, 0) | shifted(icy, -1, 0) | shifted(icy, 0, 1) | shifted(icy, 0, -1)          # no loose specks
    T.put(glass & icy, FROST, whole(1.2 + 3.6 * np.clip(haze, 0, 1)))
    mid = np.minimum(np.abs(XX - 31.5), 24) / 24.0
    low = S - 1 - np.round(3 + 2.2 * mid ** 1.5 + 2.2 * (vn(XX / 3.1, 0 * XX, 1.0, 33) - .5))
    T.put(glass & (YY >= low), FROST, whole(2.9 + 1.5 * np.clip((YY - low) / 4.0, 0, 1) + .8 * (vn(XX / 1.6, YY / 1.6, 1.0, 12) - .5)))
    ferns(T, art, glass)
    # frame and ledge; one wide pane without bars
    wood_ = 'ia_varnish'
    if art:
        fr = (YY < S + 1) & ~glass
        T.put(fr, wood_, 3.5)
        T.put((XX == 3) & (YY > 1) & (YY < S - 1) | (YY == 1) & (XX > 2) & (XX < 61), wood_, 3.0)
        T.put((XX == 60) & (YY > 1) & (YY < S - 1), wood_, 6.0)
    T.put(box(0, S - 1, 63, S - 1), wood_, 6.8)
    T.put(box(0, S, 63, S), wood_, 5.0)
    T.put(box(0, S + 1, 63, S + 1), wood_, 2.6)
    # painted boards below it
    B = P['back']
    T.put(box(0, S + 2, 63, B - 1), 'ia_beadboard', 4.7)
    T.lift(box(0, S + 2, 63, B - 1) & (np.mod(XX, 4) == 1), -.8)
    T.lift(box(0, S + 2, 63, S + 2), -1.2)


BULBS = {True: [(15, 6), (29, 3), (46, 8)], False: [(59, 6)]}


def bulbs(T, art):
    for x, y in BULBS[art]:
        T.put(box(x, 0, x, y - 2), 'ia_iron', 1.0)
        T.put(box(x, y - 2, x + 1, y - 1), 'ia_copper', 4.0)
        T.put(box(x - 1, y, x + 2, y + 2) | box(x, y + 3, x + 1, y + 3), 'ia_lamp', 8.4)
        T.put(box(x, y, x + 1, y + 1), 'ia_lamp', 9.8)


def lamplight(im, art):
    """The bulbs' warm glow on the glass and on what is near."""
    for x, y in BULBS[art]:
        d = np.hypot(XX - x - .5, YY - y - 1.5)
        k = .42 * np.clip(1 - d / (9.0 if art else 5.4), 0, 1) ** (1.6 if art else 1.1) * (d > 2.4)
        if not art:
            k = k * (XX > 54)                                                   # none of it behind the clock and the date
        im += (np.array([255, 196, 104.]) - im) * k[..., None]
    P = PLAN[art]                                                               # and a warm sheen on the counter
    k = .14 * np.exp(-((XX - 31.5) / 24.0) ** 2) * np.clip((YY - P['back'] - 1) / 3.0, 0, 1)
    im += (np.array([255, 206, 134.]) - im) * k[..., None]


# ---- the counter
def counter(T, art):
    B = PLAN[art]['back']
    T.put(YY >= B, 'ia_formica', whole(3.4 + .4 * np.exp(-((XX - 32) / 26.0) ** 2) - .02 * (YY - B), 2))
    grain = vn(XX / 1.7, YY / 1.0, 1.0, 5)
    T.lift((YY > B + 1) & (grain > .83), -.5)
    T.put(box(0, B, 63, B), 'ia_steel', 7.6)
    T.put(box(0, B + 1, 63, B + 1), 'ia_steel', 4.6)
    if art:
        T.put(box(0, 62, 63, 62), 'ia_steel', 8.0)
        T.put(box(0, 63, 63, 63), 'ia_steel', 4.0)


# ---- the food. Counted from the middle of the bun and the row of the meat
UP = dict(zip(range(-20, 21), [1, 0, -1, -1, -2, -2, -3, -2, -2, -3, -3] + [-3] * 19 + [-3, -3, -2, -2, -3, -2, -2, -1, -1, 0, 1]))
LOW = dict(zip(range(-20, 21), [2, 3, 3, 3, 3, 2, 2, 2, 3, 3] + [2] * 21 + [2, 2, 3, 3, 3, 2, 2, 3, 3, 2]))
BUN = ['...HHHhhbb...',
       '.hHHhhhhhhbb.',
       'hhHhhhhhhhbbb',
       'hhhhhhhhhbbbd',
       'bhhhhhhhbbbdd',
       'GgGGGgGGgGGgG',
       '.G..Gg...GG..']
FOOT = ['wwwwwwwwwwwwv',
        'bhhhhhhhhhbbd',
        '.bbbbbbbbbdd.']
BREAD = dict(H=('ia_bunglaze', 8.4), h=('ia_bunglaze', 6.0), b=('ia_bunglaze', 4.8), d=('ia_bunglaze', 3.4), g=('ia_greens', 4.4), G=('ia_greens', 6.0), w=('ia_dough', 6.4), v=('ia_dough', 4.0))
SEEDS = [(-3, -6), (1, -7), (-5, -5), (-1, -5), (3, -5)]


def sandwich(T, cx, my, left=20, right=20, cut=None):
    """The tenderloin in its bun. left, right: how far the meat still reaches from the middle; a bitten end is hollow, a light tan. cut: the column up to which bun and meat are eaten."""
    kept = T.copy()
    u, r = np.round(XX - cx), YY - my
    T.sprite(FOOT, cx - 6, my + 5, BREAD)
    on = np.zeros((N, N), bool)
    for x in range(-left, right + 1):
        on |= (u == x) & (r >= UP.get(x, -2)) & (r <= LOW.get(x, 2))
    for end, s in ((left, -1), (right, 1)):                                    # the hollow of the last bite
        if end < 20:
            on &= ~(np.hypot(u - s * (end + 1.2), r - .2) < 2.3)
    crumb = vn(u / 1.35 + 40, r / 1.15 + 40, 1.0, 17)
    top, low, a, b = edges(on)
    T.put(on, 'ia_crumb', whole(4.1 + 2.8 * crumb - .25 * r, 2))
    T.lift(top, .8)
    T.put(on & shifted(low, 0, -1), 'ia_crumb', whole(3.4 + 1.6 * crumb, 2))       # its front edge, a finger thick
    T.put(low, 'ia_crumb', 2.8)
    for end, s, side in ((left, -1, a), (right, 1, b)):
        if end < 20:
            T.put(side & (np.sign(u) == s) & ~low, 'ia_crumb', 6.6)
    T.sprite(BUN, cx - 6, my - 1, BREAD)
    for x, y in SEEDS:
        T.dot(cx + x, my + y, 'ia_dough', 8.4)
    if cut is not None:
        gone = (u < cut) | (np.hypot(u - cut + 1, r + 4) < 2.6) | (np.hypot(u - cut + 1, r - 1) < 2.6)
        for i, n in enumerate(kept.names):
            T.index(n)
        T.step[gone] = kept.step[gone]
        for i, n in enumerate(kept.names):
            T.name[gone & (kept.name == i)] = T.index(n)


def plate(T, cx, cy, shade=True):
    e = lambda a, b, dy=0: np.hypot((XX - cx) / a, (YY - cy - dy) / b)
    if shade:
        T.lift((e(24.6, 5.4, 1.2) <= 1) & T.isa('ia_formica'), -1.6)
    T.put(e(24.4, 5.3) <= 1, 'ia_trim', 5.8)
    ring = (e(24.4, 5.3) <= 1) & (e(22.6, 4.3) > 1)
    T.put(ring, 'ia_paint_blue', 6.6)
    T.put(e(18.5, 3.1, .4) <= 1, 'ia_trim', 5.2)


# ---- people. s skin, S its shade, n nose, e eye, h hair, H its light
def skin(v):
    return dict(s=('ia_skin', v), l=('ia_skin', v + .5), S=('ia_skin', v - .8), n=('ia_skin', v + 1.0), m=('ia_skin', max(v - 3.0, .3)), c=('ia_skin', v - 1.0), d=('ia_skin', v - 1.6), e=('ia_hair', 0))


GUEST = dict(skin(3.7), h=('ia_hair', .9), H=('ia_hair', 2.6), g=('ia_paint_yellow', 6.4), G=('ia_paint_yellow', 5.2))
CROWN = ['...hhHhh...',
         '..hhHhhhh..',
         '.hhhhhhhhh.',
         'hhhhhhhhhhh',
         'hggggggGGGh',
         'hsssssssssh',
         'hsssssssssh',
         'hsssssssssh',
         '.sssssssss.',
         '.sssssssss.',
         '.sssssssss.',
         '..sssssss..',
         '...sssss...']


def guest(T, art, dy, eyes, mouth):
    """The one it is for, from the front. eyes: (column, row) of the look, or 'shut'; mouth: flat, oh, open, chew, chew2, beam."""
    P = PLAN[art]
    x0, y0 = CX - 5, P['head'] + dy
    B = P['back']
    # body
    c = CX + .5
    nk = y0 + 13
    body = poly([(c - 12.5, B), (c - 11.6, nk + 4.5), (c - 8, nk + 1.4), (c - 2.5, nk), (c + 2.5, nk), (c + 8, nk + 1.4), (c + 11.6, nk + 4.5), (c + 12.5, B)])
    T.put(body, 'ia_cloth_plum', 5.0)
    up, _, a, b = edges(body)
    T.lift(up | a, .9)
    T.lift(b, -.9)
    T.put(box(CX - 2, nk - 1, CX + 2, nk), 'ia_skin', 2.9)
    T.put(box(CX - 3, nk + 1, CX + 3, nk + 1) | box(CX - 4, nk, CX - 3, nk) | box(CX + 3, nk, CX + 4, nk), 'ia_cloth_plum', 7.0)
    T.sprite(CROWN, x0, y0 + 12, GUEST)
    d = lambda x, y, k: T.dot(x0 + x, y0 + y, *GUEST[k])
    # face
    if eyes == 'shut':
        for x in (3, 7):
            d(x, 7, 'd')
    else:
        ex, ey = eyes
        for x in (3, 7):
            d(x + ex, 7 + ey, 'e')
            d(x + ex, (4.6 if mouth == 'oh' else 5) + 0, 'd') if mouth == 'oh' else None
    d(5, 8, 'n')
    if mouth == 'flat':
        for x in (4, 5, 6):
            d(x, 10, 'd')
    elif mouth == 'oh':
        for x in (5, 6):
            d(x, 10, 'm')
    elif mouth == 'open':
        for x in (4, 5, 6):
            d(x, 10, 'm')
    elif mouth in ('chew', 'chew2'):
        for y in (8, 9):
            d(0, y + (mouth == 'chew2'), 's'), d(10, y + (mouth == 'chew2'), 's')
        for x in ((4, 5) if mouth == 'chew' else (5, 6)):
            d(x, 10, 'd')
    elif mouth == 'beam':
        for x in (3, 7):
            d(x, 9, 'c')
        for x in (4, 5, 6):
            d(x, 10, 'd')


def rest(T, c, nk, B, s):
    """An arm at ease, its hand flat on the counter's edge."""
    arm(T, (c + s * 10, nk + 5), (c + s * 14, B - 3) if B > nk + 9 else (c + s * 12, B - 1), (c + s * 13, B), 5.2, s)
    T.put(box(c + s * 12 - 2, B + 1, c + s * 12 + 2, B + 2), 'ia_skin', 4.2)


def fist(T, x, y, s):
    """A hand at the bun's side, the fingers in front; s: 1 the hand on our left, -1 the one on our right."""
    on = box(min(x, x + 3 * s), y - 1, max(x, x + 3 * s), y + 2) & ~((XX == x + 3 * s) & (YY == y + 2))
    T.put(on, 'ia_skin', 4.4)
    T.put(on & (YY == y + 1) & ((XX - x) * s > 0), 'ia_skin', 3.6)
    T.put(on & (YY == y - 1), 'ia_skin', 5.0)


def arm(T, sh, el, wr, v, s):
    """A sleeve from the shoulder over the elbow to the wrist, and its cuff; s: -1 the arm on our left, 1 the one on our right."""
    on = thick(sh, el, 2.4, 2.1) | thick(el, wr, 2.1, 1.6)
    T.put(on, 'ia_cloth_plum', v)
    up, low, a, b = edges(on)
    T.lift(up, .8)
    T.lift((low | (b if s < 0 else a)) & ~up, -1.0)
    d = np.array(wr, float) - np.array(el, float)
    d /= max(1e-6, np.hypot(*d))
    T.put(thick(np.array(wr) + d * .2, np.array(wr) + d * .9, 1.7, 1.7), 'ia_cloth_plum', 7.0)


# ---- the farmers on their stools, seen from behind, heads turned round to us
LOOK = ['...hhhh..',
        '..hhhhhh.',
        '.hhhhhhhh',
        '.lshhhhhh',
        '..lssshhh',
        '..lesshhh',
        '.nssssShh',
        '..lsssSh.',
        '..ccsss..',
        '...sss...',
        '....SSS..']
CAP = ['...uUuu..',
       '..uUuuuuv',
       '..uuuuuuv',
       'vvvbbbbbb',
       '..lssshhh',
       '..lesshhh',
       '.nssssShh',
       '..lsssSh.',
       '..ccsss..',
       '...sss...',
       '....SSS..']
AWAY = ['...hhhh..',
        '..hhHhhh.',
        '.hhHhhhhh',
        '.hHhhhkhh',
        '.hhhhhkhh',
        '.hhkhhkhh',
        '.shkhhkhs',
        '..hkhkkh.',
        '..skkkks.',
        '...ssss..',
        '...SSS...']
CAWAY = ['...uuUu..',
         '..uuuuUu.',
         '.uuuuuuUu',
         '.bbbbbbbb',
         '.hhhhhhhh',
         '.hhhhhhhh',
         '.shhhhhhs',
         '..hhhhhh.',
         '..shhhhs.',
         '...ssss..',
         '...SSS...']
ONE = dict(skin(7.4), h=('ia_hair', 9.2), H=('ia_hair', 10), k=('ia_hair', 8.2))
TWO = dict(skin(5.8), h=('ia_hair', 1.0), u=('ia_corngold', 5.4), U=('ia_corngold', 7.0), v=('ia_corngold', 3.4), b=('ia_corngold', 3.8))


def farmer(T, art, who, way):
    """who 0: at the left, silver hair, periwinkle jumper; 1: at the right, mustard cap, pear green jacket. way: look (over the shoulder at the plate), away (at the window)."""
    P = PLAN[art]
    y = P['sit']
    x = (0, 55)[who] if not art else (2, 53)[who]
    c = x + 4.5
    ink = (ONE, TWO)[who]
    coat, v = (('ia_paint_blue', 5.0), ('ia_greens', 5.2))[who]
    seat = y + 21
    # stool: one post with a foot ring, a round seat
    T.put(box(c - 1, seat + 2, c, 63), 'ia_steel', 5.0)
    T.put(box(c - 1, seat + 2, c - 1, 63), 'ia_steel', 8.0)
    for s in (-1, 1):                                                          # legs hang in front of it, toward the window
        q = c - .5 + s * 3.5
        T.put(box(q - 1, seat + 1, q + 1, seat + 6), 'ia_denim', 2.8 if s < 0 else 2.2)
        T.put(box(q - 1, seat + 7, q + 1, seat + 8), 'ia_iron', 2.2)
    d = np.abs(XX - c + .5)
    T.put((d <= 6) & (YY == seat) | (d <= 5) & (YY == seat + 1) | (d <= 3) & (YY == seat + 2), 'ia_barnred', 3.4)
    T.put((d <= 5) & (YY == seat), 'ia_barnred', 5.2)
    body = poly([(c - 4.8, seat), (c - 5.6, y + 13.4), (c - 3.6, y + 10.8), (c + 3.6, y + 10.8), (c + 5.6, y + 13.4), (c + 4.8, seat)])
    T.put(body, coat, v)
    up, low, a, b = edges(body)
    T.lift(up | a, .9)
    T.lift(b | low, -1.0)
    for s in (-1, 1):
        T.lift(body & (XX == np.floor(c + s * 3.4)) & (YY > y + 14), -.9)
    T.put(box(c - 3, y + 10, c + 2, y + 11), coat, v - 1.6)
    rows = {(0, 'look'): LOOK, (0, 'away'): AWAY, (1, 'look'): CAP, (1, 'away'): CAWAY}[who, way]
    T.sprite(rows, x, y + 10, ink, flip=(who == 0))


# ---- the tale by pose
# the food, for each version: columns from the guest's middle, row of the meat, how far it reaches left and right, how much of all is eaten
FOOD = {
    True: {0: (0, 51, 20, 20, None), 4: (3, 47, 20, 20, None), 5: (7, 43, 20, 20, None), 6: (12, 38, 20, 20, None), 7: (16, 34, 20, 20, None), 8: (20, 31, 20, 20, None), 9: (20, 31, 16, 20, None), 10: (16, 31, 16, 20, None), 11: (16, 31, 11, 20, None), 12: (11, 31, 11, 20, None), 13: (11, 31, 7, 20, None),
           14: (4, 39, 7, 20, None), 15: (-4, 40, 7, 20, None), 16: (-12, 36, 7, 20, None), 17: (-20, 31, 7, 20, None), 18: (-20, 31, 7, 13, None), 19: (-13, 31, 7, 13, None), 20: (-13, 31, 7, 7, None), 21: (-6, 36, 7, 7, None), 22: (0, 40, 7, 7, None), 26: (8, 31, 7, 7, None), 27: (6, 31, 7, 7, 0), 28: (1, 31, 7, 7, 0), 29: None},
    False: {0: (0, 55, 20, 20, None), 4: (3, 51, 20, 20, None), 5: (7, 48, 20, 20, None), 6: (12, 45, 20, 20, None), 7: (16, 42, 20, 20, None), 8: (20, 39, 20, 20, None), 9: (20, 39, 16, 20, None), 10: (16, 39, 16, 20, None), 11: (16, 39, 11, 20, None), 12: (11, 39, 11, 20, None), 13: (11, 39, 7, 20, None),
            14: (1, 45, 7, 20, None), 15: (-3, 45, 7, 20, None), 16: (-10, 45, 7, 20, None), 17: (-20, 39, 7, 20, None), 18: (-20, 39, 7, 13, None), 19: (-13, 39, 7, 13, None), 20: (-13, 39, 7, 7, None), 21: (-6, 46, 7, 7, None), 22: (0, 51, 7, 7, None), 26: (8, 39, 7, 7, None), 27: (6, 39, 7, 7, 0), 28: (1, 39, 7, 7, 0), 29: None},
}
HELD = 3                                                                      # from this pose the hands are on the bun
# the guest: how far bent down (rows, art; a third of it on the face), the look, the mouth
LOOKS = {0: (0, (0, 1), 'oh'), 1: (2, (-1, 1), 'oh'), 2: (4, (1, 1), 'oh'), 3: (6, (0, 1), 'flat'), 6: (6, (1, 1), 'flat'), 8: (6, (1, 1), 'open'), 9: (6, (0, 0), 'chew'), 10: (6, (1, 1), 'open'), 11: (6, (0, 0), 'chew2'), 12: (6, (1, 1), 'open'),
         13: (6, (0, 0), 'chew'), 14: (6, (0, 0), 'chew2'), 15: (6, (-1, 1), 'flat'), 17: (6, (-1, 1), 'open'), 18: (6, (0, 0), 'chew'), 19: (6, (-1, 1), 'open'), 20: (6, (0, 0), 'chew2'), 21: (5, (0, 1), 'flat'), 22: (3, (0, 1), 'flat'), 23: (3, 'shut', 'beam'),
         26: (6, (0, 1), 'open'), 27: (5, 'shut', 'chew'), 28: (5, (0, 1), 'open'), 29: (3, 'shut', 'chew2'), 30: (1, 'shut', 'chew'), 31: (0, (1, 1), 'flat')}
# columns of the plate in use and of the one that comes
OLD = {0: 32, 28: 25, 29: 16, 30: 5, 31: -9}
NEW = {0: 99, 26: 82, 27: 74, 28: 66, 29: 57, 30: 48, 31: 40}
SEEN = [{0: 'look', 12: 'away', 20: 'look'}, {0: 'look', 15: 'away', 24: 'look'}]
SERVES = {0: 57, 1: 57}                                                       # its left column
CRUMBS = [(9, 41, -1), (11, 37, 1), (13, 35, -1), (18, 24, 0), (18, 28, 1), (20, 22, 2), (27, 33, 1)]          # fallen on the plate: from which pose, column, row from its middle


def still(art):
    if art not in _STILL:
        T = Tones()
        window(T, art)
        bulbs(T, art)
        _STILL[art] = T
    return _STILL[art].copy()


_STILL = {}


def scene(p, art):
    p %= BEATS
    P = PLAN[art]
    B = P['back']
    T = still(art)
    for who in (0, 1):
        farmer(T, art, who, at_pose(SEEN[who], p))
    dy, eyes, mouth = at_pose(LOOKS, p)
    dy = dy if art else round(dy / 3)
    guest(T, art, dy, eyes, mouth)
    counter(T, art)
    c = CX
    nk = P['head'] + dy + 13
    old, new = at_pose(OLD, p), at_pose(NEW, p)
    if old > -30:
        plate(T, old, P['plate'])
        for q, x, y in CRUMBS:
            if p >= q:
                T.dot(old + x - 32, P['plate'] + y, 'ia_crumb', 5.0)
    food = at_pose(FOOD[art], p)
    if food is None or p < HELD:
        if food:
            sandwich(T, c, P['meat'])
        for s in (-1, 1):
            rest(T, c, nk, B, s)
    else:
        x, y, left, right, cut = food
        fx, fy = c + x, y
        for s in (-1, 1):
            if cut is not None and s < 0:                                      # the last piece takes one hand
                rest(T, c, nk, B, s)
                continue
            sh, wr = (c + s * 10, nk + 5), (fx + s * 9, fy + 2)
            el = ((sh[0] + wr[0]) / 2 + s * 3, min(max(sh[1], wr[1]) + 4, max(B - 1, wr[1])))
            arm(T, sh, el, wr, 5.2, s)
        sandwich(T, fx, fy, left, right, cut)
        for s in (-1, 1):
            if cut is None or s > 0:
                fist(T, fx + s * 8, fy + 1, -s)
    if new < 90:                                                                # the next one, nearer to us than the resting hands
        plate(T, new, P['plate'])
        sandwich(T, new, P['meat'])
    if p in SERVES:                                                            # the hand that pushed it along
        x = SERVES[p]
        T.put(box(x + 3, P['plate'] - 2, 63, P['plate'] + 2), 'ia_cloth_red', 5.6)
        T.put(box(x + 3, P['plate'] - 2, x + 4, P['plate'] + 2), 'ia_paint_cream', 7.6)
        T.put(box(x, P['plate'] - 1, x + 2, P['plate'] + 1), 'ia_skin', 5.6)
        T.put(box(x - 1, P['plate'] - 1, x - 1, P['plate']), 'ia_skin', 5.6)
        T.put(box(x, P['plate'] - 2, x + 1, P['plate'] - 2), 'ia_skin', 6.0)
        T.put(box(x, P['plate'] + 1, x + 2, P['plate'] + 1), 'ia_skin', 4.6)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'tenderloin cafe')


if __name__ == '__main__':
    skies = {'window': [(y, pk.shade(SKY, s)) for y, s in PLAN[False]['sky'] if y < 26]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
