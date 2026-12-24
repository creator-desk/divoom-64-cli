"""small-town-picture-house: neighbours run the only cinema of a small town in the Nebraska Panhandle on a snowy evening; one sells tickets, one shows the way to the seats with a hand lamp, and one pours popcorn into a bag that is already full, so that it runs over into a child's bag and from there to a dog; Volunteers' Night, for the Nebraska series, held for 24 March 2029, on a 64x64 LED panel.

The picture. Blue dusk, a flat dark plain with one far lamp, slow snow. In front of it one old cinema front, painted wine red, with a stepped top and a wide flat canopy: a blank cream face, a row of small warm bulbs along its lower edge and a second one under its roof. None of them changes. Under the canopy, from left to right: a ticket window with a young man in a cherry-red pullover; the wide open door, and in the lobby behind it a dark doorway to the seats, where a woman with copper hair and a mint pullover holds a hand lamp low, on the side away from the child, its spot on the floor before her feet; and a low counter with a big striped bag, a white-haired woman in blue with a cream apron, and a popcorn machine. On the snow stand a guest in a green coat, a child in a violet snowsuit with a small bag, and a dog. No name, no letter and no picture of a film anywhere.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses; frame 0 shows the scoop over the bag and a ticket changing hands). The woman with the scoop watches who comes in, and not the bag. It has been full for a while: each scoop goes on top, and piece after piece rolls over the edge. The child stands right under it and catches them in a bag of its own, until that one is full too and runs over in its turn, and the dog snaps up what falls. Meanwhile the guest walks along the front with the ticket, and the one with the lamp goes ahead through the dark door; its spot on the floor grows smaller down the aisle, past three rounded seat backs. Then the woman looks down. She sees the small full bag and the dog. The child tips the whole bag into its mouth, chews with full cheeks, and holds it up again, empty. She smiles, and gives another scoop, on purpose.

How the loop closes. Nothing has to be put back. The big bag is as full at the end as at the start, because all that is added runs over. What runs over is eaten: the dog has its pieces, the child empties the small bag, and it is filled again piece by piece across the end of the loop. The scoop goes back to the machine three times. The one with the lamp comes back for the next guest, who walks in from the dark on the left while the last one sits inside. The snow falls 32 rows in a loop, and in every column two flakes follow each other 32 rows apart, so the next takes the place of the last.

The face. Clock and date stand on the plain dusk above the roof, in the light text pair. The top of the front is only two low steps there, and canopy, people and door lie whole below row 28. Above it snow falls only at the sides, in columns 0 to 9 and 56 to 63. The art version shows the same scene seven rows higher, with the whole stepped top, a row of bulbs on it and more of the snow in front.

Facts, each from a page that was read. Siouxland Public Media on cinemas in small towns of the region: those run by their community lean on volunteers, because they would not pay their way otherwise. The U.S. Access Board: a door opening is at least 32 inches wide and 80 high. UpCodes, chapter on canopies: a marquee hangs at least 8 feet above the walk. Wasserstrom, a dealer: a popcorn machine for a counter is 17.75 inches wide and 23.5 high, with a kettle and a lamp. Carnival King, a maker of bags: a middle-sized one is 5.5 inches wide and 8.6 high. The CDC: grown men average 68.9 inches, women 63.5; children of five 108 to 109 cm. Weather Spark, for a town of the Panhandle: March is the month with the most snow.

Sizes. The people give the scale: 20 px for a grown person of 1.75 m, 11.4 px to the metre; the guest is 23 px with the hat. The child is 15 px, 12.5 would be true. The dark doorway is 19 px high and 9 wide, 1.67 m by 0.8, lower than a real one of 2.03 m, which would be 23. The underside of the canopy hangs 22 px over the lobby floor, 1.9 m, where 2.44 m would be 28: people are drawn large so that a face can be read. The machine is 7 by 14 px, true would be 5 by 7. The big bag is 7 by 8 px and 11 with its heap, about a head high; true would be under 2 by 3, so it is about three times as large as life: it is what the picture is about. The front is at least 56 px wide, 4.9 m, and runs out of the picture on the right; with window, lobby and seats side by side it is narrower than any real one, and no width is claimed for it. The dog is 9 px high, 0.8 m sitting with its snout up: a big one for so small a bag. Counter and sill are lower than life, so that everyone behind them is seen down to the waist or below.

Where it departs from them. The front is made up and is no real cinema; window, seats and popcorn never lie so close together. In a real one the popcorn stands well inside, away from the snow. The guest of each round wears the same coat.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'small-town-picture-house'
FRAMES, SPEED = 48, 200
META = {"title": "Volunteers' Night", "category": "creative",
        "description": "A snowy evening in a small town in the Nebraska Panhandle. Neighbours run the only cinema: one sells tickets, one shows the way to the seats with a hand lamp, and one pours popcorn into a bag that has been full for a while. It runs over into a child's bag, and from there to a small dog. Then the one with the scoop looks down, and gives another scoop, on purpose. "
                       "#cinema #popcorn #nebraska #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'ne_cabwarm': pk.make_ramp(['#1E1426', '#46282C', '#7C4830', '#BC7C40', '#F0BA68', '#FFEEC0']),
    'ne_sourcherry': pk.make_ramp(['#2C0A1E', '#641430', '#A02440', '#CC5264', '#F09CA0', '#FFE4DE']),
    'ne_tapchrome': pk.make_ramp(['#1A1C2E', '#424C62', '#788498', '#AEB8C2', '#DEE2E2', '#FFFFFA']),
    'ne_greathall': pk.make_ramp(['#2A1C2A', '#5E3E32', '#9A6E40', '#D2A456', '#F6D68C', '#FFF6D6']),
    'ne_snoweve': pk.make_ramp(['#141C3E', '#2C3866', '#525E90', '#8A8EB2', '#C8BEC8', '#FAECDC']),
    'ne_marqueebulb': pk.make_ramp(['#4A2424', '#94501E', '#DE8C26', '#FFC04C', '#FFE698', '#FFFDE8']),
    'ne_lobbyred': pk.make_ramp(['#26102A', '#5A2238', '#96404C', '#C87468', '#ECB094', '#FEE8D0']),
    # ---- carried over through Ohio's opener from earlier series, colours unchanged
    'ne_torchpool': pk.make_ramp(['#1C1826', '#4A3C38', '#8A7048', '#CCA858', '#F4DE94', '#FFFBE2']),
    'ne_skinrose': pk.make_ramp(['#361A30', '#70403E', '#AC6C5E', '#DC9E8A', '#F8CDB8', '#FFF0E2']),
    'ne_skindeep': pk.make_ramp(['#1C0E22', '#42222E', '#6E3E38', '#A0654E', '#D29C7A', '#F8DABC']),
    'ne_cobaltglass': pk.make_ramp(['#0C1050', '#1A2C9A', '#2E58D2', '#5E92EC', '#A8CCF8', '#F0F8F8']),
    'ne_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'ne_dog': pk.make_ramp(['#22142A', '#4E2E30', '#885436', '#BC8656', '#E8C89C', '#FFF8E6']),
    'ne_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'ne_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'ne_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'ne_wool': pk.make_ramp(['#2E2A3E', '#5A5058', '#8E7E74', '#BEAC94', '#E4D6BC', '#FCF6E4']),
    'ne_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'ne_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'ne_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'ne_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'ne_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'ne_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'ne_cloth_rust': pk.make_ramp(['#30162E', '#6A2C32', '#A84E32', '#D67C48', '#F4B07C', '#FFE2BE']),
})
# drawn in quarter steps
FINE = ('ne_snoweve',)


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


# ---- the plan. Both versions share one drawing, in rows of the face; the art version stands UP rows higher and shows the stepped top of the front and more snow
UP = {True: 7, False: 0}
LEFT = 8                                                                      # the first column of the front: left of it lies the street
CANOPY = 28                                                                   # the row of snow on the canopy
DOOR = (21, 62)                                                               # the wide open door
SEATS = (22, 30)                                                              # the dark doorway to the seats, in the lobby's back wall
SILL, INSIDE, OUT = 52, 56, 61                                                # the ticket window's sill; the row of the feet in the lobby and on the snow
COUNTER, SHELF = 51, 53                                                       # the top of the popcorn counter, and of the lower shelf the big bag stands on


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


def along(a, b, r):
    """The pixels within r of the line from a to b."""
    ax, ay = a
    dx, dy = b[0] - ax, b[1] - ay
    t = np.clip(((XX + .5 - ax) * dx + (YY + .5 - ay) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
    return np.hypot(XX + .5 - ax - t * dx, YY + .5 - ay - t * dy) <= r


# ---- the front
def street(T, u):
    """The dusk, a flat dark plain with one far lamp, and the snow in front of the house, warm where the light from the door lies on it."""
    r = YY + u
    T.put(YY >= 0, 'ne_snoweve', whole(np.interp(YY, (0, 12, 25, 31, 37, 52), (1.0, 1.5, 2.4, 3.0, 3.6, 4.6)), 4))
    T.put(r >= 52, 'ne_snoweve', 1.5)                                         # the plain
    T.put(r >= 53, 'ne_snoweve', 3.5)
    T.put(box(3, 50 - u, 3, 51 - u), 'ne_marqueebulb', 6.0)
    ground = r >= INSIDE + 2
    aside = np.clip(np.maximum(23 - XX, XX - 59), 0, None) * .5               # how far a pixel lies out of the light from the door, and from the window
    d = np.minimum(np.hypot(aside, np.clip(r - 58, 0, None)), np.hypot(np.clip(np.maximum(10 - XX, XX - 18), 0, None) * .9, np.clip(r - 58, 0, None) * 1.5) + 2)
    T.put(ground, 'ne_snoweve', whole(np.clip(8.6 - .5 * d, 4.0, 8.6), 2))
    for x, y in ((1, 62), (4, 61), (7, 62), (10, 61), (13, 61), (16, 60), (18, 59)):
        T.step[box(x, y - u, x + 1, y - u)] -= 1.0                            # footprints to the window and to the door


def bulbs(T, xs, y, tones):
    """A row of small warm bulbs of unlike brightness; they never change."""
    for i, x in enumerate(xs):
        T.dot(x, y, 'ne_marqueebulb', tones[i * 5 % len(tones)])


def front(T, art, u):
    """The painted front with its stepped top, the canopy with a blank white face, the ticket window and the wide open door."""
    r = YY + u
    wall = (r >= CANOPY - 1) & (r < INSIDE + 2) & (XX >= LEFT)
    if art:
        tops = np.interp(XX, (LEFT, 17, 17.01, 26, 26.01, 45, 45.01, 54, 54.01, 63), (20, 20, 16, 16, 13, 13, 16, 16, 20, 20))
        wall |= (r >= tops) & (XX >= LEFT) & (r < CANOPY)
    else:
        wall |= (r >= CANOPY - 3) & (r < CANOPY) & (XX >= 21) & (XX <= 50)
    T.put(wall, 'ne_lobbyred', whole(np.interp(r, (13, 26, 33, 38, 57), (2.0, 2.6, 4.4, 3.6, 2.6)), 2))
    cap = wall & ~shifted(wall, 0, 1) & (r < CANOPY)
    T.put(shifted(cap, 0, -1), 'ne_snoweve', 7.0)                             # snow lies on every step
    T.put(cap, 'ne_lobbyred', 1.4)
    T.put(wall & (XX == LEFT) & (r > CANOPY + 5), 'ne_lobbyred', 4.6)
    T.put(wall & (r >= INSIDE) & (r < INSIDE + 2), 'ne_lobbyred', 1.4)
    if art:
        bulbs(T, range(20, 52, 3), 17 - u, (6.0, 7.5, 5.5, 7.0, 6.5))


def window(T, u):
    """The ticket window: warm inside, a pale frame, a sill."""
    x0, x1, top = 9, 19, 36
    T.put(box(x0, top - u, x1, SILL - u), 'ne_paint_cream', 5.4)
    T.put(box(x0 + 1, top + 1 - u, x1 - 1, SILL - 1 - u), 'ne_greathall', 5.0)
    T.put(box(x0 + 1, top + 1 - u, x1 - 1, top + 1 - u), 'ne_greathall', 3.6)


def sill(T, u):
    T.put(box(8, SILL - u, 20, SILL - u), 'ne_paint_cream', 8.0)
    T.put(box(9, SILL + 1 - u, 19, SILL + 1 - u), 'ne_lobbyred', 1.6)


def lobby(T, u):
    """Behind the open door: a golden wall, a lit floor, and one dark doorway to the seats."""
    r, (x0, x1) = YY + u, DOOR
    door = box(x0, 34 - u, x1, INSIDE + 1 - u)
    T.put(shifted(door, -1, 0) | shifted(door, 1, 0), 'ne_paint_cream', 4.6)
    T.put(door, 'ne_greathall', whole(5.6 - np.clip(np.hypot((XX - 48) * .7, r - 40) - 6, 0, 30) * .07, 4))
    T.put(door & (r >= INSIDE - 4), 'ne_lobbyred', whole(np.interp(r, (52, 57), (3.0, 4.0)), 2))
    T.put(door & (r == INSIDE - 5), 'ne_greathall', 3.0)


def aisle(u):
    """The floor of the hall, seen through the doorway: it runs away from the viewer, beside the seats."""
    r = YY + u
    return dark_door(u) & (r >= 47) & (XX >= np.interp(r, (47, 55), (28.6, 27)))


def seats(T, u, sy=None):
    """The doorway to the seats: dark, three rounded seat backs one behind the other, and the floor beside them. sy: the row of the lamp's spot, which lights the backs next to it."""
    if sy is None:
        T.put(box(SEATS[0] - 1, 36 - u, SEATS[1] + 1, INSIDE - 1 - u), 'ne_greathall', 2.4)
    r = YY + u
    T.put(dark_door(u), 'ne_lobbyred', .6)
    T.put(aisle(u), 'ne_lobbyred', whole(np.interp(r, (47, 55), (1.2, 2.6)), 4))
    for x, w, top, foot, step in ((23, 4, 43, 45, 1.8), (22, 5, 47, 49, 2.3), (22, 5, 51, 55, 2.8)):
        back = (box(x, top + 1 - u, x + w - 1, foot - u) | box(x + 1, top - u, x + w - 2, top - u)) & dark_door(u)
        step += 0 if sy is None else 1.2 * (abs(sy - (top + foot) / 2) < 3.4)
        T.put(back, 'ne_lobbyred', step)
        T.put(back & ~shifted(back, 0, 1), 'ne_lobbyred', step + .9)


