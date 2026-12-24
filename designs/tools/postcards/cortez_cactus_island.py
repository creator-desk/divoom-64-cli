"""cortez-cactus-island: three boobies fold up and dive one after another off a red desert island, and a fourth thinks it over on one blue foot, then the other; the Sea of Cortez, Mexico, for 19 March 2028, on a 64x64 LED panel.

The picture. Late low sun from the left on an island of red rock. Two giant cardon cacti, ribbed, gold on the sunny side and dark blue green on the other, stand far taller than anything else, with a small one further off. At their feet lies a crescent of pale sand with a violet kayak on it, its paddle leaning on the rock. The cove is pale turquoise at the sand and turns to deep blue. On a rock beside us sits a blue-footed booby.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). Three boobies fold up, drop like darts and go in, one three poses after the other, each with a white splash; they come up and float in a row. The fourth has watched. It lifts one blue foot, then the other, looks down once more, opens its wings, flies over the cove, climbs, folds and goes in with the biggest splash of all, while the three look up at it. It comes up with a fish, the only one that has one to show, carries it home, tips up its head and swallows it.

How the loop closes. The three fly one and the same round, three poses apart: water, take-off, climb, fold, drop, so the last frame runs into the first in the middle of their climb. The fourth flies back in view and stands on its rock again before the loop ends. The fish is eaten in view. Each ring on the water widens and fades.

The face. The tallest cactus stands whole at the right of the text and the second one below it. Clock and date stand on plain blue with the dark text pair. Everything above row 28 happens in the ten columns at the left edge: the three climb out over the left edge and come in again higher up, tip over there and drop, and only below row 28 do they come out under the text. Nothing changes at x 10-54 above row 28. The tale is the same in both versions.

Facts, each from a page that was read. San Diego Natural History Museum, field guide of Ocean Oasis, on the cardon: up to 20 m high, a trunk up to 1.5 m wide, 11 to 17 ribs. Wikipedia on the same cactus: a mature one averages about 10 m, 19.2 m is the record, the trunk is up to 1 m across, and it branches nearer its foot than a saguaro, with branches that may be as massive as the trunk. Wikipedia on San Pedro Martir Island in the Gulf of California: cardon dominates its plants, and blue-footed boobies nest there. Wikipedia on the booby: 81 cm long on average, a wingspan of up to 1.5 m, dives from 10 to 30.5 m and even 100 m, fish usually eaten under water. Animal Diversity Web on the booby: a wingspan of 152 cm on average, dives from up to 80 feet, a pale cinnamon-brown head with white streaks, a blue bill, bright blue feet. Audubon field guide: 80 to 90 cm long, 1.4 to 1.6 m across the wings. Wikipedia on the sea kayak: solo boats of 3 to 5.5 m.

Sizes. The island stands at about 4 px to the metre: the tallest cactus is 39 px in the art and 41 on the face, about 10 m, its trunk 6 px, 1.5 m; the kayak is 21 px, 5.2 m. The birds are nearer to us and so larger: 9 px across the wings in the air, about 6 px to the metre; the one on the rock is about 14 px high, about 20 px to the metre.

Where it departs from them. A dive here falls about 37 rows, 6 m at the birds' scale, less than a real one. The birds that dive are drawn at one size from the rock to the far side of the cove. A bird with a fish in its bill is the exception, since most are swallowed under water. The museum says that island cardons are often without a trunk; these have one, low and short. The island is invented.

New here: the ramps mx_cortezsky, mx_cardon, mx_cortez, mx_booby, mx_boobywhite, mx_bluefoot; the helpers `limb` (a ribbed stem along a path), `island`, `beach`, `shore`, `water`, `kayak`, `paddle`, `near_rock`, `splash`, `fly`, `drift`, `watcher`, and the birds.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'cortez-cactus-island'
FRAMES, SPEED = 48, 200
META = {"title": "Cactus Island", "category": "nature",
        "description": "Giant cardón cacti stand in the last sun on a red desert island in the Sea of Cortez, above a turquoise cove with a kayak on the sand. Three blue-footed boobies fold up and dive, one after another. The fourth lifts one blue foot, then the other, and thinks about it. "
                       "#seaofcortez #mexico #pixelart"}
# the series' text pairs: dark for hazy mornings, late gold and pale walls; light for dusk, deep shade, fir woods and dim rooms
TEXT = ('#0A1844', '#4A0C28')
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'mx_marigold': pk.make_ramp(['#5A1E34', '#A8441E', '#E8820E', '#FFB220', '#FFD860', '#FFF4B8']),
    'mx_jacaranda': pk.make_ramp(['#2A1E5C', '#583C96', '#8C66C8', '#B694E2', '#DAC4F2', '#F8EEFC']),
    'mx_dune': pk.make_ramp(['#5A4468', '#94727E', '#C8A08A', '#E6C69C', '#F8E4BC', '#FFF8E4']),
    'mx_redrock': pk.make_ramp(['#3A1636', '#74283A', '#B24A34', '#DC7E48', '#F4B678', '#FFE8C0']),
    'mx_cardon': pk.make_ramp(['#10243A', '#24484E', '#46705A', '#86A05E', '#D6C878', '#FFF0BC']),
    'mx_cortez': pk.make_ramp(['#0A2456', '#104E8A', '#1A8AAC', '#48BEB8', '#9CE0CA', '#F2F8E4']),
    'mx_booby': pk.make_ramp(['#1E1428', '#44302E', '#745040', '#A67C58', '#D6B48A', '#F6E6CA']),
    'mx_boobywhite': pk.make_ramp(['#3C4A70', '#7086A4', '#A8B8C6', '#DCDCD4', '#F8F2E2', '#FFFCF2']),
    'mx_bluefoot': pk.make_ramp(['#0A2460', '#0E54A8', '#1C90E0', '#54C0F4', '#A4E2FA', '#ECFAFC']),
    'mx_cortezsky': pk.make_ramp(['#2C549C', '#5486C0', '#82B0CC', '#C0CCB8', '#F4D49C', '#FFEEC4']),
    # ---- carried over from Italy's opener and through it from earlier series, colours unchanged
    'mx_haywood': pk.make_ramp(['#241C2E', '#483A46', '#766260', '#A28C7C', '#CEB89A', '#F6E4C0']),
    'mx_varnish': pk.make_ramp(['#2E1626', '#6A3226', '#AE622C', '#DC9640', '#F6CC7C', '#FFF2CC']),
})
# drawn in quarter steps
FINE = ('mx_cortez', 'mx_cortezsky',)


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


def at_pose(table, p):
    """The last entry at or before a pose."""
    return table[max(q for q in table if q <= p)]


# ---- the plan of each version
# sea: horizon; sand: rows of the beach's upper and lower edge at its middle; rock: the near rock's top; sky: (row, step) stops
PLAN = {
    True: dict(sea=29, sand=(39, 47), rock=59, sky=[(0, 1.0), (10, 2.2), (20, 4.4), (29, 7.6)]),
    False: dict(sea=37, sand=(45, 52), rock=60, sky=[(0, 2.4), (12, 2.7), (25, 3.4), (31, 5.2), (37, 7.6)]),
}
# the island's skyline (column, row), falling to the sea at the left
CREST = {
    True: [(11, 42), (13, 40), (16, 36), (19, 34), (22, 31), (25, 30), (28, 28), (33, 28), (37, 25), (42, 24), (47, 26), (52, 25), (57, 22), (63, 20)],
    False: [(9, 48), (11, 46), (15, 43), (18, 42), (21, 39), (25, 38), (28, 36), (33, 36), (37, 34), (42, 33), (47, 35), (52, 34), (57, 31), (63, 29)],
}
# each cactus: foot row, limbs back to front as (path of (column, row), width); the last limb is the trunk
CACTI = {
    True: [
        (33, [([(20.5, 34), (20.5, 26)], 2)]),
        (40, [([(29.5, 34), (25.5, 32.5), (24, 29), (24, 22)], 3), ([(30, 31), (34, 29), (35.5, 26), (35.5, 17)], 4), ([(30, 40), (30, 11)], 5)]),
        (39, [([(45, 27), (41, 25.5), (40, 23), (40, 18)], 3), ([(52, 33), (46.5, 30.5), (45, 27), (45, 15)], 5), ([(52, 35), (59, 33), (61, 29.5), (61, 21)], 4), ([(52.5, 39), (52.5, 5)], 6)]),
    ],
    False: [
        (41, [([(19.5, 42), (19.5, 35)], 2)]),
        (46, [([(32, 44), (28.5, 43), (27.5, 41), (27.5, 38)], 3), ([(32, 41), (35.5, 39.5), (36.5, 37), (36.5, 30)], 3), ([(32.5, 46), (32.5, 28)], 4)]),
        (40, [([(50, 34), (46.5, 33), (45.5, 31), (45.5, 28)], 3), ([(56, 38), (51.5, 36), (50, 32), (50, 18)], 4), ([(56, 38), (61, 36), (62, 33), (62, 24)], 4), ([(56.5, 40), (56.5, 4)], 6)]),
    ],
}
KAYAK = {True: (19, 45), False: (18, 51)}                                     # left end and foot row


def shore(art):
    """The beach's upper and lower edge at each column: a crescent, thin at both ends."""
    a, b = PLAN[art]['sand']
    x = XX[0]
    t = np.clip((x - 15) / 33, 0, 1)
    low = b - 6.0 * (2 * t - 1) ** 2 * np.where(t < .5, 1.0, .8)
    return np.round(np.full(N, a - 2.0)), np.round(low)


