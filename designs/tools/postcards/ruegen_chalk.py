"""ruegen-chalk: high chalk cliffs under a bare beech wood march away along a jade Baltic, and somebody on the shingle near us turns stones for fossils; Germany, held for 2029, on a 64x64 LED panel.

The picture. Early on a clear morning at the end of winter, from the shore, looking south along the coast. The sun is low over the sea, outside the picture at the left: the seaward edges of the buttresses are cream and pale gold, the sides
toward us and the gullies lilac and slate blue, crossed by thin broken lines of flint. Slumped chalk lies in fans at their feet with fallen trunks. On top a copper-brown wood, bare, a grey trunk here and there, some beeches leaning out
over the edge with roots in the air. The sea is deep blue-green far out, jade nearer, milky under the cliffs, and washes over dark flint shingle. The hunter crouches on the open beach in a yellow jacket and a plum bobble hat, a small
hammer and a rucksack beside them. A common gull works along the wash.

The story, once a loop (48 frames of 200 ms, on the shared three-frame beat). Frame 0: an ammonite held up to the light. They look at it once more, lay it back on the shingle where it was and roll the stone back over it for the next person;
sit up and watch the one larger wave run up the beach and draw back, while the gull runs ahead of it, hops up over the last of it and comes down where it was. Then they turn the nearer stone: nothing under it, and it goes back. They
turn the farther one, and there is the ammonite, and up it goes.

How the loop closes. Everything is put back by hand in plain view: both stones and the ammonite end where they lay, so the next round finds the same ammonite under the same stone. (Nothing may be taken from the shore of the national
park there, so laying it back is also the right thing to do.) The larger wave has drawn back and the shingle has dried before the last pose; the small crests come in three to a loop and the far water slides whole periods.

The face. Plain still sky behind clock and date, de_day 2.1 to 2.8; the cliffs are drawn again, lower, under row 27, the nearest one rising beside the date at columns 55 to 63.

The place, from written sources: the chalk coast of Jasmund on Ruegen, up to 118 m high, chalk with flints in layers, beech wood to the edge, trunks and chalk falling to the beach. This is an invented stretch in that manner, not a known view.

Scale. A level eye 1.6 m over the beach (1.3 m on the face), 60 px to a radian. The hunter, 3.5 m off at 17 px a metre, is 20 rows crouching with the hat, a little over a metre. The gull, 0.42 m, is 11 columns, about one and a half times its
true size there. The near cliff stands some 160 m away across a small bay, 28 rows or about 75 m high, its beeches 15 to 20 m; nobody is near its foot. The ammonite, 5 px across, is some three times a large one's true size, so that its
coil reads.

From the series' opener (rhine_castle.py): the de_* ramps, the dark text pair, beat, vn, pvn, ease, whole, colours, Tones, box, shifted. Its own: `headland` (a chalk cliff from its crests, with spurs, flint lines and a wood), `LEAN`,
`sea` and `runup` (short crests and a thin sheet of water by metres from the water's edge), `shingle`, `hunter` with its parts and poses, `GULL`, and the ramps de_kreide, de_beechwood and de_flint.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'ruegen-chalk'
FRAMES, SPEED = 48, 200
META = {"title": "Chalk Cliffs", "category": "nature",
        "description": "A clear late-winter morning on the island of R\u00fcgen: white chalk cliffs and bare leaning beeches above a jade Baltic, and somebody on the shore finds a fossil sea urchin among the flints, holds it up "
                       "to the light and lays it back. #ruegen #baltic #pixelart"}
# the series' dark text pair, for pale skies
TEXT = ('#081640', '#4C0C2A')

pk.register_ramps({                     # copied from rhine_castle.py, the series' opener
    'de_day': pk.make_ramp(['#3A6090', '#6594BE', '#92B9D3', '#BBD2DA', '#E4DFCB', '#FFF2DA']),
    'de_sand': pk.make_ramp(['#3A3E50', '#6C6868', '#9E8E78', '#C8B08A', '#E8D2A6', '#FFF0CC']),
    'de_baltic': pk.make_ramp(['#17405A', '#2A6A7C', '#4A9496', '#7EBAAC', '#B8DAC6', '#EEF4DE']),
    'de_foam': pk.make_ramp(['#3C546A', '#6C8898', '#A0B6BA', '#CEDAD4', '#EEECDE', '#FFFAEC']),
    'de_bark': pk.make_ramp(['#1A1626', '#362E3A', '#5A4A48', '#84705C', '#B4997A', '#E8D2AC']),
    'de_beech': pk.make_ramp(['#262A3C', '#4A5060', '#767A80', '#A6A49A', '#D2C8AE', '#F6E8CA']),
    'de_timber': pk.make_ramp(['#1A1420', '#38282E', '#5E4238', '#8C664A', '#BE946A', '#EECC9C']),
    'de_iron': pk.make_ramp(['#0C1020', '#1E2434', '#363E4E', '#5A626C', '#8E9090', '#D0C8B4']),
    'de_paint_yellow': pk.make_ramp(['#4E3038', '#966430', '#DA9C2C', '#FCCB46', '#FFE78C', '#FFF9D4']),
    'de_cloth_plum': pk.make_ramp(['#22143E', '#482A66', '#76468C', '#A67CB6', '#D6B6D8', '#F6ECF0']),
    'de_heron': pk.make_ramp(['#141A2C', '#303C54', '#56687E', '#8496A6', '#BEC8CA', '#F8F2E4']),
    'de_skin': pk.make_ramp(['#30162A', '#66342E', '#A05C3C', '#D69262', '#F6C29A', '#FFE8D2']),
    'de_hair': pk.make_ramp(['#120E16', '#2C1E22', '#563628', '#885A38', '#C0905C', '#ECD8B0']),
    'de_denim': pk.make_ramp(['#141C34', '#263654', '#42587C', '#6C84A0', '#A2B4C0', '#DEE4DE']),
    'de_cloth_yellow': pk.make_ramp(['#4C303A', '#926232', '#D49A30', '#F8C84C', '#FFE692', '#FFF8D6']),
    'de_cloth_teal': pk.make_ramp(['#0E2A48', '#125870', '#1C8C92', '#4EC0B4', '#A2E2CE', '#EAF8EA']),
    # ---- this picture's own
    # chalk in low sun: slate blue (0-2) and lilac (3-5) in the shade, a rosy turn (6), cream to pale gold in the light (8-10)
    'de_kreide': pk.make_ramp(['#26345A', '#4C5E8A', '#838CB2', '#C4B2B8', '#F2D6A2', '#FFF2D0']),
    # a bare beech wood: plum dark (0-2), copper brown (3-6), rust gold where the sun reaches the twigs (7-9)
    'de_beechwood': pk.make_ramp(['#1C1628', '#3A2432', '#623A3A', '#8E5842', '#BE8456', '#EAC08C']),
    # flint shingle: wet blue-black (0-2), slate (3-5), dry grey-buff (7-9)
    'de_flint': pk.make_ramp(['#111A2C', '#25334A', '#44526A', '#6E7884', '#A8A69C', '#E6DCC4']),
})
FINE = ('de_day', 'de_baltic', 'de_foam')                 # quarter steps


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


def shifted(mask, dx, dy):
    """A mask moved by whole pixels (dx right, dy down), nothing wrapping round."""
    out = np.zeros_like(mask)
    h, w = mask.shape
    ys, xs = slice(max(0, dy), min(h, h + dy)), slice(max(0, dx), min(w, w + dx))
    yo, xo = slice(max(0, -dy), min(h, h - dy)), slice(max(0, -dx), min(w, w - dx))
    out[ys, xs] = mask[yo, xo]
    return out


def pvn(x, y, period, seed=0):
    """Smooth value noise that repeats every `period` cells in x, so that what drifts by whole periods closes its loop."""
    x0, y0 = np.floor(x), np.floor(y)
    tx, ty = x - x0, y - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    a, b = _hash(x0 % period, y0, seed), _hash((x0 + 1) % period, y0, seed)
    c, d = _hash(x0 % period, y0 + 1, seed), _hash((x0 + 1) % period, y0 + 1, seed)
    return (a + (b - a) * tx) * (1 - ty) + (c + (d - c) * tx) * ty


# ---- the plan of each version: columns and rows on the panel

# horizon: its row; eye: metres over the beach; vx: the column straight ahead; shore: the water's edge at rest, (column, row) at the left and right edge of the panel;
# heads: the headlands from far to near. Each: left, the seaward profile from its top to its foot, (column, row); top, the cliff's edge, (column, row) from left to right; foot, the foot's row at its left and right end;
# aretes, the crests down its face, each (column at the top, column at the foot, how wide its lit side is, 0..1, the row where it begins); wood, how tall the beeches stand; far, 0 near to 1 hazy; flint, (row at column 0, slope) of the flint lines
PLAN = {
    True: dict(horizon=34, eye=1.6, vx=30.0, shore=((0, 52.4), (64, 44.0)),
               sky=[(0, 0.7), (9, 1.3), (18, 2.8), (26, 5.2), (32, 7.6), (34, 8.2)],
               heads=[dict(left=[(7, 30), (6, 32), (4, 35)], top=[(7, 30), (12, 28.6), (20, 27.5), (30, 26)], foot=(35, 35), aretes=[(13, 11.5, .5, 0), (20, 18, .4, 0)], wood=1.6, far=0.62, flint=[]),
                      dict(left=[(16, 23), (15, 27), (14, 30), (11, 35)], top=[(16, 23), (19, 21.6), (24, 21.8), (29, 19.6), (40, 17)], foot=(35, 36), aretes=[(22, 19, .40, 0), (31, 29, .45, 0), (40, 36, .4, 0)], wood=3.4, far=0.34,
                           flint=[(23.5, .1), (28, .1)]),
                      dict(left=[(32, 13), (31.4, 17), (29.5, 20), (29, 25), (27, 29), (23.5, 37)], top=[(32, 13), (35, 11.5), (38, 12.6), (43, 10), (47, 10.6), (53, 7.6), (58, 8.6), (64, 6)], foot=(37, 38),
                           aretes=[(41.5, 36.5, .40, 0), (45, 43, .55, 25), (54.5, 49, .32, 0), (58, 56, .55, 21), (69, 62.5, .42, 0)], wood=7.0, far=0.0,
                           flint=[(9.5, .13), (14.5, .13), (17.5, .13), (23, .13), (25, .13)])],
               fans=[(33, 31, 6, 38), (47, 29, 8, 39), (58, 30.5, 6, 39)],
               logs=[[(38, 38), (39, 38), (40, 37), (41, 37), (42, 36)], [(52, 39), (53, 39), (54, 39), (55, 38), (56, 38)]],
               leaning=[(32, 13, 'out'), (43, 10, 'low'), (53, 8, 'out')]),
    False: dict(horizon=41, eye=1.3, vx=30.0, shore=((0, 55.5), (64, 48.5)),
                sky=[(0, 2.1), (12, 2.3), (25, 2.8), (32, 4.6), (37, 7.0), (41, 8.2)],
                heads=[dict(left=[(7, 38), (6, 39), (4, 42)], top=[(7, 38), (12, 37), (20, 36), (30, 35)], foot=(42, 42), aretes=[(13, 11.5, .5, 0), (20, 18, .4, 0)], wood=1.2, far=0.62, flint=[]),
                       dict(left=[(17, 33), (16, 36), (13, 42)], top=[(17, 33), (22, 32), (30, 31), (42, 30)], foot=(42, 43), aretes=[(22, 19.5, .42, 0), (30, 28, .35, 0), (36, 35, .5, 0)], wood=2.0, far=0.34, flint=[(34, .1)]),
                       dict(left=[(39, 32), (38, 34), (37.5, 37), (35, 44)], top=[(39, 32), (41, 31.6), (47, 31), (52, 29.6), (56, 25), (59, 23), (64, 20)], foot=(44, 44),
                            aretes=[(48, 45, .4, 0), (57, 53.5, .42, 0), (66, 62, .38, 0)], wood=3.4, far=0.0, flint=[(27.5, .12), (33, .12)])],
                fans=[(41, 40, 4, 44), (56, 38.5, 6, 45)],
                logs=[[(46, 44), (47, 44), (48, 43), (49, 43)]],
                leaning=[(18, 33, 'small')]),
}
FOCAL = 60.0


def line_at(pts, x):
    return np.interp(x, [a for a, _ in pts], [b for _, b in pts])


def ground(art):
    """For each pixel below the horizon: how far away it lies on the level beach (metres), and how far to the right."""
    P = PLAN[art]
    z = FOCAL * P['eye'] / np.maximum(YY + 0.5 - P['horizon'], 0.4)
    return z, (XX + 0.5 - P['vx']) * z / FOCAL


# ---- what stands still: sky, cliffs, wood

def headland(T, H, n):
    """One headland of chalk: crests running down it with a lit side toward the sun, at the left, and a side in shade; flint lines; the beech wood along its top."""
    r = np.arange(N) + 0.0
    prof = sorted((b, a) for a, b in H['left'])
    left = np.interp(r, [a for a, _ in prof], [b for _, b in prof])
    left = left + 0.9 * (vn(r / 2.1, 0 * r, 1.0, 11 + n) - 0.5) * (1 - 0.6 * H['far'])
    top = line_at(H['top'], XX) + 1.3 * (1 - H['far']) * (vn(XX / 2.4, 0 * XX, 1.0, 21 + n) - 0.5)
    r0, r1 = H['top'][0][1], max(H['foot'])
    foot = np.interp(XX, [left[int(H['foot'][0])], N], H['foot'])
    on = (XX >= np.round(left)[:, None]) & (YY >= np.round(top)) & (YY <= foot)
    # the crests: at each row their columns, wandering a little, each with its own bends
    k = np.clip((r - r0) / (r1 - r0), 0, 1)
    crest = [left]
    side = [0.0]
    for i, (a, b, s, _) in enumerate(H['aretes']):
        crest.append(a + (b - a) * k + (2.4 * (vn(r / 5.0, 0 * r, 1.0, 31 + 7 * n + i) - 0.5) + 1.2 * (vn(r / 1.9, 0 * r, 1.0, 61 + 7 * n + i) - 0.5)) * (1 - 0.6 * H['far']))
        side.append(s)
    crest.append(np.full(N, 74.0))
    side.append(0.45)
    # a spur that begins part way down: above that row it is laid on the crest after it, so that its lit side has no width there
    for i in range(len(H['aretes']) - 1, -1, -1):
        begin = H['aretes'][i][3]
        crest[i + 1] = np.where(r < begin, crest[i + 2], np.where(r < begin + 3, (crest[i + 1] * (r - begin + 1) + crest[i + 2] * (begin + 3 - r)) / 4, crest[i + 1]))
    step = np.full((N, N), 3.0)
    for i in range(len(crest) - 1):
        a, b = crest[i][:, None], crest[i + 1][:, None]
        m = (XX + 0.5 >= a) & (XX + 0.5 < b)
        u = np.clip((XX + 0.5 - a) / np.maximum(b - a, 1), 0, 1)
        turn = 1 - side[i + 1] * (0.75 + 0.5 * vn(YY / 3.0, 0 * YY, 1.0, 91 + 5 * n + i))
        shade = 3.9 - 1.8 * u / np.maximum(turn, 0.2)                    # darker toward the gully
        lit = 7.4 + 1.5 * (u - turn) / np.maximum(1 - turn, 0.2)         # brightest at the crest
        step = np.where(m, np.where(u < turn, shade, lit), step)
    # broken faces: tall slanting slabs, a little lighter or darker
    slab = vn((XX + 0.35 * YY) / 2.1, YY / 5.0, 1.0, 101 + n) - 0.5
    step = step + 1.5 * slab * (1 - H['far'])
    lit = step > 5.6
    for i, (a, slope) in enumerate(H['flint']):
        # a line of flints: dark, thin, broken, at the tilt of the beds
        row = a + slope * XX + 1.6 * (vn(XX / 9.0, 0 * XX + i, 1.0, 111) - 0.5)
        there = vn(XX / 3.2, 0 * XX + 3 * i, 1.0, 113 + n) > 0.34
        step = np.where((np.round(row) == YY) & there, step - np.where(lit, 3.4, 1.8), step)
    # the seaward edge takes the sun whole
    edge = (XX - np.round(left)[:, None] < 1) & on
    step = np.where(edge, np.maximum(step, 8.2), step)
    # weathered brown just under the turf, streaming a little way down
    under = on & (YY - np.round(top) < 1 + 2.4 * (1 - H['far']) * vn(XX / 1.6, 0 * XX, 1.0, 121 + n) ** 2)
    f = H['far']
    step = step * (1 - f) + (5.2 + 0.42 * (step - 5.2)) * f              # haze: less shade, less light
    T.put(on, 'de_kreide', whole(step, 2))
    T.put(under & (f < 0.3), 'de_beechwood', whole(np.where(lit, 5.6, 3.0), 2))
    # the wood
    h = H['wood']
    tall = h * (0.62 + 0.75 * vn(XX / (3.1 if h > 5 else 1.9), 0 * XX, 1.0, 133 + n)) + 0.9 * (1 - f) * (vn(XX / 1.2, 0 * XX, 1.0, 141 + n) - 0.5)
    first = left[int(np.clip(round(r0), 0, N - 1))]
    tall = tall * np.clip(0.45 + (XX - first) / 5.0, 0, 1)
    up = np.round(top) - YY                                              # 1 for the row just over the edge
    wood = (up >= 1) & (up <= np.maximum(np.round(tall), 1)) & (XX >= np.round(first))
    crown = up / np.maximum(tall, 1)
    s = 1.6 + 2.6 * crown + 1.7 * (vn(XX / 2.3, YY / 2.6, 1.0, 151 + n) - 0.5) + 0.5 * np.clip(1 - (XX - first) / 8.0, 0, 1)
    s = s + np.where(wood & (up >= np.round(tall)), 1.0, 0)                # the last twigs, thin against the sky
    T.put(wood, 'de_beechwood', whole(s * (1 - f) + 4.2 * f, 2))
    if h > 3:
        # a few smooth grey trunks catching the sun between the dark ones, leaning this way and that
        x = first + 2.2
        i = 0
        while x < N:
            t0 = float(np.interp(x, [a for a, _ in H['top']], [b for _, b in H['top']]))
            lean = (_hash(i, 3, 161 + n) - 0.62) * 0.5
            for j in range(1, 1 + int(h * (0.35 + 0.35 * _hash(i, 4, 161)))):
                q = (int(round(t0 - j)), int(round(x + lean * j)))
                if 0 <= q[0] < N and 0 <= q[1] < N and wood[q]:
                    T.dot(q[1], q[0], 'de_beech', 5.2 if _hash(i, 5, 161) > 0.45 else 3.6)
            x += 2.6 + 3.4 * _hash(i, 6, 161 + n)
            i += 1
    return on


# beeches hanging over the edge: the trunk leans out to the sea, the crown is a haze of twigs, roots hang bare from the turf. t twigs, T darker, b trunk, B its lit side, r roots; the 'x' marks the cliff's edge
LEAN = {
    'out': (['.tt........',
             'tTtt.t.....',
             '.tTTtt.....',
             'ttTbTtt....',
             '..tTBb.....',
             '....tBb....',
             '......Bb...',
             '.......Bbb.',
             '........xbb',
             '........r.r',
             '.......r..r',
             '..........r'], 8, 8),
    'low': (['..tt......',
             'tTtTtt....',
             '.tTBbt....',
             '...tBbb...',
             '......Bbb.',
             '.......xbb',
             '.......r.r',
             '......r...'], 7, 5),
    'small': (['.tt....',
               'tTTt...',
               '.tBb...',
               '...Bb..',
               '....xb.',
               '....r.r'], 4, 4),
}
LEAN_INK = dict(t=('de_beechwood', 5.0), T=('de_beechwood', 3.0), b=('de_bark', 2.4), B=('de_beech', 6.4), x=('de_bark', 2.0), r=('de_bark', 1.6))


def far_shore(T, art):
    """What the cliffs have let fall at their feet: fans of slumped chalk, flints, fallen trunks."""
    P = PLAN[art]
    f0 = P['heads'][-1]
    x0 = f0['left'][-1][0]
    base = f0['foot'][1]
    strip = (YY >= base - 0.5) & (YY <= base + 1) & (XX >= x0 + 1)
    T.put(strip, 'de_flint', whole(6.0 + 2.0 * (vn(XX / 2.7, YY, 1.0, 172) - 0.5), 2))
    for i, (x, r, wide, foot) in enumerate(P['fans']):
        k = np.clip((YY - r) / (foot - r), 0, 1)
        half = wide * k ** 1.25 * (0.85 + 0.3 * vn(YY / 1.7, XX * 0 + (XX > x), 1.0, 175 + i))
        on = (YY >= r) & (YY <= foot) & (np.abs(XX - x) <= half)
        u = (XX - x) / np.maximum(half, 1)
        T.put(on, 'de_kreide', whole(np.where(u < -0.15 + 0.3 * (vn(XX / 1.5, YY / 1.5, 1.0, 177) - 0.5), 7.4, 4.8) + 1.2 * (vn(XX / 1.8, YY / 1.4, 1.0, 176) - 0.5), 2))
    for log in P['logs']:
        for i, (x, y) in enumerate(log):
            T.dot(x, y, 'de_bark', 3.0 if i % 3 else 4.6)


def still(art):
    P = PLAN[art]
    T = Tones()
    glow = 0.9 * np.clip(1 - np.hypot((XX - 2) / 26.0, (YY - P['horizon']) / 9.0), 0, 1)
    T.put(YY < P['horizon'] + 1, 'de_day', line_at(P['sky'], YY) + np.where(YY < (0 if art else 28), 0, glow))
    for n, H in enumerate(P['heads']):
        headland(T, H, n)
    for x, y, kind in P['leaning']:
        rows, cx, cy = LEAN[kind]
        T.sprite(rows, x - cx, y - cy + len(rows) - 1, LEAN_INK)
    far_shore(T, art)
    return T


# ---- the sea

def offshore(art):
    """Metres from the resting water's edge, positive out to sea, and metres along it."""
    P = PLAN[art]
    z, x = ground(art)

    def at(q):
        d = FOCAL * P['eye'] / (q[1] - P['horizon'])
        return np.array([(q[0] - P['vx']) * d / FOCAL, d])
    a, b = at(P['shore'][0]), at(P['shore'][1])
    t = (b - a) / np.hypot(*(b - a))
    along = (x - a[0]) * t[0] + (z - a[1]) * t[1]
    out = (z - a[1]) * t[0] - (x - a[0]) * t[1]
    return out + 0.16 * (vn(along / 0.8, 0 * along, 1.0, 201) - 0.5) + 0.5 * (vn(along / 3.1, 0 * along, 1.0, 202) - 0.5), along


