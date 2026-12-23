"""harbour-bridge-ferry: a small wooden ferry slips under Sydney's great steel arch at sunrise, and a pelican on a pile gets its feet wet; Australia, the third design, on a 64x64 LED panel.

The picture. The harbour bridge stands across the panel with the first gold behind it. Below its level deck lie low wooded points, a few plain roofs and two small sails. A ferry of the picture's own (navy hull, coral line, honey timber cabin, yellow funnel) crosses in front, and near us an
Australian pelican stands on an old pile.

The view. We look due east from the water off Balmain's eastern point, about 1.1 km from the middle of the bridge, with the picture plane laid along the bridge; so the near truss keeps its true shape and both halves are alike. The opera house lies some 650 m south-east of the middle of the bridge,
beyond Dawes Point. Worked out from the coordinates, its nearest edge would come about 330 m right of the arch's middle, and the panel ends there on the face and sooner in the art: it is out of the frame, and nothing of it is drawn. The sun comes up at about 119 degrees, further right still, which is
why the light lies on everything's right side and on the water at the right.

The bridge, by number. Both chords, the posts, the hangers and the diagonals are worked out from the distance to the middle column. The art has 14 panels of 5 columns, the face 12 of 4 (the real arch has 28). Each panel has one diagonal, and the diagonals of the two halves mirror each other. The left end
of the art's arch lies beyond the panel. Only the near truss is drawn.

The story, once a loop (48 frames at 200 ms, on a three-frame beat). The ferry sails off to the left. Its wave comes down the water, slaps up the pile and wets the pelican's feet; the perch rocks and the bird throws its wings open. It folds them, turns its head and glares after the boat. Then it looks up, sees
the next ferry already on its way out from under the bridge, and sinks its head between its shoulders.

How the loop closes. Two like ferries run a shuttle. One comes out from behind the south pylon, where the city's quay lies, and is under the arch while the other leaves the panel at the left. After 32 poses the second is where the first one was. Nothing sails backwards. A ferry is in sight for 49 poses, so for 17
of them there are two. The water's pattern moves four cells in 32 poses and repeats every four.

The face. The crown of the arch stands on row 27, below the date; the clock and date have plain blue sky and the light text pair.

Scale. Art: 7.2 m to a column along the bridge and 5.9 m to a row, so heights are drawn 1.2 times too large; face: 10.5 m and 8.3 m, 1.26 times. The truss at the crown is 4 rows (art) and 3 (face), about 24 m instead of 18, so that sky shows through it. The ferry is about 26 m long: 26 columns in the art when it
passes us, 19 on the face; under the bridge it is 5 to 7, up to twice its true size there, or it would be a speck. The pelican is 20 columns from tail to bill, about 1.7 m.

Facts, from written sources: span 503 m, top 134 m above the water, 49 m clear below the deck, truss 18 m deep at the crown and 57 m at the ends, four granite-faced pylons 89 m high. Not from a source: the shapes of the far points, and the ferry, which is invented.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'harbour-bridge-ferry'
FRAMES, SPEED = 48, 200
META = {"title": "Harbour Morning", "category": "creative",
        "description": "A small wooden ferry slips under Sydney's great steel arch at sunrise and out into the gold. Its wake slaps an old pile, and the pelican on top throws its wings open, glares after the boat and sees the next one coming. "
                       "#australia #sydney #pixelart"}
# the series' text pairs: light for the violet top of a sunrise or sunset, storm, dusk and night; dark for morning and late skies
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    'au_foam': pk.make_ramp(['#5C5A8C', '#9084AC', '#C4AABC', '#EACBC0', '#FCE6CC', '#FFF9EC']),
    'au_headland': pk.make_ramp(['#141A38', '#232C4A', '#38465A', '#5A6A64', '#969672', '#E0CC94']),
    'au_steel': pk.make_ramp(['#161E3C', '#303E58', '#586A7C', '#8C989C', '#C8BCA4', '#FFEBC4']),
    'au_pylon': pk.make_ramp(['#2C2A48', '#5A5468', '#8C8286', '#BEAC98', '#E6D0AC', '#FFF2D2']),
    'au_timber': pk.make_ramp(['#1E1628', '#3E2C36', '#6A4A40', '#9A7054', '#CAA076', '#F0D4A6']),
    'au_brick': pk.make_ramp(['#2A1630', '#562C38', '#8A4840', '#B87054', '#DEA47C', '#FAD8B0']),
    'au_canvas': pk.make_ramp(['#443C64', '#7C7288', '#B2A298', '#DCC8A8', '#F6E6C6', '#FFFAE6']),
    'au_glass': pk.make_ramp(['#101C36', '#22385A', '#426484', '#749AB0', '#B2CCCE', '#ECF4EA']),
    'au_lamp': pk.make_ramp(['#381A36', '#7A3638', '#C26C34', '#F2A648', '#FFD684', '#FFF5D6']),
    'au_paint_red': pk.make_ramp(['#340E2E', '#6E1A34', '#AC2E34', '#DC5040', '#F69470', '#FFD8B8']),
    'au_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
    'au_paint_blue': pk.make_ramp(['#121C4A', '#20407C', '#3A6CAE', '#6C9CC8', '#AACADC', '#ECF2E8']),
    'au_paint_rose': pk.make_ramp(['#42204C', '#82406A', '#C06882', '#E896A0', '#FAC4BC', '#FFEADC']),
    'au_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'au_pelican': pk.make_ramp(['#12142C', '#3A3C58', '#787C98', '#B4B4BE', '#E6DED0', '#FFFAEA']),
    'au_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'au_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'au_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'au_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'au_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'au_goldsky': pk.make_ramp(['#122C5C', '#22528A', '#7698AE', '#E0BE9A', '#F9C874', '#FFF0C2']),
    'au_haze': pk.make_ramp(['#35507A', '#5F7E9E', '#97A6AE', '#CDBB9C', '#F2D09A', '#FFEEC4']),
    'au_goldwater': pk.make_ramp(['#0E2350', '#1A4674', '#37789A', '#A4B8B2', '#F2CC8C', '#FFF0C4']),
})
FINE = ('au_goldsky', 'au_goldwater', 'au_foam')   # quarter steps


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


def curve(pts, x):
    """A line through (x, row) points, straight between them (in any order of x)."""
    pts = sorted(pts)
    return np.interp(x, [p[0] for p in pts], [p[1] for p in pts])


def sky_steps(stops, rows):
    """The sky's step at each row, from (row, step) stops."""
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])


