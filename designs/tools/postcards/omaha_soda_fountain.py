"""omaha-soda-fountain: a tall pink milkshake slides along the marble counter of an old railway station in Omaha, past two children who turn with their stools, to the smallest, who screws the stool up to reach the straw and sends the empty glass back; The Soda Fountain, for the Nebraska series, 26 March 2028, on a 64x64 LED panel.

The picture. A long pale marble counter with a front of darker marble. Behind it, at the left, a server of today in a teal shirt with the sleeves rolled up and a plain cream apron with a bib, one hand on the handle of a chrome tap; a second tap stands farther along. In front, on round red stools with one chrome post each, two bigger children, one in mustard and one in light blue. At the end of the counter the smallest, with copper pigtails and a green jumper, on a stool whose post has a thread. Behind them a tall doorway with a stepped top opens on the great hall: a dark ceiling with hanging lamps, a far wall with two tall round-topped windows, and a floor that shines softly below them.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses; frame 0 shows the glass on its way). The server fills the glass at the tap, which hisses, a small pale puff, tops it with cream and gives it a push. It glides past the first child and the second, who turn round after it with the whole stool, slows on the marble and stops before the edge, in front of the smallest, whose eyes are level with its edge. The straw is far too high. So the child takes hold of the marble, pushes off, and goes once all the way round: from the side, from behind, from the other side, from the front. The stool screws itself up, and the mouth is at the straw. Eyes shut, the glass goes down to the bottom.

How the loop closes. There is only one glass. The child pushes the empty one back the way it came, the two others turn after it again, and the server's hand stops it under the tap and fills it once more. Meanwhile the stool goes round the other way and screws itself down. Everybody is then where they were.

The face. Clock and date stand on the plain dark wall in the light text pair. The doorway is moved to the right edge, outside columns 10-54, and is cut by it; so are the server's head on the left and the smallest child at the top of the climb. Nothing changes at columns 10-54 above row 28. The art version shows the same people four rows higher, the whole doorway with a third lamp, and a shelf of plain glasses.

Facts, each from a page that was read. The Durham Museum, which is in Omaha's old Union Station: the great hall measures 160 by 72 feet under a ceiling 60 feet high; six chandeliers, 13 feet tall and 5 across, hang 20 feet below it, and there are ten tall windows; the list of the station's rooms has a soda fountain. The National Park Service: finished in 1931, closed to passengers in 1971. Visit Nebraska and the Nebraska Passport: visitors can still have a treat from the soda fountain of 1931. Dimensions.com: a fountain glass is 19.1 cm high and 7.9 cm across. Lamps Plus: tops of 40 to 42 inches go with seats of 28 to 32. The CDC: the median height is 109 cm for a boy and 108 for a girl of five, 134 and 133 at nine; grown men average 68.9 inches, women 63.5.

Sizes. The counter gives the scale: its front edge stands 21 px over the foot of the stools for 1.07 m, 20 px to the metre. The seats are 11 px up, 0.55 m, lower than a real one at such a counter, so that the children's heads leave the glass free. Heads are 8 and 9 px high, about twice life size, so that a face can be read, and the bodies are drawn a little large to carry them: the server's crown is 41 px over the same line, where 33 would be true for a grown person of 1.7 m. The empty glass is clear, and what stands behind it is seen through it, a little cooler. The glass is 9 px high and 12 with its cream; true to scale it would be 4, so it is a good two times as large as life: it is what the picture is about. A chandelier of 4 m is 6 px, a thirteenth of the scale in front, because it hangs far off. The stool climbs 11 px, a little over half a metre.

Where it departs from them. The room is made up: the counter, the taps, the doorway and the people belong to no real place, and whether the real counter is marble was not found in a page. Stools at a counter turn, but do not climb; the thread and its reach are our joke. A real milkshake is mixed and poured, not drawn from a tap; the hiss belongs to soda water. The same child gets every glass.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'omaha-soda-fountain'
FRAMES, SPEED = 48, 200
META = {"title": "The Soda Fountain", "category": "creative",
        "description": "A tall pink milkshake slides along the marble counter of an old railway station in Omaha, past two children who turn on their stools, and stops right in front of the smallest. The straw is far too high. One push off the marble, and the stool screws itself up. Then the empty glass comes sliding back. "
                       "#milkshake #omaha #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'ne_strawgrass': pk.make_ramp(['#33243A', '#664638', '#9E7440', '#D2A852', '#F2D586', '#FFF6CE']),
    'ne_cheekorange': pk.make_ramp(['#6A2A14', '#B4500E', '#EE8414', '#FFB040', '#FFD890', '#FFF4D8']),
    'ne_boxcar': pk.make_ramp(['#1E1228', '#4A2230', '#803C38', '#B46A50', '#DEA484', '#FAE2C6']),
    'ne_sourcherry': pk.make_ramp(['#2C0A1E', '#641430', '#A02440', '#CC5264', '#F09CA0', '#FFE4DE']),
    'ne_stationmarble': pk.make_ramp(['#3A3040', '#6E5E62', '#A28E82', '#D0BCA2', '#F0E2C6', '#FFFCF0']),
    'ne_tapchrome': pk.make_ramp(['#1A1C2E', '#424C62', '#788498', '#AEB8C2', '#DEE2E2', '#FFFFFA']),
    'ne_shakepink': pk.make_ramp(['#7A3450', '#B85C7C', '#E88CA4', '#FAB6C0', '#FFDADA', '#FFF8F2']),
    'ne_greathall': pk.make_ramp(['#2A1C2A', '#5E3E32', '#9A6E40', '#D2A456', '#F6D68C', '#FFF6D6']),
    # ---- carried over through Ohio's opener from earlier series, colours unchanged
    'ne_skinrose': pk.make_ramp(['#361A30', '#70403E', '#AC6C5E', '#DC9E8A', '#F8CDB8', '#FFF0E2']),
    'ne_skindeep': pk.make_ramp(['#1C0E22', '#42222E', '#6E3E38', '#A0654E', '#D29C7A', '#F8DABC']),
    'ne_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'ne_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'ne_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'ne_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'ne_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'ne_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
})
# drawn in quarter steps
FINE = ('ne_boxcar', 'ne_greathall',)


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
        self.cool = np.zeros((N, N), bool)                                    # seen through clear glass

    def index(self, name):
        if name not in self.names:
            self.names.append(name)
        return self.names.index(name)

    def put(self, on, name, step):
        """Paint the mask `on` with a ramp at a step (a number or an array)."""
        self.step[on] = np.broadcast_to(np.clip(step, 0, 10), (N, N))[on]
        self.name[on] = self.index(name)
        self.cool[on] = False

    def dot(self, x, y, name, step):
        x, y = int(round(x)), int(round(y))
        if 0 <= x < N and 0 <= y < N:
            self.step[y, x], self.name[y, x] = min(10, max(0, step)), self.index(name)
            self.cool[y, x] = False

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

    def lay(self, im):
        """Colour it over im."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]
        im[self.cool] = im[self.cool] * .74 + np.array(rgb('#A8C4CE'), float) * .26

    def copy(self):
        out = Tones()
        out.step, out.name, out.names = self.step.copy(), self.name.copy(), list(self.names)
        out.cool = self.cool.copy()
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