def limb(T, path, w, foot=None):
    """One stem of a cactus along a path from its root to its tip: ribs run lengthwise, the sun is on the left, the tip is round."""
    best, off, along = np.full((N, N), 1e9), np.zeros((N, N)), np.zeros((N, N))
    total = 0.0
    for (ax, ay), (bx, by) in zip(path, path[1:]):
        dx, dy = bx - ax, by - ay
        ln = np.hypot(dx, dy)
        t = np.clip(((XX - ax) * dx + (YY - ay) * dy) / ln ** 2, 0, 1)
        d = np.hypot(XX - ax - t * dx, YY - ay - t * dy)
        s = ((XX - ax) * -dy + (YY - ay) * dx) / ln                          # to the right of the way up
        near = d < best
        best, off, along = np.where(near, d, best), np.where(near, s, off), np.where(near, total + t * ln, along)
        total += ln
    on = best <= w / 2 - .02
    on &= ~((along >= total - .01) & (best > w / 2 - .35))                      # a rounder tip
    i = np.clip(np.floor(off + w / 2), 0, w - 1).astype(int)
    tone = np.array({2: [6.2, 3.0], 3: [7.4, 4.6, 2.2], 4: [7.6, 5.0, 4.2, 1.8], 5: [7.4, 5.0, 6.2, 3.2, 1.8], 6: [7.0, 8.0, 4.6, 5.8, 3.0, 1.6]}[w])[i]
    tip = along > total - .6
    T.put(on, 'mx_cardon', whole(tone + np.where(tip, .9, 0) - .8 * (vn(XX * 3, YY / 1.5, 1.0, 5) > .8), 2))
    if foot:                                                                   # old wood at the foot, grey and split
        wood = on & (YY > foot - (4 if w > 4 else 2) - 2 * (i % 2) - (i == 0))
        T.put(wood, 'mx_haywood', whole(np.interp(i, [0, w - 1], [7.4, 2.4]) - 1.2 * (vn(XX, YY / 3.0, 1.0, 9) > .6), 2))