def pvn(x, y, period, seed=0):
    """Smooth value noise that repeats every `period` cells in x, so that what drifts by whole periods closes its loop."""
    x0, y0 = np.floor(x), np.floor(y)
    tx, ty = x - x0, y - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    a, b = _hash(x0 % period, y0, seed), _hash((x0 + 1) % period, y0, seed)
    c, d = _hash(x0 % period, y0 + 1, seed), _hash((x0 + 1) % period, y0 + 1, seed)
    return (a + (b - a) * tx) * (1 - ty) + (c + (d - c) * tx) * ty


# ---- the ferry, sailing left, drawn once for each distance. h hull, d its shaded foot, s the coral line, t varnished timber, T the same in the sun, g a lit window, G the wheelhouse glass, r roof, R roof in the sun, f funnel, F its lit side, D its dark top, c deck edge, p q u v people, k their heads
INK = {'h': ('au_paint_blue', 1.6), 'd': ('au_paint_blue', 0.6), 's': ('au_paint_red', 5.6), 't': ('au_timber', 4.4), 'T': ('au_timber', 7.0), 'n': ('au_timber', 2.6), 'g': ('au_lamp', 7.4), 'G': ('au_glass', 4.6), 'm': ('au_glass', 2.4),
       'r': ('au_paint_cream', 5.4), 'R': ('au_paint_cream', 9.0), 'c': ('au_paint_cream', 4.0), 'f': ('au_paint_yellow', 4.0), 'F': ('au_paint_yellow', 7.4), 'D': ('au_paint_blue', 1.0),
       'p': ('au_cloth_red', 5.0), 'q': ('au_cloth_teal', 5.4), 'u': ('au_cloth_white', 6.0), 'v': ('au_cloth_plum', 4.0), 'k': ('au_skin', 4.6), 'j': ('au_skin', 2.6), 'l': ('au_skin', 7.4), 'H': ('au_paint_blue', 4.6)}