# ---- the plan. Both versions share one drawing; the art version stands UP rows higher and shows more of the room above and of the floor below
UP = {True: 4, False: 0}
BACK, EDGE, FLOOR = 38, 43, 58                                                # first row of the marble top, its front edge, and the first row of the floor
END = 49                                                                      # the last column of the marble top
LAG = 1                                                                       # frame 0 shows the glass on its way between the two big children


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


def along(a, b, r):
    """The pixels within r of the line from a to b."""
    ax, ay = a
    dx, dy = b[0] - ax, b[1] - ay
    t = np.clip(((XX + .5 - ax) * dx + (YY + .5 - ay) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
    return np.hypot(XX + .5 - ax - t * dx, YY + .5 - ay - t * dy) <= r


# ---- the room
def hall(T, art, u):
    """The great hall through a tall doorway with a stepped top: a dark ceiling, a far wall with tall round-topped windows, side walls in shade, a floor with a calm sheen."""
    x0, x1, top = (42, 61, 3) if art else (54, 73, 3)
    i, r = XX - x0, YY + u                                                    # columns from the doorway's left side, rows as on the face
    door = box(x0, top + 4, x1, FLOOR - 1 - u) | box(x0 + 2, top + 2, x1 - 2, 40) | box(x0 + 4, top, x1 - 4, 40)
    rim = shifted(door, -1, 0) | shifted(door, 1, 0) | shifted(door, 0, -1) | shifted(door, -1, -1) | shifted(door, 1, -1)
    T.put(rim & ~door, WALL, 4.6)
    T.put(shifted(rim, -1, 0) & ~rim & ~door, WALL, 1.0)
    left, right, ceil, floor = 3, 17, 17, 33                                  # the far wall: its sides, its top row and the row where the floor begins
    out = np.clip(np.maximum(left - i, i - right), 0, 3)                      # columns outside it: the side walls come towards us
    T.put(door, 'ne_greathall', 2.0)
    T.put(door & (r < ceil - 3 * out), 'ne_greathall', 1.25)                  # the ceiling, in the dark
    far = door & (out == 0) & (r >= ceil) & (r < floor)
    T.put(far, 'ne_greathall', 2.25)
    ground = door & (r >= floor + 3 * out)
    T.put(ground, 'ne_greathall', whole(np.interp(r, (floor, floor + 3, floor + 9, 57), (3.0, 3.75, 3.25, 2.75)), 4))    # it shines softly where the light of the windows falls
    T.put(door & (out == 0) & (r == floor), 'ne_greathall', 1.75)
    for a in (4, 12):                                                         # two tall windows with round tops, each with one upright bar
        pane = far & (i >= a) & (i <= a + 4) & (r >= ceil + 2) & (r < floor - 3) & ((r > ceil + 2) | (abs(i - a - 2) < 2))
        T.put(pane, 'ne_greathall', whole(np.interp(r, (ceil + 2, floor - 4), (5.5, 4.75)), 4))
        T.put(pane & (i == a + 2), 'ne_greathall', 4.0)
        T.step[ground & (abs(i - a - 2) < 2.5) & (r > floor)] += whole(np.interp(r, (floor + 1, floor + 9), (1.0, 0)), 4)[ground & (abs(i - a - 2) < 2.5) & (r > floor)]
    for x, y in ((46, 8), (51, 11), (56, 9)) if art else ((57, 12), (61, 15)):
        T.step[door] += .8 * np.clip(1 - np.hypot(XX - x, (YY - y) * .8) / 6, 0, 1)[door]
        T.step[box(x, top, x, y - 3) & door] -= 1.0
        T.put((box(x - 1, y - 2, x + 1, y + 2) | box(x, y + 3, x, y + 3)) & door, 'ne_greathall', 7.2)
        T.put(box(x, y - 1, x, y + 1) & door, 'ne_greathall', 8.4)
        T.put(box(x - 1, y - 2, x + 1, y - 2) & door, 'ne_greathall', 4.6)


def tap(T, x, u):
    """A chrome tap: a post on the marble that bends over to the right, a small brass handle on it."""
    for j, row in enumerate(('.hh....', '.aBBb..', 'aB..Bb.', 'aB..bB.', 'aB.....', 'aB.....', 'aB.....', 'aB.....', 'aBb....', 'abbbb..')):
        for i, c in enumerate(row):
            if c != '.':
                T.dot(x + i, 29 - u + j, *(('ne_strawgrass', 5.0) if c == 'h' else ('ne_tapchrome', dict(a=3.4, b=4.6, B=7.0)[c])))


def room(T, art):
    u = UP[art]
    T.put(YY >= 0, WALL, whole(np.interp(YY + u, (0, 12, 25, 38), (1.5, 1.7, 2.0, 2.2)), 4))
    T.put(box(0, 27 - u, 63, 27 - u), WALL, 3.2)                                      # panels below a thin moulding
    T.put(box(0, 28 - u, 63, 28 - u), WALL, 1.2)
    if art:                                                                   # a shelf of plain glasses
        T.put(box(15, 15, 37, 15), WALL, 5.0)
        T.put(box(15, 16, 37, 16), WALL, .8)
        for x, h in ((16, 6), (21, 4), (26, 7), (31, 4), (35, 6)):
            T.put(box(x, 15 - h, x + 2, 14), 'ne_tapchrome', 2.4)
            T.put(box(x, 15 - h, x, 14) | box(x, 14, x + 2, 14), 'ne_tapchrome', 5.2)
            if h > 5:                                                         # a tall one stands on a stem and a foot
                T.put(box(x, 13, x + 2, 13), WALL, 1.8)
                T.dot(x + 1, 13, 'ne_tapchrome', 4.4)
    hall(T, art, u)
    fl = YY >= FLOOR - u
    T.put(fl, 'ne_stationmarble', whole(2.0 - .08 * (YY - FLOOR + u) + .4 * (vn(XX / 9.0, YY * 1.4, 1.0, 5) - .5), 2))


def veins(T, on, lines, by):
    """Long soft veins across the marble: each runs on a slant and never meets another."""
    for x0, y0, x1, y1 in lines:
        T.step[on & along((x0, y0), (x1, y1), .55)] += by


def counter(T, art):
    """The marble: a pale top with a few soft veins, a lit front edge, and a front of darker marble in broad slabs."""
    u = UP[art]
    top = box(0, BACK - u, END, EDGE - 1 - u)
    T.put(top, 'ne_stationmarble', 6.8)
    veins(T, top, [(x, y - u, x + 9, y + 1.6 - u) for x, y in ((1, 40), (17, 39.5), (29, 41), (43, 39.4))], -.7)
    T.put(box(0, BACK - u, END, BACK - u), 'ne_stationmarble', 5.4)
    T.put(box(0, EDGE - u, END, EDGE - u), 'ne_stationmarble', 8.6)
    T.put(box(0, EDGE + 1 - u, END, EDGE + 1 - u), 'ne_stationmarble', 5.0)
    front = box(0, EDGE + 2 - u, END - 2, FLOOR + 1 - u)
    T.put(front, 'ne_stationmarble', 3.0)
    veins(T, front, [(x, y - u, x + 8, y + h - u) for x, y, h in ((2, 47, 4), (5, 53, 3), (18, 50, 5), (35, 47, 4), (38, 54, 3))], .7)
    T.put(box(0, EDGE + 2 - u, END - 2, EDGE + 2 - u), 'ne_stationmarble', 1.6)
    T.put(front & np.isin(XX, (13, 36)), 'ne_stationmarble', 2.0)
    T.put(box(END - 2, EDGE + 2 - u, END - 2, FLOOR + 1 - u), 'ne_stationmarble', 4.4)
    T.put(box(0, FLOOR - u, END - 2, FLOOR + 1 - u), 'ne_stationmarble', .8)


WALL = 'ne_boxcar'

# ---- the glass. Pink rises and sinks in it, the cream rides on top; it stands on its foot wherever it is
#        q: 0 .. 31, the pose counted from the push
WHERE = (25, 28, 32, 35, 37, 39, 40, 41, 42, 42, 42, 42, 42, 42, 42, 42, 42, 42, 42, 42, 41, 37, 33, 29, 25, 21, 18, 17, 17, 17, 17, 20)
FULL = 7
LEVEL = {0: 7, 15: 5, 16: 3, 17: 1, 18: 0, 27: 2, 28: 5, 29: 7}
CREAM = {0: 3, 16: 2, 17: 1, 18: 0, 29: 2, 30: 3}
STRAW = ((5, 10), (5, 11), (6, 11), (7, 11), (8, 10), (9, 9), (9, 8), (9, 7), (9, 6), (9, 5))
FOOT = 39                                                                     # the row of its foot, on the back third of the marble


def glass(T, q, u):
    x, y, lev, cr = WHERE[q], FOOT - u, at_pose(LEVEL, q), at_pose(CREAM, q)
    pink, clear_ = 'ne_shakepink', 'ne_tapchrome'
    for k in range(FULL):                                                     # k rows above the bottom of the bowl
        a, b, r = (0, 6, y - 2 - k) if k > 2 else (1, 5, y - 2 - k)
        for i in range(a, b + 1):
            if i in (a, b):
                T.dot(x + i, r, clear_, 7.0 if k >= lev + cr else 8.0 if i == a else 6.0)
            elif k < lev:
                T.dot(x + i, r, pink, 6.0 if i == a + 1 else 3.2 if i == b - 1 else 4.6)
            else:                                                             # clear: what stands behind is seen through it
                T.cool[r, x + i] = True
    if not lev:                                                               # a little is left at the bottom
        T.put(box(x + 2, y - 2, x + 4, y - 2), pink, 5.2)
    T.put(box(x + 2, y - 1, x + 4, y - 1), clear_, 6.4)
    T.put(box(x + 1, y, x + 5, y), clear_, 7.8)
    if cr:
        r = y - 2 - lev
        for j, row in enumerate(('wwwwwwv', '.wwwwv.', '..wwv..')[:cr] if lev > 3 else ('.wwwwv.',) * cr):
            for i, c in enumerate(row):
                if c != '.':
                    T.dot(x + i, r - j, 'ne_shakepink', 9.8 if c == 'w' else 8.0)
    for i, j in STRAW:                                                        # the straw leans to the right and has a bend
        T.dot(x + i, y - j, 'ne_cloth_teal', 5.4)
    if 14 <= q <= 18:                                                         # its end between the lips
        T.dot(x + 10, y - 5, 'ne_cloth_teal', 5.4)
    for i, j in ((4, 2), (4, 3), (4, 4), (4, 5), (5, 6), (5, 7), (5, 8), (5, 9)):
        if j - 2 >= max(1, lev + cr) or not lev:
            T.dot(x + i, y - j, 'ne_cloth_teal', 4.4)


PUFF = {28: ((27, 32, 2), (27, 33, 2)), 29: ((27, 31, 2), (27, 32, 3), (27, 33, 2)), 30: ((27, 31, 3), (28, 32, 2))}


def hiss(T, q, u):
    """The tap hisses: a small wide pale puff that spreads and is gone."""
    for x, y, w in PUFF.get(q, ()):
        T.put(box(x, y - u, x + w - 1, y - u), 'ne_tapchrome', {28: 5.4, 29: 7.0, 30: 5.0}[q])


# ---- the people. s skin, n nose, m mouth, e eye, z shut eye, r hair, R lit hair, c shirt, t trousers, u the far leg, k shoe, K the far shoe
def ink(ramp, skin, hair, h, shirt, legs, shoe, tie=('ne_sourcherry', 4.4)):
    return dict(s=(ramp, skin), n=(ramp, skin + .5), m=(ramp, skin - .8), e=('ne_hair', 0), z=(ramp, skin - 2.0), r=(hair, h), R=(hair, h + 1.0), c=shirt, d=(shirt[0], shirt[1] - 1.4),
                a=(shirt[0], shirt[1] + .8), t=legs, u=(legs[0], legs[1] - 1.0), k=shoe, K=(shoe[0], shoe[1] - 1.8), b=tie)


WHO = {'server': ink('ne_skin', 5.4, 'ne_hair', 2.6, ('ne_cloth_teal', 3.6), ('ne_denim', 2.0), ('ne_hair', 1)),
       'first': ink('ne_skindeep', 4.6, 'ne_hair', .5, ('ne_strawgrass', 6.0), ('ne_denim', 3.8), ('ne_paint_cream', 7.0)),
       'second': ink('ne_skin', 6.4, 'ne_hair', .6, ('ne_denim', 6.4), ('ne_cloth_green', 3.2), ('ne_sourcherry', 4.4), ('ne_denim', 6.0)),
       'small': ink('ne_skinrose', 6.6, 'ne_cheekorange', 2.4, ('ne_cloth_green', 5.0), ('ne_denim', 3.6), ('ne_paint_cream', 7.4))}
HEADS = {
    'first': {'side': ['.rrrrr..', 'rrRRrrr.', 'rrrrrrr.', 'rrrssss.', 'rrssses.', 'rrsssssn', '.sssmms.', '..ssss..'],
              'back': ['.rrrrr..', 'rrRRrrr.', 'rrRrrrr.', 'rrrrrrr.', 'rrrrrrr.', 'srrrrrs.', '.rrrrr..', '..sss...']},
    'second': {'side': ['.rrrrr..', 'rrRRrrr.', 'rrrrrrr.', 'rrrrsss.', 'rrrsses.', 'rrrssssn', 'rrssmms.', 'rrrsss..'],
               'back': ['.rrrrr..', 'rrRRrrr.', 'rrrRrrr.', 'rrrrrrr.', 'rrrrrrr.', '.rbbbr..', '..rRr...', '..rrr...']},
    'small': {
    'side': ['.rrrrr..', 'rrRRrrr.', 'rrrrrrr.', 'rrrssss.', 'brssses.', 'Rrsssssn', 'rr.smms.', 'r..sss..'],
    'back': ['..rrrrr..', '.rrRRrrr.', '.rrrRrrr.', '.rrrrrrr.', 'brrrrrrrb', 'Rrrrrrrrr', 'r..sss..r', '...sss...'],
    'front': ['..rrrrr..', '.rrRRrrr.', '.rrrrrrr.', '.rsssssr.', 'bsesssesb', 'RsssnsssR', 'r.smmms.r', '...sss...']}}
# shoulders to shoes: rows of shirt, two rows of thighs on the seat, then the shins from the seat's upper row down; every leg two pixels wide
SIDE = (['..cccc.......', '.cccccc......', '.dccccc......', '.dccccc......', '.dccccc......', '.dccccc......'],
        ['.ttttttttuu..', '.ttttttttuuu.'],
        ['.......tt.uu.', '.......tt.uu.', '.......tt.uu.', '.......tt.uu.', '.......kkkKK.'])
BACKS = (['..ccccc......', '.ccccccc.....', '.ccccccc.....', '.ccccccc.....', '.ccccccc.....', '.ccccccc.....'],
         ['.ttttttt.....', '.ttttttt.....'],
         ['.............', '.............', '.tt...tt.....', '.tt...tt.....', '.kk...kk.....'])
FRONT = (['..ccccc......', '.ccccccc.....', '.ccccccc.....', '.ccccccc.....', '.ccccccc.....', '.ccccccc.....'],
         ['.ttttttt.....', '.ttttttt.....'],
         ['.ttttttt.....', '.tt...tt.....', '.tt...tt.....', '.tt...tt.....', 'kkk...kkk....'])
BODY = {'side': SIDE, 'back': BACKS, 'front': FRONT}


def elbow(a, c, bone, side):
    """The elbow between shoulder a and hand c for two bones of one length; side: 1 to the right of the way from a to c, -1 to the left."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = float(np.hypot(dx, dy))
    if d > 2 * bone:
        raise ValueError(f'the hand at {c} is out of reach: {d:.1f} px for two bones of {bone}')
    h = float(np.sqrt(bone ** 2 - d * d / 4)) * side
    return (a[0] + c[0]) / 2 - dy / d * h, (a[1] + c[1]) / 2 + dx / d * h


def arm(T, who, a, c, bone, side, bare=False, dim=0.0, shade=True):
    """Two bones of one length from shoulder a to hand c, a dark line under the sleeve, then the hand; bare: the sleeve is rolled up and leaves the wrist free."""
    C = WHO[who]
    b = elbow(a, c, bone, side)
    r = 1.3 if who == 'server' else 1.05
    up, fore = along(a, b, r), along(b, c, r - .1)
    if shade:
        T.put(shifted(up | fore, 0, 1) & ~(up | fore), C['c'][0], C['c'][1] - 2.4 - dim)
    T.put(fore, *((C['s'][0], C['s'][1] - dim) if bare else (C['a'][0], C['a'][1] - dim)))
    T.put(up, C['a'][0], C['a'][1] - dim)
    if bare:
        T.put(along(b, (b[0] + .5 * (c[0] - b[0]), b[1] + .5 * (c[1] - b[1])), r - .1), C['a'][0], C['a'][1] - dim)
    return b


def hand(T, who, rows, x, y, dim=0.0):
    C = WHO[who]
    T.sprite(rows, x, y, dict(s=(C['s'][0], C['s'][1] - dim)))


def stool(T, cx, seat, foot, screw):
    """A round red seat on one chrome post with a broad foot plate; the smallest child's post has a thread."""
    T.put(box(cx, seat + 2, cx + 1, foot - 1), 'ne_tapchrome', 4.0)
    T.put(box(cx, seat + 2, cx, foot - 1), 'ne_tapchrome', 7.4)
    if screw:
        T.put(box(cx, seat + 2, cx + 1, foot - 1) & (np.mod(YY + XX, 2) == 0), 'ne_tapchrome', 2.6)
    T.put(box(cx - 2, foot, cx + 3, foot), 'ne_tapchrome', 5.8)
    T.put(box(cx - 3, foot + 1, cx + 4, foot + 1), 'ne_tapchrome', 3.4)
    T.put(box(cx - 4, seat, cx + 5, seat), 'ne_sourcherry', 5.4)
    T.put(box(cx - 4, seat + 1, cx + 5, seat + 1), 'ne_sourcherry', 3.4)


def sitter(T, who, cx, seat, view, short=0, lean=0, shut=False):
    """A child on a stool: hips on the seat, legs hanging, head and body in the same view. view: left, right, back, front. Returns the column and row of the shoulders."""
    C = dict(WHO[who])
    if shut:
        C['e'] = C['z']
    flip = view == 'left'
    body, hips, legs = BODY['side' if view in ('left', 'right') else view]
    body = body[:1] + body[1 + short:]
    x = cx - 4 if not flip else cx - 7
    under = [*hips, *legs]
    if view == 'back':                                                        # the seat hides the thighs, the shins hang on the far side of the post
        T.sprite(legs, x, seat + 4, C)
        stool(T, cx, seat, 62 - RISE_U[0], who == 'small')
        T.sprite(hips, x, seat - 1, C)
    else:
        stool(T, cx, seat, 62 - RISE_U[0], who == 'small')
        T.sprite(under, x, seat + 4, C, flip=flip)
    top = seat - 2 - len(body)
    T.sprite(body, x + lean, seat - 3, C, flip=flip)
    head = HEADS[who]['side' if view in ('left', 'right') else view]
    hx = {'right': cx - 3, 'left': cx - 4, 'back': cx - 3, 'front': cx - 3}[view] - (len(head[0]) == 9)
    T.sprite(head, hx + lean, top, C, flip=flip)
    return top + 1


RISE_U = [0]
LOOK = {'first': {0: 'left', 1: 'back', 3: 'right', 22: 'back', 24: 'left'},
        'second': {0: 'left', 4: 'back', 5: 'right', 20: 'back', 21: 'left'},
        'small': {0: 'left', 9: 'back', 10: 'right', 11: 'front', 12: 'left', 25: 'front', 26: 'right', 27: 'back', 28: 'left'}}
LIFT = {0: 0, 9: 2, 10: 5, 11: 7, 12: 10, 13: 11, 25: 9, 26: 6, 27: 4, 28: 1, 29: 0}
SEAT = 53
KID, GROWN = 4.4, 6.5                                                         # the length of one bone, in pixels


def hold_seat(T, who, cx, seat, y):
    """From behind and from the front: both hands hold the edge of the seat beside the thighs, elbows a little out."""
    for side in (-1, 1):
        arm(T, who, (cx + .5 + 2.8 * side, y + .8), (cx + .5 + 4.5 * side, seat + .8), KID, -side, shade=False)
        hand(T, who, ['ss', 'ss'], cx + 4 if side > 0 else cx - 5, seat + 1)


def big(T, who, cx, q, u):
    view = at_pose(LOOK[who], q)
    seat = SEAT - u
    f = {'right': 1, 'left': -1, 'back': 0}[view]
    y = sitter(T, who, cx, seat, view, lean=-f)                               # turned to the side they lean back a little, clear of the glass
    if view == 'back':
        hold_seat(T, who, cx, seat, y)
    else:
        a, c = (cx + .5 - f, y + 1.5), (cx + .5 + 3.5 * f, seat - 1.5)
        arm(T, who, a, c, KID, f)
        hand(T, who, ['ss', 'ss'], int(c[0] - (f < 0)), int(c[1] + .5))


SX = 56


def small(T, q, u):
    view, seat = at_pose(LOOK['small'], q), SEAT - at_pose(LIFT, q) - u
    y = sitter(T, 'small', SX, seat, view, short=1, lean=int(q == 8), shut=14 <= q <= 18)
    a = (SX + .5 + (q == 8), y + 1.5)
    if view == 'left':
        if q <= 8 or q >= 28:
            c = (END + 1.5, EDGE + .5 - u)
        elif q == 20:
            c = (SX - 7.5, 38.0 - u)
        elif q in (21, 22):
            c = (SX - 8.0, 36.5 - u)
        else:
            c = (END + .5, 38.0 - u)
        arm(T, 'small', a, c, KID, -1)
        hand(T, 'small', ['ss', 'ss'], int(c[0] - 1), int(c[1] + .5))
    elif view == 'right':
        c = (SX + 4.5, seat - 1.5)
        arm(T, 'small', a, c, KID, 1)
        hand(T, 'small', ['ss', 'ss'], int(c[0] - .5), int(c[1] + .5))
    else:
        hold_seat(T, 'small', SX, seat, y)


SERVER = ['..rrrrr..',
          '.rrRRrrr.',
          '.rrrrrrr.',
          'rrrrssss.',
          'rrrssses.',
          'rr.sssssn',
          '...sssss.',
          '...ssmms.',
          '....sss..']
LEAN = {31: 1, 0: 2, 1: 2, 2: 2, 3: 2, 4: 1}
REACH = {24: (13.5, 37.5), 25: (15.5, 37.0), 26: (16.0, 37.0), 27: (15.0, 37.0), 28: (13.0, 37.5), 30: (15.0, 37.0), 31: (17.5, 37.0), 0: (18.5, 37.0), 1: (18.0, 37.0), 2: (17.0, 37.0), 3: (15.5, 37.0), 4: (13.5, 37.5)}
REST = (11.0, 39.0)                                                           # the near hand flat on the marble
TAP = 16
# seen from the side with the chest to the right: c shirt, d its shade at the back, w the bib with its strap to the neck
CHEST = ['....cccwc...',
         '..dccccwcc..',
         '.dcccccwccc.',
         '.dcccccwwwwc',
         'dccccccwwwwc',
         'dccccccwwwwc',
         'dccccccwwwwc']


def server(T, q, u, part):
    lean, C = LEAN.get(q, 0), WHO['server']
    if part == 'body':                                                        # the chest leans from the hips, which stay behind the counter
        for j, row in enumerate(CHEST):
            T.sprite([row], (lean * (len(CHEST) - 1 - j) + 3) // (len(CHEST) - 1), 31 + j - u, dict(C, w=('ne_paint_cream', 7.0)))
        T.sprite(SERVER, lean, 31 - u + (lean > 1), C)
    elif part == 'far':                                                       # the far arm comes from behind the chest and rests on the handle of the tap
        arm(T, 'server', (10.0 + lean, 33.5 - u), (TAP + 1.5, 30.5 - u), GROWN, 1, bare=True, dim=1.4, shade=False)
        hand(T, 'server', ['ss', 'ss', 'ss'], TAP, 31 - u, dim=.7)
    else:
        c = REACH.get(q, REST)
        arm(T, 'server', (4.0 + lean, 33.5 + 2 * (lean > 0) - u), (c[0], c[1] - u), GROWN, 1, bare=True)
        bib = T.isa('ne_paint_cream') & (XX < 16) & (YY < BACK - u)              # no light pixel left alone below the sleeve
        T.put(bib & ~np.any([shifted(bib, i, j) for i in (-1, 0, 1) for j in (-1, 0, 1) if i or j], axis=0), *C['c'])
        hand(T, 'server', ['.s', 'ss', 'ss'] if q in REACH else ['sss', 'sss'], int(c[0]), int(c[1] + 1) - u)


def still(art):
    if art not in _STILL:
        T = Tones()
        room(T, art)
        _STILL[art] = T
    return _STILL[art]


_STILL = {}


def scene(p, art):
    q = (p + LAG) % BEATS
    u = RISE_U[0] = UP[art]
    T = still(art).copy()
    tap(T, TAP, u)
    tap(T, 31, u)
    server(T, q, u, 'far')
    server(T, q, u, 'body')
    counter(T, art)
    hiss(T, q, u)
    glass(T, q, u)
    server(T, q, u, 'near')
    big(T, 'first', 24, q, u)
    small(T, q, u)
    big(T, 'second', 36, q, u)
    x, y = WHERE[q] + 1, FOOT + 1 - u                                         # the foot's reflection in the marble, but not beside a face
    if not (T.isa('ne_skin', 'ne_skindeep', 'ne_skinrose') & box(x - 3, y - 1, x + 7, y + 3)).any():
        marble = T.isa('ne_stationmarble')
        T.put(marble & box(x, y, x + 4, y), 'ne_stationmarble', 5.2)
        T.put(marble & box(x, y + 1, x + 4, y + 1), 'ne_stationmarble', 6.0)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the soda fountain')


if __name__ == '__main__':
    boards = {'panelled wall': [(y, pk.shade(WALL, s)) for y, s in ((0, 1.4), (27, 2.2))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=boards)
    pk.finish(problems, code)
