"""toledo-glass: a glassblower rolls a long pipe on the rails of the bench, a helper shades the leading hand with a wooden paddle, the bubble sags while the glassblower looks at the finished bowls, and half a turn brings it round again; Hot Glass in Toledo, Ohio, for 9 March 2028, on a 64x64 LED panel.

The picture. A dark plum workshop with two lights: the mouth of a furnace, an arched opening in an iron front with a brick lining and a sill, cut by the left edge, and the glass itself. The glassblower sits on a low steel bench, body turned half to us, face to the glass. The pipe lies level across the bench's two arms, one hand on it near the glass and one near its end. Behind the pipe a helper sits low on the heels, so that the pipe passes at the shoulder, and holds a broad wet wooden paddle upright between the bubble and the glassblower's hand; dark wall shows between that hand and the helper's back. On a shelf over the fire stand finished blue bowls, no two alike, with orange on the side that faces it. The glow on wall, sleeves, faces and floor follows the heat of the bubble.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The bubble turns and cools from yellow white to orange and grows a little. The glassblower looks up at the bowls; the hands stop, and with them the marks that run along the pipe. The soft glass sinks to one side. The helper turns round to say so. The glassblower looks down, gives the pipe half a turn, the heavy side comes out on top and sinks back into a round, and both smile.

How the loop closes. The glass is dull red now, so it goes back into the fire. The glassblower leans in and pushes the end of the pipe, which slides through the hand over the rail until the bubble stands in the mouth, turns it there while it brightens, and draws it out again: hot, round and at the place of the first frame.

The face. The clock and the date stand on the plain dark wall with the light text pair, nothing changes at columns 10-54 above row 28, and the shelf with three bowls hangs under them. The art version stands eight rows higher, with a shelf of four bowls, the flue of the furnace and a rack of spare pipes.

Facts, each from a page or handbook that was read. The Tulane University student glass handbook: a bench is most commonly a steel framed chair with rails for a pipe to roll on; most of the time is spent moving between furnace, bench and glory hole; glass must be reheated often; wooden paddles do not chill the glass much and are used wet or dry; bench blow is the name for an assistant who blows while the gaffer works. The glossary of glassblower.info: rolling the pipe all the time keeps the piece from sagging downward; an assistant holds a wooden paddle as a quick heat shield so that the gaffer's arm and hand do not burn, most often with the handle toward the fingers. The MIT glass lab: two raised parallel rails carry the pipe as it is rolled back and forth, and the colour of the glass gives away its temperature. Corning Museum of Glass: a blowpipe is an iron or steel tube, usually four to five feet long. The Henry Ford: a blowpipe of its glass shop is 55.25 inches long. Pittsburgh Glass Center: glory holes of 12 and 18 inches; Tulane has one of 36. Wikipedia, Glassblowing: most of the work is done between 870 and 1040 degrees Celsius, where the glass is bright orange. A page on the physics of coloured glass: a blue glass no longer looks blue when it glows, which is why nothing here is blue but the cold bowls.

Why Toledo. Wikipedia on the city and on its oldest glass company: glass makers came in the 1880s, one of them from Massachusetts in 1888, and gave it the name of the Glass City. The Cleveland Museum of Art, UrbanGlass and Bowling Green State University: in 1962 a workshop in a garage of the Toledo Museum of Art showed that artists could melt and blow glass at a small furnace of their own, and that began studio glass in the United States. No museum, company or person is shown.

Sizes, at about 27 px to the metre, set by a seated person of 1.3 m. The pipe is 44 px, 1.6 m, a hand longer than the pipes in the sources, so that it reaches over both rails with the helper clear of the hand. The mouth of the furnace is 14 px high, 0.5 m. The rails stand 13 px over the floor, 0.5 m, a height taken from general knowledge: no source with a figure was found. The blade of the paddle is 6 by 9 px, 0.22 by 0.33 m, a guess too. The bubble is 9 to 10 px, 0.33 to 0.37 m, about a fifth larger than a large piece, so that it carries the picture.

Where it departs from them. The bench stands right beside the fire, so that the bubble can go in without anybody getting up; in a workshop the glassblower stands and walks to it. The reheating takes two seconds instead of half a minute or more, a guess. Nobody blows in view, although the bubble grows by a pixel; that it draws together again in the fire is a guess. The mouth is an arch with a flat floor and a sill, so that it cannot be taken for a sun; the glory holes in the sources are round. Shins are shorter than life, as on all small figures. Neither wears the tinted glasses that many glassblowers wear: at this size they hide the eye.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'toledo-glass'
FRAMES, SPEED = 48, 200
META = {"title": "Hot Glass", "category": "creative",
        "description": "A glass workshop in Toledo, Ohio. A glassblower rolls a long pipe on the rails of the bench and an orange bubble turns at its end, while a helper shades that hand with a wet wooden paddle. One look too long at the blue bowls on the shelf, and the soft glass sags. Half a turn, and it settles back into a round. "
                       "#glassblowing #toledo #pixelart"}
# the series' light text pair, for shaded rock, night, dusk, halls and workshops
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'oh_hemlockdark': pk.make_ramp(['#0A1C22', '#1A3A38', '#345E4E', '#648A6C', '#A2BC9C', '#E2ECD8']),
    'oh_drayhorse': pk.make_ramp(['#1C1020', '#46221E', '#7E4028', '#B46E3C', '#E0AA72', '#FCE8C4']),
    'oh_furnace': pk.make_ramp(['#48101E', '#A82C14', '#F06410', '#FFA02C', '#FFDC78', '#FFFCE2']),
    'oh_workshop': pk.make_ramp(['#0E0C1A', '#261C2C', '#463038', '#76503E', '#BC844E', '#F6CC8E']),
    'oh_bowlblue': pk.make_ramp(['#0A1240', '#162E84', '#2C5CC4', '#629CE8', '#AED6F6', '#F2FCFF']),
    # ---- carried over through the Netherlands's opener from earlier series, colours unchanged
    'oh_quaybrick': pk.make_ramp(['#1A1220', '#38222C', '#64383A', '#9A5E50', '#CE9A7C', '#F4DEC2']),
    'oh_elmbark': pk.make_ramp(['#1A1826', '#38323E', '#625A58', '#94897A', '#C8BCA0', '#F0E8CC']),
    'oh_skinrose': pk.make_ramp(['#361A30', '#70403E', '#AC6C5E', '#DC9E8A', '#F8CDB8', '#FFF0E2']),
    'oh_skindeep': pk.make_ramp(['#1C0E22', '#42222E', '#6E3E38', '#A0654E', '#D29C7A', '#F8DABC']),
    'oh_gatesteel': pk.make_ramp(['#1C2638', '#3C4C62', '#66788A', '#98A6AE', '#CCD2CE', '#F6F4E8']),
    'oh_blackiron': pk.make_ramp(['#0C0A14', '#221C24', '#40363A', '#6E5E58', '#AE9884', '#F0DEC2']),
    'oh_willow': pk.make_ramp(['#0C2832', '#184840', '#38743C', '#78A03C', '#BCCA5C', '#F4F0A4']),
    'oh_iron': pk.make_ramp(['#1C1626', '#3C2A34', '#6A4238', '#9E6444', '#D09468', '#F6D2A2']),
    'oh_darkwood': pk.make_ramp(['#1A1426', '#3A2A32', '#66483C', '#967050', '#C8A074', '#F0D6A8']),
    'oh_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'oh_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'oh_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
})
# drawn in quarter steps
FINE = ()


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


# ---- the plan of each version: the same bench, people and fire; the art version stands higher, shows the floor and a longer shelf
RISE = {True: 8, False: 0}
AXIS = 49                                                                     # the row of the pipe, and the middle of the furnace mouth
REST = 13                                                            # the bubble's middle column at the bench
LONG = 44                                                                     # the pipe, from the glass to its end
BONE = 7.0                                                                    # each of the two bones of every arm
FLOOR = 60
ARMS = {}


def at_pose(table, p):
    """The last entry at or before a pose."""
    return table[max(q for q in table if q <= p)]


def thick(a, b, ra, rb):
    """The pixels of a limb from a to b, half widths ra and rb."""
    (x0, y0), (x1, y1) = a, b
    dx, dy = x1 - x0, y1 - y0
    t = np.clip(((XX - x0) * dx + (YY - y0) * dy) / max(dx * dx + dy * dy, 1e-6), 0, 1)
    return np.hypot(XX - x0 - t * dx, YY - y0 - t * dy) <= ra + (rb - ra) * t


def edge(T, on, up, down):
    """Light along the upper edge of a shape and shade along its lower one, in runs, never a lone dot."""
    a, b = on & ~shifted(on, 0, 1), on & ~shifted(on, 0, -1)
    T.lift(a & (shifted(a, 1, 0) | shifted(a, -1, 0)), up)
    T.lift(b & (shifted(b, 1, 0) | shifted(b, -1, 0)), down)


# ---- the workshop
def room(T, art):
    r = -RISE[art]
    f = FLOOR + r - 3
    s = np.interp(YY, (0, 12, 25, f), (1.2, 1.7, 2.4, 3.0))
    T.put(YY < f, 'oh_workshop', whole(s, 2))
    T.put(YY >= f, 'oh_workshop', whole(3.0 - .10 * (YY - f), 2))
    if art:                                                                   # spare pipes in a rack on the wall
        T.put(box(49, 5, 63, 6), 'oh_darkwood', 2.6)
        for x, y in ((51, 17), (55, 41), (58, 39), (62, 42)):
            T.put(box(x, 7, x, y), 'oh_iron', 3.0)
            T.put(box(x, y - 2, x, y), 'oh_iron', 4.4)
    T.put((YY >= f) & (YY % 5 == (f + 3) % 5) & (vn(XX / 7.0, YY, 1.0, 5) > .45), 'oh_workshop', 2.4)


FX = 0.0                                                                      # the column the fire's light comes from
MOUTH = (1, 3, 4)                                                             # the last open column in the rows of the arch, from its crown down


def furnace(T, art, p):
    """An iron front with an arched opening lined with brick, cut by the frame's edge: flat floor, upright side, a sill, the door slid up over it."""
    r = -RISE[art]
    y = AXIS + r
    T.put(box(0, y - 14, 7, FLOOR + 1 + r), 'oh_blackiron', 3.0)
    T.put(box(7, y - 14, 7, FLOOR + 1 + r), 'oh_blackiron', 1.6)
    T.put(box(0, y - 14, 6, y - 14), 'oh_blackiron', 4.4)
    if art:
        T.put(box(0, 0, 4, y - 15), 'oh_blackiron', 1.8)                      # the flue
        T.put(box(4, 0, 4, y - 15), 'oh_blackiron', 1.0)
        T.put(box(0, 9, 5, 10), 'oh_blackiron', 3.0)
    on = box(0, y - 6, MOUTH[-1], y + 4)
    for i, x in enumerate(MOUTH):
        on |= box(0, y - 9 + i, x, y - 9 + i)
    ring = (shifted(on, 1, 0) | shifted(on, 2, 0) | shifted(on, 0, -1) | shifted(on, 0, -2) | shifted(on, 1, -1)) & ~on & (YY <= y + 4)
    T.put(ring, 'oh_quaybrick', np.where((YY - y) % 3 == 2, 3.0, 4.6))
    deep = np.hypot(XX / 3.2, (YY - y - .5) / 5.0)                            # the far end of the chamber, hottest; vault, side and floor lead to it, each a step darker
    breath = .3 * np.sin(2 * np.pi * p / 16.0)
    T.put(on, 'oh_furnace', whole(4.8 + .5 * breath, 2))
    T.put(on & (YY >= y + 3), 'oh_furnace', 5.8)
    T.put(on & (deep <= 1), 'oh_furnace', whole(8.8 + breath - 1.8 * deep ** 2 + .8 * (vn(XX / 3.0, (YY + p / 2) / 3.0, 1.0, 9) - .5), 2))
    T.put(box(0, y + 5, 8, y + 5), 'oh_quaybrick', 6.0)                       # the sill
    T.put(box(0, y + 6, 8, y + 6), 'oh_quaybrick', 2.6)
    T.put(box(0, y - 13, 5, y - 12), 'oh_gatesteel', 2.6)                     # the door
    T.put(box(0, y - 13, 5, y - 13), 'oh_gatesteel', 4.0)