FERRY = {
    26: ['...............DD.........',
         '...............fF.........',
         '....rrrrrR.....fF..rrrR...',
         '....tGGGtT.....fF..tmmT...',
         '....tGGktT.j.l.fF..tmmT...',
         '....tttttT.p.q.fF..tttT...',
         '...rrrrrrrrrrrrrrrrrrrrR..',
         '..l.tggtggtggtggtggtggT.k.',
         '..u.tggtggtggtggtggtggT.v.',
         'H.ccccccccccccccccccccccc.H'[:26],
         'hhhhhhhhhhhhhhhhhhhhhhhhhH',
         '.sssssssssssssssssssssssH.',
         '..dddddddddddddddddddddd..'],
    19: ['...........DD......',
         '...........fF......',
         '..rrrrR....fF.rrrR.',
         '..tGGtT.j.lfF.tmmT.',
         '..tttttTpTqfF.tttT.',
         '..rrrrrrrrrrrrrrrR.',
         '.l.tgtggtggtggtgT.k',
         '.u.tgtggtggtggtgT.v',
         'hhhhhhhhhhhhhhhhhhH',
         '.sssssssssssssssss.',
         '..ddddddddddddddd..'],
    14: ['........D.....',
         '........F.....',
         '..rrR...F.rrR.',
         '..tGT.k.F.tmT.',
         '.rrrrrrrrrrrR.',
         '..tggtggtggT..',
         'hhhhhhhhhhhhhH',
         '.ssssssssssss.',
         '..dddddddddd..'],
    10: ['.....D....',
         '.rr..F.rR.',
         '.tG..F.tT.',
         '.rrrrrrrR.',
         '..ggtggtT.',
         'hhhhhhhhhH',
         '.dddddddd.'],
    7: ['.r.F.R.',
        '.rrrrR.',
        '.gtgtg.',
        'hhhhhhH'],
    5: ['.rFR.',
        '.gtg.',
        'hhhhH'],
}

# ---- the pelican, facing right. w white in the light, s white in shade, S deeper shade, K black wing, k black with sheen, W the white panel of the wing, b bill, B its lit ridge, o pouch, y the yellow ring, e eye, L leg
FEATHER = {'w': ('au_pelican', 8.8), 'W': ('au_pelican', 8.2), 's': ('au_pelican', 6.4), 'S': ('au_pelican', 4.6), 'K': ('au_pelican', 0.5), 'k': ('au_pelican', 2.0), 'b': ('au_paint_rose', 6.6), 'B': ('au_paint_rose', 8.6), 'o': ('au_paint_rose', 5.0),
           'y': ('au_paint_yellow', 6.4), 'e': ('au_pelican', 0.0), 'L': ('au_steel', 3.4), 'x': ('au_pelican', 2.6)}
HEAD = {
    'rest': ['...www........',
             '..swwww.......',
             '..swwyewBB....',
             '..swwwwbbbBBB.',
             '..sww.oobbbbbb',
             '..sww..ooooo..',
             '..sww.........',
             '.swww.........'],
    'up': ['...www........',
           '..swwww.......',
           '..swwyewBBBBB.',
           '..swwwwbbbbbbb',
           '..sww.oooooo..',
           '..sww..ooo....',
           '..sww.........',
           '..sww.........',
           '..sww.........',
           '.swww.........'],
    'slump': ['...www........',
              '..swwww.......',
              '..swxxewB.....',
              '..swwwwbbBB...',
              '.sswwwoobbBBB.',
              '.sswww.ooobbbb'],
}
HEAD['back'] = ['........www....',
                '.......wwwws...',
                '....BBwxxwws..',
                '.BBBbbbeywws..',
                'bbbbbboowwws..',
                '..ooooo.wwws..',
                '........wwws..',
                '........wwww..']
BODY = ['......kKSsssswww..',
        '....KKKWWWsswwwww.',
        '..KKKKKKWWWsswwww.',
        '.KKKKKKKKKWssswww.',
        'KKKKKKkkkKsssswW..',
        'kKKKkkSssssssww...',
        '.K...SSsssssss....',
        '.......SL..sL.....',
        '......LLL.LLL.....']