WASH = (10, 15, 16, 23)                # the one larger wave: it starts up the beach, is highest, turns, and has drawn back


def swell(p, up, full, down, end):
    """0 to 1 and back over poses, eased: rises from `up` to `full`, falls from `down` to `end`."""
    return float(ease((p - up) / (full - up)) * (1 - ease((p - down) / (end - down))))


def runup(art, along, p):
    """How far up the beach the water has run at pose p, in metres."""
    small = 0.10 * np.sin(2 * np.pi * (3 * p / BEATS - along / 5.0))
    k = np.clip((along - RUN[art][0]) / RUN[art][1], -1, 1)
    return small + RUN[art][2] * swell(p, *WASH) * (1 - 0.72 * ease(k)) * (0.92 + 0.16 * vn(along / 0.5, 0 * along, 1.0, 205))


RUN = {True: (2.4, 3.6, 2.0), False: (2.2, 3.4, 1.7)}


def sea(T, art, p, S):
    """The Baltic: deep blue-green far out, jade nearer, milky at the chalk's foot; short crests coming in; a thin sheet of water running up the shingle and back. Returns the mask of water."""
    P = PLAN[art]
    h = P['horizon']
    z, _ = ground(art)
    out, along = offshore(art)
    run = runup(art, along, p)
    water = (YY >= h) & (out > -run) & ~((S.name >= 0) & (YY < h + 7) & ~S.isa('de_day'))
    d = YY - h
    s = 1.3 + 3.1 * ease((d - 1) / 9.0) + 0.5 * np.clip((XX - 14) / 30.0, 0, 1)
    # the far water: long soft patches, sliding whole periods
    s = s + 1.0 * (pvn((XX / 6.0 + 12 * p / BEATS) % 12, YY / 1.3, 12, 211) - 0.5) * np.clip(d / 3.0, 0.3, 1)
    # milky where the chalk clouds it, under the near cliffs
    foot = P['heads'][-1]['foot'][1]
    x0 = P['heads'][-1]['left'][-1][0]
    milk = np.clip(1 - np.abs(YY - foot - 2.0) / (3.6 + 1.6 * vn(XX / 7.0, 0 * XX, 1.0, 212)), 0, 1) * ease((XX - x0 + 5) / 9.0)
    s = s + 2.5 * milk
    # crests coming in, short ones, each its own length
    warp = 0.9 * vn(along / 1.7, 0 * along, 1.0, 215) + 0.35 * vn(along / 0.6, 0 * along, 1.0, 216)
    a = out / 1.9 + 3.0 * p / BEATS + warp
    n = np.floor(a)
    c = a - n
    here = vn(along / 1.5 + 17.3 * (n % 3), 0 * along + 5.7 * (n % 3), 1.0, 217)
    near = np.clip((17.0 - z) / 9.0, 0, 1) * (out > 0.25)
    face = np.exp(-((c - 0.30) / 0.16) ** 2)
    lip = np.exp(-((c - 0.50) / 0.10) ** 2)
    s = s + near * np.clip(2.2 * (here - 0.28), 0, 1) * (-1.3 * face + 2.0 * lip)
    # the sheet on the beach: thin, the shingle's dark showing through
    thin = np.clip(1 - (out + run) / 1.5, 0, 1) * ease((0.7 - out) / 0.5)
    s = s - 1.7 * thin
    T.put(water, 'de_baltic', np.clip(s, 0.6, 8.2))
    crest = water & (near > 0.25) & (here > 0.56) & (np.abs(c - 0.52) < 0.055 + 0.05 * near)
    crest = crest & shifted(crest, 1, 0) | crest & shifted(crest, -1, 0)
    crest = crest & (shifted(crest, 1, 0) & shifted(crest, -1, 0) | shifted(crest, 1, 0) & shifted(crest, 2, 0) | shifted(crest, -1, 0) & shifted(crest, -2, 0))
    T.put(crest, 'de_foam', 6.2)
    # foam: the edge of the sheet, and a second broken line behind it
    ragged = vn(along / 0.32, 0 * along, 1.0, 221)
    rim = water & ~shifted(water, 0, -1) & (YY > h + 7)
    T.put(rim & (ragged > 0.22), 'de_foam', whole(6.6 + 1.6 * ragged, 4))
    rim2 = water & (np.abs(out + run - 0.42 - 0.2 * ragged) < 0.10) & (vn(along / 0.55, 0 * along, 1.0, 222) > 0.5)
    rim2 = rim2 & (shifted(rim2, 1, 0) & shifted(rim2, -1, 0) | shifted(rim2, 1, 0) & shifted(rim2, 2, 0) | shifted(rim2, -1, 0) & shifted(rim2, -2, 0))
    T.put(rim2, 'de_foam', 5.0)
    return water