def island(T, art):
    """Red rock in the last sun: broken beds that lean to the sea, lit faces to the left, wine shade to the right."""
    top = np.interp(XX, [a for a, _ in CREST[art]], [b for _, b in CREST[art]]) + 1.6 * (vn(XX / 2.3, 0 * XX, 1.0, 3) - .5)
    up, low = shore(art)
    foot = PLAN[art]['sand'][1]
    on = (YY >= np.round(top)) & (YY <= foot - np.round(1.6 * vn(XX / 3.0, 0 * XX, 1.0, 17)) - np.where(XX < 15, 4, 0)) & (XX >= 13)
    v = YY - top
    lean = YY + .22 * XX
    bed = vn(XX / 9.0, lean / 2.4, 1.0, 12) - .5
    block = vn(XX / 3.4 + YY / 6.0, lean / 3.0, 1.0, 14) - .5
    on &= ~((XX >= 12) & (XX <= 44) & (YY > low - 1))
    T.put(on, 'mx_redrock', whole(4.5 + 1.6 * bed + 2.4 * block - .05 * v + 1.3 * (v < 1.2) - .035 * (XX - 30), 2))
    # clefts, in shade on the side away from the sun
    for x, y0, y1, w in ((24, 0, 9, 1.4), (41, 2, 14, 2.0), (48, 5, 16, 1.4), (58, 3, 18, 2.4)):
        mid = x + .35 * v + 1.2 * (vn(YY / 2.4, 0 * YY + x, 1.0, 21) - .5)
        T.lift(on & (v >= y0) & (v <= y1) & (np.abs(XX - mid) <= w / 2), -1.8)
        T.lift(on & (v >= y0) & (v <= y1) & (XX - mid > w / 2) & (XX - mid <= w / 2 + 1), 1.0)


