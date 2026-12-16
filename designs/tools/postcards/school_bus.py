"""First Day: children climb onto a yellow school bus under maples just turning, and a mother waves. The opener of Back to School.

The picture: a quiet street on a late-summer morning. Our own yellow bus stands at the kerb, seen from its door side and a little from the front, running off the left edge: a rounded roof, one level row of windows, dark guard lines, a short bonnet, a plain disc wheel, the folding door open. It carries no badge, word, number or sign, and its warning lamps stay dark.
The smallest child is on the step with a hand on the rail, a girl waits her turn, the big boy looks back to wave. Two children are in their seats. The mother holds up her hand, a small dog on its lead beside her. Behind: a house, a picket fence, two maples with their first orange.

Scale: the bus is 3.1 m high, 38 rows in the art (12 px to the metre) and 31 rows on the face (10 px); a ten-metre bus of which about five to six metres show. The people on the pavement stand some 2 m nearer to us, at about 14 px to the metre in the art and 12 to 13 on the face; the smallest child stands in the bus's own plane.

The story, one a loop: the smallest child climbs one step, turns, waves to the mother, turns again and steps back down to where she began. Meanwhile the big boy lowers his hand and turns round to watch, then turns back and waves once more; the waiting girl looks up and down again; a child in a window waves back; a leaf comes out from behind a crown, drifts down and goes out of sight behind the bus.
Every figure is on the panel in every frame and ends in its first pose, so nobody appears or vanishes at the join; the leaf starts and ends behind something. Poses change on a shared beat of three frames, the mother and the smallest child on its first frame, the others on the second.

The face: the same street lower down, the sky between the maples kept for the clock and date; nothing beside the digits changes.

For the designs that follow in Back to School, the series' children. The sun is on the left; a capital letter is the lit tone of its small one.
- SMALL, 1.15 to 1.2 m: 16 px, fair skin, auburn hair, teal backpack, cream shirt, red trousers. Poses: 0 side-on from behind with a hand on the rail, 1 one foot up, 2 side view, 3 and 4 facing us and waving.
- MID, 1.3 m: 18 px, light tan skin, black bob, red backpack, lilac shirt, violet skirt. Poses: 0 waiting, 1 looking up.
- BIG, 1.4 m: 20 px, dark brown skin, short black curls, blue backpack, green shirt, navy trousers rolled up. Poses: 0 and 1 waving, 2 arm down, 3 head turned, 4 turned round.
- MOM, 1.7 m: 23 px, brown skin, dark hair in a bun, cream jersey, jeans. SEATED and SEATED_WAVE: heads of 6 px for a window.
- A head is 5 px wide and 4 rows high with its hair: hair, forehead, one eye pixel just inside the edge, jaw; then a neck row in a darker skin tone. The children are 4, 4.5 and 5 heads tall, the mother nearly 6.
- SHORTER lists the rows to leave out of each sprite for a smaller scene (14, 17, 18 and 20 px); never a head row.
- INKS holds each one's colours, and SKIN, HAIR, RED, BLUE, TEAL, VIOLET, GREEN, CREAM and DENIM are the ramps `bs_kid_skin` (steps 2.8 and 4 dark brown, 5 and 6.4 brown, 7.2 and 8.4 light tan, 7.6 and 8.8 fair), `bs_kid_hair` (0.4 to 1.6 black, 5.4 auburn, 8 blond), `bs_kid_red`, `_blue`, `_teal`, `_violet`, `_green`, `_cream` and `_denim`.

Helpers to reuse: Tones, crown (a maple with patches just turning), bus, wheel, doorway, person, shadow (long morning shadows on the ground), DOG.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'school-bus'
FRAMES, SPEED = 48, 200
META = {"title": "First Day", "category": "everyday",
        "description": "First morning of the school year: children with bright new backpacks climb onto a yellow bus under maples just turning, and a parent waves from the pavement. "
                       "#backtoschool #schoolbus #pixelart"}
# ink blue and plum on a pale morning sky
TEXT = ('#0B1C48', '#5A0C34')

pk.register_ramps({
    # the morning: clear blue (0-3), pale blue (4-6), cream near the roofs (7-10)
    'bs_bus_sky': pk.make_ramp(['#5C9CDA', '#84B8E6', '#A8D0EC', '#CCE2E6', '#ECEAD4', '#FFF2D0']),
    # the bus: brown shade (0-2), amber (3-4), school-bus yellow (5-7), sunlit (8-10)
    'bs_bus_yellow': pk.make_ramp(['#4E2420', '#944A18', '#D47E10', '#F4A814', '#FFC832', '#FFEC9A']),
    'bs_bus_ink': pk.make_ramp(['#14122C', '#262442', '#403E5E', '#66647E', '#9694A6', '#D0CED0']),
    'bs_bus_glass': pk.make_ramp(['#2A3458', '#445C82', '#6C8AAC', '#98B8CC', '#C4DEE2', '#F2FAF0']),
    'bs_bus_leaf': pk.make_ramp(['#12302E', '#1C5234', '#367C38', '#62A23C', '#A0CA4A', '#E4EC86']),
    'bs_bus_turn': pk.make_ramp(['#56182A', '#A02C26', '#D85028', '#F48A30', '#FFBC4C', '#FFE890']),
    'bs_bus_road': pk.make_ramp(['#34325A', '#504E72', '#706E8C', '#9492A2', '#BCB6B6', '#E0D6CA']),
    'bs_bus_path': pk.make_ramp(['#5A5082', '#80749C', '#AC9CAE', '#D4C0B4', '#F0DEC0', '#FFF4D8']),
    'bs_bus_house': pk.make_ramp(['#5E6896', '#8A94BA', '#B6BED2', '#DCDEDE', '#F6F0DE', '#FFFCF0']),
    'bs_bus_roof': pk.make_ramp(['#34284E', '#564068', '#7C5A78', '#A07886', '#C69C98', '#E8CAB2']),
    'bs_bus_wood': pk.make_ramp(['#2A1A30', '#4A3040', '#6E4A48', '#96684C', '#C0945E', '#E6C68C']),
    # the children of the series and their clothes
    'bs_kid_skin': pk.make_ramp(['#2A1020', '#5C2E2C', '#8E4E34', '#BC7846', '#E2A678', '#FFDABA']),
    'bs_kid_hair': pk.make_ramp(['#160E26', '#2E1A30', '#5C2E30', '#A2522E', '#DC9448', '#F8DC9C']),
    'bs_kid_red': pk.make_ramp(['#4A1038', '#8C1C42', '#CE2C42', '#F45850', '#FF9484', '#FFD2C4']),
    'bs_kid_blue': pk.make_ramp(['#141C58', '#1C3A96', '#2462CC', '#3E92EC', '#86C2FA', '#D4EEFF']),
    'bs_kid_teal': pk.make_ramp(['#0C2E4C', '#0C5668', '#128A88', '#2EBEA6', '#86E4C6', '#DCFAEA']),
    'bs_kid_violet': pk.make_ramp(['#281650', '#4A2C86', '#7448B8', '#A074DC', '#CCA8F2', '#F0E2FF']),
    'bs_kid_green': pk.make_ramp(['#0E2E38', '#145440', '#268046', '#56AE4E', '#A2D66E', '#E6F6B4']),
    'bs_kid_cream': pk.make_ramp(['#4A4474', '#78709A', '#AEA4B4', '#DCD0C8', '#F8EEDC', '#FFFEF4']),
    'bs_kid_denim': pk.make_ramp(['#161A42', '#28346A', '#3E5490', '#5C7CB4', '#8CA8D0', '#C6D6EA']),
})
SKY, YELLOW, INK, GLASS, LEAF, TURN, ROAD, PATH, HOUSE, ROOF, WOOD = (
    'bs_bus_' + w for w in ('sky', 'yellow', 'ink', 'glass', 'leaf', 'turn', 'road', 'path', 'house', 'roof', 'wood'))
SKIN, HAIR, RED, BLUE, TEAL, VIOLET, GREEN, CREAM, DENIM = (
    'bs_kid_' + w for w in ('skin', 'hair', 'red', 'blue', 'teal', 'violet', 'green', 'cream', 'denim'))
FINE = (SKY,)                          # laid in quarter steps; the others in half steps
YY, XX = np.mgrid[0:N, 0:N].astype(float)


def colours(name, step):
    """The colour of a ramp at an array of steps."""
    t = np.array([rgb(c) for c in pk.paint_kit.RAMPS[name]], float)
    s = np.clip(step, 0, 9.9999)
    i = np.floor(s).astype(int)
    f = (s - i)[..., None]
    return t[i] * (1 - f) + t[i + 1] * f


def whole(step, per=1.0):
    """Round tones to whole steps, so that shapes stay crisp."""
    return np.floor(np.asarray(step) * per + 0.5) / per


def vn(x, y, scale=4.0, seed=0):
    """Smooth noise in 0..1 over arrays of places."""
    x, y = np.broadcast_arrays(np.asarray(x, float) / scale, np.asarray(y, float) / scale)
    x0, y0 = np.floor(x), np.floor(y)

    def h(a, b):
        v = np.sin(a * 127.1 + b * 311.7 + seed * 74.7) * 43758.5453
        return v - np.floor(v)
    tx, ty = x - x0, y - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    return (h(x0, y0) * (1 - tx) + h(x0 + 1, y0) * tx) * (1 - ty) + (h(x0, y0 + 1) * (1 - tx) + h(x0 + 1, y0 + 1) * tx) * ty


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour, so that light and shade are laid along each material's own ramp and never turn grey. A step of -1: nothing."""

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

    def box(self, x0, y0, x1, y1, name, step):
        self.put((XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1), name, step)

    def dot(self, x, y, name, step):
        x, y = int(x), int(y)
        if 0 <= x < N and 0 <= y < N:
            self.step[y, x], self.name[y, x] = min(10, max(0, step)), self.index(name)

    def lift(self, on, by):
        on = on & (self.step >= 0)
        self.step[on] = np.clip(self.step + by, 0, 10)[on]

    def sprite(self, rows, x0, foot, legend):
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}."""
        y0 = foot - len(rows) + 1
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch in legend:
                    self.dot(x0 + i, y0 + j, *legend[ch])

    def copy(self):
        t = Tones()
        t.step, t.name, t.names = self.step.copy(), self.name.copy(), list(self.names)
        return t

    def lay(self, im):
        for i, name in enumerate(self.names):
            on = (self.name == i) & (self.step >= 0)
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]


# ---- the plan of each version. Rows of the bus from the roof to the road; the columns are the same in both

PLAN = {
    True: dict(roof=17, rail=21, win=(23, 31), guards=(33, 37, 47), stripe=38, skirt=48, wheel=6.4, bonnet=34, bumper=(45, 47), lamp=39, road=54, kerb=56, step=49,
               feet=61, sky=[(0, 1.6), (10, 3.2), (20, 6.0), (32, 9.0)], drop=False),
    False: dict(roof=29, rail=32, win=(34, 39), guards=(42, 50), stripe=46, skirt=53, wheel=5.4, bonnet=43, bumper=(50, 52), lamp=47, road=59, kerb=60, step=54,
                feet=62, sky=[(0, 1.2), (12, 2.6), (24, 5.0), (34, 8.4)], drop=True),
}
DOOR = (33, 43)                        # the doorway's columns
WINDOWS = ((-6, -1), (2, 7), (10, 15), (18, 23), (26, 31))
FRONT = 44                             # the column where the cabin's side ends and its slanting windscreen begins
NOSE = 57                              # and where the bonnet's side ends and the front begins


# ---- maples

def crown(T, blobs, seed, turned, k=0, breeze=0.0):
    """A maple's crown: overlapping clumps (x, y, radius), far ones first, each shaded as a ball lit from the left, with ragged leafy edges; `turned` lists the clumps whose sunny tips have gone orange (index: how far, 0 to 1)."""
    for i, (cx, cy, r) in enumerate(blobs):
        dx, dy = XX - cx, YY - cy
        ang = np.arctan2(dy, dx)
        edge = r * (0.86 + 0.34 * vn(ang * 3.2 + 9, r, 1.0, seed + i)) + 2.0 * (vn(XX, YY, 1.7, seed + 40 + i) - 0.5)
        d = np.hypot(dx, dy * 1.12)
        on = d <= edge
        ball = 5.0 - 2.0 * dx / r - 2.0 * dy / r + 2.6 * (vn(XX, YY, 2.2, seed + 80) - 0.5)
        T.put(on, LEAF, whole(np.clip(ball, 1.2, 8.4)))
        a = turned.get(i, 0.0)
        if a:
            out = 0.55 * d / edge - 0.22 * (0.5 * dx + dy) / r + 0.95 * vn(XX, YY, 3.0, seed + 120)
            T.put(on & (out > 1.45 - 0.75 * a), TURN, whole(np.clip(ball + 0.4, 3.2, 8.0)))