def shingle(T, art, p):
    """The beach near us: flints, rounded, larger toward us, dark where they are wet, a white lump of chalk or a rusty one here and there."""
    P = PLAN[art]
    h = P['horizon']
    out, along = offshore(art)
    z, x = ground(art)
    # cells of a size on the ground, wider than deep: a point in each, jittered
    u, v = x / 0.27, 8.0 * np.log(np.maximum(YY + 0.5 - h, 0.5))
    best, second = np.full((N, N), 9.0), np.full((N, N), 9.0)
    who, dv, du = np.zeros((N, N)), np.zeros((N, N)), np.zeros((N, N))
    for j in (-1, 0, 1):
        for i in (-1, 0, 1):
            cu, cv = np.floor(u) + i, np.floor(v) + j
            pu, pv = cu + 0.2 + 0.6 * _hash(cu, cv, 231), cv + 0.2 + 0.6 * _hash(cu, cv, 232)
            d = np.hypot(u - pu, 1.15 * (v - pv)) * (0.8 + 0.5 * _hash(cu, cv, 233))
            closer = d < best
            second = np.where(closer, best, np.minimum(second, d))
            who, dv = np.where(closer, _hash(cu, cv, 234), who), np.where(closer, v - pv, dv)
            du = np.where(closer, u - pu, du)
            best = np.minimum(best, d)
    wet = np.maximum(np.clip(1 - (-out - 0.1) / 0.8, 0, 1), wetness(art, along, out, p))
    s = 3.8 + 1.4 * (who - 0.5) + np.where((dv < -0.12) & (du < 0.12), 0.8, np.where((dv > 0.15) | (du > 0.3), -0.5, 0)) - np.where(second - best < 0.12, 1.0, 0)
    s = s - 1.5 * wet + 0.9 * np.clip((-out - 1.5) / 2.0, 0, 1)
    s = np.where(wet > 0.6, s + 1.6 * ((who > 0.82) & (dv < -0.1)), s)  # a wet one shines
    T.put(YY >= h + 5, 'de_flint', whole(s, 2))
    # nothing bright where the stones of the story lie
    plain = (np.hypot((XX - 21) / 22.0, (YY - 60) / 5.0) < 1)
    plain |= (XX > 27) & (XX < 52) & (YY > h + 9)
    plain |= np.hypot((XX - 58) / 8.0, (YY - 54) / 7.0) < 1
    who = np.where(plain, 0.7, who)
    pale = (who > 0.935) & (second - best >= 0.13) & (YY >= h + 5)
    T.put(pale, 'de_kreide', whole(np.where(dv < -0.1, 6.4, 4.4) - 1.6 * wet, 2))
    buff = (who > 0.40) & (who < 0.50) & (second - best >= 0.13) & (YY >= h + 5)
    T.put(buff, 'de_sand', whole(np.where(dv < -0.1, 4.0, 2.8) - 1.4 * wet, 2))
    rust = (who < 0.05) & (XX > 52) & (second - best >= 0.13) & (YY >= h + 5)
    T.put(rust, 'de_beechwood', whole(np.where(dv < -0.1, 5.6, 4.0) - 1.2 * wet, 2))