def beach(T, art):
    up, low = shore(art)
    on = (YY >= up) & (YY <= low) & (XX >= 15) & (XX <= 48)
    edge = up + 1 + np.round(1.8 * vn(XX / 3.0, 0 * XX, 1.0, 33))
    T.put(on & (YY >= edge), 'mx_dune', whole(4.6 + .8 * (vn(XX / 4.0, YY * 1.4, 1.0, 34) - .5) - .7 * (YY == low), 2))


def water(T, art, p):
    """The cove: pale turquoise by the sand, turquoise, then deep blue; far out the open sea lies dark under the horizon."""
    s = PLAN[art]['sea']
    _, low = shore(art)
    on = T.isa('mx_cortez') & (YY >= s)
    # how far from the sand, across and down
    d = np.full((N, N), 99.0)
    for c in range(16, 48):
        d = np.minimum(d, np.hypot((XX - c) / 1.25, np.maximum(0, YY - low[c]) * 1.0 + np.maximum(0, low[c] - YY) * 1.6))
    st = np.interp(d, [0, 2, 5, 9, 14, 20, 30], [7.4, 6.6, 5.6, 4.7, 3.7, 2.9, 2.3])
    st = st + .9 * (vn(XX / 6.0, YY / 1.6, 1.0, 41) - .5)
    st = st - (0 if art else .3)
    turn = 2 * np.pi * (p / BEATS + vn(XX / 5.0, YY * 1.3, 1.0, 43) * 2)
    dash = vn(XX / 4.4, YY * 2.3, 1.0, 42)
    st = st + np.where(dash > .74, .55 + .35 * np.sin(turn), 0) - np.where(dash < .2, .5, 0)
    st = np.where(YY == s, 1.6, st)
    T.put(on, 'mx_cortez', whole(np.clip(st, 1, 8), 4))
    lap = .5 + .5 * np.sin(2 * np.pi * p / BEATS * 2 + XX / 5.0)
    edge = on & shifted(~on, 0, 1) & (YY > s)
    T.put(edge, 'mx_cortez', whole(np.where(XX < 48, 7.6, 5.6) + .8 * lap, 2))


KAYAK_ROWS = ['..................aaa',
              '...........aaaaaabbb.',
              '.....aaaaoooobbbbbc..',
              'aaaaabbboooobbbbcc...',
              '.bbbbccccaaaccccd....',
              '...cccddddddddd......']


