"""calcots-fire: one friend shows how to eat a charred spring onion, the other pulls too hard, and the onion dips itself; Spain, for 13 February 2029, on a 64x64 LED panel.

The picture. A farmyard in Catalonia late on a winter afternoon. A low stone hearth stands across the front with vine cuttings blazing under a grate and a row of calçots, long spring onions, blackening on it: root ends toward us, leaves over the back rail. A clay bowl of red sauce stands on the hearth's wall, a bundle of cuttings lies at the left, raw onions wait at the end of the wall. Two friends in white bibs stand behind it, and a shaggy fawn dog sits at the right with a vine stick before its feet. Behind them a honey-stone farmhouse, a slope of bare vines and blue hills under a rose and apricot sky.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The first friend, chin up, lowers a peeled onion by its burnt leaves, bites the red end, drops the leaves into the fire and lays two raw onions on the empty places. The second friend holds a black one and tries it: the burnt outside will not come. A harder pull, and it comes with a jerk; the onion jumps out of its skin, turns over once in the air and lands root end down in the bowl. Both gape. The second friend looks as if it had been meant, the first laughs, and the onion is eaten, perfectly dipped. The dog has stared at every onion. It gets none, for onions are poison to dogs. It picks up its stick and holds it out: that was what it hoped for. The second friend throws it, and the dog runs.

How the loop closes. The dog brings the stick back and lays it down where it lay. Each friend takes one black onion from the grate, which leaves the two empty places of the first frame; the two raw ones laid there blacken in patches while the story goes on. The first friend peels in one go, dips and lifts the onion: the first frame.

The face. Clock and date stand on the plain sky, which never changes. Hills, farmhouse and people stand lower than in the art and the grate is seen flatter. Nothing changes at x 10-54 above row 28.

Facts, from written sources (Foods from Spain on the Calçot de Valls; Barcelona Metropolitan, Great British Chefs and Wikipedia on the calçotada; the Merck Veterinary Manual and PDSA on onions and dogs). Calçots are grilled over a fire of vine cuttings until the outside is black, held by the green leaves, peeled, dipped in salvitxada, a sauce close to romesco, and lowered into the mouth with the head tipped back; people wear bibs; the season runs from November to April. The protected ones have a white part 15-25 cm long and 1.7-2.5 cm thick.

Where it departs from them. The onions are not wrapped in paper to rest and no roof tile is shown. Held onions are about 3 px thick, half as thick again as at the scale of the heads, so that they can be read. The house is no real one.

Sizes. A head is 11 rows, near 45 px to the metre, the bodies half of that, as in the other designs of the set; a held onion is 11 to 13 px, near 0.27 m; the dog sits 14 rows high.

Set here: the ramps sp_calcot, sp_char, sp_romesco, sp_fawncoat, sp_vinehill; `hills`, `house`, `hearth`, `blaze`, `onion`, `grate`, `tuft`, `bowl`, `arm` (two bones, the elbow found from shoulder and hand), `friend`, `flight`, `stick`, `dog`, `firelight`, `merge`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'calcots-fire'
FRAMES, SPEED = 48, 200
META = {"title": "Calçots on the Fire", "category": "creative",
        "description": "Long spring onions blacken over a blaze of vine cuttings in a Catalan farmyard. One friend shows how to peel and dip them, the other pulls too hard, and the onion finds the red sauce by itself. #calcots #catalonia #pixelart"}
# the series' dark text pair, for a light sky toward a low sun
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
    # ---- new in this design
    'sp_calcot': pk.make_ramp(['#1C3428', '#3C6A38', '#7FA04C', '#C8D284', '#F2EFC4', '#FFFDEE']),      # a peeled spring onion: dark leaf green (0-2), leaf (4), pale yellow green (6), cream white (8-10)
    'sp_char': pk.make_ramp(['#100B12', '#241A1E', '#45332E', '#75615A', '#AFA096', '#E2D8CC']),      # charred onion skin and leaves: black (0-2), brown black (3-4), ash (6), pale ash (8-10)
    'sp_romesco': pk.make_ramp(['#571E22', '#8E3322', '#C8512A', '#E67A3C', '#F5A868', '#FFE0B8']),      # red pepper and almond sauce: brick shade (0-2), orange red (4-6), glint (8-10)
    'sp_fawncoat': pk.make_ramp(['#30202E', '#573C3C', '#87634A', '#B28A60', '#D6B688', '#F6E4C4']),      # a shaggy fawn sheepdog: umber shade (0-2), fawn (4-6), pale brow and chest (8-10)
    'sp_vinehill': pk.make_ramp(['#231C38', '#40304C', '#69495A', '#996C62', '#CC9A76', '#F4D0A0']),      # bare vineyard earth late in the day: ink violet (0-1), violet brown (3-4), rose brown (6), lit clods (8-10)
    # ---- the series' own, unchanged
    'sp_lowsun': pk.make_ramp(['#45447E', '#7A689E', '#BC8A9E', '#ECB28C', '#FCD68E', '#FFF2C8']),
    'sp_drystone': pk.make_ramp(['#3A3454', '#645C7C', '#968C98', '#C2B4A8', '#E4D4B8', '#FCF2DA']),
    'sp_limerange': pk.make_ramp(['#2C3C6C', '#4A6298', '#7290BC', '#AAB4C6', '#DCCDB8', '#F8E6C4']),
    'sp_tile': pk.make_ramp(['#3A1C34', '#6E3440', '#A65440', '#CE7C54', '#EAAA7E', '#FCDCB6']),
    'sp_corkbark': pk.make_ramp(['#2A1626', '#562C2E', '#8A4A38', '#B87454', '#D8A684', '#F2DAC0']),
    'sp_ember': pk.make_ramp(['#1C0C18', '#5A1A1C', '#B03A1C', '#EE7A24', '#FEC058', '#FFF4C4']),
    'sp_flesh': pk.make_ramp(['#3A1428', '#7A2C3C', '#B85C62', '#DE9490', '#F4C2B4', '#FFE8DC']),
    'sp_iron': pk.make_ramp(['#1C1626', '#3C2A34', '#6A4238', '#9E6444', '#D09468', '#F6D2A2']),
    'sp_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'sp_darkwood': pk.make_ramp(['#1A1426', '#3A2A32', '#66483C', '#967050', '#C8A074', '#F0D6A8']),
    'sp_paint_blue': pk.make_ramp(['#121C4A', '#20407C', '#3A6CAE', '#6C9CC8', '#AACADC', '#ECF2E8']),
    'sp_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'sp_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'sp_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'sp_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'sp_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'sp_cloth_rust': pk.make_ramp(['#30162E', '#6A2C32', '#A84E32', '#D67C48', '#F4B07C', '#FFE2BE']),
    'sp_slate': pk.make_ramp(['#161C30', '#28344E', '#42526E', '#68788E', '#98A6B2', '#D4DCDC']),
    'sp_honeystone': pk.make_ramp(['#3E3040', '#6E5250', '#A27C5C', '#CEA66E', '#EACB90', '#FCEEC8']),
})
# drawn in quarter steps
FINE = ('sp_lowsun', 'sp_slate')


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


def curve(pts, x):
    """A line through (x, row) points, straight between them (in any order of x)."""
    pts = sorted(pts)
    return np.interp(x, [p[0] for p in pts], [p[1] for p in pts])


# ---- the plan of each version

# y: the friends' shoulder row; wall: the top row of the low hearth wall; back, front: the grate; ground: the row where the yard begins; dog: its foot row; rise: how far the hills lie lower than in the art
PLAN = {
    True: dict(y=27, wall=42, back=47, front=54, ground=43, dog=62, rise=0),
    False: dict(y=45, wall=53, back=55, front=59, ground=54, dog=62, rise=17),
}
SKY = {True: [(0, 3.4), (8, 4.6), (16, 6.6), (24, 8.4)], False: [(0, 3.6), (12, 4.0), (24, 4.9), (30, 6.4), (36, 8.0)]}


def at_pose(table, p):
    return table[max(q for q in table if q <= p)]


def thick(a, b, ra, rb):
    """The pixels of a limb from a to b, half widths ra and rb."""
    (x0, y0), (x1, y1) = a, b
    dx, dy = x1 - x0, y1 - y0
    t = np.clip(((XX - x0) * dx + (YY - y0) * dy) / max(dx * dx + dy * dy, 1e-6), 0, 1)
    return np.hypot(XX - x0 - t * dx, YY - y0 - t * dy) <= ra + (rb - ra) * t


# ---- behind the yard: a range in blue air, a slope of bare vines, the farmhouse
RANGE = [(0, 15), (7, 13), (13, 14), (20, 12), (27, 15), (36, 16), (44, 13), (50, 11), (57, 13), (63, 12)]
SLOPE = [(0, 19), (12, 20), (24, 22), (40, 22), (52, 20), (63, 18)]


def hills(T, art):
    dy = PLAN[art]['rise']
    T.put(YY >= np.round(curve(RANGE, XX)) + dy, 'sp_limerange', whole(3.4 + .12 * (YY - dy - 12), 2))
    top = np.round(curve(SLOPE, XX)) + dy
    on = YY >= top
    d = YY - top
    T.put(on, 'sp_vinehill', whole(4.7 - .05 * d + .9 * (vn(XX / 9.0, YY / 2.0, 1.0, 11) - .5), 2))
    T.put(on & (d < 1), 'sp_vinehill', 6.4)
    y, row = 4.0, 0                                                           # rows of bare old vines, wider apart toward us
    while y < 32:
        gap, big = 4.5 + .22 * y, y > 8
        for k in range(16):
            x = int(round(-4 + k * gap + (row * 2.7) % gap))
            f = int(curve(SLOPE, x) + dy + y)
            T.dot(x, f, 'sp_vinehill', 1.4)
            T.dot(x + (1 if (k + row) % 2 else -1), f - 1, 'sp_vinehill', 1.8)
            if big:
                T.dot(x, f - 1, 'sp_vinehill', 1.4)
                T.dot(x + (2 if (k + row) % 2 else -2), f - 2, 'sp_vinehill', 2.2)
                T.dot(x + (-1 if (k + row) % 2 else 1), f - 2, 'sp_vinehill', 2.4)
            T.dot(x + 1, f + 1, 'sp_vinehill', 3.0)
        y += 4.0 + .16 * y
        row += 1


def house(T, art):
    """The farmhouse: a broad gable front of honey stone in shade, a strip of its side in the sun, a low roof of old tiles, one round-arched door off the middle."""
    dy = PLAN[art]['rise']
    foot = 28 + dy
    front = box(26, 18 + dy, 37, foot)
    for i in range(4):
        front |= box(27 + 2 * i, 17 - i + dy, 36 - 2 * i, 17 - i + dy)
    grain = vn(XX / 2.4, YY / 1.2, 1.0, 21) - .5
    T.put(front, 'sp_honeystone', whole(4.6 + 1.0 * grain, 2))
    T.put(box(25, 19 + dy, 26, foot), 'sp_honeystone', 7.6)
    for x in range(24, 40):                                                   # the roof, one row thick and a dark row under it
        r = int(14 + dy + np.floor(abs(x - 31.5) / 2.0))
        T.dot(x, r, 'sp_tile', 7.8 if x < 32 else 4.8)
        if 25 < x < 38:
            T.dot(x, r + 1, 'sp_honeystone', 2.4)
    T.put(box(28, 23 + dy, 31, foot) | box(29, 22 + dy, 30, 22 + dy), 'sp_honeystone', 6.6)
    T.put(box(29, 23 + dy, 30, foot), 'sp_darkwood', 1.8)
    T.put(box(35, 19 + dy, 35, 21 + dy), 'sp_darkwood', 1.4)


def yard(T, art):
    """Trodden earth, warm where the fire shines."""
    g = PLAN[art]['ground']
    T.put(YY >= g, 'sp_vinehill', whole(3.7 + .8 * (vn(XX / 5.0, YY / 1.6, 1.0, 31) - .5) + 1.9 * np.clip((YY - g - 4) / 5.0, 0, 1), 2))


# ---- the hearth: a low wall, the grate, the blaze under it
STONES = [(0, 7), (8, 13), (14, 18), (19, 25), (26, 33), (34, 41), (42, 45)]


def hearth(T, art):
    w, b = PLAN[art]['wall'], PLAN[art]['back']
    T.put(box(0, w, 45, 61), 'sp_drystone', 2.6)
    for x0, x1 in STONES:
        v = 4.6 + 1.4 * _hash(x0, 1, 41)
        T.put(box(x0, w, x1, w + 1), 'sp_drystone', whole(v, 2))
        T.put(box(x0, w, x1, w), 'sp_drystone', whole(v + 1.4, 2))
        T.put(box(x1, w, x1, w), 'sp_drystone', 4.0)
        T.put(box(x1, w + 1, x1, w + 1), 'sp_drystone', 4.2)
    for i, (x0, x1) in enumerate(((0, 4), (5, 14), (15, 20), (21, 31), (32, 39), (40, 45))):
        T.put(box(x0, w + 3, x1 - 1, b + 2), 'sp_drystone', whole(3.8 + 1.0 * _hash(x0, 2, 41), 2))
    T.put(box(5, b + 1, 43, 63), 'sp_ember', whole(3.2 + 1.2 * np.clip((YY - b) / 8.0, 0, 1), 2))      # soot, red with the fire's own light
    T.put(box(5, b + 1, 43, 64) & (vn(XX / 3.0, YY / 1.5, 1.0, 44) > .66), 'sp_ember', 3.0)
    T.put(box(5, PLAN[art]['front'], 43, 64), 'sp_ember', 1.2)
    T.put(box(44, w + 2, 45, 61), 'sp_drystone', 4.0)
    T.step[(YY > 61) & (XX > 43)] = -1


# tongues of flame: column, height, half width, sway, turns a loop, phase
TONGUES = [(8.5, 6, 3.4, .8, 3, .1), (14.5, 9.5, 4.4, 1.0, 2, 1.7), (21, 12, 4.6, 1.2, 2, 4.4), (27, 7, 3.8, 1.0, 3, .9), (32.5, 11.5, 4.6, 1.2, 2, 2.6), (39, 8, 4.2, .9, 2, .4)]


def blaze(T, art, p):
    """Flames of vine wood: red outside, gold in the heart, each tongue with its own slow breath."""
    foot = 63
    room = foot - PLAN[art]['front'] + (1.0 if art else 2.5)
    heat = np.zeros((N, N))
    for x, h, w, sway, turns, ph in TONGUES:
        a = 2 * np.pi * turns * p / BEATS + ph
        h = h / 10.5 * room * (1 + .16 * np.sin(a))
        up = np.clip((foot + 1 - YY) / h, 0, 3)
        mid = x + sway * np.sin(a * 1.0 + 2.2 * up) * up
        wide = w * np.clip(1.15 - up, 0, 1) ** .8
        heat = np.maximum(heat, np.where(up < 1.15, 1.15 - np.abs(XX - mid) / np.maximum(wide, .01), 0) * (1.1 - .5 * up))
    on = (heat > .05) & (XX >= 5) & (XX <= 43)
    T.put(on, 'sp_ember', np.select([heat < .3, heat < .58, heat < .86], [3.8, 5.2, 6.8], 8.4))
    for x0, y0, x1, y1 in ((7, 62, 17, 59.5), (14, 60, 24, 62.4), (20, 62, 31, 59.6), (28, 60, 37, 62.2), (34, 62.4, 42, 60)):  # the cuttings themselves
        s = thick((x0, y0), (x1, y1), .5, .4)
        T.put(s, 'sp_ember', whole(1.6 + 1.8 * vn(XX, YY, 2.0, 43), 1))


# ---- the onions
def onion(T, a, b, kind, wide=1.25, held=False, seed=0):
    """One long onion from its leaf end a to its root end b. Kinds: black, bare, red (dipped), stub (only the leaves left)."""
    (x0, y0), (x1, y1) = a, b
    dx, dy = x1 - x0, y1 - y0
    long = max(np.hypot(dx, dy), .1)
    t = ((XX - x0) * dx + (YY - y0) * dy) / long ** 2
    off = np.abs((XX - x0) * dy - (YY - y0) * dx) / long
    on = (t >= -.02) & (t <= 1.02) & (off <= wide * np.where(t > .9, .62, np.where(t > .7, 1.05, np.where(t < .08, .6, .9))))
    side = ((XX - x0) * dy - (YY - y0) * dx) / long * (1 if dy >= 0 else -1)      # which side is lit
    if kind == 'black':
        T.put(on, 'sp_char', whole(1.2 + .8 * (side < -.3), 2))
        T.put(on & (side > .2) & (t > .36), 'sp_char', whole(4.0 + 1.6 * (_hash(XX * 0, YY, 53 + seed) > .5), 2))
        if seed % 2:
            T.put(on & (np.abs(t - .55 - .04 * seed) < .08) & (side < .3), 'sp_calcot', 8.0)   # the pale inside shows where it has cracked
        T.put(on & (t < .36), 'sp_calcot', whole(1.0 + 1.4 * (_hash(XX, YY, 52) > .55), 2))
        T.put(on & (t > .92), 'sp_char', 7.4)
        return
    v = np.where(t < .2, 1.0, np.where(t < .36, 3.6, np.where(t < .5, 5.8, 8.4)))
    T.put(on, 'sp_calcot', whole(v - 1.2 * (side < -.3) * (t > .36), 2))
    if not held:                                                              # in a hand the burnt end is behind the fist
        T.put(on & (t < .2), 'sp_char', 1.6)
    if kind == 'red':
        T.put(on & (t > .66), 'sp_romesco', whole(4.8 + 1.6 * (side > .2), 2))


def tuft(T, x, y, way=1):
    """Burnt leaves behind a fist: a thin slanting wisp on one side, nothing over the hand."""
    for dx, dy, v in ((2, 0, 1.6), (3, -1, 1.0), (4, -1, 2.6)):
        T.dot(x + way * dx, y + dy, 'sp_char', v)


# where the onions lie on the grate; the two that are taken and laid anew: A's, B's
SLOTS = [6, 10.5, 15, 19.5, 24, 28.5, 33, 37]
TAKEN = {2: (20, 5), 7: (29, 5)}


def grate(T, art, p):
    """The onions side by side over the fire, root ends toward us, leaves over the back rail."""
    b, f = PLAN[art]['back'], PLAN[art]['front']
    lean = 4.5 if art else 3.0
    T.put(box(6, b, 43, b), 'sp_iron', 1.4)
    T.put(box(5, f, 44, f), 'sp_iron', 3.4)
    T.put(box(5, f + 1, 44, f + 1), 'sp_iron', .8)
    for x in (5, 43):
        T.put(box(x, f + 2, x, 63), 'sp_iron', 1.2)
    for i, x in enumerate(SLOTS):
        done = 1.0
        if i in TAKEN:
            off, on = TAKEN[i]
            if p >= off or p < on:
                continue
            done = float(np.clip((p - on) / 13.0, 0, 1))
        S = Tones()
        a, z = (x + lean, b - 1.6), (x, f + .4)
        onion(S, a, z, 'black', 1.2, seed=i)
        if done < 1:
            R = Tones()
            t = np.clip((YY - a[1]) / (z[1] - a[1]), 0, 1)
            R.put(S.step >= 0, 'sp_calcot', whole(np.where(t < .45, 3.0 + 2.0 * t, 8.4) - 1.6 * done, 2))
            keep = vn(XX, YY, 1.9, 58) < .15 + .75 * done                                   # it blackens in patches
            merge(T, R)
            S.step[~keep] = -1
        merge(T, S)


def merge(T, S, flip=False):
    """Lay one painting over another, mirrored if asked."""
    st, nm = (S.step[:, ::-1], S.name[:, ::-1]) if flip else (S.step, S.name)
    for i, name in enumerate(S.names):
        on = (st >= 0) & (nm == i)
        if on.any():
            T.put(on, name, st)


def bowl(T, art, p):
    """The clay bowl of sauce on the wall."""
    w = PLAN[art]['wall']
    for r, (x0, x1) in enumerate(((27, 36), (26, 37), (27, 36), (28, 35), (29, 34))):
        T.put(box(x0, w - 5 + r, x1, w - 5 + r), 'sp_tile', whole(5.0 - .5 * r + 1.4 * (XX < x0 + 2) - 1.2 * (XX > x1 - 2), 2))
    T.put(box(28, w - 5, 35, w - 5), 'sp_romesco', 4.4)
    T.put(box(29, w - 5, 31, w - 5), 'sp_romesco', 6.4)


def heap(T, art):
    """Raw onions waiting at the left end of the wall."""
    w = PLAN[art]['wall']
    for i, (x, y, l) in enumerate(((0, 1, 8), (-1, 2, 8), (1, 3, 6))):
        for k in range(l):
            T.dot(x + k, w - y, 'sp_calcot', [2.4, 3.0, 3.6, 5.4, 7.4, 8.4, 8.4, 6.6][min(7, k + 8 - l)] - .5 * (i == 0))


def bundle(T, art):
    """Vine cuttings tied up beside the fire."""
    for i, (y0, y1, v) in enumerate(((62, 60, 2.4), (61, 58.6, 4.0), (59.6, 57.4, 3.0), (58, 56.6, 4.6), (56.8, 55, 3.4))):
        T.put(thick((-2, y0), (3.4 + (i % 2), y1), .7, .5), 'sp_corkbark', v)
    T.put(thick((2, 55.4), (3, 62), .6, .6), 'sp_drystone', 6.0)


# ---- the friends. Both are drawn looking right; the second is mirrored
def skin(v):
    return dict(s=('sp_skin', v), l=('sp_skin', v + .8), S=('sp_skin', v - .8), n=('sp_skin', v + 1.1), m=('sp_skin', v - 1.9), c=('sp_skin', v - .8), d=('sp_skin', v - 1.7), e=('sp_hair', 0))


AINK = dict(skin(6.6), h=('sp_steel', 6.2), H=('sp_steel', 4.6), t=('sp_steel', 6.2))
BINK = dict(skin(4.2), h=('sp_hair', .8), H=('sp_hair', 2.4), t=('sp_cloth_rust', 6.0))
HEAD = {
    'A': {
        'level': ['....hhhhh....',
                  '..hhHHhhhhh..',
                  '.hhHhhhHHHh..',
                  '.hhHhhHssss..',
                  '.hHhhssssll..',
                  '.hhhsSsssesl.',
                  '..hhsSssssln.',
                  '...hSssssss..',
                  '....ssssssm..',
                  '....SSssss...',
                  '....SSsss....'],
        'up': ['...hhhhh.....',
               '.hhHHhhhhh...',
               '.hHhhHHhsss..',
               '.hHhhHssssl..',
               '.hhHsSssesl..',
               '.hhhsSssssln.',
               '..hhSssssss..',
               '...hsssssso..',
               '....sssssc...',
               '....SSsss....',
               '....SSsss....'],
    },
    'B': {
        'level': ['.hhh.hhhh....',
                  'hhHhhhhHhhh..',
                  'hhhthhhhhhhh.',
                  '.hhthhhhssss.',
                  '...hhhsssslt.',
                  '...hhsSssesl.',
                  '...hhsSssssln',
                  '....hsssssss.',
                  '.....sssssm..',
                  '.....Sssss...',
                  '.....Ssss....'],
        'up': ['..hhhhhh.....',
               'hhhHhhHhhh...',
               'hhhthhhhssl..',
               '.hhthhhsssl..',
               '...hhsSsseln.',
               '...hhsSsssln.',
               '...hhsssssss.',
               '....hssssso..',
               '.....ssssc...',
               '.....Ssss....',
               '.....Ssss....'],
    },
}
HEAD['B']['level'][4] = '...hhhssssl..'
HEAD['B']['up'][4] = '...hhsSssel..'


def head(F, who, kind, x, y):
    """Kinds: level, up (chin up, the eye a row higher), open (up, ready for the bite), chew, down (looks down), grin, laugh, strain, gape."""
    up = kind in ('up', 'open', 'bite')
    r = [list(q) for q in HEAD[who]['up' if up else 'level']]
    ink = dict(AINK if who == 'A' else BINK)
    ink['o'] = ('sp_flesh', 1.2) if kind == 'open' else ink['m']
    e = [(j, i) for j, q in enumerate(r) for i, ch in enumerate(q) if ch == 'e'][0]
    m = [(j, i) for j, q in enumerate(r) for i, ch in enumerate(q) if ch in 'mo'][0]
    if kind in ('chew', 'grin', 'laugh', 'strain', 'bite', 'open'):
        r[e[0]][e[1]], r[e[0]][e[1] - 1] = 'd', 'd'
    if kind == 'open':
        r[e[0]][e[1]], r[e[0]][e[1] - 1] = 'e', 's'
    if kind == 'down':
        r[e[0]][e[1]], r[e[0] + 1][e[1]] = 'd', 'e'
    if kind in ('grin', 'laugh'):
        r[m[0]][m[1] - 1], r[m[0] - 1][m[1] - 1 + 1] = 'm', 'c'
    if kind == 'laugh':
        r[m[0]][m[1] - 1] = 'x'
        ink['x'] = ('sp_flesh', 1.4)
    if kind == 'gape':
        r[m[0]][m[1]] = 'x'
        r[m[0] - 1][m[1]] = 'x'
        ink['x'] = ('sp_flesh', 1.2)
    F.sprite([''.join(q) for q in r], x + 2, y, ink)


WEAR = {'A': dict(coat=('sp_cloth_yellow', 4.4), cuff=('sp_cloth_yellow', 7.4), hand=('sp_skin', 6.6)),
        'B': dict(coat=('sp_paint_blue', 3.6), cuff=('sp_paint_blue', 6.8), hand=('sp_skin', 4.4))}
UP, FORE = 10.0, 13.0                                                          # the two halves of an arm


def arm(F, a, h, who, dim=0.0, floor=99):
    """An arm from shoulder a to hand h, the elbow always hanging, but not below the row `floor`."""
    a, h = np.array(a, float), np.array(h, float)
    d = h - a
    r = max(.1, float(np.hypot(*d)))
    k = min(r, UP + FORE - .2)
    u = float(np.clip((UP ** 2 - FORE ** 2 + k ** 2) / (2 * k), -3, UP))
    q = np.sqrt(max(0.0, UP ** 2 - u ** 2))
    d = d / r
    e = max((a + d * u * r / k + q * i * np.array((-d[1], d[0])) for i in (1, -1)), key=lambda z: (round(z[1]), -z[0]))
    e[1] = min(e[1], floor)
    w = WEAR[who]
    f = (h - e) / max(.1, float(np.hypot(*(h - e))))
    c = h - f * 1.8
    on = thick(a, e, 1.9, 1.7) | thick(e, c, 1.7, 1.4)
    F.put(on, w['coat'][0], w['coat'][1] - dim)
    up, low = on & ~shifted(on, 0, 1), on & ~shifted(on, 0, -1)
    F.lift(up & (shifted(up, 1, 0) | shifted(up, -1, 0)), .8)
    F.lift(low & (shifted(low, 1, 0) | shifted(low, -1, 0)), -1.0)
    F.put(thick(c - f * .4, c, 1.5, 1.4), w['cuff'][0], w['cuff'][1] - dim * .5)
    return h


def fist(F, h, who):
    on = thick((h[0] - .4, h[1]), (h[0] + .4, h[1]), 1.25, 1.25)
    F.put(on, *WEAR[who]['hand'])
    F.lift(on & ~shifted(on, 0, 1), .6)
    F.lift(on & ~shifted(on, 0, -1), -1.4)                                    # the fingers' edge against the stem


# What each friend does, by pose. Hands and onions in columns from the figure's own left and rows from the shoulders; W stands for the wall's top row.
W = 100
EAT = {
    'high': dict(head='open', far=(26, -15), on=('red', (25, -14), (18.6, -6)), near='rest'),
    'low': dict(head='open', far=(25, -14), on=('red', (24, -13), (17.6, -5)), near='rest'),
    'bite': dict(head='bite', far=(25, -10), on=('red', (24, -9.6), (15.5, -2.9)), tip=(15,), near='rest'),
    'chew': dict(head='chew', far=(22, 0), on=('stub', (22, 1), (22, 5)), near='rest'),
    'feed': dict(head='down', far=(23, W - 1), on=('stub', (23, W), (23, W + 4)), near='rest'),
    'peel': dict(head='down', far=(22, -8), on=('black', (22, -7), (21, 5)), near=(20.4, 4)),
    'skin': dict(head='down', far=(22, -9), on=('bare', (22, -8), (21.4, 3)), near=(19, 8), skin=((19, 7), (20, 13))),
    'toss': dict(head='level', far=(24, -7), on=('bare', (24, -6), (24.6, 5)), near=(18, W - 1), skin=((18.4, W), (19.4, W + 5))),
    'over': dict(head='down', far=(27, W - 19), on=('bare', (27.4, W - 18), (30, W - 7)), near='rest'),
    'dip': dict(head='down', far=(28, W - 17), on=('red', (28.4, W - 16), (31, W - 5)), near='rest'),
    'lift': dict(head='level', far=(26, W - 20), on=('red', (26.2, W - 19), (28, W - 7)), near='rest'),
    'raise': dict(head='up', far=(24, -13), on=('red', (23.6, -12), (20.5, -1)), near='rest'),
    'hold': dict(head='level', far=(22, -2), on=('black', (22, -1), (21, 10)), near='rest'),
    'idle': dict(head='level', far=(20, W - 1), near='rest'),
}


def pose(kind, **more):
    return dict(EAT[kind], **more)


A_AT = {0: pose('high'), 1: pose('low'), 2: pose('bite'), 3: pose('chew'), 4: pose('feed'), 5: dict(head='down', far=(20, W - 2), near=(8, W - 3)),
        6: dict(head='down', far=(20, W - 2), near=(17, W + 3), raw=True), 7: pose('idle'), 9: pose('idle', head='up'), 14: pose('idle', head='gape'), 15: pose('idle', head='down'),
        17: pose('idle'), 18: pose('idle', head='laugh'), 20: dict(head='grin', far=(20, W + 3), near='rest'), 21: pose('hold'), 22: pose('peel'), 23: pose('skin'), 24: pose('toss'), 25: pose('over'), 27: pose('dip'), 28: pose('lift'), 30: pose('raise'), 31: pose('high', head='up')}
B_AT = {0: pose('hold'), 4: pose('hold', head='down'), 5: pose('peel'), 6: pose('peel', near=(20.4, 5)), 7: pose('peel', head='strain', far=(22, -9), near=(20, 5), on=('black', (22, -8), (20.6, 5))),
        8: pose('peel', head='strain', far=(22.4, -10), near=(19.4, 6), on=('black', (22.4, -9), (20, 6)), lean=-1),
        9: dict(head='gape', far=(23, -7), near=(18, 9), skin=((18, 8), (20, 14)), lean=-1),
        10: dict(head='up', far=(22, -3), near=(18, 8), skin=((18, 7), (19, 13))), 14: dict(head='gape', far=(22, -1), near=(18, 8), skin=((18, 7), (19, 13))),
        15: dict(head='down', far=(21, 3), near=(18, 8), skin=((18, 7), (19, 13))), 17: dict(head='chew', far=(21, 3), near=(18, 8), skin=((18, 7), (19, 13))),
        18: dict(head='level', far=(20, W - 1), near=(19, W - 1), skin=((19.4, W), (20.4, W + 5))),
        19: dict(head='down', far=(28, W - 17), near='rest'), 20: pose('lift'), 21: pose('high'), 22: pose('low'), 23: pose('bite', on=('red', (24.8, -9.6), (16.4, -2.9)), tip=(15, 16)), 24: pose('feed', head='chew'),
        25: dict(head='down', far=(21, 3), near=(14.6, W + 3), stick=((10.6, W + 4.4), (18, W + 2.6))),
        26: dict(turn=1, head='level', far=(12, 8), near=(3, -5), stick=((-2, -8), (7.4, -2.4), 0)), 27: dict(turn=1, head='level', far=(12, 8), near=(19.4, -9)),
        28: dict(turn=1, head='grin', far=(12, 8), near='rest'), 29: dict(head='down', far=(24, W + 3), near='rest'), 30: pose('hold', head='down'), 31: pose('hold')}


TURN = 42                                                                     # columns to the right that the second friend stands when turned away


def friend(T, over, art, who, p):
    """One friend at pose p: legs, body and head go into T, behind the wall; the arms and what they hold into `over`, in front of it."""
    q = (A_AT if who == 'A' else B_AT)
    q = at_pose(q, p)
    y, w = PLAN[art]['y'], PLAN[art]['wall']
    turn, x = q.get('turn', 0), 2 + q.get('lean', 0)

    def at(c):
        return (c[0] + x - 2, (c[1] - W + w) if c[1] > 50 else c[1] + y)
    F, R = Tones(), Tones()                                                   # R: what is in front of the wall
    coat = WEAR[who]['coat']
    if who == 'B':                                                            # legs, seen beside the wall
        T0 = Tones()
        T0.put(poly([(6, w - 6), (16, w - 6), (15.6, 60), (6, 60)]), 'sp_slate', 2.6)
        T0.put(box(6, 59, 11, 60) | box(12, 59, 17, 60), 'sp_slate', 1.0)
        T0.put(box(11, 59, 11, 60), 'sp_slate', 2.4)
        merge(T, T0, True)
    far = q['far']
    arm(F, (x + 11.4, y + 2.6), at(far), who, 1.2, w - 2)
    if far[1] > 50 or far[0] > 21:                                            # past the body it reaches over the wall
        arm(R, (x + 11.4, y + 2.6), at(far), who, 1.2, w - 2)
        R.step[(XX < x + 15.5) & (YY < w)] = -1
    b = w + 2
    torso = poly([(x + 2, b), (x + 1.4, y + 7), (x + 2.6, y + 1.6), (x + 5.4, y), (x + 11, y), (x + 13.6, y + 2), (x + 14.2, y + 7), (x + 14, b)])
    F.put(torso, *coat)
    F.lift(torso & ~shifted(torso, 1, 0), -.8)
    n = 14 if art else 7
    bib = poly([(x + 6.4, y), (x + 12.4, y - .2), (x + 15.2, y + 3), (x + 15.4, y + n - 3), (x + 13.4, y + n - .4), (x + 9.6, y + n - .4), (x + 7.2, y + n - 3)])
    F.put(bib, 'sp_cloth_white', whole(6.6 - .06 * (YY - y), 2))
    F.lift(bib & ~shifted(bib, 1, 0), -1.4)
    F.lift(bib & ~shifted(bib, 0, -1), -1.2)
    fold = thick((x + 11, y + 4), (x + 12, y + n - 3), .4, .4)
    F.lift(fold & bib, -.8)
    F.put(box(x + 3, y, x + 6, y), 'sp_cloth_white', 6.0)                     # the tie round the neck
    F.dot(x + 2, y + 1, 'sp_cloth_white', 7.0)
    head(F, who, q['head'], x, y)
    if 'on' in q:
        kind, a, z = q['on']
        a, z = at(a), at(z)
        if kind == 'stub':
            onion(R, a, z, 'black', 1.0)
        else:
            onion(R, a, z, kind, held=True)
        for c in q.get('tip', ()):                                            # the bite: the red end meets the lips, clear of the nose
            R.dot(*at((c, -3)), 'sp_romesco', 6.0)
        tuft(R, at(far)[0], at(far)[1], 1 if a[0] >= z[0] else -1)
    if not turn:
        fist(R, at(far), who)
    near = q['near']
    near = (12.5, 9) if near == 'rest' else near
    h = at(near)
    if 'raw' in q:
        for i in (0, 3):
            onion(R, (h[0] + 1 + i, h[1] - 3), (h[0] - 1 + i, h[1] + 4), 'bare', 1.1)
    if 'skin' in q:
        onion(R, at(q['skin'][0]), at(q['skin'][1]), 'black', 1.1, seed=2)
    if 'stick' in q:
        stick(R, *at(q['stick'][0]), *at(q['stick'][1]), *q['stick'][2:])
    if q['near'] == 'rest':
        arm(R, (x + 5.6, y + 3), (x + 9.5, min(y + 13, w - 1)), who, 0, w - 2)
        fist(R, (x + 9.5, min(y + 13, w - 1)), who)
    else:
        arm(R, (x + 5.6, y + 3), h, who, 0, w - 2)
        fist(R, h, who)
    full = (F.step >= 0) | (R.step >= 0)                                      # no pinhole between arm and body
    hole = ~full & shifted(full, 1, 0) & shifted(full, -1, 0) & shifted(full, 0, 1) & shifted(full, 0, -1)
    F.put(hole & (YY >= y), coat[0], coat[1] - 1.0)
    for S, out in ((F, T), (R, over)):
        if turn:
            S.step, S.name = np.roll(S.step, TURN, 1), np.roll(S.name, TURN, 1)
            S.step[:, :40] = -1
        merge(out, S, who == 'B' and not turn)


# the onion on its own way: column, row from the shoulders (or from the wall, W), the way its root end points in degrees (0 right, 90 down)
FLY = {9: (40, -13, 110), 10: (38, -17, 200), 11: (35, -15, 290), 12: (32, -9, 20), 13: (31, W - 17, 75)}
FLYLOW = {9: (40, -11, 110), 10: (38, -11, 200), 11: (35, -11, 290), 12: (32, -8, 20), 13: (31, W - 14, 75)}


def flight(T, art, p):
    y, w = PLAN[art]['y'], PLAN[art]['wall']
    way = FLY if art else FLYLOW
    if p in way:
        x, r, deg = way[p]
        r = r - W + w if r > 50 else r + y
        d = np.array((np.cos(np.radians(deg)), np.sin(np.radians(deg)))) * 5.8
        onion(T, (x - d[0], r - d[1]), (x + d[0], r + d[1]), 'bare')
    elif 14 <= p <= 19:                                                       # it stands in the sauce
        onion(T, (33.4, w - 16), (31.6, w - 5.2), 'bare')
        if p < 19:
            for dx, dy, v in ((0, -1, 1.6), (1, -1, 2.4), (2, 0, 1.4), (-1, 0, 2.0)):
                T.dot(34 + dx, w - 16 + dy, 'sp_char', v)
        if p == 14:
            for dx, dy in ((-4, -4), (-3, -2), (-2, -1), (3, -2), (4, -5), (5, -2), (-6, -2)):
                T.dot(31 + dx, w - 5 + dy, 'sp_romesco', 6.0)
        elif p == 15:
            for dx, dy in ((-7, 1), (7, 0), (-2, -1), (3, -1)):
                T.dot(31 + dx, w - 5 + dy, 'sp_romesco', 6.0)


def stick(T, x0, y0, x1, y1, bent=1):
    """A crooked vine cutting; bent=0 is the straight one that runs through a raised fist."""
    mx, my = (x0 + x1) / 2 + (y1 - y0) * .14 * bent, (y0 + y1) / 2 - bent
    T.put(thick((x0, y0), (mx, my), .7, .6) | thick((mx, my), (x1, y1), .6, .5), 'sp_corkbark', 2.4)
    if bent:
        T.dot(mx + .6, my - 1.2, 'sp_corkbark', 3.4)


# ---- the dog, looking left
DINK = dict(f=('sp_fawncoat', 5.4), F=('sp_fawncoat', 7.6), d=('sp_fawncoat', 3.6), p=('sp_fawncoat', 2.4), P=('sp_fawncoat', 3.2), e=('sp_hair', 0), n=('sp_hair', 0), c=('sp_cloth_teal', 5.4), k=('sp_corkbark', 5.6), K=('sp_corkbark', 3.6))
DOG = {
    'up': ['.n.............',
           'FFFfff.........',
           '.FFFefpp.......',
           '..FFffppp......',
           '...Ffffpp......',
           '...FcccfF......',
           '..FFffffff.....',
           '..FFFffffff....',
           '..FFFfffffff...',
           '...FFFfffffff..',
           '...FFdffffffd..',
           '...FFd.fffffff.',
           '...FF..dffffffd',
           '..FFF.FFFFFfddF'],
    'level': ['...............',
              '...ffff........',
              '..Fefffpp......',
              'nFFFfffppp.....',
              'FFFFfffpp......',
              '.FFfcccfF......',
              '..FFffffff.....',
              '..FFFffffff....',
              '..FFFfffffff...',
              '...FFFfffffff..',
              '...FFdffffffd..',
              '...FFd.fffffff.',
              '...FF..dffffffd',
              '..FFF.FFFFFfddF'],
    'stick': ['...............',
              '...ffff........',
              '..Fefffpp....f.',
              'nFFFfffppp...ff',
              'FFFFfffpp....f.',
              '.FFffffp....ff.',
              '....cccfffffff.',
              '...FFfffffffff.',
              '...FFffffffffd.',
              '...FFFffffffdd.',
              '...FF.....ffd..',
              '...FF.....fdd..',
              '...Fd.....fFd..',
              '..FFd....FFfd..'],
    'run1': ['...............',
             '.......FfFf....',
             'ff.....fffep...',
             '.ff...FffffFFn.',
             '..fffffccFFFF..',
             '..fffffffFF....',
             '..dffffffFFF...',
             '.ddffd..dfFF...',
             'Fdd.......dfFF.',
             'F............F.'],
    'run2': ['...............',
             '.......FfFf....',
             '.......fffep...',
             'fff...FffffFFn.',
             '..fffffccFFFF..',
             '..fffffffFF....',
             '...ffffffFF....',
             '...dfdfdfF.....',
             '....fFdFF......',
             '....F..F.......'],
}
DOG['stand'] = DOG['stick']
for _k in ('run1', 'run2'):                                                   # drawn to the right; coming home it is mirrored
    DOG[_k + 'l'] = [r[::-1] for r in DOG[_k]]
DOG_AT = {0: (48, 'up'), 15: (48, 'level'), 17: (48, 'up'), 22: (48, 'level'), 23: (48, 'stick'), 25: (48, 'stand'), 27: (51, 'run1'), 28: (60, 'run2'), 29: (70, 'run1'), 30: (55, 'run2l'), 31: (48, 'level')}


def dog(T, art, p):
    f = PLAN[art]['dog']
    x, kind = at_pose(DOG_AT, p)
    if p < 23 or p == 31:                                                     # the stick lies before its feet
        stick(T, 43.6, f + .8, 50.6, f + .6)
    sh = box(x + 1, f, x + 14, f + 1) & ~(T.isa('sp_corkbark'))
    T.lift(sh, -1.4)
    T.sprite(DOG[kind], x, f, DINK)
    if kind == 'stick' and p < 25 or kind == 'run2l':
        r = f - 7.6 if kind == 'stick' else f - 4
        stick(T, x - 4, r + .4, x + 3, r - .6)
    if p == 27:
        stick(T, 60, PLAN[art]['y'] - 12, 65, PLAN[art]['y'] - 15)


_STILL = {}


def still(art):
    """All that never moves."""
    if art not in _STILL:
        T = Tones()
        T.put(YY >= 0, 'sp_lowsun', whole(np.interp(YY, *zip(*SKY[art])), 4))
        hills(T, art)
        house(T, art)
        yard(T, art)
        _STILL[art] = T
    return _STILL[art]


def firelight(im, art):
    """The blaze on whatever stands round it: each pixel raised in proportion to itself, so that blue stays blue; steady."""
    r = np.hypot((XX - 25) * .8, (YY - 60) * 1.0)
    k = np.round(np.clip(1.0 - r / (30.0 if art else 22.0), 0, 1) * np.clip((YY - PLAN[art]['y'] - 1) / 12.0, 0, 1) * 10) / 10
    k = .5 * k * (1 - .7 * im.max(2) / 255.0)
    return im * (1 + k[..., None] * np.array([1.3, .6, .05]))


def scene(p, art):
    p %= BEATS
    T = still(art).copy()
    over = Tones()
    friend(T, over, art, 'A', p)
    friend(T, over, art, 'B', p)
    H = Tones()
    hearth(H, art)
    bowl(H, art, p)
    blaze(H, art, p)
    bundle(H, art)
    grate(H, art, p)
    # bodies stand behind the wall, arms and onions reach over it
    merge(T, H)
    merge(T, over)
    heap(T, art)
    flight(T, art, p)
    dog(T, art, p)
    im = np.zeros((N, N, 3))
    T.lay(im)
    return firelight(im, art)


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the calcots')


if __name__ == '__main__':
    skies = {'low sun': [(y, pk.shade('sp_lowsun', float(np.interp(y, *zip(*SKY[False]))))) for y in (4, 24)]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