def wetness(art, along, out, p):
    """How wet the last wave has left the beach, 0..1: wet where it ran, drying until the end of the loop."""
    reach = np.max([runup(art, along, q) for q in range(BEATS)], axis=0)
    ran = np.clip((out + reach) / 0.25, 0, 1)
    dry = 1 - ease((p - 22) / 9.0) if p >= WASH[1] else 0.0
    return ran * dry


# ---- the one who looks for fossils

# drawn in parts, so that head, back and arm move apart from each other: they crouch side on, facing the light and the water at the left.
# H hat, h its shade, c the pale cuff, b bobble, k hair, S skin in the light, s skin, t skin in shade, e eye, m mouth; J jacket in the light, j jacket, d its shade, D its folds; P, p, q trousers; O, o, x boots
HEAD = {
    'level': ['...bb....',
              '..HbbHh..',
              '.HHHHHhh.',
              '.ccccccC.',
              '.Ssssskk.',
              '.sesstkk.',
              '.Ssssttk.',
              '..smtt...',
              '...tt....'],
    'down': ['....bb...',
             '...HbbHh.',
             '..HHHHHhh',
             '.cHHHHHhh',
             '.sccccCkk',
             '.Sessskkk',
             '.sSsstkk.',
             '..msttt..',
             '....tt...'],
    'up': ['....bb...',
           '...HbbHh.',
           '..HHHHhh.',
           '.cccHHhh.',
           'SsscccCk.',
           'Sesstkkk.',
           '.ssstkk..',
           '.mmtt....',
           '...tt....'],
}
BODY = {
    # crouching with the back bent over the stones
    'bent': ['....JJJjj........',
             '...JJJjjjjj......',
             '...JJjjjjjjjj....',
             '...JjjjjjjjjdD...',
             '....jjjjjjjjjdD..',
             '....PPDjjjjjddD..',
             '...PPPPpDdjjjdD..',
             '...PPpppppDddDq..',
             '....Ppqppppppqq..',
             '....Ppq.qpppqq...',
             '....OOo..qqOoo...',
             '...OOOoo..OOoox..'],
    # sitting back on the heels
    'sat': ['.....JJJjj.......',
            '....JJJjjjj......',
            '....JJjjjjjj.....',
            '....JJjjjjjjj....',
            '....JjjjjjjjdD...',
            '....PDjjjjjjdD...',
            '...PPPPpDjjjdD...',
            '...PPpppppDddDq..',
            '....Ppqppppppqq..',
            '....Ppq.qpppqq...',
            '....OOo..qqOoo...',
            '...OOOoo..OOoox..'],
}
INK = dict(H=('de_cloth_plum', 4.6), h=('de_cloth_plum', 2.8), c=('de_cloth_plum', 8.4), C=('de_cloth_plum', 6.8), b=('de_cloth_plum', 6.4), k=('de_hair', 1.0), S=('de_skin', 5.6), s=('de_skin', 4.6), t=('de_skin', 3.4), D=('de_cloth_yellow', 2.0),
           e=('de_hair', 0.0), m=('de_skin', 2.4), J=('de_cloth_yellow', 7.4), j=('de_cloth_yellow', 5.6), d=('de_cloth_yellow', 3.6), P=('de_denim', 5.4), p=('de_denim', 4.0), q=('de_denim', 2.4),
           O=('de_timber', 6.4), o=('de_timber', 4.4), x=('de_timber', 2.6))