def canopy(T, art, u):
    """A flat wide box: snow on top, a blank white face, one row of bulbs under its edge, a second one under the roof."""
    x0, x1 = 6, 63
    T.put(box(x0, 33 - u, x1, 35 - u), 'ne_marqueebulb', 1.6)
    T.put(box(x0 + 2, 35 - u, x1, 35 - u), 'ne_marqueebulb', .8)
    T.put(box(x0, CANOPY + 1 - u, x1, 32 - u), 'ne_paint_cream', 7.0)
    T.put(box(x0, CANOPY + 1 - u, x0, 32 - u) | box(x0, 32 - u, x1, 32 - u), 'ne_paint_cream', 5.6)
    lump = (vn(XX / 5.0, 0 * YY, 1.0, 3) > .45) & (XX > x0 + 1)
    T.put(box(x0, CANOPY - u, x1, CANOPY - u) | (lump & art & (YY + u == CANOPY - 1)), 'ne_snoweve', 8.0)
    bulbs(T, range(x0 + 1, x1 + 1, 3), 33 - u, (9.6, 8.0, 9.0, 7.4, 8.6, 9.4, 7.8))
    bulbs(T, range(x0 + 5, x1, 6), 35 - u, (6.4, 5.4, 6.0))


# ---- the people. s skin, n nose, m mouth, e eye, r hair, R lit hair, c pullover or coat, d its shade, a sleeve, t trousers, u the far leg, k shoe, K the far shoe, w apron, h hat or hood, H its light, j its cuff
def ink(ramp, skin, hair, h, shirt, legs, shoe, hat=('ne_paint_cream', 7.0)):
    return dict(s=(ramp, skin), n=(ramp, skin + .5), m=(ramp, skin - .9), e=('ne_hair', 0), z=(ramp, skin - 2.0), y=(ramp, skin - 1.0), r=(hair, h), R=(hair, h + 1.0), c=shirt, d=(shirt[0], shirt[1] - 1.4),
                a=(shirt[0], shirt[1] + 1.4), t=legs, u=(legs[0], legs[1] - 1.0), k=shoe, K=(shoe[0], shoe[1] - 1.8), h=hat, H=(hat[0], hat[1] + 1.2), j=(hat[0], hat[1] - 1.4))