def kayak(T, art):
    """A violet kayak drawn up on the sand, its bow toward the water: a slim lens with a cockpit in it."""
    x, y = KAYAK[art]
    V = 'mx_jacaranda'
    T.put(box(x + 2, y + 1, x + 13, y + 1), 'mx_dune', 2.4)
    T.sprite(KAYAK_ROWS, x, y, {'a': (V, 7.6), 'b': (V, 5.6), 'c': (V, 4.2), 'd': (V, 2.0), 'o': (V, 0)})


PADDLE = ['...yy', '...yy', '...yz', '...s.', '..s..', '..s..', '..s..', '.s...', 'yz...', 'yy...', 'yy...']


def paddle(T, art):
    """Its paddle, stood in the sand and leaning on the rock."""
    x, y = KAYAK[art]
    T.sprite(PADDLE, x + 21, y - 2, {'y': ('mx_marigold', 7.6), 'z': ('mx_marigold', 5.6), 's': ('mx_varnish', 6.8)})


# ---- the birds, all drawn by hand, looking to the right; flipped for the other way
INK = {'b': ('mx_booby', 2.6), 'd': ('mx_booby', 1.2), 'm': ('mx_booby', 4.8), 'l': ('mx_booby', 6.6), 'w': ('mx_boobywhite', 8.6), 's': ('mx_boobywhite', 5.0),
       'h': ('mx_booby', 8.4), 'n': ('mx_booby', 6.8), 'k': ('mx_bluefoot', 2.6), 'e': ('mx_booby', .2), 'f': ('mx_bluefoot', 5.2), 'y': ('mx_bluefoot', 6.6), 'g': ('mx_bluefoot', 3.6), 'F': ('mx_boobywhite', 9.0), 'G': ('mx_boobywhite', 3.0)}
FLY = {
    'up': ['bb.......', '.bb...dd.', '.mbb.dd..', '..mbbd...', '..mmbwhh.', 'bbmwwwhek', '..fsww...'],
    'mid': ['.bb..dd...', '..bbbdd...', '...bmmbhh.', 'bbmwwwwhek', '...sww....'],
    'down': ['......hh..', 'bbmmwwwhek', '.bmmmwww..', 'bbmmb.....', '.bbb......', '..b.......'],
    'turn': ['b.......b', 'bb.....bb', '.bbm.mbb.', '..bmwmb..', '...whw...', '...sks...', '...f.f...'],
    'fold1': ['..bb.....', '.bbmb....', 'bb.mmb...', '...bmwwh.', '....wwhhe', '.....w.hk', '........k'],
    'fold2': ['b....b...', 'bb..bb...', '.bbmbb...', '..bmwb...', '..mwwm...', '...whw...', '...hhe...', '....hk...', '.....k...'],
    'dart': ['..b..', '.bbb.', '.bmb.', '.bmw.', '.bww.', '.mww.', '..hh.', '..eh.', '..k..', '..k..'],
}
FLOAT = {
    'float': ['.....hh.', '.....hek', 'b...hh..', 'bbmmww..', '.bbwwws.'],
    'gaze': ['.......k', '.....hk.', 'b....eh.', 'bbmmhw..', '.bbwwws.'],
    'rise': ['..hh.', '..hek', '.hh..', '.bw..', '.bww.'],
    'fish': ['..hh.F.', '..hekF.', '.hh..G.', '.bw....', '.bww...'],
}
# the one on the rock, larger because it is nearer; looks to the left. Head, body and feet are separate pieces.
HEAD = {
    'ahead': (0, 0, ['...hhn..', '..hehhn.', 'kkkhhnn.', '...hhnn.', '...hhnn.']),
    'down': (-1, 2, ['..hhnn..', '.hhhhnn.', '.hehnnn.', 'kkhh....', 'kk......']),
    'up': (0, 0, ['k.......', 'kkhhn...', '.khehn..', '..hhhnn.', '...hhnn.', '...hhnn.']),
    'far': (-1, 0, ['..hhn...', '.hehhn..', 'kkkhhnn.', '..hhhnn.', '...hhnn.']),
}
BODY = ['..wwwbm...', '.wwwwbbm..', '.wwwsbbbm.', '.wwwwbbbb.', '.wwwwsbbbb', '..wwwsbbbd', '...wwss.dd', '....ss...d']
WINGS = ['..dd.......ll', '..ddd....mmll', '...dd..bmmml.', '...ddd.bbmm..', '....dbbbmm...', '....bbbbm....', '....bbbb.....']
LEGS = {
    'both': ['.......g.g...', '.......g.g...', '.....fff.fff.', '....ffff.ffff'],
    'left': ['.yyy.........', '.yyyy........', '..yyyyg......', '....yygg.....', '.......gg....', '.........g...', '.........g...', '........fff..', '.......ffff..'],
    'right': ['.............', '.............', '.............', 'yyy..........', 'yyyyy..g.....', '.yyyyygg.....', '...yy..g.....', '......fff....', '.....ffff....'],
}