BOWLS = {'a': ['.BBBBB.', 'BkkkkkB', 'oBBBBBb', '.obbbb.', '..bbb..'], 'c': ['.BBBBBBB.', 'BkkkkkkkB', '.oBBBBbb.', '...bbb...'], 'd': ['.BBBB.', 'BkkkkB', 'BBBBBb', 'obBBbb', 'obbbbb', '.bbbb.'],
         'b': ['BBBB', 'BkkB', 'oBBb', '.bb.'], 'e': ['.BBB.', 'BkkkB', 'oBBbb', '.bbb.'], 'f': ['.BBBB.', 'BkkkkB', '.oBbb.']}
SHELF = {True: (13, 44, 18, ((14, 'c'), (24, 'd'), (31, 'a'), (39, 'e'))), False: (9, 25, 34, ((9, 'e'), (15, 'b'), (20, 'f')))}


def shelf(T, art):
    """A board with finished bowls, no two alike, each with an open rim."""
    x0, x1, y, L = SHELF[art]
    T.put(box(x0, y, x1, y), 'oh_darkwood', 5.0)
    T.put(box(x0, y + 1, x1, y + 1), 'oh_darkwood', 2.4)
    for x, n in L:
        T.sprite(BOWLS[n], x, y - 1, dict(b=('oh_bowlblue', 3.8), B=('oh_bowlblue', 5.4), k=('oh_bowlblue', 1.8), o=('oh_furnace', 3.8)))