WHO = {'pourer': ink('ne_skindeep', 4.6, 'ne_wool', 8.0, ('ne_cobaltglass', 4.0), ('ne_denim', 2.4), ('ne_hair', 1)),
       'seller': ink('ne_skinrose', 6.6, 'ne_hair', 5.4, ('ne_sourcherry', 3.4), ('ne_denim', 2.4), ('ne_hair', 1)),
       'usher': ink('ne_skinrose', 6.8, 'ne_cloth_rust', 4.6, ('ne_cloth_teal', 6.4), ('ne_denim', 4.0), ('ne_paint_cream', 6.0)),
       'guest': ink('ne_skin', 5.0, 'ne_hair', .6, ('ne_cloth_green', 3.6), ('ne_denim', 2.6), ('ne_hair', 2.6), ('ne_paint_cream', 7.0)),
       'child': ink('ne_skin', 6.6, 'ne_hair', .8, ('ne_cloth_plum', 5.0), ('ne_cloth_plum', 4.4), ('ne_cloth_yellow', 5.0), ('ne_cloth_plum', 5.6))}
HEADS = {
    'pourer': {'side': ['..rrrr..', '.rRRrrr.', 'rrrrrrr.', 'rrrssss.', 'rrssses.', '.rsssssn', '..ssmms.', '..ssss..'],
               'down': ['..rrrr..', '.rRRrrr.', 'rrrrrrr.', 'rrrrsss.', 'rrsssss.', '.rssszs.', '..sssssn', '..smms..'],
               'smile': ['..rrrr..', '.rRRrrr.', 'rrrrrrr.', 'rrrrsss.', 'rrsssss.', '.rssszs.', '..smsssn', '..ssmm..'],
               'front': ['..rrrr..', '.rrRRrr.', 'rrrrrrrr', 'rssssssr', 'rsesessr', '.ssnsss.', '.ssmms..', '..ssss..']},
    'seller': {'side': ['..rrrr..', '.rRRrrr.', '.rrrrrr.', '.rrssss.', '.rrsses.', '.rsssssn', '..smmss.', '..ssss..']},
    'usher': {'side': ['.rrrrr..', '.rRRrrr.', 'rrrrrrr.', 'rrrssss.', 'rrrsses.', 'rrsssssn', 'rrsmmss.', 'r..ssss.']},
    'guest': {'side': ['...oo...', '..hHHh..', '.hhHhhh.', '.hhhhhh.', '.jhjhjh.', '.rrssss.', '.rrsses.', '.rsssssn', '.rsmmss.', '..ssss..']},
    'child': {'up': ['..hhhh..', '.hHHhhh.', 'hhhrsss.', 'hhrsses.', 'hhrssssn', 'hhsssss.', 'hhssmms.', '.hhsss..'],
              'full': ['..hhhh..', '.hHHhhh.', 'hhhrsss.', 'hhrssys.', 'hhrssssn', 'hhssssss', 'hhssmss.', '.hhsss..'],
              'eat': ['..hhhh..', '.hHHhhh.', 'hhhrsss.', 'hhrsyss.', 'hhrsssss', 'hhssssss', 'hhssssm.', '.hhsss..']}}