# each pose: head and its shift from its place, body, hand from the shoulder of the body that does not lean further, (right, down)
POSE = {
    'show': ('up', (0, 0), 'sat', (-9, -5)),
    'raise': ('level', (0, 0), 'sat', (-9, -1)),
    'near': ('down', (-1, 1), 'sat', (-8, 1)),
    'lay': ('down', (-3, 2), 'bent', (-11, 6)),
    'watch': ('level', (0, 0), 'sat', (-4, 5)),
    'reach': ('down', (-3, 2), 'bent', (-7, 7)),
    'lift': ('down', (-2, 1), 'bent', (-8, 4)),
    'far': ('down', (-3, 2), 'bent', (-11, 6)),
    'tilt': ('down', (-3, 2), 'bent', (-13, 4)),
    'push': ('down', (-3, 2), 'bent', (-12, 5)),
}
LEAN_IN = {6: 1, 7: 2, 8: 2, 9: 2, 10: 1, 24: 1, 25: 2, 26: 2, 27: 1}         # how far the back bends on toward the farther stone, pose by pose
BONE = 5.9                                                                  # half an arm, shoulder to elbow and elbow to hand, the same in every pose


def hunter(T, x0, foot, pose, lean):
    """The fossil hunter, 17 columns wide with the boots on row `foot`, back and head `lean` columns further forward. Returns where the hand is."""
    head, (hx, hy), body, hand = POSE[pose]
    rows = BODY[body]
    top = foot - len(rows) + 1
    for i, row in enumerate(rows):
        T.sprite([row], x0 - max(0, lean - (i > 2)) * (i < 5), top + i, INK)
    T.sprite(HEAD[head], x0 + 2 + hx - lean, top + hy, INK)
    # the arm, two pixels thick: sleeve lit above, folded dark below; the elbow hangs below the way from the shoulder to the hand
    sx, sy = x0 + 6 - (body == 'bent'), top + 2
    x, y = sx + hand[0], sy + hand[1]
    sx -= lean
    far = np.hypot(x - sx, y - sy)
    assert far <= 2 * BONE, ('out of reach', pose, round(float(far), 1))
    out = np.sqrt(BONE ** 2 - far ** 2 / 4) / far
    elbow = int(np.floor((sx + x) / 2 + (y - sy) * out + 0.5)), int(np.floor((sy + y) / 2 - (x - sx) * out + 0.5))
    way = pk.line(sx, sy, *elbow) + pk.line(*elbow, x, y)[1:]
    for u, v in way[:-1]:
        T.dot(u, v + 1, 'de_cloth_yellow', 3.4)
        T.dot(u + 1, v + 1, 'de_cloth_yellow', 3.4)
    for u, v in way[:-1]:
        T.dot(u, v, 'de_cloth_yellow', 8.0)
        T.dot(u + 1, v, 'de_cloth_yellow', 6.4)
    for q, s in (((x, y), 5.8), ((x + 1, y), 4.8), ((x - 1, y + 1), 5.2), ((x, y + 1), 4.4), ((x + 1, y + 1), 3.6)):        # three pixels wide at the fingers
        T.dot(q[0], q[1], 'de_skin', s)
    return x, y