OPENBODY = ['........SsssswwW..',
            '......SssssswwwwW.',
            '....sssssssswwwww.',
            '..KSsssssssssswww.',
            '.KKSSsssssssssww..',
            'KKK.SSsssssssww...',
            '.K...SSsssssss....',
            '.......SL..sL.....',
            '......LLL.LLL.....']


# ---- the plan of each version

# hor: the row of the far shore's water; base: the bridge's own waterline; cx: the arch's middle column; pan: columns to a panel; half: panels on each side of the middle; up: rows to a metre; sky: (row, step) stops; feet: the row of the pelican's feet; foot: how far below `hor` each size of ferry floats
PLAN = {
    True: dict(hor=33, base=34, cx=22, pan=5, half=7, up=0.17, crown=4, sky=[(0, 0.4), (7, 1.3), (13, 2.8), (19, 5.0), (26, 6.7), (33, 7.8)], feet=56, bird=5, foot={26: 7, 19: 5, 14: 3, 10: 2, 7: 2, 5: 1},
               way=[(0, 62), (6, 57), (12, 52), (18, 47), (24, 43), (30, 40), (32, 34), (49, -17)], long=[(0, 5), (9, 7), (15, 9), (20, 12), (25, 17), (30, 23), (32, 26)]),
    False: dict(hor=42, base=43, cx=32, pan=4, half=6, up=0.12, crown=3, sky=[(0, 0.4), (14, 1.1), (25, 1.9), (28, 3.6), (32, 6.0), (37, 7.2), (42, 8.0)], feet=59, bird=4, foot={19: 8, 14: 5, 10: 3, 7: 2, 5: 1},
                way=[(0, 61), (6, 57), (12, 53), (18, 50), (24, 47), (30, 47), (32, 41), (50, -13)], long=[(0, 5), (12, 7), (20, 9), (25, 12), (30, 16), (32, 19)]),
}


def heights(t):
    """The top chord of the arch in metres above the water at t from -1 to 1 along the span, 134 at the crown and 67 at the ends, and how far the truss has deepened from its 18 metres there towards its 57 at the ends (0 to 1)."""
    return 134 - 76 * t ** 2 + 9 * t ** 4, t ** 2


def sky(T, art):
    P = PLAN[art]
    glow = np.exp(-(((XX - 66) / 22.0) ** 2 + ((YY - P['hor'] + 2) / 13.0) ** 2))
    st = sky_steps(P['sky'], YY) + 1.6 * glow * (YY > (0 if art else 25))
    T.put(YY < P['hor'] + 1, 'au_goldsky', whole(st, 4))
    for i, (x, y, a, b) in enumerate([(50, 4.4, 13, 1.5), (30, 2.2, 8, 0.9), (5, 6.6, 10, 1.1), (59, 9.4, 7, 0.8)] if art else [(3, 21.4, 7, 0.8), (61, 23.4, 6, 0.8)]):
        u = (XX - x) / a
        thick = b * np.sqrt(np.clip(1 - u * u, 0, 1)) * (0.5 + 1.0 * vn(XX / 3.4, 0 * XX, 1.0, 40 + i))
        on = np.abs(YY - y) < thick
        T.put(on, 'au_haze', 2.0)
        T.put(on & ~shifted(on, 0, -1), 'au_haze', 6.0 if x < 40 else 7.4)