BODY = ['..cccc..', '.cccccc.', '.dccccc.', '.dccccc.', '.dccccc.', '.dccccc.', '.dccccc.']
APRON = ['..cccw..', '.ccccww.', '.dccwww.', '.dcwwww.', '.dcwwww.', '.dcwwww.', '.dcwwww.', '.dcwwww.']
BIB = ['..cwwc..', '.ccwwcc.', '.cwwwwc.', '.cwwwwc.', '.cwwwwc.', '.cwwwwc.', '.cwwwwc.', '.cwwwwc.']
LEGS = {'stand': ['..ttuu..', '..ttuu..', '..ttuu..', '..ttuu..', '..kkkKK.'],
        'stride': ['..ttuu..', '..ttuu..', '.tt..uu.', '.tt..uu.', 'kkk..KKK'],
        'pass': ['..tttu..', '..tttu..', '..tttu..', '...ttu..', '...kkk..']}


WHO['guest'].update(j=('ne_cloth_green', 5.4), o=('ne_cloth_green', 6.4))


def elbow(a, c, bone, side):
    """The elbow between shoulder a and hand c for two bones of one length; side: 1 to the right of the way from a to c, -1 to the left."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = float(np.hypot(dx, dy))
    if d > 2 * bone:
        raise ValueError(f'the hand at {c} is out of reach: {d:.1f} px for two bones of {bone}')
    h = float(np.sqrt(bone ** 2 - d * d / 4)) * side
    return (a[0] + c[0]) / 2 - dy / d * h, (a[1] + c[1]) / 2 + dx / d * h


def arm(T, who, a, c, bone, side, dim=0.0, shade=True, r=1.05):
    """Two bones of one length from shoulder a to hand c in a long sleeve, a dark line under it. The hand is drawn after it."""
    C = WHO[who]
    b = elbow(a, c, bone, side)
    on = along(a, b, r) | along(b, c, r - .1)
    if shade:
        under = shifted(on, 0, 1) & ~on & ~shifted(on, 0, -1)
        under &= np.any([shifted(under, i, j) for i in (-1, 0, 1) for j in (-1, 0, 1) if i or j], axis=0)      # a line, no lone dark pixel
        T.put(under, C['c'][0], C['c'][1] - 2.4 - dim)
    T.put(on, C['a'][0], C['a'][1] - dim)
    return b


def hand(T, who, x, y, dim=0.0, rows=('ss', 'ss')):
    C = WHO[who]
    T.sprite(rows, x, y, dict(s=(C['s'][0], C['s'][1] - dim), g=('ne_cloth_yellow', 6.4 - dim), o=('ne_paint_cream', 7.4 - dim)))


BONE, SMALL = 3.6, 2.9                                                        # the length of one bone in pixels: a grown person's, the child's


# ---- popcorn
CORN = {'1': ('ne_cloth_yellow', 6.6), '2': ('ne_cloth_yellow', 8.0), '3': ('ne_cloth_yellow', 9.2), '4': ('ne_cloth_white', 9.8)}
BAG = ['cbbcbbc'] * 5 + ['dbbcbbc'] * 2 + ['.bbcbb.']
PAPER = {'c': ('ne_paint_cream', 8.6), 'd': ('ne_paint_cream', 7.0), 'b': ('ne_cloth_rust', 6.6)}
BX = 41                                                                       # the first column of the big bag


def bag(T, u):
    """The big bag, full from the first frame to the last, with a heap that hangs over its edge."""
    T.sprite(BAG, BX, SHELF - 1 - u, PAPER)
    T.sprite(['..34....', '.243342.', '23431324'], BX - 1, SHELF - 8 - u, CORN)


def machine(T, q, u):
    """The popcorn machine: a glass box with thin posts, a round pot on a rod and a drift of popcorn."""
    x0, x1, b = 57, 63, COUNTER - 1
    T.put(box(x0, 39 - u, x1, b - u), 'ne_marqueebulb', whole(np.interp(YY + u, (39, 50), (8.4, 6.4)), 2))
    T.put(box(x0, 37 - u, x1, 38 - u) | box(x0, b - u, x1, b - u), 'ne_cloth_red', 4.4)
    T.put(box(x0 + 1, 37 - u, x1 - 1, 37 - u), 'ne_cloth_red', 6.0)
    T.put(box(x0, 39 - u, x0, b - u) | box(x1, 39 - u, x1, b - u), 'ne_cloth_red', 3.6)
    T.sprite(['..c..', 'ccccc', 'bBbbb', 'bbbbb', '.bbb.'], x0 + 1, 43 - u, dict(B=('ne_tapchrome', 7.0), b=('ne_tapchrome', 4.0), c=('ne_tapchrome', 2.2)))
    T.sprite(['..34.', '13423', '32413'], x0 + 1, b - 1 - u, CORN)
    for x, k in ((x0 + 1, 0), (x0 + 5, 2)):                                   # popped pieces drop from the rim to the heap
        T.dot(x, 43 + (q + k) % 4 - u, *CORN['4'])


def counter(T, u):
    """Dark wood in two heights: the machine's counter, and a low shelf in front of it for the bag."""
    for x0, x1, y in ((BX + 7, DOOR[1], COUNTER), (BX + 1, BX + 7, SHELF)):
        T.put(box(x0, y - u, x1, y - u), 'ne_paint_cream', 6.0)
        T.put(box(x0, y + 1 - u, x1, INSIDE - u), 'ne_cabwarm', 3.0)
        T.put(box(x0, y + 1 - u, x1, y + 1 - u), 'ne_cabwarm', 1.6)


