"""cana-island-ice: spray freezes on a walker's waving mitten, and the coat of ice slips off whole and waves back; Wisconsin, held for 22 January 2029, on a 64x64 LED panel.

The picture. Cana Island on Lake Michigan, off Door County, at noon on a clear January day after a storm that glazed everything. A tall white tower with a dark lantern stands at the right, level and still, the largest thing in the picture; beside it the keeper's house, cream brick under a red roof, joined to it by a short covered way. White cedars round them hang their heads under the ice, and one bough reaches in close to us at the left with a bead at every tip. A causeway of round stones runs out to the island over deep blue water, dry and grey in the middle, thick with ice at the edge. A walker in a plum coat stands on it.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). A small mitten of ice stands on a round stone, one hand up, and the walker waves to it. A swell strikes the rocks and throws up a curtain of fine spray with a short piece of rainbow in it. The water lifts the ice mitten off the stone and carries it out over the lake, still waving, and the walker waves goodbye. The spray drifts over; when it has gone there is ice on the raised mitten, clear as glass. The walker looks at it and taps it twice against the stone.

How the loop closes. The coat of ice slips off whole, thumb and all. It has the shape of the hand that waved, so when the walker stands it on the stone it is waving already, and the walker waves back. The next swell is on its way. What the lake takes with one hand it makes with the other: the same swell carries one mitten of ice off, out of the picture at the right edge, and freezes the next.

The face. The tower stands in the right-hand column beside the clock, the house and the walker below it, and the bough is short; nothing changes at x 10-54 above row 28. The dark text pair stands on plain sky.

Facts, from written sources (the encyclopedia's article on the light, the lighthouse societies' lists, Door County's visitor and travel pages). The tower is 89 feet, 27 m, high in all, built in 1869 of cream brick, which weathered so badly that it was cased in steel plates in 1902; it is painted white. The keeper's house, of the same brick with a red roof, is joined to it by a covered way about ten feet long. A causeway of stones leads out to the island, and in years of high water it lies one to three feet under the lake.

Sizes. On the island a metre is about 1.5 px in the art and 1.6 on the face: the tower is 40 px high (43 on the face) for its 27 m, 8 wide at the foot and 6 under the gallery, about 5 m and 4; the house is 12 px to the ridge, about 8 m, and 13 wide; the covered way 5 px, 3 m. The walker stands where a metre is about 11 px: 23 px with the hat, the head and the mittens larger than life.

Where it departs from them. The lake is drawn at low water, with the causeway dry. Causeway and island are drawn much closer than they are, and the island's trees far fewer. The view is an invented one to the north-east, with the winter noon sun behind us at the right; the piece of bow is the right-hand limb of a circle whose centre lies low to the left, opposite the sun. Spray that freezes on wool so fast, and a coat of ice that comes off in one piece, are the tale's.

New here: `wi_noonlake`, `wi_whitecedar`, `wi_creambrick`, `wi_lampiron`; `lake`, `cedar`, `bough`, `house`, `tower`, `lump`, `shoreline`, `causeway`, `rocks`, `spray`, `wash`, `walker`, `mitten`. The other ramps and the drawing kit are those of `mendota_iceboats.py`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'cana-island-ice'
FRAMES, SPEED = 48, 200
META = {"title": "Cana Island", "category": "nature",
        "description": "A white lighthouse and its keeper's house stand among cedars on the Door County shore, every branch and stone glazed with ice. Spray freezes on a walker's waving mitten, and the coat of ice slips off whole and waves back. "
                       "#lighthouse #wisconsin #pixelart"}
# the series' text pair for light skies
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
    # ---- new in this design
    'wi_noonlake': pk.make_ramp(['#081844', '#0E3272', '#1656A2', '#2E8CC2', '#92CEE2', '#F4FAF8']),  # Lake Michigan under a cold noon: ink navy (0-1), deep blue (2-4), green blue light through a crest (6-7), foam (9-10)
    'wi_whitecedar': pk.make_ramp(['#081A20', '#12342E', '#265640', '#558250', '#A0BC80', '#E6EEC8']),  # white cedar in winter: blue black (0-1), dark green (2-4), olive green (6), sunlit sprays (8-10)
    'wi_creambrick': pk.make_ramp(['#4A3650', '#8C6A66', '#C8A276', '#E8CE98', '#FAEABE', '#FFFAE6']),  # cream brick of a keeper's house: plum shade (0-1), tan (3-4), cream (6-8)
    'wi_lampiron': pk.make_ramp(['#0A0E20', '#1A2036', '#343E58', '#5E6C86', '#9CACC0', '#E2EAEE']),  # the iron of a lantern and its gallery, nearly black: blue black (0-2), slate (4-6), sheen (8-10)
    # ---- from the opener of Wisconsin, unchanged
    'wi_icemorning': pk.make_ramp(['#1E4E96', '#4484C6', '#86B8E2', '#B8D8EE', '#DEEAEE', '#FBF3E0']),
    'wi_whiteice': pk.make_ramp(['#3C4E86', '#6088B4', '#94BAD6', '#C6DCEA', '#E8EEF0', '#FFFBF0']),
    'wi_sailcloth': pk.make_ramp(['#46588E', '#7E94BE', '#B4C6DC', '#E2E6E6', '#F8F2E2', '#FFFEF6']),
    'wi_barnred': pk.make_ramp(['#2C0E24', '#641A2C', '#A82A30', '#D84C40', '#F28E74', '#FCD2BC']),
    'wi_glaze': pk.make_ramp(['#2E4274', '#5A7CAE', '#8EB4D4', '#BEDAE8', '#E6F4F6', '#FFFFFF']),
    'wi_hillside': pk.make_ramp(['#1E2040', '#34355A', '#524E70', '#7A7086', '#AA9C9E', '#E0D2C2']),
    'wi_ledge': pk.make_ramp(['#20243C', '#3E4258', '#646674', '#8E8C8C', '#BCB6A6', '#ECE4CC']),
    'wi_brick': pk.make_ramp(['#30142C', '#642A30', '#9C4636', '#C8704C', '#E8A07A', '#FCD8B4']),
    'wi_iron': pk.make_ramp(['#1C1626', '#3C2A34', '#6A4238', '#9E6444', '#D09468', '#F6D2A2']),
    'wi_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
    'wi_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'wi_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'wi_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'wi_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'wi_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'wi_cloth_rust': pk.make_ramp(['#30162E', '#6A2C32', '#A84E32', '#D67C48', '#F4B07C', '#FFE2BE']),
})
# drawn in quarter steps
FINE = ('wi_noonlake', 'wi_icemorning', 'wi_whiteice')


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

# hor: the row where the lake ends; tower: its left column at the foot, the row of the vent ball and the row of the foot; gallery: how far the gallery stands out beyond the shaft's top
# walker: column of the middle and row of the soles; stone: middle, top row and half width of the stone the ice mitten stands on; curtain: column and row where the swell strikes; path: the causeway's middle and half width by row
PLAN = {
    True: dict(hor=33, tower=(44, 1, 43), gallery=2, walker=(13, 61), stone=(30, 55, 5.6), curtain=(46, 57), sky=[(0, 1.6), (12, 2.4), (24, 3.6), (32, 4.8)],
               path=[(44, 30, 3), (46, 27, 3.6), (48, 25, 4), (50, 19, 5.6), (52, 13, 9), (56, 10, 12), (64, 10, 19)], left=24,
               cedars=[(27, 2), (24, 1), (41, 0), (59, 2), (55, 0), (62, 1)],
               bough=(-1, 3, 16, 11)),
    False: dict(hor=39, tower=(55, 3, 48), gallery=1, walker=(13, 62), stone=(30, 56, 5.4), curtain=(45, 58), sky=[(0, 2.6), (12, 2.8), (25, 3.1), (32, 3.8), (38, 4.8)],
                path=[(48, 28, 2.6), (49, 25.5, 2.8), (50, 22.5, 3.2), (52, 17, 5.4), (55, 12, 9), (59, 10, 12), (64, 10, 18)], left=30,
                cedars=[(38, 2), (35, 1), (52, 0)],
                bough=(-10, 3, 7, 11)),
}


def at_pose(table, p):
    return table[max(q for q in table if q <= p)]


def thick(a, b, ra, rb):
    """A straight limb between two (column, row) points, with a radius at each end."""
    ax, ay = a
    dx, dy = b[0] - ax, b[1] - ay
    t = np.clip(((XX - ax) * dx + (YY - ay) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
    return np.hypot(XX - ax - t * dx, YY - ay - t * dy) <= ra + (rb - ra) * t


# ---- sky and lake
LONG = 4.4                                                                    # metres from one swell to the next
SWELLS = 2                                                                    # how many come in during a loop


def lake(T, art, p):
    """Deep blue, with short steep swells that come toward us: a dark back, a clear green blue face under a thin crest."""
    H = PLAN[art]['hor']
    d = np.maximum(YY - H + .5, .5)
    Z = 170.0 / d
    X = (XX - 32) * Z / 64.0
    u = Z / LONG + .20 * X + SWELLS * (p + 3) / BEATS + .35 * (vn(X / 2.6 + 40, Z / 5.0, 1.0, 3) - .5)
    f = u - np.floor(u)
    size = np.clip((d - 5) / 9.0, 0, 1)
    face = np.interp(f, [0, .10, .24, .5, .8, 1], [1.5, 1.0, .35, -.5, -.6, 1.5])
    calm = vn(XX / 6.0, YY / .9, 1.0, 4) - .5
    T.put(YY >= H, 'wi_noonlake', whole(np.interp(d, [0, 3, 10, 32], [2.9, 2.5, 2.5, 2.3]) + size * face + .8 * calm * (1 - .5 * size), 4))
    crest = (size > .45) & (f < .055 + .03 * size) & (vn(X / 1.6 + 9, np.floor(u) * 3.0, 1.0, 5) > .48) & (XX > 21)
    T.put(crest, 'wi_noonlake', 6.4)


def sky(T, art):
    P = PLAN[art]
    T.put(YY < P['hor'], 'wi_icemorning', whole(sky_steps(P['sky'], YY), 4))


# ---- the island
CEDARS = [['...G...', '..gGG..', '..gGib.', '..gGi..', '.dgGi..', '.dggG..', '.dggGi.', 'ddggGi.', 'ddgggGi', '.ddggG.', 'ddgggG.', '.ddgg..', '..tt...'],
          ['.gG...', '.dGGb.', 'dgGi..', 'dggGi.', '.dgGi.', 'ddggGi', 'ddggG.', '.ddgG.', '..dg..'],
          ['...gG....', '..gGGG...', '..dGi.b..', '..dGi....', '.ddGi....', '.dggGi...', 'ddggGi...', '.dgggG...', 'ddgggGi..', 'dddggGi..', '.ddgggGi.', 'ddggggG..', '.dddgggGi', 'ddddgggGi', '..ddgggG.', '...tt....']]
SPRAYS = dict(d=('wi_whitecedar', 1.4), g=('wi_whitecedar', 3.0), G=('wi_whitecedar', 4.6), t=('wi_hillside', 2.0), i=('wi_glaze', 5.0), b=('wi_glaze', 9.0))


def cedar(T, x, foot, kind):
    """A white cedar: a narrow flame of dark sprays with clear ice along the side to the sun, its head pulled over by the weight, a bright bead at its end."""
    T.sprite(CEDARS[kind], x - len(CEDARS[kind][0]) // 2, foot, SPRAYS)


def house(T, x, foot):
    """The keeper's house, cream brick under a red roof, joined to the tower by a short covered way. x: its left column, foot: the row of its lowest course."""
    T.put(box(x, foot - 6, x + 12, foot), 'wi_creambrick', 5.6)
    T.put(box(x, foot - 6, x, foot), 'wi_creambrick', 4.0)
    for k in range(5):                                                        # the roof's long side
        T.put(box(x - 1 + k // 2, foot - 7 - k, x + 13 - (k + 1) // 2, foot - 7 - k), 'wi_barnred', 5.0 - .25 * k)
    T.put(box(x + 1, foot - 12, x + 11, foot - 12), 'wi_glaze', 7.0)
    for k in range(5):                                                        # the gable that looks at us
        T.put(box(x + 2 + k, foot - 7 - k, x + 8 - k, foot - 7 - k) if k < 4 else box(0, 0, -1, -1), 'wi_creambrick', 6.4)
        T.dot(x + 1 + k, foot - 7 - k, 'wi_barnred', 3.6)
        T.dot(x + 9 - k, foot - 7 - k, 'wi_glaze', 6.6)
    T.put(box(x + 2, foot - 6, x + 8, foot), 'wi_creambrick', 6.4)
    T.put(box(x + 9, foot - 6, x + 9, foot), 'wi_creambrick', 4.2)
    T.put(box(x + 4, foot - 5, x + 5, foot - 3), 'wi_lampiron', 2.4)
    T.put(box(x + 11, foot - 4, x + 11, foot - 2), 'wi_lampiron', 2.8)
    T.put(box(x + 9, foot - 14, x + 10, foot - 12), 'wi_brick', 4.4)
    T.put(box(x + 9, foot - 14, x + 10, foot - 14), 'wi_glaze', 7.4)
    T.put(box(x + 13, foot - 3, x + 17, foot), 'wi_creambrick', 4.8)           # the covered way
    T.put(box(x + 13, foot - 4, x + 17, foot - 4), 'wi_barnred', 4.6)
    for i, n in ((0, 2), (2, 1), (11, 1), (12, 3), (14, 2), (16, 1)):           # icicles along the eaves
        T.put(box(x + i, foot - 6 + 3 * (i > 12), x + i, foot - 7 + 3 * (i > 12) + n), 'wi_glaze', 6.4)


LANTERN = ['..kk..', '.kkkK.', 'kkkkKK', 'kgggGk', 'kgggWk', 'kgggGk']
SHAFT = [3.4, 4.6, 5.8, 6.8, 7.6, 8.2, 8.4, 7.8]


def tower(im, art):
    """White steel plates round the old brick, tapering evenly to both sides, a dark lantern on a gallery, and ice hanging from it. Laid over the picture, for its edges are part sky."""
    x, top, foot = PLAN[art]['tower']
    deck = top + 8
    T = Tones()
    for i in range(8):
        T.put(box(x + i, deck + 1, x + i, foot), 'wi_sailcloth', SHAFT[i])
    T.lift(box(x, deck + 1, x + 7, foot) & ((YY - deck) % 7 == 6), -.7)          # where two rings of plates meet
    T.lift(box(x, deck + 2, x + 7, deck + 2), -1.0)
    T.lift(box(x, deck + 1, x + 7, deck + 1), -3.0)                            # the gallery's shade
    for i, y in ((4, deck + 9), (3, deck + 21)):
        T.put(box(x + i, y, x + i, y + 2), 'wi_lampiron', 2.6)
        T.dot(x + i, y + 3, 'wi_glaze', 5.0)
    was = im.copy()
    T.lay(im)
    share = np.clip((YY - deck) / (foot - deck), 0, 1)                           # the outer column on each side: nothing at the top, whole at the foot
    side = ((XX == x) | (XX == x + 7)) & (YY > deck) & (YY <= foot)
    share = np.round(share * 6)[..., None] / 6
    im[side] = (was * (1 - share) + im * share)[side]
    T = Tones()
    ink = dict(k=('wi_lampiron', 1.4), K=('wi_lampiron', 4.4), g=('wi_noonlake', 2.4), G=('wi_noonlake', 5.0), W=('wi_glaze', 8.8))
    T.sprite(LANTERN, x + 1, deck - 2, ink)
    g = PLAN[art]['gallery']
    T.put(box(x + 1 - g, deck - 1, x + 6 + g, deck - 1), 'wi_lampiron', 4.0)
    T.put(box(x + 1 - g, deck, x + 6 + g, deck), 'wi_lampiron', 1.6)
    for i, n in ((-g, 3), (1, 1), (4, 2), (5 + g, 2)):
        T.put(box(x + 1 + i, deck + 1, x + 1 + i, deck + n), 'wi_glaze', 6.0)
    T.lay(im)


def lump(T, cx, cy, rx, ry, tone, seed, bare=False):
    """A round stone under clear ice: the dark stone shows through at the foot and in the middle, the ice stands pale over its crown, with one hard light toward the sun and short drips. bare: the swell keeps its crown free of all but clear ice."""
    dx, dy = (XX - cx) / rx, (YY - cy) / ry
    a = np.arctan2(dy, dx)
    r = np.hypot(dx, dy) * (1 + .06 * np.sin(3 * a + seed) + .04 * np.sin(5 * a + 2 * seed))
    on = r < 1
    lit = .55 * dx - .8 * dy
    T.put(on, 'wi_ledge', whole(tone + 1.3 * lit, 2))
    drip = .34 * (vn(XX / 1.3, 0 * YY, 1.0, seed) - .5)
    cap = on & (dy < -.18 + .25 * dx + drip) & ((dx > .58) if bare else True)
    T.put(cap, 'wi_glaze', whole(2.0 + 2.4 * lit, 2))
    if rx > 2.4:
        clear = cap & (np.hypot((dx + .12) / .5, (dy + .42) / .26) < 1)                   # where the ice is clearest the stone looks through
        T.put(clear, 'wi_ledge', whole(tone + 1.4 * lit + 1.0, 2))
        T.put(cap & ~shifted(on, 0, 1) & (dx > -.45), 'wi_glaze', whole(5.4 + 2.4 * dx, 2))
        gx, gy = int(round(cx + .36 * rx)), int(round(cy - .62 * ry))
        T.put(box(gx, gy, gx + (rx > 4), gy) & on, 'wi_glaze', 10)
        for u, n in ((-.5, 2), (.1, 3), (.62, 2)) if rx > 4 and not bare else ():               # what ran down froze on the way
            y = int(cy + (-.18 + .25 * u) * ry)
            T.put(box(round(cx + u * rx), y, round(cx + u * rx), y + n - 1) & on, 'wi_glaze', 4.0)
    elif rx > 1.1:
        T.dot(cx + .4 * rx, cy - .5 * ry, 'wi_glaze', 7.6)
    return on


def island(T, art):
    P = PLAN[art]
    x, _, foot = P['tower']
    for cx, kind in P['cedars']:
        cedar(T, cx, foot - 1, kind)
    house(T, x - 18, foot - 1)


EDGE = [(1.5, 1.6, 1.8, 1.2), (6, 1.6, 2.8, 2.0), (10.4, 2.4, 1.5, 1.0), (14, 1.2, 1.9, 1.4), (19.4, 1.4, 3.6, 2.7), (25, 3.0, 1.9, 1.2), (28, 1.6, 1.3, 1.0), (32.5, 1.0, 3.2, 2.6), (37, 2.8, 2.0, 1.2), (41, 1.8, 2.6, 2.2)]


def shoreline(T, art):
    """The island's edge: a low bank of ice, and stones of unlike sizes heaped along the water."""
    foot, left = PLAN[art]['tower'][2], PLAN[art]['left']
    d = YY - (foot - .6 - 1.4 * np.clip((XX - left) / 6.0, 0, 1) + 1.2 * (vn(XX / 3.0, 0 * YY, 1.0, 21) - .5))
    on = (d >= 0) & (YY <= foot + 1) & (XX > left)
    T.put(on, 'wi_whiteice', whole(5.4 - 1.0 * d + 1.0 * (vn(XX / 2.0, YY, 1.0, 22) - .5), 2))
    for i, (dx, dy, rx, ry) in enumerate(EDGE):
        lump(T, left + dx, foot + dy, rx, ry, 2.2, i)


def bough(T, x0, y0, x1, y1):
    """A cedar bough near us, dragged down by clear ice: broad flat sprays that hang close together from a sloping branch, glass along their sunny side, a bead at every tip."""
    n = int((x1 - x0) / 2.2)
    for i in range(n, -1, -1):
        s = i / n
        x, y = x0 + (x1 - x0) * s, y0 + (y1 - y0) * s ** 1.35
        long = [9, 6, 10, 7, 9, 5, 8, 6, 5][i % 9] * (1.0 - .35 * s)
        for k in range(int(long) + 1):
            q = k / long
            w = np.interp(q, [0, .45, 1], [1.5, 1.7, .4])
            cx = x + .22 * k * (1 if i % 3 else .3)
            m = (YY == round(y) + k) & (np.abs(XX - cx) <= max(.5, w))
            T.put(m, 'wi_whitecedar', whole(1.8 + 1.5 * (i % 2) + 1.4 * (_hash(np.floor(XX), YY, 72) - .5), 2))
            if k > 1 and (k + i) % 4:
                T.put(m & ~shifted(m, -1, 0), 'wi_glaze', 4.0)
        T.dot(x + .22 * long * (1 if i % 3 else .3), round(y) + int(long) + 1 + i % 2, 'wi_glaze', 9.0)
        if i % 2:
            T.dot(x + .22 * long * (1 if i % 3 else .3), round(y) + int(long) + 1, 'wi_glaze', 5.0)
        T.put(box(round(x) - 1, round(y) - 1, round(x) + 1, round(y) - 1), 'wi_glaze', 5.4 + (i % 2))


# ---- the causeway
def causeway(T, art):
    """A causeway of round stones: the ones people walk on lie flat and dry with frost between them, those at the edge are thick with ice."""
    P = PLAN[art]
    rows, mid, half = zip(*P['path'])
    m, h = np.interp(YY, rows, mid), np.interp(YY, rows, half)
    on = (YY >= rows[0]) & (np.abs(XX - m) < h * (1 + .12 * (vn(XX / 3.0, YY / 2.0, 1.0, 31) - .5)))
    T.put(on, 'wi_whiteice', whole(2.4 + .8 * (vn(XX / 4.0, YY / 1.6, 1.0, 32) - .5), 4))
    L, y, j = [], rows[0] + 1.0, 0
    while y < 66:
        hh, mm = np.interp(y, rows, half), np.interp(y, rows, mid)
        r = .8 + .115 * (y - rows[0])
        n = max(1, int(hh * 2 / (r * 2.25)))
        for i in range(n):
            v = -1 + 2 * (i + .5 + .45 * (_hash(i, j, 33) - .5) + .25 * (j % 2 * 2 - 1)) / n
            k = .82 + .34 * _hash(i, j, 35)
            L.append((y + .5 * (_hash(i, j, 36) - .5) * r, mm + v * hh, r * k, r * k * .62, i + 7 * j, abs(v) > .70))
        L.append((y + .2, mm + hh - .4 * r, r * 1.05, r * .8, 90 + j, True))            # and a heap along the water
        y, j = y + r * 1.25, j + 1
    for y, x, rx, ry, seed, edge in sorted(L):
        if edge:
            lump(T, x, y, rx * 1.2, ry * 1.35, 2.4, seed)
        else:
            dx, dy = (XX - x) / rx, (YY - y) / ry
            T.put(dx ** 2 + dy ** 2 < 1, 'wi_ledge', whole(5.1 + .5 * dx - .9 * dy + .9 * (_hash(seed, 1, 37) - .5), 2))


def rocks(T, art):
    """The big stones at the edge that meet the swell, and the one with a flat crown on which the ice mitten stands."""
    x, y = PLAN[art]['curtain']
    for dx, dy, rx, ry, s in ((8.5, 1.5, 3.4, 2.4, 51), (-5.5, 1.0, 3.6, 3.0, 52), (3.4, 2.6, 5.0, 3.8, 53), (-2.6, 5.6, 4.6, 3.2, 54), (11, 5.4, 4.6, 3.0, 55)):
        lump(T, x + dx, y + dy, rx, ry, 2.2, s)
    x, top, half = PLAN[art]['stone']
    lump(T, x, top + 4.4, half, 4.9, 2.2, 56, True)
    m = T.isa('wi_ledge') & (np.abs(XX - x) < half) & (YY >= top) & (YY <= top + 9)
    T.put(m & (YY == top), 'wi_glaze', 2.6)


# ---- the swell that strikes, and its spray
HIGH = {0: 0, 6: .30, 7: .66, 8: .92, 9: 1.0, 10: .96, 11: .80, 12: .58, 13: .34, 14: .14, 15: 0}
THICK = {0: 0, 6: .9, 7: .86, 8: .74, 9: .62, 10: .5, 11: .4, 12: .3, 13: .2, 14: .12, 15: 0}
BOW = {7: .25, 8: .55, 9: .8, 10: .85, 11: .7, 12: .45, 13: .2, 14: 0}
BANDS = [('#E87C6C', 0), ('#F0D080', 1), ('#7CC0C4', 2)]


def spray(im, art, p):
    """A curtain of fine spray over the rocks: threads that rise from the foot, open a little toward the top and lean with the wind toward the walker; in it a short piece of rainbow."""
    a = at_pose(THICK, p)
    if not a:
        return
    P = PLAN[art]
    x, y = P['curtain']
    tall = at_pose(HIGH, p) * (20.0 if art else 15.0)
    v = (y + 3 - YY) / max(1.0, tall)
    drift = max(0, p - 8) * 1.3
    mid = x - 1 - (2.5 + drift) * np.clip(v, 0, 1)
    s = (XX - mid) / (8.0 + 5.0 * np.clip(v, 0, 1) + .5 * drift)
    edge = 1 - .30 * vn(XX / 2.1, 0 * YY, 1.0, 61) - .45 * s ** 2
    thread = .45 + .9 * vn(s * 6.5, v * 1.5 + 1.7, 1.0, 62)
    on = np.clip((edge - v) * 3.2, 0, 1) * np.clip((1 - s ** 2) * 2.2, 0, 1) * (v > -.1)
    k = np.clip(a * on * thread * (1.15 - .45 * np.clip(v, 0, 1)), 0, .86)[..., None]
    im[:] = im * (1 - k) + np.array(rgb('#E6F2F6')) * k
    b = at_pose(BOW, p) if p >= 7 else 0
    if b:
        cx, cy, r = x - (17 if art else 18), y + (6 if art else 4), 24.0
        q = np.hypot(XX - cx, YY - cy)
        for c, i in BANDS:
            m = (np.abs(q - r + 1.3 * i) < .66) & (YY < y - 3) & (YY > P['tower'][2]) & (on > .1)
            w = b * .72 * np.clip(on * 2.6, 0, 1)[..., None]
            im[m] = (im * (1 - w) + np.array(rgb(c)) * w)[m]


WASH = {6: [(3, 1, 3), (4, 0, 1)], 7: [(-3, 0, 6), (-4, 1, 9), (3, 2, 3)], 8: [(-4, 1, 4), (1, 1, 3), (4, 2, 1), (-5, 2, 1)], 9: [(-4, 2, 1), (-1, 1, 2), (4, 3, 1)], 10: [(-4, 4, 1), (3, 3, 1)]}


def wash(T, art, p):
    """The swell runs over the crown of the stone, lifts what stands there and runs off again."""
    x, top, _ = PLAN[art]['stone']
    for dx, dy, w in WASH.get(p, ()):
        T.put(box(x + dx, top + dy, x + dx + w - 1, top + dy), 'wi_noonlake', 8.6 if dy < 2 else 7.4)


# ---- the walker
INK = dict(h=('wi_hair', 3.0), s=('wi_skin', 7.6), S=('wi_skin', 8.6), n=('wi_skin', 8.8), m=('wi_skin', 3.0), M=('wi_skin', 5.8), e=('wi_hair', 0), r=('wi_skin', 6.2),
           a=('wi_cloth_rust', 4.6), A=('wi_cloth_rust', 6.0), q=('wi_cloth_rust', 3.2), b=('wi_cloth_white', 6.0), B=('wi_cloth_white', 7.4),
           C=('wi_cloth_plum', 6.0), c=('wi_cloth_plum', 5.0), k=('wi_cloth_plum', 3.4), l=('wi_denim', 3.4), L=('wi_denim', 2.0), f=('wi_iron', 1.4), v=('wi_cloth_white', 6.6), t=('wi_cloth_white', 5.0),
           y=('wi_paint_yellow', 5.4), Y=('wi_paint_yellow', 6.8), x=('wi_paint_yellow', 3.6), g=('wi_glaze', 5.6), G=('wi_glaze', 8.0), W=('wi_glaze', 10), i=('wi_glaze', 3.6))
HAT = ['...bB..', '...bb..', '.qaaAA.', 'qqaaAAA', 'qqaaAAA', 'bbbBBBB']
FACE = {'calm': ['hhssSS.', 'hhsseS.', 'hrsssSn', 'hssssM.', '..sss..'],
        'glad': ['hhssSS.', 'hhsseS.', 'hrsssSn', 'hsssSm.', '..sss..'],
        'wide': ['hhssSS.', 'hhsseS.', 'hrsssSn', 'hssssm.', '..sssS.']}
SCARF = '.tvvvv.'
BODY = ['.kccC..', 'kkccCC.', 'kkccCC.', 'kkcccCC', 'kkcccCC', 'kkcccCC', 'kkcccCC', 'kkccccC', '.LL.ll.', '.LL.ll.', '.LL.ll.', '.ff.fff']
# mittens by how they are held; the anchor is the wrist
MITT = {'up': (['..yY.', '..yyY', 'y.yyY', 'yyyyY', '.xyyY', '..ff.'], 2, 5), 'ahead': (['..yY..', 'fyyyyY', 'fxyyyY', '.xxyy.'], 0, 1), 'down': (['ff.', 'yyY', 'xyY', '.xy'], 1, 0)}
# the same mittens under a coat of ice: the wool shows through the middle, a clear rim stands round it
GLAZED = {'up': (['..gG.', '..yyG', 'g.yyW', 'gyyyG', '.gyyG', '..ff.'], 2, 5), 'ahead': (['..gG..', 'fyyyyG', 'fyyyyW', '.gggG.'], 0, 1)}


def mitten(T, kind, x, y, iced):
    rows, ax, ay = (GLAZED if iced else MITT)[kind]
    T.sprite(rows, round(x) - ax, round(y) - ay + len(rows) - 1, INK)


def arm(T, a, h, by, bend):
    e = ((a[0] + h[0]) / 2 + bend[0], (a[1] + h[1]) / 2 + bend[1])
    m = thick(a, e, 1.25, 1.1) | thick(e, h, 1.1, .8)
    T.put(m, 'wi_cloth_plum', 5.0 + by)
    T.put(shifted(m, 0, 1) & ~m & T.isa('wi_cloth_plum'), 'wi_cloth_plum', 3.2)


def walker(T, art, p):
    x, foot = PLAN[art]['walker']
    face, nod, near, how, iced, far = at_pose(TALE, p)
    top = foot - len(BODY) + 1
    if far:
        arm(T, (x + 1.6, top + 1.6), (x + far[0], top + far[1]), -1.4, (0, .8))
        mitten(T, 'ahead', x + far[0] + 1, top + far[1], False)
    T.sprite(BODY, x - 3, foot, INK)
    T.sprite(FACE[face], x - 3, top - 1 + nod, INK)
    T.sprite(HAT, x - 3, top - 6 + nod, INK)
    T.sprite([SCARF], x - 3, top, INK)
    hx, hy = x + near[0], top + near[1]
    arm(T, (x - .4, top + 1.8), (hx, hy), .6, {'up': (.8, 1.6), 'ahead': (0, .9), 'down': (.4, 0)}[how])
    mitten(T, how, hx + (how == 'ahead'), hy - (how == 'up'), iced)


ICE = ['..gG.', '..giG', 'g.giW', 'ggiiG', '.giiG', '.ggGG']
LYING = ['..gG...', 'giiigG.', 'giiiiiW', 'ggggGG.']


def ice_mitten(T, x, foot, low=0):
    """The coat of ice by itself, hollow, thumb and all; low: rows of it that are under water."""
    T.sprite(ICE[:len(ICE) - low], x, foot - low, INK)


# ---- the tale, by pose: face, nod, near hand (columns before the middle, rows from the shoulder), how it is held, ice on it, far hand
TALE = {0: ('glad', 0, (7, -3), 'up', 0, None), 6: ('wide', 0, (7, -3), 'up', 0, None), 9: ('glad', 0, (7, -3), 'up', 0, None), 11: ('glad', 0, (7, -3), 'up', 1, None),
        14: ('wide', 0, (7, -3), 'up', 1, None), 17: ('wide', 1, (6, 2), 'ahead', 1, None), 19: ('calm', 1, (8, 5), 'ahead', 1, None), 20: ('calm', 1, (8, 3), 'ahead', 1, None), 21: ('calm', 1, (8, 5), 'ahead', 1, None),
        22: ('wide', 1, (7, 4), 'ahead', 0, None), 24: ('calm', 1, (8, 3), 'ahead', 0, None), 26: ('glad', 0, (3, 7), 'down', 0, None), 29: ('glad', 0, (7, -3), 'up', 0, None)}
# the ice mitten: where it is, by pose
AWAY = {7: (3, -1), 8: (6, -2), 9: (8, -2), 10: (10, -3), 11: (12, -3), 12: (14, -2), 13: (16, -2), 14: (18, -2), 15: (20, -3), 16: (22, -3), 17: (24, -3), 18: (26, -2), 19: (28, -2), 20: (30, -3), 21: (32, -3), 22: (34, -3)}


def scene(p, art):
    p %= BEATS
    P = PLAN[art]
    T = Tones()
    sky(T, art)
    lake(T, art, p)
    island(T, art)
    x, top, _ = P['stone']
    im = np.zeros((N, N, 3))
    T.lay(im)
    tower(im, art)
    T = Tones()
    shoreline(T, art)
    causeway(T, art)
    if p in AWAY:
        ice_mitten(T, x + AWAY[p][0], top + AWAY[p][1] + (not art), 1)
    T.lay(im)
    spray(im, art, p)
    T = Tones()
    rocks(T, art)
    wash(T, art, p)
    if p < 7 or p >= 24:
        ice_mitten(T, x - 3, top)
    elif p in (22, 23):
        T.sprite(LYING, x - 4, top, INK)
    bough(T, *P['bough'])
    walker(T, art, p)
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the island in ice')


if __name__ == '__main__':
    skies = {'ice morning': [(y, pk.shade('wi_icemorning', s)) for y, s in PLAN[False]['sky'] if y < 26]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
