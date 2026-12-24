"""farm-auction: an auctioneer on a hay wagon sells an old armchair in a snowy farmyard, and the dog in the front row scratches its ear at the wrong moment; Iowa, for 8 February 2028, on a 64x64 LED panel.

The picture. A hay wagon is the stage. On its hay-strewn deck stand an auctioneer in a berry red coat, mouth open and hands never still, and the thing for sale, a sea green armchair with one gold patch. We stand behind the front row: a blue coat at the left, a green coat at the right, and between them, up on a bale like any other buyer, a brown and white dog. More people look on from the yard, in front of a red barn with snow on its roof. The sun is low at the left; it lies in cream strips on the snow, and everything else is mauve shade. Breath stands in the air.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The blue coat lifts an open mitten: a bid, and the auctioneer's glove goes out to it. The green coat lifts one, and gets the other glove. The auctioneer asks round, both hands open. In that silence the dog scratches its ear, and there is a paw in the air: sold! The row turns to look. The dog looks up too, jumps on to the wagon, sits down in its armchair and shuts its eyes, and the auctioneer, at a loss, scratches an ear as well.

How the loop closes. The blue coat pats the empty bale, the dog hops down again and takes its place in the row, and there stands the armchair, for sale once more; the hand that patted the bale goes up for the first bid. Nothing leaves the picture and nothing is changed behind anybody's back.

The face. The wagon stands lower and the auctioneer at its right end, clear of the clock, with every gesture below row 28; clock and date stand on plain winter sky in the dark text pair, and nothing changes at x 10-54 above row 28. The tale is the same in both versions, but there the hand at the auctioneer's ear and the glove for the green coat fall outside the panel, and only the top of the bale shows.

Facts. A maker of flat hay wagons gives lengths of 18 and 22 feet and a deck 37 inches above the ground. The state's public television keeps a photograph of a farm sale at Alexander, Iowa, in 1916, with a large crowd and the implements standing in the snow. An encyclopedia's article on the auction chant describes the filler words between the numbers that keep up its rhythm. That bids are made by a lifted hand, and that household goods are sold from hay wagons, is general knowledge.

Sizes. 13 px to the metre on the wagon: the auctioneer is 25 rows with the cap, the deck 0.94 m or 13 rows above the ground (10 on the face, where the row in front needs the room), the armchair 13 rows. The wagon runs out of the picture at the right; its 5.5 m would be 72 px. The front row stands nearer, 17 px to the metre, cut off by the lower edge. The dog is 14 rows sitting, 0.8 m, a third larger than a farm collie.

Where it departs from them. Heads and dog are larger than life. A real wagon stands on four wheels; two are seen, the far pair being hidden in the shade behind the near one. A real sale would have a clerk, numbered cards and a great deal of machinery; here there are no cards, no lettering and no makers' marks.

Set here for the series: the ramp ia_creamsky with the dark text pair; `yard` with `SUNNY`, `barn`, `bale`, `wheel`, `wagon`, `chair`, `head` with `FRONT`, `LEFT` and `BACK`, `sleeve`, `auctioneer` with `ARMS`, `bidder`, `group`, `dog` with `DOG` and `THRONE`, `breath`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'farm-auction'
FRAMES, SPEED = 48, 200
META = {"title": "Farm Auction", "category": "creative",
        "description": "An auctioneer on a hay wagon chants to a row of caps and thick coats in a snowy Iowa farmyard, and an old armchair is for sale. One mitten goes up, then another. Then the dog in the front row scratches its ear: sold! "
                       "#iowa #winter #pixelart"}
# the series' text pairs: dark for clear mornings, pale and pink skies; light for dusk, moonrise, night and lamplight
TEXT = ('#0A1844', '#4A0C28')
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'ia_creamsnow': pk.make_ramp(['#3E3A6C', '#6E6496', '#A494B4', '#D6C0BE', '#F4E2C6', '#FFF8E6']),
    'ia_silo': pk.make_ramp(['#12162E', '#2A3052', '#4C5378', '#7E819C', '#B8B4B8', '#F4E4C6']),
    'ia_corngold': pk.make_ramp(['#3A1E2E', '#784426', '#B67A24', '#E2AA34', '#F8D670', '#FFF4C4']),
    'ia_loess': pk.make_ramp(['#382A48', '#6C5054', '#A47E56', '#D0A866', '#ECD098', '#FCF0D0']),
    'ia_creamsky': pk.make_ramp(['#6C7CB0', '#98A2C6', '#C2B8CC', '#E6CEC0', '#F8E4C0', '#FFF5DA']),
    # ---- from Wisconsin (wi_*) and through it from earlier series, unchanged
    'ia_barnred': pk.make_ramp(['#2C0E24', '#641A2C', '#A82A30', '#D84C40', '#F28E74', '#FCD2BC']),
    'ia_cranberry': pk.make_ramp(['#1E0A1E', '#4A1230', '#821C3C', '#BE3448', '#E87A78', '#FCD0C4']),
    'ia_lakeblue': pk.make_ramp(['#0A1C4A', '#123A78', '#1E60A6', '#4A92CA', '#98C6E2', '#E4F2F4']),
    'ia_violetshade': pk.make_ramp(['#1E1A40', '#383264', '#5A5088', '#8274A8', '#B0A0C4', '#DED2DE']),
    'ia_iron': pk.make_ramp(['#1C1626', '#3C2A34', '#6A4238', '#9E6444', '#D09468', '#F6D2A2']),
    'ia_darkwood': pk.make_ramp(['#1A1426', '#3A2A32', '#66483C', '#967050', '#C8A074', '#F0D6A8']),
    'ia_paint_blue': pk.make_ramp(['#121C4A', '#20407C', '#3A6CAE', '#6C9CC8', '#AACADC', '#ECF2E8']),
    'ia_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'ia_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'ia_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'ia_wool': pk.make_ramp(['#2E2A3E', '#5A5058', '#8E7E74', '#BEAC94', '#E4D6BC', '#FCF6E4']),
    'ia_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'ia_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'ia_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'ia_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'ia_cloth_rust': pk.make_ramp(['#30162E', '#6A2C32', '#A84E32', '#D67C48', '#F4B07C', '#FFE2BE']),
    'ia_fox': pk.make_ramp(['#2A1420', '#6A2A1E', '#B4501E', '#E4823A', '#F8BE80', '#FFF0D8']),
})
# drawn in quarter steps
FINE = ('ia_creamsnow', 'ia_creamsky', 'ia_lakeblue',)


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
# hor: the row where the yard ends; deck: the row the auctioneer's boots stand on; end: the wagon's left end; ground: where its wheels stand; wheel: middle columns; man, chair: left columns;
# near: the top rows of the two bidders' heads and their left columns; dog: left column and foot row on its bale; far: the group in the yard, (left column, foot row, who); barn: right end, ridge, eaves, foot
PLAN = {
    True: dict(hor=24, deck=35, end=21, ground=48, wheel=(35.5, 65.5), man=43, chair=27, a=(1, 37), b=(51, 39), dog=(19, 57), far=[(1, 40, 0), (8, 38, 1), (15, 40, 2)], barn=(21, 5, 13, 27),
               sky=[(0, 1.0), (8, 3.0), (15, 5.8), (22, 8.2)]),
    False: dict(hor=32, deck=44, end=21, ground=54, wheel=(35.5, 65.5), man=54, chair=30, a=(1, 43), b=(51, 45), dog=(19, 62), far=[(1, 46, 0), (8, 44, 1), (15, 46, 2)], barn=(9, 14, 21, 35),
                sky=[(0, 0.8), (12, 1.6), (24, 3.4), (28, 5.4), (32, 8.0)]),
}
SKY, SNOW, HILL = 'ia_creamsky', 'ia_creamsnow', 'ia_violetshade'


def at_pose(table, p):
    """The last entry at or before a pose."""
    return table[max(q for q in table if q <= p)]


def thick(a, b, ra, rb):
    """The pixels of a limb from a to b, half widths ra and rb."""
    (x0, y0), (x1, y1) = a, b
    dx, dy = x1 - x0, y1 - y0
    t = np.clip(((XX - x0) * dx + (YY - y0) * dy) / max(dx * dx + dy * dy, 1e-6), 0, 1)
    return np.hypot(XX - x0 - t * dx, YY - y0 - t * dy) <= ra + (rb - ra) * t


# ---- the farmyard
def yard(T, art):
    P = PLAN[art]
    H = P['hor']
    T.put(YY < 64, SKY, whole(sky_steps(P['sky'], YY) + 1.2 * np.exp(-(XX / 26.0) ** 2) * np.clip((YY - H + 14) / 14.0, 0, 1), 4))
    # two far swells of snow and a line of bare woods between them
    far = H - 2.6 - 1.6 * np.sin(XX / 13.0 + 2.2)
    T.put(YY >= np.round(far), SNOW, 4.6)
    T.put((YY >= np.round(far)) & (YY < np.round(far) + 1), SNOW, 7.6)
    for x0, x1, high, seed in ((20, 34, 2.6, 5), (38, 52, 3.4, 9)):                       # two windbreaks far off, low at their ends
        t = np.clip((XX - x0) / (x1 - x0), 0, 1)
        wood = far - high * np.sin(np.pi * t) ** .7 * (.6 + .7 * vn(XX / 2.2, 0 * XX, 1.0, seed))
        T.put((XX > x0) & (XX < x1) & (YY >= np.round(wood)) & (YY < np.round(far)), HILL, whole(5.6 - .5 * (YY - far + 2), 2))
    near = H + .4 + 1.0 * np.sin(XX / 11.0 + .6)
    on = YY >= np.round(near)
    d = np.clip((YY - H) / (64.0 - H), 0, 1)
    st = 3.1 + .6 * (vn(XX / 14.0, YY / 3.0, 1.0, 14) - .5) - .5 * d
    band = sum(np.clip(1.4 - np.abs(YY - H - y - a * np.sin(XX / w + q)) / t, 0, 1) for y, a, w, q, t in SUNNY[art])          # the low sun comes between the buildings and lies in long strips
    T.put(on, SNOW, whole(st + 1.5 * np.clip(band, 0, 1) + 2.4 * np.clip(band * 2 - 1.6, 0, 1), 4))
    T.lift(on & (YY < np.round(near) + 1), 1.6)


SUNNY = {True: [(3.2, .7, 12.0, 0, 1.3), (17.5, 1.0, 15.0, 1.0, 1.8), (28.5, 1.0, 13.0, 2.4, 1.6)], False: [(3.0, .7, 12.0, 0, 1.2), (15.0, .8, 15.0, 1.0, 1.6), (26.5, .8, 13.0, 2.4, 1.4)]}


def barn(T, art):
    """The long side of a barn, its big roof under snow, at the left edge."""
    x1, ridge, eaves, foot = PLAN[art]['barn']
    wall = box(0, eaves, x1 - 1, foot)
    T.put(wall, 'ia_barnred', 3.6)
    T.lift(wall & (np.mod(XX, 3) == 1), -.6)
    T.put(box(x1 - 1, eaves, x1 - 1, foot), 'ia_barnred', 2.4)
    roof = poly([(-1, ridge), (x1 - 2, ridge), (x1 + 1, eaves), (-1, eaves)])
    T.put(roof, SNOW, whole(6.4 - 2.2 * (YY - ridge) / (eaves - ridge), 4))
    T.put(roof & (YY == ridge), SNOW, 8.6)
    T.put(box(0, eaves, x1 - 1, eaves), 'ia_barnred', 1.4)
    if art:                                                                    # a sliding door on its rail, off the middle
        T.put(box(5, eaves + 4, 14, foot), 'ia_barnred', 2.0)
        T.put(box(4, eaves + 3, 17, eaves + 3), 'ia_silo', 6.4)
    T.put(box(0, foot + 1, x1 + 5, foot + 1), SNOW, 2.0)


def bale(T, x0, y0, x1, y1, lit=0.0, seed=1):
    """A small square bale: stalks along it, two strings, the sun on its top."""
    on = box(x0, y0, x1, y1)
    T.put(on, 'ia_loess', whole(4.4 + lit + 2.2 * (vn(XX / 2.6, YY * 1.1, 1.0, seed) - .5), 2))
    T.put(box(x0, y0, x1, y0), 'ia_loess', whole(6.6 + lit + 1.4 * (vn(XX / 2.0, YY, 1.0, seed + 3) - .5), 2))
    T.lift(box(x1, y0 + 1, x1, y1) | box(x0, y1, x1, y1), -1.4)
    w = x1 - x0
    for x in (x0 + w // 4 + 1, x1 - w // 4 - 1):
        T.put(box(x, y0 + 1, x, y1), 'ia_loess', 2.4)


def wheel(T, cx, foot, r):
    """A rubber tyre on a plain steel rim."""
    d = np.hypot(XX - cx, YY - (foot - r))
    T.put(d <= r, 'ia_iron', .8)
    T.put((d <= r) & (d > r - 1.1) & (YY < foot - r) & (XX < cx + 1), 'ia_iron', 2.4)
    T.put(d <= r - 2.2, 'ia_silo', 5.0)
    T.put((d <= r - 2.2) & (XX + YY < cx + foot - r - .5), 'ia_silo', 7.0)
    T.put(d <= .8, 'ia_silo', 2.0)


def wagon(T, art):
    P = PLAN[art]
    D, e, G = P['deck'], P['end'], P['ground']
    # its shade on the snow, thrown right and toward us
    T.lift((YY >= G - 4) & (YY <= G + 1) & (XX >= e + 2 + (YY - G + 4)) & T.isa(SNOW), -1.6)
    T.lift((YY > D + 3) & (YY < G - 4) & (XX >= e + 6) & T.isa(SNOW), -.8)
    for x in P['wheel']:
        wheel(T, x, G + .5, 5.0)
    T.put(box(e + 4, D + 4, 63, D + 4), 'ia_iron', 1.4)                      # the beam under it
    top = poly([(e + 2, D - 3), (64, D - 3), (64, D + 1), (e, D + 1)])
    T.put(top, 'ia_loess', whole(5.0 + 2.4 * (vn(XX / 2.4, YY * 1.3, 1.0, 31) - .5), 2))          # boards under loose hay
    T.put(box(e, D + 1, 63, D + 3), 'ia_darkwood', 4.0)
    T.put(box(e, D + 1, 63, D + 1), 'ia_darkwood', 6.2)
    T.put(box(e, D + 3, 63, D + 3), 'ia_darkwood', 2.6)
    for x, n in ((e + 3, 2), (e + 9, 1), (e + 12, 3), (e + 20, 2), (e + 26, 1), (e + 34, 2), (e + 38, 1)):          # hay that hangs over the edge
        T.put(box(x, D + 1, x + 1, D + 1), 'ia_loess', 7.4)
        T.put(box(x, D + 2, x, D + n), 'ia_loess', 6.2)
    if art:                                                                    # the bales at the back of the wagon
        bale(T, 55, D - 7, 66, D - 1, .4, 41)
        bale(T, 57, D - 14, 68, D - 8, .8, 47)


# ---- the armchair
CHAIR = ['...aaaaaaa...',
         '..aAAAAAAAa..',
         '..aAAAAAAAd..',
         '..aAAAAAAAd..',
         '..aAAAApPAd..',
         '..aAAAAppAd..',
         'aa.AAAAAAA.ad',
         'aAadddddddaAd',
         'aAacccccccaAd',
         'aAaCCCCCCCaAd',
         'aAdddddddddAd',
         'aAdDDDDDDDdAd',
         '.w.........w.']


def chair(T, art, front=False):
    """The lot: an old wing armchair with one patch. front: only its arms and apron, for whoever sits in it."""
    ink = dict(a=('ia_cloth_teal', 5.4), A=('ia_cloth_teal', 3.8), d=('ia_cloth_teal', 2.4), D=('ia_cloth_teal', 1.4), c=('ia_cloth_teal', 5.8), C=('ia_cloth_teal', 4.4), p=('ia_corngold', 5.0), P=('ia_corngold', 6.4), w=('ia_darkwood', 1.6))
    rows = CHAIR
    if front:
        rows = ['.' * 13] * 6 + [r[:3] + '.......' + r[10:] for r in CHAIR[6:9]] + CHAIR[9:]
    T.sprite(rows, PLAN[art]['chair'], PLAN[art]['deck'] - 1, ink)


# ---- people. s skin, S its shade, l lit; n nose, m the open mouth, c a corner, e eye; h hair; u cap, U its light, v its shade; b band, B its light
def skin(v):
    return dict(s=('ia_skin', v), l=('ia_skin', v + .5), S=('ia_skin', v - .8), n=('ia_skin', v + 1.0), m=('ia_skin', max(v - 3.0, .3)), c=('ia_skin', v - 1.0), d=('ia_skin', v - 1.6), e=('ia_hair', 0))


FRONT = ['..uuuUu..',
         '.uuuuuUu.',
         'vuuuuuuUu',
         'bbbbbbbBB',
         'hPPPPPPPh',
         'hsesssesh',
         'hsssnsssh',
         '.sssssss.',
         '.ss123ss.',
         '.ss456ss.',
         '...SSS...']
LEFT = ['...uUuu..',
        '..uUuuuuv',
        '..uuuuuuv',
        '.Pbbbbbbb',
        '..lssshhh',
        '..lesshhh',
        '.nssssShh',
        '..lsssShh',
        '..12sss..',
        '..45sss..',
        '....SSS..']
BACK = ['..uuuUu..',
        '.uuuuuUu.',
        'vuuuuuuUu',
        'bbbbbbbBB',
        'hhhhhhhhh',
        'hhhhhhhhh',
        'shhhhhhhs',
        '.hhhhhhh.',
        '.hhhhhhh.',
        '..hhhhh..',
        '...SSS...']
MOUTH = {'front': {'wide': 'cmc.m.', 'open': '.m....', 'flat': 'ccc...', 'glad': 'c.cccc'}, 'side': {'wide': 'mm....', 'open': 'mc....', 'flat': 'c.....', 'glad': 'cc....'}}


def head(T, view, ink, x, y, mouth='flat', eye='on', flip=False):
    """A head, its left column and top row. view: front, side (looking left; flip: right) or back."""
    rows = {'front': FRONT, 'side': LEFT, 'back': BACK}[view]
    if view != 'back':
        code = MOUTH[view][mouth]
        rows = [''.join((code[int(c) - 1] if code[int(c) - 1] != '.' else 's') if c.isdigit() else c for c in r) for r in rows]
        if eye != 'on':
            r = [list(q) for q in rows]
            for i, c in enumerate(r[5]):
                if c == 'e':
                    r[5][i] = 's' if eye != 'shut' else 'd'
                    if eye != 'shut':
                        r[4 if eye == 'up' else 6][i] = 'e'
            rows = [''.join(q) for q in r]
    return T.sprite(rows, x, y + len(rows) - 1, ink, flip)


def sleeve(T, a, b, c, cloth, v, cuff, glove, wide=1.6, hand=True):
    """An arm from shoulder a over elbow b to wrist c, a cuff, and a gloved hand."""
    on = thick(a, b, wide, wide * .9) | thick(b, c, wide * .9, wide * .8)
    T.put(on, cloth, v)
    T.lift(on & ~shifted(on, 0, 1), .9)
    T.lift(on & ~shifted(on, 0, -1), -1.2)
    d = np.array(c, float) - np.array(b, float)
    d = d / max(1e-6, np.hypot(*d))
    q = np.array(c, float) + d * 1.2
    if not hand:
        return q
    T.put(thick(np.array(c) + d * .2, np.array(c) + d * .5, wide * .85, wide * .85), *cuff)
    m = q + d * 1.1
    X, Y = np.round(m)
    on = box(X - 1, Y - 1, X + 1, Y + 1) & ~((XX == X + (1 if d[0] > 0 else -1)) & (YY == Y + (1 if d[1] > 0 else -1)))
    if d[1] < -.6:                                                            # held up: the flat of an open hand
        t = X + (2 if m[0] < a[0] else -2)
        on = box(X - 1, Y - 2, X + 1, Y + 1) | box(t, Y, t, Y + 1)              # its thumb toward the head
    T.put(on, *glove)
    T.lift(on & ~shifted(on, 1, 0), .8)
    return m


# the auctioneer, about fifty, deep brown skin, black hair under a green cap with a fleece band
MAN = dict(skin(3.6), h=('ia_hair', .7), u=('ia_cloth_green', 3.0), U=('ia_cloth_green', 4.6), v=('ia_cloth_green', 1.8), b=('ia_wool', 6.0), B=('ia_wool', 7.6), P=('ia_cloth_green', 1.6))
# what the arms do: near and far elbow and wrist, counted from the coat's left column and the head's top row
ARMS = {
    'you': (((-3.0, 14.6), (-6.2, 11.2)), ((11.2, 17.6), (11.2, 20.0))),        # an open hand laid toward the left of the row
    'beat1': (((-2.6, 16.6), (-4.2, 12.2)), ((12.4, 18), (11.0, 20.6))),
    'beat2': (((-2.4, 17.0), (-2.6, 19.8)), ((13.0, 16.6), (14.0, 12.6))),
    'down': (((-2.0, 17.4), (-1.6, 21.8)), ((12.6, 16.8), (13.4, 13.0))),     # a hand held down over the edge toward the right of the row
    'ask': (((-3.2, 15.4), (-5.6, 11.4)), ((13.0, 16.4), (15.2, 14.0))),
    'sold': (((-3.6, 17.0), (-7.4, 12.0)), ((12.6, 16.4), (14.0, 12.4))),
    'rest': (((.2, 17.6), (.0, 20.0)), ((11.0, 17.6), (11.0, 20.0))),
    'ear2': (((.2, 17.6), (.0, 20.0)), ((13.6, 14.8), (11.8, 10.6))),
    'ear': (((.2, 17.6), (.0, 20.0)), ((13.6, 14.0), (11.8, 9.4))),            # a glove behind the ear, just like the dog
}


def auctioneer(T, art, view, arms, mouth, eye='on'):
    P = PLAN[art]
    x, f = P['man'], P['deck'] - 1
    b = f - 26
    coat, v = 'ia_cranberry', 4.6
    for dx, s in ((6, 2.6), (2, 3.6)):
        T.put(box(x + dx, f - 5, x + dx + 2, f - 1), 'ia_denim', s)
        T.put(box(x + dx - (dx == 2), f - 1, x + dx + 2, f), 'ia_iron', 2.0)
    near, away = ARMS[arms]
    if not art and near[1][1] < 14.6:                                         # nothing moves beside the clock
        near = (near[0][0], max(near[0][1] + .6, 17.8)), (max(near[1][0], -6.6), 14.6)          # and the elbow stays bent
    sh = lambda q: (x + q[0], b + q[1])
    cuff, glove = (coat, 2.6), ('ia_cloth_green', 3.4)
    sleeve(T, (x + 8.6, b + 14), sh(away[0]), sh(away[1]), coat, v - .8, cuff, glove, 1.5)
    body = poly([(x + .4, f - 4), (x + .4, b + 14.4), (x + 2.4, b + 12), (x + 8.6, b + 12), (x + 10.6, b + 14.4), (x + 10.8, f - 4)])
    T.put(body, coat, v)
    T.put(body & ~shifted(body, 1, 0), coat, v + 1.4)
    T.put(body & ~shifted(body, -1, 0), coat, v - 1.4)
    T.lift(body & (XX == x + 5) & (YY > b + 14), -1.4)
    T.put(box(x + 2, b + 11, x + 8, b + 12), 'ia_paint_blue', 7.0)              # a scarf
    T.put(box(x + 6, b + 13, x + 7, b + 16), 'ia_paint_blue', 6.4)
    T.put(box(x + 7, b + 13, x + 7, b + 16), 'ia_paint_blue', 5.0)
    head(T, view, MAN, x + 1, b + 1, mouth, eye)
    sleeve(T, (x + 2, b + 14), sh(near[0]), sh(near[1]), coat, v + .4, cuff, glove, 1.5)


A_INK = dict(skin(7.4), h=('ia_hair', 7.6), u=('ia_cloth_plum', 4.0), U=('ia_cloth_plum', 5.4), v=('ia_cloth_plum', 2.6), b=('ia_cloth_plum', 6.4), B=('ia_cloth_plum', 7.2), P=('ia_cloth_plum', 2.0))
B_INK = dict(skin(5.2), h=('ia_hair', 1.0), u=('ia_cloth_rust', 5.0), U=('ia_cloth_rust', 6.2), v=('ia_cloth_rust', 3.8), b=('ia_wool', 6.4), B=('ia_wool', 7.6), P=('ia_cloth_rust', 2.6))


def bidder(T, art, who, view, how, mouth='flat', eye='on', flip=False):
    """One of the front row, seen from behind down to the knees. how: rest, half, up (a bid), pat (A only: a hand on the bale)."""
    x, b = PLAN[art][who]
    ink, coat, v, fur, glove = {'a': (A_INK, 'ia_lakeblue', 3.6, ('ia_wool', 7.4), ('ia_wool', 8.0)), 'b': (B_INK, 'ia_cloth_green', 3.2, ('ia_corngold', 6.0), ('ia_paint_blue', 7.4))}[who]
    s = 1 if who == 'a' else -1                                               # the arm toward the dog
    c = x + 4
    body = poly([(c - 7.4, 64), (c - 7.0, b + 17), (c - 4, b + 12.4), (c + 5, b + 12.4), (c + 8.0, b + 17), (c + 8.4, 64)])
    T.put(body, coat, v)
    T.lift(body & ~shifted(body, 1, 0) | (body & ~shifted(body, 0, 1) & (XX < c + 1)), 1.5)
    T.lift(body & ~shifted(body, -1, 0), -1.0)
    for dx in (-4, 5):                                                        # where the sleeves hang against the back
        T.lift(body & (XX == c + dx) & (YY > b + 17), -1.2)
    T.lift(body & (YY == b + 22), -.9)                                         # a seam across the shoulders
    T.put(box(c - 3, b + 11, c + 4, b + 12), *fur)
    T.put(box(c - 3, b + 12, c + 4, b + 12), fur[0], fur[1] - 1.4)
    head(T, view, ink, x, b + 1, mouth, eye, flip)
    if how == 'rest':
        return
    sh = (c + .5 + 6.2 * s, b + 15.6)
    elbow, wrist = {'half': ((c + .5 + 9.6 * s, b + 19.6), (c + .5 + 10.4 * s, b + 14.6)), 'up': ((c + .5 + 9.8 * s, b + 18.0), (c + .5 + 10.4 * s, b + 11.4)), 'pat': ((c + .5 + 9.0 * s, b + 19.4), (c + .5 + 13.4 * s, b + 17.4)), 'pat2': ((c + .5 + 9.0 * s, b + 18.4), (c + .5 + 13.4 * s, b + 15.0))}[how]
    band = (coat, v - 1.6)
    if how in ('half', 'up'):                                                  # an open mitten, its thumb toward the face
        sleeve(T, sh, elbow, wrist, coat, v + .7, band, glove, 2.0, hand=False)
        X, Y = int(round(wrist[0])) - 2, int(round(wrist[1]))
        T.sprite(['...ggG', '..gggG', '..gggG', 'g.gggG', 'g.gggG', 'ggggGG', '.gggGG', '..ccc.'], X - (1 if s > 0 else 0), Y, dict(g=glove, G=(glove[0], glove[1] - 1.2), c=band), flip=s < 0)
        return
    sleeve(T, sh, elbow, wrist, coat, v + .7, band, glove, 2.0)


# the others in the yard, small, looking on from beyond the wagon's end
SMALL = ['.uuuu.', 'uuuuuU', 'hssssS', 'hssses', '.ssss.', '.rrrr.', 'cccccC', 'cccccC', 'cCcccC', 'cCcccC', 'cCcccC', 'cccccC', '.tttt.', '.tttt.', '.kk.kk']
CREW = [dict(u=('ia_cloth_green', 4.0), U=('ia_cloth_green', 5.2), h=('ia_hair', 8.4), s=('ia_skin', 7.6), S=('ia_skin', 8.2), r=('ia_corngold', 6.4), c=('ia_wool', 5.6), C=('ia_wool', 4.2)),
        dict(u=('ia_paint_blue', 5.4), U=('ia_paint_blue', 6.4), h=('ia_hair', .8), s=('ia_skin', 4.2), S=('ia_skin', 4.8), r=('ia_wool', 7.4), c=('ia_corngold', 5.0), C=('ia_corngold', 3.8)),
        dict(u=('ia_wool', 7.4), U=('ia_wool', 8.4), h=('ia_hair', 3.4), s=('ia_skin', 6.4), S=('ia_skin', 7.0), r=('ia_cloth_teal', 5.0), c=('ia_cloth_plum', 5.6), C=('ia_cloth_plum', 4.2))]


def group(T, art):
    for x, f, who in PLAN[art]['far']:
        T.lift(box(x + 1, f, x + 9, f) & T.isa(SNOW), -1.4)
        T.sprite(SMALL, x, f, dict(CREW[who], e=('ia_hair', 0), t=('ia_denim', 2.6), k=('ia_iron', .8)))


# ---- the dog, drawn looking right: caramel and white, brown ears, a red collar
DOG = {
    'sit': ['.....bbbb.....',
            '...ddbbbbw....',
            '...dddbebww...',
            '...dddbbwwwn..',
            '...dd.bwwww...',
            '.....rrrw.....',
            '....bbbrww....',
            '...bbbbbww....',
            '..bbbbbbww....',
            '..bbbbbbww....',
            '.bbbbDbbww....',
            '.bbbbbDb.ww...',
            '.bbbbbDb.ww...',
            'bbbbbbb..www..'],
    'look': ['......bbbw....',
             '....dbbebwwn..',
             '...ddbbbwww...',
             '...dddbbww....',
             '...dd.bww.....',
             '.....rrrw.....',
             '....bbbrww....',
             '...bbbbbww....',
             '..bbbbbbww....',
             '..bbbbbbww....',
             '.bbbbDbbww....',
             '.bbbbbDb.ww...',
             '.bbbbbDb.ww...',
             'bbbbbbb..www..'],
    # a hind foot behind the ear, eyes shut
    'scratch1': ['.ww...........',
                 '.lww.bbbb.....',
                 '..lldbbbbw....',
                 '..Dlldbdbww...',
                 '.Dll.dbbwwwn..',
                 '.Dll.dbwwww...',
                 '..Dllrrrw.....',
                 '...Dllbrww....',
                 '..bbDllbww....',
                 '..bbbDlbww....',
                 '.bbbbDlbww....',
                 '.bbbbbbb.ww...',
                 '.bbbbbbb.ww...',
                 'bbbbbbb..www..'],
    'scratch2': ['..............',
                 '.....bbbb.....',
                 '...ddbbbbw....',
                 '.wwwdbbdbww...',
                 '.llwwdbbwwwn..',
                 'Dll..dbwwww...',
                 '.Dll.rrrw.....',
                 '..Dllbbrww....',
                 '..bDllbbww....',
                 '..bbDllbww....',
                 '.bbbbDlbww....',
                 '.bbbbbbb.ww...',
                 '.bbbbbbb.ww...',
                 'bbbbbbb..www..'],
    'crouch': ['..............',
               '.....bbbb.....',
               '...ddbbebw....',
               '..dddbbbwwn...',
               '..dd.bbwww....',
               '....rrrww.....',
               '...bbbrww.....',
               '..bbbbbbww....',
               '.bbbbbbbww....',
               '.bbDbbbb.ww...',
               'bbbDbbb..www..'],
    'leap': ['............bbb..',
             '..........ddbebw.',
             '.........dddbbwwn',
             '.........ddbbwww.',
             '........rrrwww...',
             '.l....bbbbrwwwwww',
             '..l.bbbbbbbww.www',
             '..bbbbbbbbww.....',
             '..bbbbbwww.......',
             '.bbb.............',
             'bb...............',
             'w................'],
    'walk': ['..........bbbb...',
             '........ddbbbbw..',
             '........dddbebww.',
             'l.......dddbbwwwn',
             '.l......dd.bwwww.',
             '.bb.bbbbbrrrw....',
             '..bbbbbbbbbrw....',
             '..bbbbbbbbbww....',
             '..bbbbwwwwwww....',
             '..bb.b....ww.w...',
             '..b..b....w..w...',
             '..w..w....w..w...'],
}
THRONE = {'on': ['..bbbbb..',
                 'ddbbwbbdd',
                 'dbebwbebd',
                 'ddbwwwbdd',
                 'd.wwnww.d',
                 '..wwwww..',
                 '..rrrrr..',
                 '.bbwwwbb.',
                 '.bbwwwbb.',
                 '.bwwbwwb.']}
THRONE['shut'] = [r.replace('e', 'D') for r in THRONE['on']]
PELT = dict(b=('ia_fox', 5.0), l=('ia_fox', 7.0), D=('ia_fox', 2.6), d=('ia_fox', 2.6), w=('ia_wool', 8.6), n=('ia_hair', 0), e=('ia_hair', 0), r=('ia_cloth_red', 4.8))


def dog(T, art, act, p):
    P = PLAN[art]
    x, f = P['dog']
    cx, D = P['chair'], P['deck']
    if act in ('on', 'shut'):
        rows = THRONE[act]
        T.sprite(rows, cx + 2, D - 5, PELT)
        chair(T, art, front=True)
        return
    where = {'leap': (x + 3, (f + D) // 2 - 1, False), 'down': (x - 2, (f + D) // 2 + 1, True), 'walk': (cx - 3, D, False), 'back': (cx - 6, D, True), 'home': (x - 1, f, True)}
    kind = {'down': 'leap', 'back': 'walk', 'home': 'walk'}.get(act, act)
    X, F, flip = where.get(act, (x, f, False))
    T.sprite(DOG[kind], X, F, PELT, flip)
    if kind in ('sit', 'look', 'scratch1', 'scratch2'):                        # the tail along the bale
        T.put(box(x - 2, f - (1 if act == 'look' and p % 2 else 0), x, f - (1 if act == 'look' and p % 2 else 0)), *PELT['b'])


# ---- the tale by pose. Frame 0: a bid from the left of the row.
CALL = {0: ('side', 'you', 'wide', 'on'), 1: ('side', 'you', 'open', 'on'), 2: ('front', 'beat1', 'wide', 'on'), 3: ('front', 'beat1', 'open', 'on'), 4: ('front', 'beat2', 'wide', 'on'), 5: ('front', 'beat2', 'open', 'on'),
        6: ('front', 'down', 'wide', 'down'), 7: ('front', 'down', 'open', 'down'), 8: ('front', 'down', 'wide', 'down'), 9: ('front', 'beat1', 'open', 'on'), 10: ('front', 'ask', 'wide', 'on'), 11: ('front', 'ask', 'open', 'on'),
        12: ('side', 'ask', 'open', 'on'), 14: ('side', 'ask', 'flat', 'down'), 15: ('side', 'sold', 'wide', 'down'), 17: ('side', 'sold', 'open', 'down'), 19: ('side', 'rest', 'flat', 'down'), 21: ('side', 'rest', 'open', 'on'), 23: ('side', 'rest', 'glad', 'on'),
        25: ('side', 'ear', 'flat', 'on'), 26: ('side', 'ear2', 'flat', 'on'), 27: ('side', 'ear', 'flat', 'on'), 28: ('side', 'ear2', 'flat', 'down'), 29: ('side', 'ear', 'flat', 'down'), 30: ('side', 'rest', 'flat', 'down'), 31: ('front', 'beat1', 'open', 'on')}
A_AT = {0: ('up', 'glad', 'on'), 4: ('half', 'flat', 'on'), 5: ('rest', 'flat', 'on'), 17: ('rest', 'flat', 'down'), 19: ('rest', 'open', 'on'), 21: ('rest', 'glad', 'up'), 26: ('pat', 'open', 'up'), 27: ('pat2', 'open', 'up'), 28: ('pat', 'glad', 'up'), 29: ('rest', 'glad', 'on'), 31: ('half', 'glad', 'on')}
B_AT = {0: ('back', 'rest', 'flat', 'on'), 5: ('back', 'half', 'flat', 'on'), 6: ('back', 'up', 'flat', 'on'), 9: ('back', 'half', 'flat', 'on'), 10: ('back', 'rest', 'flat', 'on'), 16: ('side', 'rest', 'flat', 'on'), 18: ('side', 'rest', 'open', 'on'), 22: ('side', 'rest', 'glad', 'up')}
DOG_AT = {0: 'look', 11: 'sit', 12: 'scratch2', 13: 'scratch1', 14: 'scratch2', 15: 'scratch1', 17: 'look', 18: 'crouch', 19: 'leap', 20: 'walk', 21: 'on', 24: 'shut', 26: 'on', 28: 'back', 29: 'down', 30: 'home', 31: 'look'}
PUFF = [['.oo.', 'ooo.'], ['..oo.', '.oooo', '.ooo.'], ['.ooo..', 'oooooo', '.oooo.'], ['..oo..', '.ooooo', 'ooo.o.']]


def breath(im, T, art, p):
    """Slow soft puffs that grow, rise and thin out, clear of the faces."""
    P = PLAN[art]
    air = T.isa(SKY, SNOW, HILL)                                               # it passes behind people, hands and things
    M = (P['man'], P['deck'] - 27)
    A, B = P['a'], P['b']
    for x, y, way, starts in ((M[0] - 2, M[1] + 8, -1, (0, 8, 15, 23)), (A[0] + 11, A[1] + 8, 1, (7, 13, 21)), (B[0] - 3, B[1] + 8, -1, (18, 25)), (P['far'][2][0] + 7, P['far'][2][1] - 10, 1, (3, 19))):
        for b in starts:
            k = (p - b) % BEATS
            if k < 4:
                rows = PUFF[k]
                for j, r in enumerate(rows):
                    for i, ch in enumerate(r):
                        u, v = x + way * (i + k // 2), y - k - 1 + j
                        if ch == 'o' and 0 <= u < 64 and 0 <= v < 64 and air[v, u] and (art or v > 27 or not 10 <= u <= 54):
                            im[v, u] += (colours(SNOW, np.array(9.0)) - im[v, u]) * (.7, .6, .44, .26)[k]


def still(art):
    """Everything that never moves, painted once."""
    if art not in _STILL:
        T = Tones()
        yard(T, art)
        barn(T, art)
        group(T, art)
        wagon(T, art)
        chair(T, art)
        _STILL[art] = T
    return _STILL[art].copy()


_STILL = {}


def scene(p, art):
    p %= BEATS
    T = still(art)
    P = PLAN[art]
    auctioneer(T, art, *at_pose(CALL, p))
    x, f = P['dog']
    act = at_pose(DOG_AT, p)
    if act in ('on', 'shut', 'walk', 'back'):
        dog(T, art, act, p)
    T.lift(box(x + 1, f + 5, x + 20, f + 8) & T.isa(SNOW), -1.4)
    bale(T, x - 1, f + 1, x + 14, min(f + 7, 70), 0, 51)
    if act not in ('on', 'shut', 'walk', 'back'):
        dog(T, art, act, p)
    view, how, mouth, eye = at_pose(B_AT, p)
    bidder(T, art, 'b', view, how, mouth, eye)
    how, mouth, eye = at_pose(A_AT, p)
    bidder(T, art, 'a', 'side', how, mouth, eye, True)
    im = np.zeros((N, N, 3))
    T.lay(im)
    breath(im, T, art, p)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'farm auction')


if __name__ == '__main__':
    skies = {'cream sky': [(y, pk.shade(SKY, s)) for y, s in PLAN[False]['sky'] if y < 26]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