# ---- who does what when. q: the pose
# the one with the scoop: where the face turns, the hand, what the scoop does
TIP, AWAY = (46.0, 43.5), (46.5, 42.5)
POUR = {0: ('left', TIP, 'tip'), 3: ('left', AWAY, 'last'), 4: ('front', (50.0, 46.0), 'empty'), 5: ('right', (57.5, 45.5), 'dip'), 6: ('right', (58.5, 46.5), 'dip'), 10: ('front', (50.0, 45.5), 'full'),
        11: ('left', TIP, 'tip'), 14: ('left', AWAY, 'last'), 16: ('down', AWAY, 'empty'), 20: ('front', (50.0, 46.0), 'empty'), 21: ('right', (58.5, 46.5), 'dip'),
        22: ('front', (50.0, 45.5), 'full'), 23: ('smile', AWAY, 'full'), 24: ('smile', TIP, 'tip'), 28: ('smile', AWAY, 'last'), 29: ('right', (57.5, 45.5), 'dip'), 30: ('right', (58.5, 46.5), 'dip'), 31: ('left', AWAY, 'full')}
PX = 48


def pourer(T, q, u, part):
    C = dict(WHO['pourer'], w=('ne_paint_cream', 7.4))
    look, (hx, hy), how = at_pose(POUR, q)
    turn = {'left': -1, 'down': -1, 'smile': -1, 'front': 0, 'right': 1}[look]
    x = PX - (turn > 0)                                                   # a small step back from the machine, so that the face stays clear of it
    if part == 'body':
        T.sprite(APRON if turn else BIB, x, 51 - u, C, flip=turn < 0)
        T.sprite(HEADS['pourer'][look if turn < 1 and look != 'left' else 'side'], x, 43 + (look in ('down', 'smile')) - u, C, flip=turn < 0)
        return
    c = (47.5, 48.5 - u)                                                      # one hand never lets go of the bag
    arm(T, 'pourer', (x + 1.5, 46.0 - u), c, BONE, -1, dim=1.0)
    hand(T, 'pourer', 46, 49 - u, dim=.4)
    c = (hx, hy - u)
    arm(T, 'pourer', (x + (3.5, 5.5, 5.0)[turn + 1], 46.5 - u), c, BONE, -1 if turn < 1 else 1)
    scoop(T, how, c)
    hand(T, 'pourer', int(c[0] - 1), int(c[1] + .5))