def trunk(T, pts, w0, w1):
    """A trunk or limb through hand-set points, lit on the left."""
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = int(max(abs(x1 - x0), abs(y1 - y0)) * 2 + 1)
        for j in range(n + 1):
            t = j / n
            x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
            w = w0 + (w1 - w0) * (y - pts[-1][1]) / (pts[0][1] - pts[-1][1] + 1e-6)
            for i in range(int(round(w))):
                T.dot(round(x - w / 2 + i), round(y), WOOD, 6.0 if i == 0 else 3.4 if i < w - 1 else 2.0)


# ---- the street behind

def backdrop(T, P, art, k):
    s = np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']])
    T.put(YY < N, SKY, whole(s, 4))
    d = 0 if art else 12
    # far gardens: a hazy row of round trees
    for x, y, r in ((24, 17, 4.6), (31, 18, 3.6), (18, 18, 4), (38, 18, 4)):
        T.put(np.hypot(XX - x, (YY - y - d) * 1.2) <= r, LEAF, whole(7.4 - 0.25 * (XX - x)))
    # the house across the street: a slate roof with a dormer, pale boards, a shuttered window
    ridge, eaves = (7, 15) if art else (26, 32)
    x0, x1 = (31, 56) if art else (36, 60)
    slope = (YY - ridge) / (eaves - ridge)
    T.box(x0 + 2, eaves, x1 - 2, eaves + 26, HOUSE, 6.4)
    T.put((YY > eaves) & (XX >= x0 + 2) & (XX <= x1 - 2) & ((YY - eaves) % 3 == 0), HOUSE, 5.4)
    T.box(x0 + 2, eaves + 1, x1 - 2, eaves + 1, HOUSE, 3.0)
    T.put((YY >= ridge) & (YY <= eaves) & (XX >= x0 + 5 - 5 * slope) & (XX <= x1 - 5 + 5 * slope), ROOF, whole(5.6 - 1.0 * ((YY - ridge) % 3 == 2), 2))
    T.put((YY == ridge) & (XX >= x0 + 5) & (XX <= x1 - 5), ROOF, 7.6)
    c = x0 + (8 if art else 11)
    T.box(c, ridge - 3, c + 3, ridge + 1, TURN, 2.2)
    T.box(c, ridge - 3, c, ridge + 1, TURN, 3.4)
    T.box(c, ridge - 3, c + 3, ridge - 3, HOUSE, 7.0)
    w, u = eaves + 4, x1 - 7
    T.box(u, w, u + 4, w + 6, GLASS, 4.0)
    T.box(u, w, u + 4, w + 2, GLASS, 6.0)
    # hedge and pickets
    h = P['bonnet'] - 4
    T.put((YY >= h - 1 - (vn(XX, 0, 2.2, 5) > 0.5)) & (XX >= 44), LEAF, whole(4.6 + 1.8 * vn(XX, YY, 1.7, 8)))
    T.put((YY >= h + 1) & (XX >= 44), LEAF, 3.4)
    T.put((YY >= h + 1) & (XX >= 44) & (XX % 3 != 1), HOUSE, 8.4)
    T.put((YY >= h + 1) & (XX >= 44) & (XX % 3 == 0), HOUSE, 7.0)
    T.box(44, h + 3, 63, h + 3, HOUSE, 6.0)