PACK = ['..tTt...',
        '.t...t..',
        '.TTTTt..',
        'TTTTTtd.',
        'TTTTTtd.',
        'tttttdd.',
        'TTgTTtd.',
        'TTgTTtd.',
        'TTTTttd.',
        '.ddddd..']
PACK_INK = dict(T=('de_cloth_teal', 4.6), t=('de_cloth_teal', 3.2), d=('de_cloth_teal', 1.4), g=('de_cloth_teal', 7.0))
HAMMER = ['..iI...',
          '.iIwW..',
          '.II.wW.',
          '.....wW']
HAMMER_INK = dict(i=('de_iron', 9.0), I=('de_iron', 6.4), W=('de_timber', 8.0), w=('de_timber', 5.4))
SPOT = {True: dict(hunter=(35, 61), pack=(54, 60), hammer=(49, 63), stones=(30, 22), row=61, gull=(3, 61)), False: dict(hunter=(35, 62), pack=(54, 61), hammer=(49, 63), stones=(30, 22), row=62, gull=(3, 62))}
# flints from the chalk: dark glass with a crust of white
STONE = {
    'near': ['..wWgg.',
             '.WgggGd',
             'wgGGGGd',
             '.ddddd.'],
    'near up': ['...ggG.',
                '..gggGd',
                '.WgGGGd',
                'wWgGGd.',
                '.wwdd..'],
    'far': ['.WWwg..',
            'WwgggG.',
            'gggGGGd',
            '.ddddd.'],
    'far up': ['..WWg..',
               '.WwggG.',
               '.WgggGd',
               'wggGGd.',
               'gGGd...',
               '.dd....'],
    'far over': ['..ggg..',
                 '.gggGG.',
                 'gWgGGGd',
                 '.wWwwd.'],
}
STONE_INK = dict(w=('de_kreide', 6.4), W=('de_kreide', 8.4), g=('de_flint', 7.0), G=('de_flint', 5.4), d=('de_flint', 0.8))
# an ammonite: one ribbed whorl winding in, open at its mouth
AMMONITE = ['.LlL.',
            'LddlL',
            'ldLdl',
            'LddLd',
            '.lLlL']