def scoop(T, how, c):
    """The scoop: held level only with popcorn on it or in the heap of the machine; empty it stays tipped, its mouth down over the bag."""
    S = dict(CORN, a=('ne_tapchrome', 4.4), b=('ne_tapchrome', 2.4))
    x, y = int(c[0] - 1), int(c[1] + .5)
    if how == 'full':
        T.sprite(['.232.', '24321', 'aaaab', '.bbb.'], x - 5, y, S)
    elif how == 'tip':
        T.sprite(['..aab', '.3aab', '23ab.', '32...'], x - 5, y, S)
    elif how == 'empty':
        T.sprite(['..aab', '.baab', '.bab.', '.3...'], x - 5, y, S)
    elif how == 'last':
        T.sprite(['..aab', '.baab', '3bab.', '32...'], x - 5, y, S)
    elif how == 'dip':
        T.sprite(['..bbb', '..aaa'], x, y + 2, S)


# popcorn that runs over: poses at which a piece leaves the scoop, its way down, and the way on from the full small bag to the dog
OVER = (0, 2, 4, 11, 13, 15, 24, 26, 28)
FALL = ((BX, 42), (BX - 1, 43), (BX - 2, 46), (BX - 2, 49), (BX - 2, 53))
SPILL = (7, 9, 16)
HOP = ((42, 53), (43, 54), (43, 55))
LEVEL = {0: 2, 1: 3, 5: 4, 23: 0, 29: 1, 31: 2}                              # rows of popcorn in the child's bag


def pieces(T, q, u):
    for s in OVER:
        k = (q - s) % BEATS
        if k < len(FALL):
            x, y = FALL[k]
            T.put(box(x, y - u, x + 1, y - u), *CORN['3'])
            T.dot(x, y - u, *CORN['4'])
    for s in SPILL:
        k = q - s
        if 0 <= k < len(HOP):
            x, y = HOP[k]
            T.put(box(x, y - u, x + 1, y - u), *CORN['3'])


# the guest: where the back stands, the row of the feet, the legs
GUEST = {0: (0, 61, 'stand'), 3: (2, 61, 'pass'), 4: (4, 61, 'stride'), 5: (6, 61, 'pass'), 6: (8, 61, 'stride'), 7: (10, 61, 'pass'), 8: (12, 61, 'stride'), 9: (14, 60, 'pass'), 10: (16, 59, 'stride'), 11: (18, 58, 'pass'),
         12: (20, 57, 'stride'), 13: (22, 57, 'pass'), 14: (24, 57, 'stride'), 15: (27, 58, 'pass'), 16: None, 28: (-6, 61, 'stride'), 29: (-4, 61, 'pass'), 30: (-2, 61, 'stride'), 31: (0, 61, 'stand')}


def through(T, draw, inside, dim=1.0):
    """What draw(G) paints, seen only through the doorway to the seats and darker there, once a person is inside."""
    if not inside:
        draw(T)
        return
    G, old = T.copy(), T.step.copy()
    draw(G)
    on = box(SEATS[0], 37 - T.u, SEATS[1], INSIDE + 1 - T.u) & ((G.step != old) | (G.name != T.name))
    for i, n in enumerate(G.names):
        m = on & (G.name == i)
        if m.any():
            T.put(m, n, G.step - dim)