# ---- the tale
# One round of a bird: {pose since it tipped over: (view, middle column, middle row, looks left)}. Three birds fly it 3 poses apart; from 5 on they are in or on the water.
ROUND = {
    True: {0: ('fold1', 12, 9, True), 1: ('fold2', 9, 17, False), 2: ('dart', 9, 31, True), 24: ('up', 14, 49, True), 25: ('down', 8, 43, True), 26: ('turn', 4, 35, True), 27: ('up', 9, 28, False),
           28: ('down', 16, 23, False), 29: ('up', 22, 16, False), 30: ('turn', 22, 9, True), 31: ('mid', 17, 6, True)},
    False: {0: ('fold1', 5, 9, True), 1: ('fold2', 5, 17, False), 2: ('dart', 6, 32, True), 24: ('up', 14, 50, True), 25: ('down', 8, 44, True), 26: ('up', 5, 38, True), 27: ('down', 5, 31, True),
            28: None, 29: None, 30: None, 31: ('mid', 5, 7, False)},
}
STARTS = (31, 2, 5)                                                           # the pose in which each of the three tips over
HITS = {True: [(9, 52), (19, 55), (29, 58)], False: [(9, 54), (19, 57), (29, 60)]}   # where each goes in and comes up
# the fourth: on its rock, then in the air, under water, and home again
WATCH = {0: ('ahead', 'both', 0), 2: ('down', 'both', 0), 4: ('ahead', 'both', 0), 5: ('up', 'both', 0), 6: ('down', 'both', 0), 8: ('ahead', 'left', 0), 10: ('down', 'both', 0), 11: ('ahead', 'right', 0),
         13: ('down', 'both', 0), 14: ('far', 'both', 2), 28: ('ahead', 'both', 3), 29: ('ahead', 'both', 1), 30: ('up', 'both', 1), 31: ('up', 'both', 0)}         # head, feet, 1 a fish in the bill, 2 wings open, 3 both
AWAY = {
    True: {15: ('down', 44, 50, True), 16: ('up', 34, 45, True), 17: ('down', 25, 36, True), 18: ('up', 17, 26, True), 19: ('turn', 15, 15, True), 20: ('fold1', 15, 8, True), 21: ('fold2', 14, 18, False), 22: ('dart', 14, 36, True),
           26: ('up', 33, 43, False), 27: ('up', 49, 46, False)},
    False: {15: ('down', 44, 51, True), 16: ('up', 33, 46, True), 17: ('down', 21, 40, True), 18: ('up', 10, 33, True), 19: ('turn', 4, 20, True), 20: ('fold1', 5, 9, True), 21: ('fold2', 5, 18, False), 22: ('dart', 7, 36, True),
            26: ('up', 39, 42, False), 27: ('up', 49, 47, False)},
}
BIG_HIT = {True: (14, 54), False: (14, 56)}
PERCH = {True: (53, 59), False: (53, 60)}