# ---- the two at work. Heads look right in the letters and are turned as needed
GAFFER = {'down': ['..hhhhhh...',
                   '.hHHhhhhh..',
                   'hhhhhhhhhh.',
                   'hhhhhsssss.',
                   'hhhhssssss.',
                   'hhSksssess.',
                   '.hssssssssn',
                   '..sssssmms.',
                   '..ssssssss.',
                   '...ssssss..'],
          'up': ['..hhhhhh...',
                 '.hHHhhhhh..',
                 'hhhhhhssss.',
                 'hhhhhsssss.',
                 'hhhhsssess.',
                 'hhSkssssss.',
                 '.hssssssssn',
                 '..sssssmms.',
                 '..ssssssss.',
                 '...ssssss..',
                 '...SSSSS...']}
HELPER = ['....hhhhh..',
          '..hhHHhhhh.',
          'hhbhhhhhhh.',
          'HhbhhhSsss.',
          'hh.hhsssss.',
          'hh.hSssess.',
          '.h.hssssssn',
          '....sssmms.',
          '....ssssss.',
          '.....ssss..']
DARK, FAIR = 4.8, 6.2
SKIN = {'gaffer': ('oh_skindeep', DARK), 'helper': ('oh_skinrose', FAIR)}
SHIRT = {'gaffer': ('oh_paint_cream', 5.6), 'helper': ('oh_hemlockdark', 5.2)}
LEGS = {'gaffer': ('oh_elmbark', 4.6), 'helper': ('oh_denim', 2.6)}
HAIR = {'gaffer': ('oh_hair', .6), 'helper': ('oh_drayhorse', 3.8)}