def guest(T, q, u):
    g = at_pose(GUEST, q)
    if not g:
        return
    x, f, legs = g
    C = WHO['guest']

    def draw(G):
        arm(G, 'guest', (x + 2.5, f - 9.5 - u), (x + 1.0, f - 2.7 - u), BONE, 1, dim=2.4, shade=False)
        hand(G, 'guest', x, f - 2 - u, dim=1.0, rows=('oo', 'oo'))
        G.sprite(LEGS[legs], x, f - u, C)
        G.sprite(BODY, x, f - 5 - u, C)
        G.sprite(HEADS['guest']['side'], x, f - 12 - u, C)
        c = (x + 9.5, f - 9.0 - u) if q < 2 or q == 31 else (x + 8.0, f - 7.0 - u)
        if q < 28:                                                            # the next one has no ticket yet
            G.put(box(int(c[0]), int(c[1]) - 2, int(c[0]) + 1, int(c[1]) - 1), *TICKET)
        arm(G, 'guest', (x + 4.0, f - 9.5 - u), c, BONE, 1)
        hand(G, 'guest', int(c[0] - 1), int(c[1] + .5), rows=('oo', 'oo'))
    through(T, draw, x >= 22)


TICKET = ('ne_denim', 8.6)


def seller(T, q, u):
    x, C = 11, WHO['seller']
    T.sprite(BODY, x, SILL - u, C, flip=True)
    T.sprite(HEADS['seller']['side'], x, SILL - 7 - u, C, flip=True)
    c = (11.0, 50.0 - u) if q in (0, 1, 31) else (14.0, 50.5 - u)
    arm(T, 'seller', (x + 2.5, 47.5 - u), (11.5, 50.5 - u), BONE, -1, dim=2.4, shade=False)
    arm(T, 'seller', (x + 5.5, 47.5 - u), c, BONE, -1)
    sill(T, u)
    hand(T, 'seller', 10, 51 - u, dim=.6)
    if q in (30, 31):
        T.put(box(int(c[0]) - 3, int(c[1]) - 2, int(c[0]) - 2, int(c[1]) - 1), *TICKET)
    hand(T, 'seller', int(c[0] - 1), int(c[1] + .5))


# the one with the hand lamp: where the back stands, which way, the legs; and the middle of the lamp's spot
USHER = {0: (23, -1, 'stand'), 6: (23, 1, 'stand'), 7: (25, 1, 'stride'), 8: (27, 1, 'pass'), 9: (30, 1, 'stride'), 10: None, 24: (28, -1, 'stride'), 25: (25, -1, 'pass'), 26: (23, -1, 'stand')}
SPOT = {0: (26.0, 57.0, 4.4), 6: (26.5, 57.0, 4.4), 7: (27.5, 56.5, 4.0), 8: (29.0, 55.0, 3.2), 9: (29.0, 54.0, 2.8), 12: (29.0, 53.0, 2.4), 16: (29.0, 52.0, 2.2), 17: (29.5, 51.5, 1.8), 21: (29.0, 52.0, 2.2),
        22: (29.0, 53.0, 2.4), 23: (29.0, 54.0, 2.8), 24: (29.0, 55.0, 3.2), 25: (26.5, 56.5, 4.0), 26: (26.0, 57.0, 4.4)}


def usher(T, q, u):
    g = at_pose(USHER, q)
    sx, sy, w = at_pose(SPOT, q)
    seats(T, u, sy)
    d = np.hypot((XX + .5 - sx) / w, (YY + u + .5 - sy) / max(w * .32, .9))
    floor = aisle(u) | box(DOOR[0], INSIDE - u, 40, INSIDE + 1 - u)
    T.put(floor & (d < 1.0), 'ne_torchpool', whole(np.clip(8.2 - 3.6 * d, 4.0, 7.6), 2))
    if not g:
        return
    x, way, legs = g
    C, f = WHO['usher'], INSIDE - 1

    def lamp(G, c):
        """A hand lamp pointing down: a dark grip under the hand, a lit head under the grip."""
        a, y = int(c[0] - 1), int(c[1] + .5)
        G.put(box(a, y + 1, a + 1, y + 1), 'ne_tapchrome', 2.6)
        G.put(box(a, y + 2, a + 1, y + 2), 'ne_marqueebulb', 9.6)
        hand(G, 'usher', a, y)

    def draw(G):
        s = (lambda a: x + a) if way > 0 else (lambda a: x + 8 - a)
        c = (x + .5, f - (4.5 if way < 0 else 3.9) - u)                       # the lamp stays in one hand, on the side away from the child
        if way > 0:
            arm(G, 'usher', (s(2.5), f - 9.5 - u), c, BONE, way, dim=1.4, shade=False)
            lamp(G, c)
        else:
            arm(G, 'usher', (s(2.5), f - 9.5 - u), (s(1.0), f - 2.7 - u), BONE, way, dim=2.6, shade=False)
            hand(G, 'usher', int(s(1.0) - 1), f - 2 - u, dim=1.0)
        G.sprite(LEGS[legs], x, f - u, C, flip=way < 0)
        G.sprite(BODY, x, f - 5 - u, C, flip=way < 0)
        G.sprite(HEADS['usher']['side'], x, f - 12 - u, C, flip=way < 0)
        if way > 0:
            arm(G, 'usher', (s(4.0), f - 9.5 - u), (s(7.0), f - 3.9 - u), BONE, way)
            hand(G, 'usher', int(s(7.0) - 1), f - 3 - u)
        else:
            arm(G, 'usher', (s(4.0), f - 9.5 - u), c, BONE, way)
            lamp(G, c)
    through(T, draw, 6 < q < 26, dim=.5)