MAPLES = {
    True: dict(left=[(22, 0, 7), (2, 12, 8), (16, 10, 6.5), (24, 7, 5), (-1, 4, 9), (9, 12, 7), (17, 3, 8), (8, 4, 9)], lt={0: 0.7, 2: 0.6, 3: 0.95, 4: 0.3, 6: 0.45, 5: 0.4},
               right=[(54, 2, 6), (64, 22, 6), (56, 9, 5.5), (66, 12, 9), (60, 14, 6), (62, 4, 8)], rt={0: 0.95, 1: 0.6, 2: 0.8, 4: 0.6, 5: 0.35},
               gaps=((5, 9), (14, 6), (20, 11), (60, 9)), trunks=(((7, 20), (8, 10)), ((62, 44), (61, 26), (61, 12)))),
    False: dict(left=[(10, 8, 3), (5, 6, 5.5), (10, 21, 4.5), (0, 25, 6.5), (7, 25, 5), (-1, 9, 8), (9, 14, 5.5), (2, 17, 8)], lt={0: 0.8, 1: 0.6, 2: 0.95, 4: 0.6, 6: 0.6, 5: 0.3, 7: 0.3},
                right=[(57, 7, 5), (65, 28, 6), (54, 18, 4.5), (57, 25, 5), (66, 10, 8), (56, 13, 5.5), (62, 19, 7)], rt={0: 0.8, 1: 0.6, 2: 0.95, 3: 0.75, 5: 0.5, 6: 0.3},
                gaps=((3, 13), (6, 22), (59, 15)), trunks=(((4, 31), (4, 20)), ((62, 50), (61, 34), (60, 20)))),
}