def fly(T, view, x, y, left, fish=False):
    rows = FLY[view]
    w = max(map(len, rows))
    foot = int(round(y + len(rows) / 2))
    x0 = int(round(x - w / 2))
    T.sprite(rows, x0, foot, INK, left)
    if fish and view in ('up', 'mid', 'down'):
        r = next(i for i, q in enumerate(rows) if 'k' in q)
        T.sprite(['.F', 'FG'], x0 - 1 if left else x0 + w, foot - len(rows) + 2 + r, INK, left)


def splash(im, x, y, q, size):
    """Water thrown up where a bird went in: a crown that rises, opens and falls back, then rings that widen and fade. q: poses since."""
    white = np.array(pk.rgb(pk.shade('mx_cortez', 9.6)), float)
    pale = np.array(pk.rgb(pk.shade('mx_cortez', 7.4)), float)

    def lay(k, c):
        k = np.round(np.clip(k, 0, 1) * 5)[..., None] / 5
        im[:] = im + (c - im) * k
    if q < 6:
        h, k = [(3.0, .8), (9.0, 1), (10.0, .9), (7.0, .7), (3.5, .5), (1.5, .3)][q]
        h, open_ = h * size, [1.0, .9, 1.05, 1.2, 1.25, 1.25][q] * (.4 + .6 * size)
        # five jets that bend outward, of unlike height, with water showing between them
        jets = ((.25, 1.0), (-1.3, .66), (1.5, .50), (-2.4, .36), (2.6, .26))
        if size > 1:
            jets = ((.2, 1.0), (-.6, .82), (.95, .70), (-1.35, .62), (1.7, .46), (-2.2, .34), (2.4, .26))
        for i, (way, tall) in enumerate(jets):
            up = (y - YY) / (h * tall)
            mid = x + way * open_ * (.7 + 2.1 * np.clip(up, 0, 1.2) ** 1.4)
            half = .62 * (1.15 - .45 * up)
            on = (up >= 0) & (up <= 1)
            on |= (q in (1, 2)) & (np.abs(up - 1.0 - 1.6 / (h * tall)) < .5 / (h * tall))     # a drop flung off the tip
            if q >= 2:                                                         # it breaks into drops
                on &= vn(XX * 1.7, YY / 1.7 - q * 1.3, 1.0, 60 + i) > .18 + .09 * q
            lay(on * (np.abs(XX - mid) <= half) * k * np.where(up > .55, 1, .8), white if i < 3 else pale)
        lay((np.hypot((XX - x) / (2.2 * open_ + 1.5), (YY - y) / 1.1) < 1) * k, white)
    if q >= 1:
        r = (1.6 + 1.5 * q) * (.7 + .3 * size)
        d = np.hypot(XX - x, (YY - y) * 2.6)
        lay((np.abs(d - r) < 1.0) * (vn(XX / 2.5, YY, 1.0, 70 + q) > .25) * (YY >= y - 5) * np.clip(.62 - .07 * q, 0, 1), pale)


def near_rock(T, art):
    """The rock beside us that the fourth bird sits on: lit top, wine shade, a few white marks of birds."""
    r = PLAN[art]['rock']
    top = np.interp(XX, [46, 48, 51, 55, 59, 61, 63], [64, r + 3, r + 1, r, r, r - 1, r - 3]) + .9 * (vn(XX / 1.8, 0 * XX, 1.0, 51) - .5)
    on = YY >= np.round(top)
    v = YY - top
    T.put(on, 'mx_redrock', whole(6.2 - .75 * v + 1.8 * (vn(XX / 2.6 + YY / 3.0, YY / 1.6, 1.0, 52) - .5) - .05 * (XX - 44), 2))
    T.put(on & (v < 1.0) & (XX > 47), 'mx_redrock', 7.6)


def watcher(T, art, p):
    head, legs, fish = at_pose(WATCH, p)
    x, foot = PERCH[art]
    if fish & 2:
        T.sprite(WINGS, x + 1, foot - 8, INK)
    T.sprite(BODY, x, foot - 3, INK)
    T.sprite(LEGS[legs], x - 3, foot, INK)
    dx, dy, rows = HEAD[head]
    T.sprite(rows, x - 2 + dx, foot - 11 + dy, INK)
    if fish & 1:
        T.sprite(['F.', 'FG', 'FG', 'G.'], x - (3 if head == 'up' else 2) + dx, foot - (15 if head == 'up' else 11), INK)