def shores(T, art):
    """Far points low on the water, paler with distance, with haze at their feet: wooded ones, and plain roofs among the trees at the left. The nearer ground the bridge stands on closes both ends."""
    P = PLAN[art]
    h, c, e = P['hor'], P['cx'], P['pan'] * P['half']
    far = curve([(0, 2.0), (12, 2.6), (24, 3.8), (33, 4.3), (42, 3.4), (50, 2.6), (64, 3.4)], XX) - (0 if art else 1.0)
    T.put((YY >= h - np.round(far)) & (YY < h + 1), 'au_haze', whole(3.0 + 0.6 * (h - YY < 1) + 1.2 * np.exp(-((XX - 50) / 16.0) ** 2), 2))
    near = np.round(np.where(XX < c, curve([(c - e - 9, 5.0), (c - 0.74 * e, 3.6), (c - 0.42 * e, 2.0), (c - 0.2 * e, 0)], XX), curve([(c + 0.62 * e, 0), (c + 0.8 * e, 2.4), (c + e, 4.4), (c + e + 9, 6.4)], XX)) + 0.9 * (_hash(XX // 2, 0 * XX, 8) - 0.5))
    on = (YY >= h + 1 - near) & (YY < h + 1)
    T.put(on, 'au_headland', whole(3.6 + 1.0 * (h - YY < 1) + 1.0 * (vn(XX / 2.0, YY, 1.0, 5) - 0.5), 2))
    for x, w, up in ((0.55, 3, 2), (0.72, 2, 3), (0.86, 3, 3)):                 # low roofs, no two alike
        x0 = int(c - x * e)
        T.put(box(x0, h - up + 1, x0 + w - 1, h), 'au_haze', 3.6)
        T.put(box(x0, h - up + 1, x0 + w - 1, h - up + 1), 'au_brick', 5.0)
        T.put(box(x0 + w - 1, h - up + 2, x0 + w - 1, h), 'au_haze', 6.6)


def bridge(T, art, shine=None):
    """The arch by number: every shape is worked out from the distance to the middle column, so left and right are the same; only the light differs."""
    P = PLAN[art]
    c, w, n, b, v = P['cx'], P['pan'], P['half'], P['base'], P['up']
    e = w * n
    row = lambda m: int(np.floor(b - m * v + 0.5))                               # noqa: E731
    top, low = {}, {}
    for d in range(e + 1):
        hi, deep = heights(d / e)
        top[d] = row(hi)
        low[d] = int(np.floor(b - hi * v + P['crown'] + (57 * v - P['crown']) * deep + 0.5))
    deck = row(57)
    sun = lambda x: 0.5 + 0.5 * np.clip((x - c) / e, -1, 1)                       # noqa: E731
    # the far pylon of each pair, behind the arch, a little to the right
    pylon(T, c - e - 1, b, v, art, far=True)
    pylon(T, c + e + 1, b, v, art, far=True)
    web = 3.6
    for d in range(e + 1):
        for x in {c - d, c + d}:
            t0, l0 = top[d], low[d]
            if d % w == 0:                                                       # the posts between the chords
                for y in range(t0 + 1, l0 if art else l0 - 1):              # on the face they stop a row short, or post, chord and hanger make crosses
                    T.dot(x, y, 'au_steel', web - 0.6)
                if l0 < deck:                                                    # and the hangers below them
                    for y in range(l0 + 1, deck):
                        T.dot(x, y, 'au_steel', web + 0.4)
            else:                                                                # one diagonal in each panel, falling towards the middle
                k = d // w
                a0, a1 = top[(k + 1) * w] + 0.5, low[k * w] - 0.5
                f = (d - k * w) / w
                y = int(round(a1 + (a0 - a1) * f))
                if t0 < y < min(l0, deck):
                    T.dot(x, y, 'au_steel', web + (0.6 if art else 1.2))
    for d in range(e + 1):
        for x in {c - d, c + d}:
            for line, st in ((low, 1.8), (top, 1.6)):
                y0 = line[d]
                y1 = max(y0, line[min(d + 1, e)] - 1)
                for y in range(y0, y1 + 1):
                    T.dot(x, y, 'au_steel', st)
            if x > c and top[d] > top[0]:
                T.dot(x, top[d] - 1, 'au_goldsky', 8.0 + 2.0 * d / e)                    # the sun's edge along the upper chord, on the side that slopes towards it
    # the deck: level, from one side of the panel to the other
    on = (YY == deck) | (YY == deck + 1)
    T.put(on & (YY == deck), 'au_steel', whole(4.2 + 3.6 * sun(XX), 2))
    T.put(on & (YY == deck + 1), 'au_steel', 1.4)
    for x in list(range(c - e - 8, -1, -5)) + list(range(c + e + 8, N, 5)):        # the approach spans' piers
        T.put(box(x, deck + 2, x, b - 1), 'au_pylon', 3.0)
    if shine is not None:                                                        # light thrown up from the ferry's wash plays along the underside
        T.lift((YY == deck + 1) & (np.abs(XX - shine) < 3.5), 2.6 - 0.6 * np.abs(XX - shine))
    pylon(T, c - e - 1, b, v, art)
    pylon(T, c + e + 1, b, v, art)


def pylon(T, x, b, v, art, far=False):
    """A granite pylon outside the end of the arch at column x: a slightly tapering tower on a wider foot, lit on its right side."""
    side = -1 if x < PLAN[art]['cx'] else 1
    wide = 4 if art else 3
    x0 = x - wide + 1 if side < 0 else x
    if far:
        x0 += 3 if side < 0 else 2
    y0 = int(np.floor(b - 89 * v + 0.5)) + (1 if far else 0)
    lift = -1.4 if far else 0.0
    for y in range(y0, b + 1):
        foot = y > b - 7 * (v / 0.12) and not far
        for i in range(-1 if foot and side < 0 else 0, wide + (1 if foot and side > 0 else 0)):
            s = 7.4 if i >= wide - 1 else 4.6 if i > 0 else 3.8
            T.dot(x0 + i, y, 'au_pylon', s + lift - 0.06 * (y - y0) + (0.8 if y == y0 else 0))
    if not far:
        T.put(box(x0, y0 + 2, x0 + wide - 2, y0 + 2), 'au_pylon', 3.0)


def water(T, art, p):
    """Level strokes on one ramp: gold where the sun lies on the water at the right, blue at the left and towards us, dark under the bridge where its shadow falls to our side."""
    P = PLAN[art]
    d = YY - P['hor'] - 1
    on = d >= 0
    glow = np.exp(-((XX - 62) / (15.0 + 0.55 * np.maximum(d, 0))) ** 2)
    st = 4.4 - 1.8 * ease(d / 13.0) - 1.0 * ease((d - 10) / 18.0) + 3.0 * glow
    shade = np.exp(-((d - 2.4) / 1.5) ** 2) * (np.abs(XX - P['cx']) < P['pan'] * P['half'] + 6)
    st = st - 1.8 * shade
    long = 5.0 + 0.25 * np.maximum(d, 0)
    s = pvn(XX / 8.0 + p / 8.0, YY * 1.0, 4, 3)                                 # four cells a loop, and the pattern repeats every four
    f = vn(XX / long, YY * 1.0, 1.0, 21)
    st = st + 1.9 * (s - 0.5) + 1.5 * (f - 0.5)
    T.put(on, 'au_goldwater', whole(st, 2))
    # the sun's own glints: short unlike dashes that brighten and dim in place
    cell = (XX + np.floor(5 * _hash(0 * XX, YY, 30))) // (2 + np.floor(3 * _hash(0 * XX, YY, 29)))
    n = _hash(cell, YY, 31)
    breathe = np.sin(2 * np.pi * (p / BEATS + _hash(cell, YY, 32)))
    T.put(on & (n < 0.10 + 0.34 * glow) & (glow > 0.25), 'au_goldwater', whole(st + 1.0 + 1.6 * glow + 0.7 * breathe, 2))


def sails(T, art):
    """Two small sloops far out, seen between the bridge and the points: a mainsail and a jib on each, no bare spar."""
    P = PLAN[art]
    h = P['hor'] + 2
    for x, rows in ((int(P['cx'] - 0.30 * P['pan'] * P['half']), ['.w.', '.ww', 'jww', 'nnn']), (int(P['cx'] + 0.84 * P['pan'] * P['half']), ['w.', 'ww', 'nn'])):
        T.sprite(rows, x, h, {'w': ('au_canvas', 8.6), 'j': ('au_canvas', 5.6), 'n': ('au_headland', 2.0)})


# ---- what moves

def pick(L, sizes):
    return min(sizes, key=lambda s: abs(np.log(s / L)))


def berth(t, art):
    """A ferry t poses after it comes out from behind the south pylon: its size, first column and waterline row; None when it is not in sight."""
    P = PLAN[art]
    if not 0 < t < 50:
        return None
    L = pick(np.interp(t, *zip(*P['long'])), [s for s in FERRY if art or s < 26])
    x = np.interp(t, *zip(*P['way']))
    return L, int(round(x - L / 2)), P['hor'] + P['foot'][L]


def ferry(T, art, t):
    got = berth(t, art)
    if not got:
        return
    L, x0, foot = got
    rows = FERRY[L]
    for r in range(1, 4 if L > 12 else 2):                                       # its broken image, darker than the water
        y = foot + r
        inset = 1 + 2 * r
        T.put(box(x0 + inset, y, x0 + L - 1 - inset, y) & (_hash(XX // 2, YY, 44) > 0.25 * r), 'au_goldwater', 1.6 + 0.6 * r)
        if L > 12 and r == 2:
            for x, w in ((6, 2), (13, 1), (16, 2)):
                T.put(box(x0 + x, y, x0 + x + w - 1, y), 'au_lamp', 5.4)
    m = T.sprite(rows, x0, foot, INK)
    if L < 9:
        T.lift(m, -0.8)                                                          # still in the bridge's shadow
    # a clean bow wave at the left, a wash along the side, and the wake behind
    if L >= 10:
        for i, (dx, dy, s) in enumerate(((-2, 0, 6.0), (-1, 0, 8.4), (0, 0, 8.4), (0, -1, 7.0), (1, 0, 7.0), (3, 0, 6.6), (4, 0, 6.6))):
            if L > 12 or i in (1, 2, 5):
                T.dot(x0 + dx, foot + dy, 'au_foam', s)
        for k, (dx, w) in enumerate(((0, 4), (6, 3), (11, 5), (19, 3))[:4 if L > 12 else 2]):
            T.put(box(x0 + L + dx, foot, x0 + L + dx + w - 1, foot), 'au_foam', 8.4 - 0.4 * k)
            if L > 12 and k < 3:
                T.put(box(x0 + L + dx + 3, foot + 1 + (k > 0), x0 + L + dx + w + 2, foot + 1 + (k > 0)), 'au_foam', 7.8 - 0.3 * k)


def wake(T, art, p):
    """The ferry's wave on its way to the pile: two level, broken crests that come down the water towards us and spread."""
    P = PLAN[art]
    for lag, s in ((0, 1.4), (2, 0.9)):
        q = (p - lag) / 7.0
        if not 0 < q < 1.25:
            continue
        y = P['hor'] + 7 + (P['feet'] - P['hor'] - 2) * q ** 1.4 + 0.10 * (XX - 8) * (1.4 - q)
        on = (np.abs(YY - y) < 0.5 + 0.4 * q) & (XX < 52 - 8 * q) & (vn(XX / 5.0, 0 * XX, 1.0, 60 + lag) > 0.30) & (YY > P['hor'] + 6)
        T.lift(shifted(on, 0, 1) & ~on & T.isa('au_goldwater'), -0.6)
        T.lift(on & T.isa('au_goldwater'), s)


# pose by pose: the wings (0 folded, 1 half open, 2 high, 3 spread), the head, how far the perch leans
def mood(p):
    wing = {8: 1, 9: 2, 10: 2, 11: 3, 12: 2, 13: 1}.get(p, 0)
    head = 'rest' if p < 6 or p >= 30 else 'up' if p < 14 or 21 <= p < 25 else 'back' if p < 21 else 'slump'
    lean = {10: 1, 11: 1, 13: -1}.get(p, 0)
    return wing, head, lean


def perch(T, art, p):
    """The pile and the pelican on it."""
    P = PLAN[art]
    wing, head, lean = mood(p)
    x, y = P['bird'], P['feet']
    px = x + 6
    line = 63 - (1 if p in (8, 9) else 0)
    for yy in range(y + 1, N):
        dx = lean if yy < y + 4 else 0
        for i, s in enumerate((1.6, 2.6, 3.6, 3.2, 4.4, 5.6)):
            T.dot(px + i + dx, yy, 'au_timber', s + 0.8 * (yy == y + 1) - 1.0 * (yy > y + 5) + 0.8 * (float(_hash(i, yy // 3, 4)) - 0.5))
    T.put(box(px - 1, line + 1, px + 6, N), 'au_goldwater', 2.0)
    T.put(box(px - 2, line, px + 7, line), 'au_goldwater', whole(4.4 + 1.6 * _hash(XX, 0 * XX, 3), 2))
    for i, h in enumerate(SLAP.get(p, ())):                                      # the slap: up both sides of the pile, over the feet, and down
        if h:
            T.put(box(px - 4 + i, line - h, px - 4 + i, line - 1), 'au_glass', whole(7.2 - 0.5 * (YY - line + h) + 1.2 * _hash(XX, YY, 6), 2))
            T.dot(px - 4 + i, line - h, 'au_foam', 9.0)
    for dx, dy in DROPS.get(p, ()):
        T.dot(px + dx, y + dy, 'au_foam', 7.6)
    x += lean
    if wing:
        T.sprite(WINGS[wing][1], x + WINGS[wing][3], y - WINGS[wing][4], FEATHER)
    T.sprite(OPENBODY if wing else BODY, x, y, FEATHER)
    H = HEAD[head]
    T.sprite(H, x + (3 if head == 'back' else 11), y - 7 + (1 if head == 'slump' else 0), FEATHER)
    if wing:
        T.sprite(WINGS[wing][0], x + WINGS[wing][2], y - WINGS[wing][5], FEATHER)


# the slap of water: how high it stands in each column from four left of the pile to four right of it, and the loose drops
SLAP = {7: (0, 0, 1, 2, 1, 0, 1, 1, 2, 3, 1, 0, 0), 8: (0, 1, 2, 4, 2, 1, 1, 2, 3, 5, 3, 1, 0), 9: (0, 1, 3, 5, 3, 2, 1, 2, 4, 6, 4, 2, 0), 10: (1, 2, 3, 3, 2, 1, 1, 2, 3, 4, 3, 2, 1), 11: (1, 1, 1, 0, 0, 0, 0, 0, 1, 1, 2, 1, 1)}
DROPS = {9: [(9, 0), (-4, 1)], 10: [(10, -1), (-5, 2), (8, 1)], 11: [(11, 2), (-6, 4)]}

# near wing, far wing, column of each, how far above the feet each one's last row lies
WINGS = {
    1: (['KK............',
         'KKK...........',
         'kKKKK.........',
         '.kKKKKK.......',
         '..kKKKKWW.....',
         '...kKKKKWWWw..',
         '.....kKKKWWwws',
         '.......kKWwwss'], ['.kkk.', '.kkkS', '..kSS', '..SSW', '...WW'], -2, 7, 7, 5),
    2: (['..KK............',
         '.KKKKK..........',
         '.kKKKKK.........',
         '..KKKKKK........',
         '..kKKKKKK.......',
         '...KKKKKKKW.....',
         '...kKKKKKKWW....',
         '.....kKKKKWWWw..',
         '......kkKKKWWww.',
         '........kKKWWwws',
         '..........kWwwss'], ['..kkk..', '.kkkkk.', '.kkkkk.', '.kkkkS.', '..kkSS.', '..kSSW.', '...SWW.', '...SWW.', '....WW.'], -4, 6, 7, 5),
    3: (['KKK...............',
         'KKKKKKK...........',
         '.kKKKKKKKK........',
         '...KKKKKKKKWW.....',
         '....kkKKKKKWWWw...',
         '.......kKKKKWWwws.',
         '.........kkKWWwwss'], ['.........kkKK', '....kkkkkKKk.', '.WWkkkkkkk...', 'WWWWkkkk.....', 'WWWSS........', 'WSS..........'], -6, 14, 5, 5),
}

_STILL = {}


def still(art):
    if art not in _STILL:
        T = Tones()
        sky(T, art)
        shores(T, art)
        _STILL[art] = T
    return _STILL[art]


def scene(p, art):
    T = still(art).copy()
    water(T, art, p)
    sails(T, art)
    young = berth(p, art)
    if young and young[0] < 6:
        ferry(T, art, p)
    bridge(T, art, young[1] + young[0] / 2 if young and 8 <= p < 26 else None)
    wake(T, art, p)
    if young and young[0] >= 6:
        ferry(T, art, p)
    ferry(T, art, p + BEATS)
    sea = T.copy()
    perch(T, art, p)
    bird = T.isa('au_pelican', 'au_paint_rose') & ~sea.isa('au_paint_rose')
    by = shifted(bird, 0, 1) | shifted(bird, 0, -1) | shifted(bird, 1, 0) | shifted(bird, -1, 0) | shifted(bird, 2, 0) | shifted(bird, -2, 0)
    T.put(by & sea.isa('au_foam') & T.isa('au_foam') & (YY < PLAN[art]['feet'] - 6), 'au_goldwater', 2.6)      # no foam touches its head, or the two are one white shape
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'tide')


if __name__ == '__main__':
    skies = {'sunrise': [(y, pk.shade('au_goldsky', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