CX = 31
CHEW = {0: 'up', 20: 'eat', 23: 'full', 27: 'up'}


def child(T, q, u):
    C, f, how = WHO['child'], OUT, at_pose(CHEW, q)
    x = CX - (how == 'eat')
    T.sprite(['.ccccc..', 'cccccc..', 'dccccc..', 'dccccc..', 'dccccc..', 'tt.ttt..', 'kk.kkkk.'], x, f - u, C)
    T.sprite(HEADS['child'][how], x, f - 7 - u, C)
    P = {**CORN, **PAPER}
    if how == 'eat':                                                          # the small bag upside down over the mouth, both mittens at its bottom
        c, far = (x + 6.5, f - 11.0 - u), (x + 9.0, f - 11.0 - u)
        arm(T, 'child', (x + 6.0, f - 7.0 - u), far, SMALL, 1, dim=1.2, shade=False)
        arm(T, 'child', (x + 5.0, f - 6.5 - u), c, SMALL, 1)
        T.sprite(['.bcb.', '.bcb.', '.bcb.', 'cbcbc', 'cbcbc'], x + 5, f - 9 - u, P)
        hand(T, 'child', int(far[0]), int(far[1] + .5), rows=('gg', 'gg'), dim=.8)
    else:
        n = at_pose(LEVEL, q)
        c = (x + 8.5, f - 4.0 - u)
        T.sprite(['cbcbc', 'cbcbc', 'dbcbd', '.bcb.'], x + 8, f - 3 - u, P)
        T.put(box(x + 9, f - 6 - u, x + 11, f - 6 - u), *(CORN['2'] if n > 1 else ('ne_paint_cream', 4.0)))
        if n > 2:
            T.sprite(['.342.', '32423'][n < 4:], x + 8, f - 6 - u, P)
        arm(T, 'child', (x + 4.0, f - 5.5 - u), c, SMALL, 1)
    hand(T, 'child', int(c[0] - 1), int(c[1] + .5), rows=('gg', 'gg'))


DOG = ['n.oooo....', 'BBeoOo....', '.BBoOo....', '..BBo.....', '..BBoo....', '..BBooo...', '..BBoOOoo.', '..B.Ooooo.', '.BB.OoooOo']
SNAP = {0: 'sit', 10: 'snap', 11: 'sit', 12: 'snap', 13: 'sit', 19: 'snap', 20: 'sit'}


def dog(T, q, u):
    D = dict(o=('ne_dog', 5.4), O=('ne_dog', 3.2), B=('ne_dog', 8.4), n=('ne_hair', .4), e=('ne_hair', .2))
    T.sprite(DOG, 45, OUT - u, D)
    if at_pose(SNAP, q) == 'snap':
        T.dot(45, OUT - 6 - u, 'ne_dog', 1.0)


def dark_door(u):
    return box(SEATS[0], 37 - u, SEATS[1], INSIDE - 1 - u)


# ---- the snow: flakes one after another down their columns, each at the end of the loop where the next one was at its start
FLAKES = ((2, 3, 5), (5, 14, 2), (1, 22, 9), (7, 27, 4), (59, 6, 1), (62, 18, 7), (56, 25, 3), (12, 9, 6), (18, 28, 0), (24, 2, 8), (31, 19, 5), (37, 11, 1), (43, 29, 9), (49, 5, 4), (53, 21, 7))


def snow(T, q, art, u, keep):
    for x, y, s in FLAKES:
        for n in (0, 1):
            row = y + q + 32 * n
            col = x + int(np.round(1.2 * np.sin(2 * np.pi * (row / 32 + s / 10))))
            if row > 62 or keep[row, col] or (not art and row < CANOPY and 9 < col < 56):
                continue
            near = row + u > CANOPY - 3
            if CANOPY - 1 <= row + u <= 35:                                   # white before a white canopy
                continue
            T.dot(col, row, 'ne_snoweve', 8.6 if near else 6.0)


def still(art):
    if art not in _STILL:
        T, u = Tones(), UP[art]
        street(T, u)
        front(T, art, u)
        window(T, u)
        lobby(T, u)
        seats(T, u)
        canopy(T, art, u)
        _STILL[art] = T
    return _STILL[art]


_STILL = {}


def scene(p, art):
    q = p % BEATS
    u = UP[art]
    T = still(art).copy()
    T.u = u
    usher(T, q, u)
    empty = T.copy()
    seller(T, q, u)
    pourer(T, q, u, 'body')
    machine(T, q, u)
    counter(T, u)
    bag(T, u)
    pourer(T, q, u, 'arms')
    guest(T, q, u)
    dog(T, q, u)
    child(T, q, u)
    pieces(T, q, u)
    keep = (T.name != empty.name) | (T.step != empty.step) | T.isa('ne_greathall', 'ne_skinrose', 'ne_cloth_teal', 'ne_cloth_rust', 'ne_torchpool') | (dark_door(u))
    snow(T, q, art, u, keep)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the picture house')


if __name__ == '__main__':
    dusk = {'snowy dusk': [(y, pk.shade('ne_snoweve', s)) for y, s in ((0, 1.0), (12, 1.5), (25, 2.4), (31, 3.0), (52, 4.6))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=dusk)
    pk.finish(problems, code)