def head(T, who, rows, x, foot, look, smile=False):
    """look -1: to the left, 1: to the right. x: the column of the ear side of the letters after turning."""
    n, v = SKIN[who]
    h, k = HAIR[who]
    R = [list(q) for q in rows]
    if smile:
        R[6][6] = R[7][7] = 'm'
        R[7][9] = 's'
    T.sprite([''.join(q) for q in R], x, foot, dict(h=(h, k), H=(h, k + 1.4), b=('oh_willow', 6.4), s=(n, v), S=(n, v - .4), k=(n, v - .8), n=(n, v + .4), m=(n, v - 1.0), e=('oh_hair', 0)), look < 0)


def arm(T, art, who, part, a, c, side, dim=0.0, over=()):
    """An arm of two equal bones from the shoulder a to the wrist c, the elbow solved between them; the build stops when a hand is out of reach. A short sleeve, then the bare forearm."""
    r = RISE[art]
    a, c = np.array(a, float) - (0, r), np.array(c, float) - (0, r)
    d = float(np.hypot(*(c - a)))
    assert d <= 2 * BONE, (who, part, 'out of reach', a, c, round(d, 1))
    out = side * np.sqrt(BONE ** 2 - d * d / 4) / max(d, .1)
    e = np.array([(a[0] + c[0]) / 2 - (c[1] - a[1]) * out, (a[1] + c[1]) / 2 + (c[0] - a[0]) * out])
    ARMS.setdefault((art, who, part), []).append((tuple(np.round(a, 1)), tuple(np.round(e, 1)), tuple(np.round(c, 1))))
    u, w = (e - a) / BONE, (c - e) / BONE
    n, v = SKIN[who]
    m, k = SHIRT[who]
    bare, up = thick(a, e, 1.5, 1.3) | thick(e, c, 1.4, 1.0), thick(a, a + u * BONE * .62, 2.3, 2.1)
    if who == 'helper':                                                       # sleeves down to the wrist
        up = thick(a, e, 1.9, 1.5) | thick(e, c - w * 1.6, 1.5, 1.2)
    if over:
        T.lift((shifted(bare | up, 1, 0) | shifted(bare | up, -1, 0) | shifted(bare | up, 0, 1)) & T.isa(*over), -1.0)
    T.put(bare, n, v + .2 - dim)
    edge(T, bare, .6, -.6)
    T.put(up, m, k + (1.0 if who == 'helper' else .3) - dim)
    edge(T, up, .8, -1.0)
    return c