def drift(hx, n, q):
    """The three paddle a little apart while they float and make room."""
    return hx + [-1, 5, 7][n] * min(1, max(0, (q - 7) / 9)) // 1


def birds(im, art, p):
    """Everything that flies, floats and splashes."""
    T = Tones()
    here = []
    for n, (start, (hx, hy)) in enumerate(zip(STARTS, HITS[art])):
        q = (p - start) % BEATS
        if q >= 3 and q < 15:
            here.append((hx, hy, q - 3, 1.0))
        spot = ROUND[art].get(q)
        if spot:
            view, x, y, left = spot
            if q == 2:
                x, y = (x + hx) / 2, y
            if q == 24:
                x, y = drift(hx, n, 23) - 2, hy - 5
            if q == 25:
                x, y = (drift(hx, n, 23) + ROUND[art][26][1]) / 2, y
            fly(T, view, x, y, left)
        elif 6 <= q < 24:
            sway = [0, 0, 1, 1, 0, 0][(p + n * 2) % 6]
            big = (p - 23) % BEATS
            if big < 5:
                sway = [-1, -1, 0, 1, 0][(big - n) % 5]
            if q > 21:
                sway = 0
            look = 'rise' if q == 6 else 'gaze' if 13 <= p <= 21 else 'float'
            rows = FLOAT[look]
            hx = drift(hx, n, q)
            T.sprite(rows, hx - 3, hy + sway, INK, n == 2 and look != 'gaze')
            T.put((YY == hy + sway + 1) & (np.abs(XX - hx - .5) < 4) & (vn(XX / 2.0, 0 * XX + p // 3, 1.0, 77) > .3), 'mx_cortez', 2.0)
    q = p - 23
    bx, by = BIG_HIT[art]
    if 0 <= q or p < 2:
        here.append((bx, by, q % BEATS, 1.75))
    if p in AWAY[art]:
        fly(T, *AWAY[art][p], fish=p >= 26)
    elif p == 25:
        T.sprite(FLOAT['fish'], bx + 2, by, INK)
    for h in here:
        splash(im, *h)
    if not 15 <= p <= 27:
        watcher(T, art, p)
    T.lay(im)


def still(art):
    """Everything that never moves, painted once: sky, far coast, rock, sand, cacti."""
    if art not in _STILL:
        P = PLAN[art]
        T = Tones()
        T.put(YY >= 0, 'mx_cortezsky', whole(sky_steps(P['sky'], YY), 4))
        far = P['sea'] - 1 - np.round(2.2 * vn(XX / 5.0, 0 * XX, 1.0, 81) * np.clip((XX + 2) / 9, 0, 1))
        T.put((YY >= far) & (YY < P['sea']), 'mx_dune', 1.8)
        T.put(YY >= P['sea'], 'mx_cortez', 2)
        for foot, limbs in CACTI[art][:1]:
            for path, w in limbs:
                limb(T, path, w)
        island(T, art)
        beach(T, art)
        for foot, limbs in CACTI[art][1:]:
            for i, (path, w) in enumerate(limbs):
                limb(T, path, w, foot if i == len(limbs) - 1 else None)
        _STILL[art] = T
    return _STILL[art].copy()


_STILL = {}


def scene(p, art):
    p %= BEATS
    T = still(art)
    water(T, art, p)
    kayak(T, art)
    paddle(T, art)
    near_rock(T, art)
    im = np.zeros((N, N, 3))
    T.lay(im)
    birds(im, art, p)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'cactus island')


if __name__ == '__main__':
    skies = {'late afternoon': [(y, pk.shade('mx_cortezsky', s)) for y, s in PLAN[False]['sky'] if y < 26]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