GAP = ['.gG.', 'gGGg', '.Gg.'], ['gG.', '.Gg'], ['.Gg', 'GGg', 'g..']       # where the low sun comes through the leaves


def maples(T, art, k):
    M = MAPLES[art]
    trunk(T, M['trunks'][0], 3, 3)
    trunk(T, M['trunks'][1], 4, 3)
    U = Tones()
    crown(U, M['left'], 301, M['lt'])
    crown(U, M['right'], 101, M['rt'])
    on = U.step >= 0
    # a breath of air turns the leaves to the light, once a loop, from left to right
    u = (XX + 0.5 * YY - 96 * (k // 3 * 3 / FRAMES) + 10) % 96
    by = np.where(u < 22, 1.0 * np.sin(np.pi * np.clip(u / 22, 0, 1)), 0) * (vn(XX, YY, 2.4, 61) > 0.42)
    if not art:
        by = by * ((XX < 9) | (XX > 55) | (YY > 28))
    U.lift(on, whole(by, 2))
    for name in (LEAF, TURN):
        i = U.index(name)
        hit = on & (U.name == i)
        T.put(hit, name, U.step)
    for i, (x, y) in enumerate(M['gaps']):
        T.sprite(GAP[i % 3], x, y, dict(g=(LEAF, 7.6), G=(LEAF, 9.4)))

LEAVES = ['LL.', '.Ll'], ['.L', 'Ll'], ['.lL', 'LL.'], ['L.', 'lL']


def falling(T, art, k):
    """One leaf: out from behind the crown, down past the sky, and out of sight behind the bus; a row a beat."""
    b = k // 3
    if 1 <= b <= 14:
        x, y = (28, 4 + b) if art else (54, 26 + (b * 4 + 1) // 3)
        sway = (0, 1, 2, 2, 1, 0, 0, 1, 2, 3, 3, 2, 1, 1, 2)[b]
        T.sprite(LEAVES[b % 4], x + sway, y, dict(L=(TURN, 5.4), l=(TURN, 3.6)))


# ---- the bus

def bus(T, P):
    top, rail, (w0, w1), skirt = P['roof'], P['rail'], P['win'], P['skirt']
    road, bon = P['road'], P['bonnet']
    # road, its shade under the bus, the kerb
    T.box(0, skirt - 4, 63, 63, ROAD, 5.0)
    T.box(0, skirt - 4, 61, road, ROAD, 1.4)
    T.box(0, road, 63, road, ROAD, 2.4)
    # the side, darker toward the skirt; a rounded roof; the cabin's end
    side = (XX <= FRONT) & (YY >= top) & (YY <= skirt)
    side &= XX <= FRONT - np.interp(YY, [top, top + 1, top + 2, top + 3], [5, 3, 1, 0])
    T.put(side, YELLOW, whole(np.interp(YY, [rail, w1, skirt], [6.4, 6.2, 5.2]), 2))
    T.put(side & (YY < rail), YELLOW, np.interp(YY, [top, top + 1, top + 2, rail], [9.0, 8.4, 7.6, 7.0]))
    T.put(side & (YY == rail), YELLOW, 3.4)
    # the slanting windscreen and the roof's front end
    n = bon - w0
    for y in range(top + 1, bon + 1):
        a, b = FRONT + 1, FRONT + 4 + (y >= rail) + max(0, (y - w0) * 2 // n)
        if y < top + 3:
            a, b = FRONT + 1 - (top + 3 - y) * 2, FRONT + 4 - (top + 3 - y)
        for x in range(a, b + 1):
            T.dot(x, y, YELLOW, 5.0 if y < rail else 4.2)
            if w0 <= y < bon - 1 and FRONT + 1 < x < b:
                T.dot(x, y, GLASS, 6.6 if x + (y - w0) // 2 < FRONT + 5 else 5.0)
    T.dot(FRONT + 1, rail - 1, RED, 2.4)                               # warning lamps, unlit
    T.dot(FRONT + 4, rail - 1, RED, 2.4)
    # the bonnet: its side, its sloping top, then the front in half shade
    for x in range(FRONT + 1, NOSE + 7):
        y0 = bon + (x > FRONT + 5) + (x > NOSE - 2) + (x > NOSE) + (x > NOSE + 5)
        for y in range(y0, P['bumper'][0]):
            T.dot(x, y, YELLOW, (8.6 if y == y0 else 7.0 if y == y0 + 1 else 5.8) if x <= NOSE else (6.4 if y == y0 else 3.9))
    lamp = P['lamp']
    for y in range(lamp - 1, P['bumper'][0] - 1):                      # plain level slats between the lamps
        for x in (NOSE + 4, NOSE + 5, NOSE + 6):
            T.dot(x, y, INK, 1.6 if (y - lamp) % 2 else 3.4)
    T.box(NOSE + 1, lamp, NOSE + 3, lamp + 2, CREAM, 8.4)
    T.box(NOSE + 1, lamp, NOSE + 2, lamp + 1, CREAM, 9.8)
    T.box(NOSE + 1, lamp + 3, NOSE + 3, lamp + 3, YELLOW, 2.6)
    # the guard lines, level from the tail to the door, the middle one on to the bonnet
    for g in P['guards']:
        T.box(0, g, FRONT, g, INK, 1.4)
    for x in range(FRONT + 1, NOSE - 1):
        T.dot(x, P['stripe'], INK, 1.4)
    # windows on one level row
    for a, b in WINDOWS:
        T.box(a - 1, w0 - 1, b + 1, w1 + 1, INK, 1.6)
        T.box(a, w0, b, w1, GLASS, 4.4)
        T.put((XX >= a) & (XX <= b) & (YY >= w0) & (YY <= w1) & (XX - a + (YY - w0) < 5), GLASS, 6.4)
    # bumper
    T.box(NOSE - 2, P['bumper'][0], NOSE + 6, P['bumper'][1], INK, 1.8)
    T.box(NOSE - 2, P['bumper'][0], NOSE + 6, P['bumper'][0], INK, 4.4)
    wheel(T, 51.5, P)


def wheel(T, cx, P):
    r = P['wheel']
    cy = P['road'] - r + 0.5
    d = np.hypot(XX - cx, YY - cy)
    T.put((d <= r + 2.1) & (YY <= P['skirt'] + 1) & (YY < cy + 1), YELLOW, whole(7.4 - 0.12 * (XX - cx) * 2, 2))     # the arch's lip
    T.put((d <= r + 1.0) & (YY <= P['skirt'] + 1), INK, 0.4)
    T.put(d <= r, INK, 1.8)
    T.put(d <= r * 0.56, INK, whole(7.4 - 0.5 * (XX - cx) - 0.3 * (YY - cy)))
    T.put(d <= r * 0.2, INK, 4.4)


def doorway(T, P):
    """The open door: frame, the light inside, three steps, the handrail and the two leaves folded back."""
    a, b = DOOR
    w0, w1, st = P['win'][0], P['win'][1], P['step']
    T.box(a, w0 - 1, b, st + 1, INK, 1.4)
    T.box(a + 1, w0, b - 3, st, ROOF, 4.4)
    T.box(a + 1, w0, b - 3, w0 + 1, ROOF, 2.6)
    T.box(a + 1, w0 + 2, b - 3, w1 - 1, GLASS, 7.6)                    # the far window
    for i, y in enumerate((st, st - 3, st - 6)):                       # the treads
        T.box(a + 1, y, b - 3, y, PATH, 7.4 - 0.8 * i)
        T.box(a + 1, y + 1, b - 3, y + 1, ROOF, 1.8)
    T.box(a + 1, w1, a + 1, st - 2, INK, 5.6)                        # the rail
    T.box(b - 2, w0, b - 2, st - 1, INK, 2.2)
    T.box(b - 1, w0, b - 1, st - 1, GLASS, 6.4)
    T.box(b, w0, b, st - 1, INK, 2.2)
    T.box(b - 1, (w0 + st) // 2 + 1, b - 1, (w0 + st) // 2 + 2, INK, 2.2)


def pavement(T, P):
    y0 = P['kerb']
    T.box(0, y0 - 1, 63, y0 - 1, ROAD, 2.0)
    T.box(0, y0, 63, y0, PATH, 8.0)
    T.put(YY > y0, PATH, 6.0)
    T.put((YY > y0 + 1) & (np.floor(XX - 0.8 * (YY - y0)) % 15 == 0), PATH, 5.0)


# ---- people. The sun is on the left: the lit letter of each pair is a capital

MOM_BODY = [
    '.CCccxxx....',
    '.CCcxcx.....',
    '.CCcxcx.....',
    '.CCcxcx.....',
    '.CCccxx.....',
    '.CCcccx.....',
    '..CcxsS.....',
    '..Cccxx.....',
    '..Jjjjj.....',
    '..Jjjjj.....',
    '..Jj.jj.....',
    '..Jj.jj.....',
    '..Jj.jj.....',
    '..Jj.jj.....',
    '..zz.zz.....',
    '..oo.ooo....']
MOM = {0: [                            # the mother, 1.7 m: one hand up, its palm swinging
    '...hhh..ss..',
    'hhhhhsS.ss..',
    'hhhhSeS..s..',
    '..hhSSs..c..',
    '...zzz..cc..',
    '..Ccccccc...',
    '.CCccccc....'] + MOM_BODY, 1: [
    '...hhh....ss',
    'hhhhhsS..sss',
    'hhhhSeS..s..',
    '..hhSSs..c..',
    '...zzz..cc..',
    '..Ccccccc...',
    '.CCccccc....'] + MOM_BODY}
BIG_LEGS = [
    '...Jjjjqqq.',
    '...JjjjJ...',
    '...Jj.jj...',
    '...Jj.jj...',
    '...Sz.sz...',
    '...Sz.sz...',
    '...ww.ww...',
    '..ooo.oo...']
BIG_PACK = [
    '...CccPppp.',
    '...CccPpppq',
    '...CccPpppq',
    '...CccPpppq',
    '...CccPpppq',
    '...CscPpppq']
BIG_HEAD = ['....hhh....', '...Sshhh...', '...Seshh...', '...SSss....']
BIG = {0: ['SS..hhh....', 'SS.Sshhh...', '.s.Seshh...', '.s.SSss....', '.cc.zz.....', '..cCccPp...'] + BIG_PACK + BIG_LEGS,      # the big boy, 1.4 m, waving back
       1: ['.SS.hhh....', '.SSSshhh...', '.s.Seshh...', '.s.SSss....', '.cc.zz.....', '..cCccPp...'] + BIG_PACK + BIG_LEGS,
       2: BIG_HEAD + ['....zz.....', '...CccPp...'] + BIG_PACK + BIG_LEGS}                                              # his arm down
BIG[3] = [r[::-1][2:] + '..' for r in BIG_HEAD] + BIG[2][4:]           # only his head turned to the bus
BIG[4] = [r[::-1] for r in BIG[2]]                                     # and all of him
MID_BODY = [
    '....zz....',
    '.Pp.Cpcc..',
    'PpppCpcc..',
    'PpppcSsc..',
    'PpppCccc..',
    'PpppCccc..',
    'Ppppcccc..',
    '.qqqdddd..',
    '...Ddddd..',
    '...Dddddd.',
    '....Sz.s..',
    '....Sz.s..',
    '....ww.w..',
    '....oo.oo.']
MID = {0: ['....hhh...', '...hhhsS..', '...hhSeS..', '...hhSSs..'] + MID_BODY,      # the girl who waits, 1.3 m
       1: ['...hhh....', '..hhhSeS..', '..hhhSSs..', '...hhSs...'] + MID_BODY}      # she looks up
SMALL_LEGS = [
    '..Jjjjjj..',
    '..Jjjjjj..',
    '..Jj.jj...',
    '..Jj.jj...',
    '..ww.ww...',
    '..oo.oo...']
SMALL_TOP = [
    '...hhhhh..',
    '..Shhhhhh.',
    '..Seshhhh.',
    '..SSshhh..',
    '....zz....',
    '.cCPPPpc..',
    'scCPPPppc.',
    '..CPPPppc.',
    '..CPqqppc.',
    '..cqpppqs.']
SMALL = {0: SMALL_TOP + SMALL_LEGS,    # the smallest, 1.15 m, on the step, hand on the rail
         1: SMALL_TOP + ['..Jjjjjj..', '..Jjjjjj..', '..Jj.ww...', '..Jj.oo...', '..ww......', '..oo......'],      # one foot up
         2: [                          # turning
    '...hhhhh..',
    '..Shhhhhh.',
    '..Seshhhh.',
    '..SSshhh..',
    '....zz....',
    '...CccPp..',
    '...CccPpp.',
    '...CccPppq',
    '...Cscpppq',
    '...Cccqqq.',
    '...Jjjj...',
    '...Jjjj...',
    '...Jj.j...',
    '...Jj.j...',
    '...ww.w...',
    '..ooooo...'],
         3: [                          # waving to her mother
    '.S.hhhhh..',
    'SS.hhhhhh.',
    'S.hhSSshh.',
    'S.hSeSeh..',
    's..SSss...',
    'cc..zz....',
    '.cCpCcpc..',
    '..CpCcpcc.',
    '...pCcp.c.',
    '...CCcc.s.',
    '...CCcc...',
    '..JJjjjj..',
    '..Jj.jj...',
    '..Jj.jj...',
    '..ww.ww...',
    '..oo.oo...']}
SMALL[4] = ['...hhhhh..', 'S..hhhhhh.', 'SShhSSshh.', 'S.hSeSeh..'] + SMALL[3][4:]
SEATED = [                             # already in their seats; the last row is left out on the face
    '.hhhh.',
    'hhSShh',
    'keSSek',
    '.SSSS.',
    'CCcccc',
    'CCcccc']
SEATED_WAVE = [
    '....SS',
    '.hhhSS',
    'hhSShS',
    'keSSek',
    '.SSSSC',
    'CCcccc',
    'CCcccc']
DOG = {0: [
    '..kbbb.',
    '..kbebn',
    '..kbWW.',
    't.bbr..',
    't.bbWW.',
    '.bbbbW.',
    '.bbbWW.'], 1: [
    '..kbbb.',
    '..kbebn',
    '..kbWW.',
    '..bbr..',
    'ttbbWW.',
    '.bbbbW.',
    '.bbbWW.']}


INKS = {
    'mom': dict(h=(HAIR, 1.6), s=(SKIN, 5.0), S=(SKIN, 6.4), e=(HAIR, 0.0), z=(SKIN, 4.0), c=(CREAM, 7.2), C=(CREAM, 9.0), x=(CREAM, 5.4), j=(DENIM, 3.4), J=(DENIM, 5.0), o=(RED, 3.0)),
    'big': dict(h=(HAIR, 0.8), s=(SKIN, 2.8), S=(SKIN, 4.0), e=(HAIR, 0.0), z=(SKIN, 2.2), c=(GREEN, 4.6), C=(GREEN, 6.4), P=(BLUE, 6.6), p=(BLUE, 4.6), q=(BLUE, 2.8), j=(DENIM, 2.0), J=(DENIM, 3.4), w=(CREAM, 8.0), o=(INK, 2.0)),
    'mid': dict(h=(HAIR, 0.4), s=(SKIN, 7.2), S=(SKIN, 8.4), e=(HAIR, 0.0), z=(SKIN, 6.0), c=(VIOLET, 7.6), C=(VIOLET, 9.0), P=(RED, 6.4), p=(RED, 4.6), q=(RED, 2.8), d=(VIOLET, 4.0), D=(VIOLET, 5.6), w=(CREAM, 8.6), o=(VIOLET, 2.0)),
    'small': dict(h=(HAIR, 5.4), s=(SKIN, 7.6), S=(SKIN, 8.8), e=(HAIR, 1.4), z=(SKIN, 6.8), c=(CREAM, 7.0), C=(CREAM, 9.0), P=(TEAL, 7.2), p=(TEAL, 5.4), q=(TEAL, 3.2), j=(RED, 4.0), J=(RED, 5.6), w=(CREAM, 8.6), o=(INK, 2.4)),
    'seat1': dict(h=(HAIR, 8.0), k=(HAIR, 8.0), s=(SKIN, 7.4), S=(SKIN, 8.8), e=(HAIR, 0.0), c=(VIOLET, 4.6), C=(VIOLET, 6.2)),
    'seat2': dict(h=(HAIR, 0.6), k=(SKIN, 3.8), s=(SKIN, 3.8), S=(SKIN, 5.0), e=(HAIR, 0.0), c=(RED, 5.0), C=(RED, 6.6)),
    'dog': dict(k=(HAIR, 2.0), b=(HAIR, 6.0), W=(CREAM, 9.0), e=(HAIR, 0.0), n=(HAIR, 0.4), r=(RED, 4.6), t=(HAIR, 6.0)),
}
# rows left out for the face, whose bus is smaller: counted from the top
SHORTER = {'mom': (9, 10, 16), 'big': (13, 16), 'mid': (15,), 'small': (8, 13)}


# fallen leaves on the pavement: column, row, ramp, step
LITTER = {True: ((37, 61, TURN, 5.6), (45, 59, TURN, 3.8), (54, 62, TURN, 6.6), (58, 58, TURN, 4.6), (21, 63, TURN, 6.4)),
          False: ((37, 62, TURN, 5.6), (47, 63, TURN, 3.8), (55, 61, TURN, 6.4))}


def person(who, rows, art):
    return rows if art else [r for i, r in enumerate(rows) if i not in SHORTER.get(who, ())]


# one letter a beat of three frames, sixteen beats a loop: a is pose 0, b pose 1 and so on
CAST = dict(mom='abababaaabababaa', big='ababcdeeeeeedcca', mid='aaaaabbbbbbbbaaa', small='aaabcdfdfdfcbaaa', seat='aaaaaabbabbaaaaa', dog='abbaabbaabbaabba')
RISE = 'aaaaddddddddaaaa'                  # how many rows the smallest child has climbed: a none, d three


def pose(who, b):
    """The number of somebody's pose on a beat."""
    return 'abcdef'.index(CAST[who][b])


def beat(k, late=0):
    """The beat of frame k; `late` frames later for a second group, so that not everything steps at once."""
    return ((k - late) % FRAMES) // 3


def shadow(P, rows, x0, foot):
    """The long shadow of a sprite over the pavement, away from the low sun."""
    on = np.zeros((N, N), bool)
    for j, row in enumerate(rows):
        h = len(rows) - 1 - j
        for i, ch in enumerate(row):
            if ch != '.':
                for q in (0.0, 0.5):
                    x, y = int(round(x0 + i + 1.7 * (h + q))), int(round(foot - 0.16 * (h + q)))
                    if 0 <= x < N and P['kerb'] <= y < N:
                        on[y, x] = True
    return on


def picture(art, k=0):
    P = PLAN[art]
    T = Tones()
    backdrop(T, P, art, k)
    falling(T, art, k)
    maples(T, art, k)
    bus(T, P)
    b, c = beat(k), beat(k, 1)
    w1 = P['win'][1]
    for who, x, rows in (('seat2', 10, SEATED_WAVE if pose('seat', c) else SEATED), ('seat1', 18, SEATED)):
        T.sprite(rows if art else rows[:-1], x, w1, INKS[who])
    doorway(T, P)
    pavement(T, P)
    f = P['feet']
    small = person('small', SMALL[min(4, pose('small', b))], art)
    up = 'abcd'.index(RISE[b])
    cast = [('dog', DOG[pose('dog', c)], 8, f), ('mom', MOM[pose('mom', b)], 0, f if art else f + 1),
            ('big', BIG[pose('big', c)], 13, f), ('mid', MID[pose('mid', c)], 23, f - 1)]
    dark = np.zeros((N, N), bool)
    for who, rows, x, foot in cast:
        dark |= shadow(P, person(who, rows, art), x, foot)
    T.lift(dark, -1.5)
    for x, y, ramp, step in LITTER[art]:
        T.dot(x, y, ramp, step)
        T.dot(x + 1, y, ramp, step - 1.5)
    T.sprite(small, 33, P['step'] - 1 - up, INKS['small'])
    for who, rows, x, foot in cast[::-1]:
        T.sprite(person(who, rows, art), x, foot, INKS[who])
        if who == 'dog':                                               # its lead, up to the mother's hand
            for x, y in ((7, 9), (8, 8), (8, 7), (9, 6), (9, 5), (9, 4), (10, 3)) if art else ((7, 7), (8, 7), (8, 6), (9, 5), (9, 4), (10, 3)):
                T.dot(x, f - y, RED, 3.4)
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


def paint_version(v):
    frames = []
    for k in range(FRAMES):
        im = picture(v.art, k)
        frames.append({(x, y): hexc(tuple(int(c + 0.5) for c in im[y, x])) for y in range(N) for x in range(N)})
    pk.press(v, frames, 'street')


def ground():
    """The face's sky as stops of (row, colour), for the check of the text."""
    im = picture(False)
    return [(y, hexc(tuple(int(c + 0.5) for c in im[y, 31]))) for y in range(26)]


if __name__ == '__main__':
    _, problems, code = pk.build(SLUG, paint_version, META, FRAMES, SPEED, text=TEXT, skies={'morning': ground()})
    pk.finish(problems, code)