AMMONITE_INK = dict(L=('de_sand', 8.6), l=('de_sand', 6.8), d=('de_sand', 2.4))


def story(p):
    """What the hunter does at pose p: (pose, near stone, far stone, where the ammonite is: 'under', 'open', 'hand')."""
    if p <= 3 or p == 31:
        return 'show', 'near', 'far over', 'hand'
    if p == 4 or p == 30:
        return 'raise', 'near', 'far over', 'hand'
    if p == 5 or p in (28, 29):
        return 'near', 'near', 'far over', 'hand'
    if p in (6, 7, 27):
        return 'lay', 'near', 'far over', 'open'
    if p in (8, 26):
        return 'push', 'near', 'far over', 'open'
    if p in (9, 25):
        return 'tilt', 'near', 'far up', 'open'
    if p in (10, 24):
        return 'far', 'near', 'far', 'under'
    if p in (20, 23):
        return 'reach', 'near', 'far', 'under'
    if p in (21, 22):
        return 'lift', 'near up', 'far', 'under'
    return 'watch', 'near', 'far', 'under'


# a common gull: white head and breast, grey back, black wing tips, yellow bill and legs
GULL = {
    'stand': ['..www......',
              '.wkwww.....',
              'yywwwwg....',
              '..swwggggg.',
              '..wwwgggggK',
              '..swwwggKKw',
              '...ssssss..',
              '....l..l...',
              '....l..l...',
              '...ll.ll...'],
    'peck': ['...........',
             '...........',
             '......gg...',
             '..wwwggggg.',
             '.wkwwwggggK',
             '.wwwwwwgKKw',
             'yy.ssssss..',
             'y...l..l...',
             '....l..l...',
             '...ll.ll...'],
    'run a': ['.www.......',
              'wkwww......',
              'ywwwwg.....',
              '.swwgggg...',
              '..wwwgggggK',
              '..sswwgggKK',
              '...ssssss..',
              '...l...l...',
              '..l.....l..',
              '.ll........'],
    'run b': ['.www.......',
              'wkwww......',
              'ywwwwg.....',
              '.swwgggg...',
              '..wwwgggggK',
              '..sswwgggKK',
              '...ssssss..',
              '....ll.....',
              '....l.l....',
              '...ll......'],
    'up': ['.......KK..',
           '..K...KgG..',
           '..GK..ggG..',
           '..sG.gggG..',
           '.wwsgggG...',
           'wkwwwggg...',
           'ywwwwwggww.',
           '...ssswww..'],
    'down': ['.ww........',
             'wkww.......',
             'ywwwgggg...',
             '..swwggggww',
             '...ssgggGw.',
             '.....gggG..',
             '......ggGK.',
             '.......GK..',
             '........K..'],
}
GULL_INK = dict(w=('de_foam', 8.4), s=('de_foam', 5.4), k=('de_hair', 0.0), y=('de_paint_yellow', 6.4), g=('de_heron', 6.4), G=('de_heron', 5.0), K=('de_heron', 0.8), l=('de_paint_yellow', 4.6))