HANDS = {'hold': ['....', 'tss.', 'sss.', 'SSs.'], 'grip': ['.tt.', 'ssss', 'ssss', '.SS.'], 'roll': ['tt..', 'ssss', 'sss.', 'SS..']}


def hand(T, who, c, kind, dim=0.0, flip=False):
    n, v = SKIN[who]
    v += .5 - dim
    T.sprite(HANDS[kind], int(round(c[0])) - 2, int(round(c[1])) + 2, dict(s=(n, v), t=(n, v + .6), S=(n, v - .8)), flip)


def bench(T, art):
    """A steel seat with two arms for rails: the pipe lies across them."""
    r = -RISE[art]
    T.put(box(46, 56 + r, 63, 57 + r), 'oh_darkwood', 4.4)
    T.put(box(46, 57 + r, 63, 57 + r), 'oh_darkwood', 2.8)
    for x in (48,):
        T.put(box(x, 58 + r, x + 1, FLOOR + 1 + r), 'oh_iron', 2.6)


def rail(T, art, x):
    r = -RISE[art]
    T.put(box(x, AXIS + 2 + r, x, FLOOR + 2 + r), 'oh_gatesteel', 3.6)
    T.put(box(x + 1, AXIS + 2 + r, x + 1, FLOOR + 2 + r), 'oh_gatesteel', 2.2)
    for i in range(5):
        T.dot(x + 3 - i, AXIS + r + (i + 1) // 2, 'oh_gatesteel', 6.0)
        T.dot(x + 3 - i, AXIS + 1 + r + (i + 1) // 2, 'oh_gatesteel', 3.6)


def helper(T, art, look, paddle, glad):
    """On both knees behind the pipe, sitting back on the heels, the paddle upright between the glass and the glassblower's hand."""
    r = -RISE[art]
    B = poly([(27.6, 49 + r), (29.4, 47 + r), (33.6, 47 + r), (36, 50.4 + r), (37, 55 + r), (37, 58 + r), (28.4, 58 + r), (27.6, 53 + r)])
    n, v = LEGS['helper']
    leg = thick((34.4, 59 + r), (27.6, 59.4 + r), 2.3, 1.9) | thick((28, 61.6 + r), (36, 61.8 + r), 1.2, 1.2)
    T.put(leg, n, v)
    edge(T, leg, .8, -.8)
    T.put(box(37, 60 + r, 38, 62 + r), 'oh_darkwood', 3.0)                    # the shoe, on its toes
    n, v = SHIRT['helper']
    T.put(B, n, v - .6)
    T.put(B & ~shifted(B, -1, 0), n, v - 1.8)
    T.put(B & ~shifted(B, 1, 0), n, np.where(np.abs(YY - AXIS - r) == 1, v - 1.0, v + .8))        # no lit edge right above and below the pipe
    head(T, 'helper', HELPER, 25 if look < 0 else 26, 46 + r, look, glad)
    x, y = paddle
    blade = box(x - 3, y - 13 + r, x + 2, y - 5 + r) & ~(((XX == x - 3) | (XX == x + 2)) & ((YY == y - 13 + r) | (YY == y - 5 + r)))
    T.put(blade, 'oh_darkwood', 3.4)
    T.put(blade & ~shifted(blade, 1, 0) & (np.abs(YY - AXIS - r) != 1), 'oh_darkwood', 5.6)
    T.put(blade & ~shifted(blade, 1, 0) & (np.abs(YY - AXIS - r) == 1), 'oh_darkwood', 2.0)     # the lit edge stops at the pipe, or the two make a cross
    T.put(blade & ~shifted(blade, -1, 0), 'oh_darkwood', 2.8)
    T.put(box(x - 1, y - 4 + r, x, y + 3 + r), 'oh_darkwood', 4.6)
    for part, a, y1, dim, over in (('far', (30, 50), y - 2.6, 1.8, ()), ('near', (32.6, 50.2), y + 1.6, 0, (n,))):
        c = arm(T, art, 'helper', part, a, (x + 1.4, y1), -1, dim, over)
        hand(T, 'helper', (c[0] - .6, c[1]), 'hold', dim / 1.5)


def glass(T, art, p, dx):
    """The bubble: a rounded drop at the end of the pipe, brightest at its core. heat 1: straight from the fire, 0: dull red."""
    r = -RISE[art]
    heat, (a, b, out), sag = heat_of(p), at_pose(SIZE, p), at_pose(SAG, p)
    x, y = REST + dx + out, AXIS + r
    tip = (x - 1.0, y + sag)                                                  # the heavy end hangs lower than the shoulder; both ends of a line round which the glass lies
    top = (x + 1.0, y + round(sag * .3))
    t = np.clip(((XX - top[0]) * (tip[0] - top[0]) + (YY - top[1]) * (tip[1] - top[1])) / max((tip[0] - top[0]) ** 2 + (tip[1] - top[1]) ** 2, 1e-6), 0, 1) if sag else 0
    mx, my = (top[0] + t * (tip[0] - top[0]), top[1] + t * (tip[1] - top[1])) if sag else (x, y)
    fat = b - .1 if sag else b
    core = np.hypot((XX - mx) / (fat if sag else a), (YY - my) / fat)
    on = (core <= 1) | ((XX >= x) & (XX <= x + 6) & (np.abs(YY - y) <= np.interp(XX, (x, x + 3, x + 6), (b, b * .62, 1.0))) & ((core <= 1.25) | (XX > x + 2)))
    beside = sum(shifted(on, u, v).astype(int) for u, v in ((1, 0), (-1, 0), (0, 1), (0, -1)))
    on = on & ((beside > 1) | (XX > x + 3))                                   # no single pixel stands out of the round
    T.put(on, 'oh_furnace', whole(np.interp(heat, (0, 1), (5.2, 9.6)) - core ** 1.6 * np.interp(heat, (0, 1), (2.6, 3.4)), 2))
    return on


def pipe(T, art, p, dx):
    r = -RISE[art]
    x0 = REST + dx + 5
    turn = at_pose(TURN, p)
    for i in range(LONG):
        v = 6.4 + (1.6 if (i + 3 * turn) % 12 in (0, 1, 2) else 0)
        T.dot(x0 + i, AXIS + r, 'oh_gatesteel', v)
    for i in range(4):
        T.dot(x0 + i, AXIS + r, 'oh_furnace', 4.0 - .5 * i)


def gaffer(T, art, p, lean, look, glad):
    r = -RISE[art]
    n, v = LEGS['gaffer']
    far = thick((55, 55 + r), (48, 56 + r), 2.4, 2.2) | thick((48, 56 + r), (47, 61 + r), 2.0, 1.5)
    T.put(far, n, v - 1.0)
    near = thick((58, 55 + r), (54, 57 + r), 2.8, 2.5) | thick((54, 57 + r), (54, 62 + r), 2.1, 1.7)
    T.put(near, n, v)
    edge(T, near, .8, -.8)
    for x in (45, 51):
        T.put(box(x, 62 + r, x + 4, 63 + r), 'oh_darkwood', 3.4)
    x = lean
    B = poly([(50 + x, 40 + r), (54 + x, 38.6 + r), (58 + x, 40 + r), (60 + x, 43 + r), (60.4, 55 + r), (49.6, 55 + r), (48.6 + x, 43 + r)])
    n, v = SHIRT['gaffer']
    T.put(B, n, v - .8)
    T.put(B & ~shifted(B, -1, 0), n, v - 2.4)
    T.put(B & ~shifted(B, 1, 0), n, v + .6)
    head(T, 'gaffer', GAFFER[look], 46 + x, 38 + r, -1, glad)


# ---- the tale, by pose
HEAT = {0: 1.0, 14: .05, 18: 0.0, 21: 0.0, 27: 1.0, 32: 1.0}
SIZE = {0: (4.2, 4.2, 0), 3: (4.5, 4.5, 0), 6: (5.0, 4.6, -.5), 25: (4.5, 4.5, 0), 27: (4.2, 4.2, 0)}      # half width, half height, how far the middle goes toward the fire
SAG = {0: 0, 10: 1.0, 11: 2.0, 13: 3.0, 17: -2.0, 18: -1.0, 19: 0}
SLIDE = {0: 0, 21: -3, 22: -6, 23: -9, 24: -11, 28: -9, 29: -6, 30: -3, 31: 0}
LEANS = {0: 0, 22: -1, 30: 0}
PUSH = {0: 0, 21: -1, 31: 0}                                               # the hand at the end of the pipe goes with it; the other stays over the rail
LOOK = {0: 'down', 7: 'up', 14: 'down'}
EYES = {0: -1, 12: 1, 18: -1}
GLAD = {0: False, 18: True, 24: False}
PADDLE = {0: (21, 55), 22: (21, 56), 29: (21, 55)}
TURN = {p: p for p in range(8)} | {15: 9, 16: 11, 17: 12, 18: 13, 19: 14} | {p: p - 5 for p in range(20, 32)}


def heat_of(p):
    k = sorted(HEAT)
    return float(np.interp(p, k, [HEAT[q] for q in k]))


def still(art):
    if art not in _STILL:
        T = Tones()
        room(T, art)
        _STILL[art] = T
    return _STILL[art].copy()


_STILL = {}


def shine(T, art, x, y, power, reach):
    """The glow of a hot thing on all that is not itself hot."""
    d2 = ((XX - x) ** 2 + (YY - y) ** 2) / reach ** 2
    by = power / (1 + d2)
    if not art:
        by = by * np.clip((YY - 28) / 5.0, 0, 1)
    return by


def scene(p, art):
    p %= BEATS
    r = -RISE[art]
    T = still(art)
    dx, lean = at_pose(SLIDE, p), at_pose(LEANS, p)
    shelf(T, art)
    furnace(T, art, p)
    bench(T, art)
    helper(T, art, at_pose(EYES, p), at_pose(PADDLE, p), at_pose(GLAD, p))
    rail(T, art, 60)
    gaffer(T, art, p, lean, at_pose(LOOK, p), at_pose(GLAD, p))
    rail(T, art, 41)
    pipe(T, art, p, dx)
    glass(T, art, p, dx)
    how = 'roll' if at_pose(TURN, p) % 4 in (1, 2) else 'grip'
    c = arm(T, art, 'gaffer', 'far', (50.5 + lean, 42.4), (41, AXIS - 1), -1, .3, (SHIRT['gaffer'][0],))
    hand(T, 'gaffer', c + (0, 1), how)
    c = arm(T, art, 'gaffer', 'near', (58.4 + lean, 42.4), (54.4 + at_pose(PUSH, p), AXIS - 1), -1, 0, (SHIRT['gaffer'][0],))
    hand(T, 'gaffer', c + (0, 1), how)
    hot = T.isa('oh_furnace')
    g = shine(T, art, REST + dx, AXIS + r, 1.4 + 1.6 * heat_of(p), 9.0) + shine(T, art, FX, AXIS + r, 1.6, 10.0)
    who = T.isa(*(x[0] for t in (SKIN, SHIRT, LEGS) for x in t.values()), 'oh_darkwood')
    g = g * np.where(who & ~shifted(who, 1, 0), 1.7, 1)                       # what faces the fire catches most
    T.lift(~hot, np.round(g * 2) / 2)
    im = np.zeros((N, N, 3))
    T.lay(im)
    warm = np.where(hot, 0, np.minimum(np.round(g * 2) / 2, 3))[..., None] / 3
    im = im * (1 - warm * np.array([-.10, .06, .26]))
    return np.clip(im, 0, 255)


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'hot glass')


if __name__ == '__main__':
    walls = {'workshop wall': [(y, pk.shade('oh_workshop', s)) for y, s in ((0, 1.2), (12, 1.7), (27, 2.5))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=walls)
    pk.finish(problems, code)