def gull_at(p):
    """The gull at pose p: (drawing, columns right of its place, rows up, facing right). It works along the wash, runs before the wave, hops up over the last of it and comes back down where it was."""
    way = {8: ('stand', 0, 0, 1), 9: ('run a', 1, 0, 1), 10: ('run b', 3, 0, 1), 11: ('run a', 5, 0, 1), 12: ('run b', 7, 0, 1), 13: ('up', 8, 3, 1), 14: ('down', 8, 7, 1), 15: ('up', 7, 9, 0), 16: ('down', 6, 9, 0), 17: ('up', 4, 8, 0),
           18: ('down', 2, 6, 0), 19: ('up', 1, 3, 0), 20: ('stand', 0, 0, 0), 24: ('peck', 0, 0, 0), 25: ('peck', 0, 0, 0), 4: ('peck', 0, 0, 0), 5: ('peck', 0, 0, 0)}
    return way.get(p, ('stand', 0, 0, 0))


def folk(T, art, p):
    F = SPOT[art]
    pose, near, far, fossil = story(p)
    T.sprite(PACK, F['pack'][0], F['pack'][1], PACK_INK)
    a, b = F['stones']
    r = F['row']
    if fossil == 'open':
        T.sprite(AMMONITE, b + 2, r, AMMONITE_INK)
    T.sprite(STONE[far], b - (7 if far == 'far over' else 2 if far == 'far up' else 0), r - (1 if far == 'far up' else 0), STONE_INK)
    if near == 'near':
        T.sprite(STONE['near'], a, r + 1, STONE_INK)
    x, y = hunter(T, *F['hunter'], pose, LEAN_IN.get(p, 0))
    T.sprite(HAMMER, F['hammer'][0], F['hammer'][1], HAMMER_INK)
    if near == 'near up':
        T.sprite(STONE['near up'], x - 5, y + 2, STONE_INK)
        T.dot(x, y, 'de_skin', 5.8)                                         # the thumb on the stone
        T.dot(x + 1, y, 'de_skin', 4.8)
    if fossil == 'hand':
        T.sprite(AMMONITE, x - 2, y, AMMONITE_INK)
    kind, right, up, flip = gull_at(p)
    T.sprite(GULL[kind], F['gull'][0] + right, F['gull'][1] - up, GULL_INK, bool(flip))


def scene(p, art):
    S = still(art) if art not in _STILL else _STILL[art]
    _STILL[art] = S
    T = S.copy()
    B = Tones()
    shingle(B, art, p)
    out, _ = offshore(art)
    beach = (YY >= PLAN[art]['horizon'] + 7) & (B.step >= 0)
    for name in B.names:
        m = beach & (B.name == B.index(name))
        T.put(m, name, B.step)
    sea(T, art, p, S)
    folk(T, art, p)
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


_STILL, _CACHE = {}, {}


def film(art):
    """The 48 frames, on the shared beat of three: two that may change and a third that holds."""
    if art not in _CACHE:
        poses = [np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)]
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'shore')


if __name__ == '__main__':
    skies = {'morning': [(y, pk.shade('de_day', s)) for y, s in PLAN[False]['sky'] if y < 28]}
    assert min(pk.contrast(rgb(t), rgb(pk.shade('de_day', i / 10))) for t in TEXT for i in range(20, 60)) >= 4.55
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
