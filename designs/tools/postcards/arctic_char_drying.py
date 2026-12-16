"""arctic-char-drying: split arctic char drying on a wooden rack by a blue bay in low amber sun, for the Nunavut series on a 64x64 LED panel.

The picture. A gravel beach on a blue bay in August, low brown hills across the water, the sun low and far out on the left. One level pole rests on two pairs of slanting legs, and over it hang six char, split and scored: two fillets to a fish, joined
at the tail, the near one deep glowing orange with close level cuts and a thin edge of silver skin, the far one half behind it and darker, the tail fin standing on the pole. Under the rack a thick-coated grey and cream dog with a curled tail stands
guard. On the right is a canvas wall tent with its dark door open to the sun; in front of it a kettle steams on a small iron stove, and a neighbour in a teal jacket and a knitted hat sits with a red mug. One gull is in the air and one stands on the
stones, and both want the fish.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The gull glides down toward the rack; the dog trots two steps after it, lifts its head and barks once; the gull swings up and away. The dog turns, trots back to its place,
sits, wags its tail twice and stands up again. Meanwhile the neighbour drinks, a breath of air goes along the rack and each char sways in turn, and the gull comes gliding back to where it began.

The face. The same camp ten rows further down with a shorter rack, so that the clock has plain sky. The gull keeps to the column left of the clock; nothing at x 10-54 above row 28 changes.

Scale (art version): the eye is 1.45 m above the beach, so pixels a metre = (row of the feet - row of the horizon) / 1.45. Rack 24 px a metre (pole at 1.8 m, fillets 0.6 to 0.8 m), dog 18 (0.75 m to the ears), neighbour 14.5 (1.0 m, sitting), tent 8
(2.1 m to the ridge)."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'arctic-char-drying'
FRAMES, SPEED = 48, 200
META = {"title": "Char Season", "category": "nature",
        "description": "Split arctic char glow orange on a wooden drying rack beside a blue bay in Nunavut, with a canvas tent, a kettle steaming, and a dog that keeps the gulls off. #nunavut #arctic #pixelart"}
# the series' dark pair, as the opener sets it
TEXT = ('#0A2856', '#5E1A20')

# The series' ramps that this picture uses, as the opener (narwhal_sound.py) sets them: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # low-sun day: clear cool blue (0-2), pale blue (3-4), pearl (5-6), apricot cream (7-8), pale gold over the horizon (9-10)
    'nu_day': pk.make_ramp(['#4E8CD2', '#7EB2E6', '#B4D6F0', '#EBE6E4', '#FFE0B4', '#FFF0C6']),
    # a whale's breath, spray, waterfall mist: blue (0-2), silver blue (3-5), pearl (6-7), warm white (8-10)
    'nu_mist': pk.make_ramp(['#3E6AA8', '#6E98C8', '#A4C2E0', '#D4DCE8', '#FBEBD2', '#FFFCF0']),
    # ice-blue sound in low sun: deep blue (0-1), blue (2-3), ice blue (4-5), pale lilac (6), apricot (7-8), gold shine (9-10)
    'nu_sound': pk.make_ramp(['#0D2C62', '#1B5592', '#4A92C4', '#A9C6DC', '#F8CFA0', '#FFE9A8']),
    # banded cliff rock: violet (0-1), maroon grey (2-3), russet (4-5), ochre (6-7), buff (8-10)
    'nu_cliff': pk.make_ramp(['#231F4C', '#4A3C62', '#7E5A66', '#B48464', '#E4B884', '#FFE8BE']),
    # gravel beach and pitch: violet grey (0-2), mauve (3-4), stone (5-6), sand (7-8), cream (9-10)
    'nu_gravel': pk.make_ramp(['#33365F', '#5E5A7E', '#8E8292', '#BCA69C', '#E6CDA8', '#FFF0CE']),
    # green tundra, moss, sedge: blue teal (0-1), moss (2-4), sage green (5-6), gold green (7-8), pale (9-10)
    'nu_tundra': pk.make_ramp(['#123E56', '#2A6450', '#5A8C48', '#9AB250', '#DCD27A', '#FFF4BE']),
    # tundra in gold, dwarf willow in autumn: umber violet (0-1), copper (2-3), gold (4-6), yellow (7-8), pale (9-10)
    'nu_gold': pk.make_ramp(['#4C2A50', '#96583E', '#D8963A', '#F8C44C', '#FFE48A', '#FFF8D0']),
    # tundra in rust, lichen, iron stone: plum (0-1), brown red (2-3), rust (4-5), orange (6-7), peach (8-10)
    'nu_rust': pk.make_ramp(['#30183E', '#6A3042', '#A85038', '#DA8044', '#F8B880', '#FFE6C2']),
    # red house paint: plum (0-1), deep red (2-3), red (4-5), warm red (6-7), coral edge (8-10)
    'nu_house_red': pk.make_ramp(['#3A1242', '#7E1C40', '#C42E38', '#EC5840', '#FF9A70', '#FFE0BC']),
    # yellow house paint: plum brown (0-1), ochre (2-3), mustard (4-5), yellow (6-7), butter (8-10)
    'nu_house_yellow': pk.make_ramp(['#54304E', '#A0623E', '#DC9C34', '#FBCB48', '#FFE78C', '#FFFAD8']),
    # white trim, doors, hulls: blue shade (0-1), lilac blue (2-3), pearl (4-5), cream (6-8), white (9-10)
    'nu_white': pk.make_ramp(['#4E6CB0', '#8CA2D4', '#C6CEE6', '#F2E6DC', '#FFF4DA', '#FFFFF8']),
    # roofs, steel, legs, tyres: ink (0-2), blue slate (3-4), slate (5-6), sheen (7-8), pale (9-10)
    'nu_steel': pk.make_ramp(['#0A1030', '#1E2A54', '#3E4E7C', '#7486AC', '#B4C0D4', '#F4ECDC']),
    # lit windows, lamps, and what stands in their light: night violet (0-1), plum (2-3), brick (4), orange (5-6), honey (7-8), cream (9-10)
    'nu_window': pk.make_ramp(['#1A2260', '#5A2E68', '#B8544E', '#FF9C42', '#FFD674', '#FFF8DA']),
    # weathered wood, racks, planks, crates: plum (0-1), brown violet (2-3), driftwood (4-5), honey grey (6-7), cream (8-10)
    'nu_wood': pk.make_ramp(['#2A1C48', '#5C4058', '#927062', '#C8A07A', '#F0D0A0', '#FFF2D4']),
    # canvas tent, sailcloth: violet shade (0-1), mauve (2-3), tan (4-5), canvas (6-7), cream (8-10)
    'nu_canvas': pk.make_ramp(['#4A4678', '#867A9A', '#C0A69C', '#EAD0A6', '#FFECC6', '#FFFBEC']),
    # arctic char, split and drying: wine (0-1), red (2-3), orange (4-6), salmon (7-8), pale (9-10)
    'nu_char': pk.make_ramp(['#541A40', '#A83234', '#EC6230', '#FF8E4E', '#FFC094', '#FFEBD6']),
    # polar bear: blue shade (0-2), lilac (3-4), warm pearl (5), butter (6-7), cream (8-10)
    'nu_bear': pk.make_ramp(['#566EAE', '#8E98CA', '#C8BCD0', '#F2DABA', '#FFEFD0', '#FFFEF4']),
    # black-and-white seabirds, and a raven (0-4 only): ink (0-1), blue black (2-3), slate (4-5), silver (6-7), white (8-10)
    'nu_bird': pk.make_ramp(['#080C26', '#182044', '#3C4870', '#8A98BC', '#DCE0EA', '#FFFDF4']),
    # skin, every tone: deep brown (1-2), brown (3-4), warm mid tones (5-6), light tan (7), fair (8-9)
    'nu_skin': pk.make_ramp(['#3A1A32', '#703C38', '#A86A46', '#D89A68', '#F6C69A', '#FFEAD4']),
    # hair: black (0-1), dark brown (2-3), brown (4-5), grey silver (7-10)
    'nu_hair': pk.make_ramp(['#0C0A22', '#241A34', '#4A3040', '#76584E', '#AEA2A4', '#E8E2DE']),
    # jackets in teal: navy (0-1), teal (2-3), aqua (4-6), pale aqua (7-8), shine (9-10)
    'nu_teal': pk.make_ramp(['#10305C', '#146E84', '#28A2A0', '#66D0C0', '#B6EEDA', '#F6FEEE']),
    # jackets in plum and lilac: ink violet (0-1), plum (2-3), violet (4-5), lilac (6-7), pale (8-10)
    'nu_plum': pk.make_ramp(['#24165A', '#522E86', '#8854B4', '#BA90D6', '#E4C8EC', '#FFF4F8']),
    # jeans, blue cloth: navy (0-1), denim (2-3), blue (4-5), light denim (6-7), pale (8-10)
    'nu_denim': pk.make_ramp(['#111E54', '#244684', '#4272B2', '#7AA4D6', '#B8D4EE', '#F6F6F0']),
    # this design's own gravel, the shore in amber light: violet shade (0-1), plum grey (2-3), warm taupe (4-5), sand (6-7), cream (8-10)
    'nu_char_beach': pk.make_ramp(['#2C2C56', '#584C6A', '#887276', '#BCA084', '#E8CEA2', '#FFF0CE']),
})
FINE = ('nu_day',)          # laid in quarter steps; the others in half steps


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)

BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


def _hash(ix, iy, seed):
    v = np.sin(ix * 127.1 + iy * 311.7 + seed * 74.7) * 43758.5453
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
    """Round tones to whole steps, so that shapes stay crisp."""
    return np.round(step * per) / per

YY, XX = np.mgrid[0:N, 0:N].astype(float)


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour, so that light (a shaft of sun, a lamp, a
    shadow) can be laid on afterwards along each material's own ramp and never turns grey. A step of -1: nothing."""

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

    def sprite(self, rows, x0, foot, legend, flip=False, light=0.0):
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}."""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in legend:
                    self.dot(x0 + i, foot - len(rows) + 1 + j, legend[ch][0], legend[ch][1] + light)

    def lay(self, im, lift=None, only=None):
        """Colour it over im. lift: steps added per pixel; only: the ramps that take the lift."""
        for i, name in enumerate(self.names):
            on = self.name == i
            s = self.step
            if lift is not None and (only is None or name in only):
                s = s + lift
            im[on] = colours(name, whole(s, 4 if name in FINE else 2))[on]


def poly(pts, jog=0):
    """The pixels whose middles lie inside a polygon of (x, row) corners; jog: columns each pixel is moved by first (an array), which roughens the edges."""
    on, at = np.zeros((N, N), bool), XX + jog
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi > YY) != (yj > YY)) & (at < (xj - xi) * (YY - yi) / (yj - yi) + xi)
        j = i
    return on


def uncross(T, lum=12, rounds=4):
    """Break every small plus of five pixels that stands out from its four corners: its left arm takes the tone of the corner above it. Run it on the still picture only."""
    for _ in range(rounds):
        im = np.zeros((N, N, 3))
        T.lay(im)
        g = im @ np.array([0.299, 0.587, 0.114])
        c = np.stack([g[1:-1, 1:-1], g[:-2, 1:-1], g[2:, 1:-1], g[1:-1, :-2], g[1:-1, 2:]])
        d = np.stack([g[:-2, :-2], g[:-2, 2:], g[2:, :-2], g[2:, 2:]])
        whole_ = (T.step[1:-1, 1:-1] >= 0) & (T.step[:-2, :-2] >= 0) & (T.step[1:-1, :-2] >= 0)
        hits = list(zip(*np.where(whole_ & ((c.min(0) > d.max(0) + lum) | (c.max(0) < d.min(0) - lum)))))
        if not hits:
            return
        for y, x in hits:
            T.step[y + 1, x], T.name[y + 1, x] = T.step[y, x], T.name[y, x]


def sky(T, stops, glow=None, ramp='nu_day'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


def sound(T, rows, ramp='nu_sound', seed=4, on=None):
    """Calm water: rows of (first row, step), each a level band whose edge is broken into long pieces; far bands thin, near ones deep."""
    ys, ss = zip(*rows)
    at = YY + 1.5 * (vn(XX / 7.0, YY * 1.3, 1.0, seed) - 0.5) * np.clip((YY - ys[0]) / 8, 0, 1)
    s = np.interp(at, ys, ss)
    n = vn(XX / 8.0, YY * 1.1, 1.0, seed + 1)
    T.put((YY >= ys[0]) if on is None else on, ramp, whole(s + 0.5 * (n > 0.76) - 0.5 * (n < 0.2), 2))


def dashes(T, pieces, ramps=('nu_sound',)):
    """Still light on water, laid by hand: (row, first column, last column, step), only where one of `ramps` lies."""
    ok = [T.index(r) for r in ramps]
    for y, a, b, step in pieces:
        for x in range(max(a, 0), min(b, N - 1) + 1):
            if T.name[y, x] in ok:
                T.dot(x, y, ramps[0], step)


def line(T, x0, y0, x1, y1, name, step):
    """A 1 px line, one pixel to a row or a column, whichever is longer: a rope, a string of lamps, an oar."""
    n = int(max(abs(x1 - x0), abs(y1 - y0), 1))
    for i in range(n + 1):
        T.dot(math.floor(x0 + (x1 - x0) * i / n + 0.5), math.floor(y0 + (y1 - y0) * i / n + 0.5), name, step)


# ---- the land

def hills(T, far, near, foot):
    """Low bare brown hills across the bay, standing on the level row `foot`: a hazy far line, then a nearer one, its sunny slopes on the left of each rise."""
    a = np.round(np.interp(XX, *zip(*far)))
    T.put((YY >= a) & (YY <= foot), 'nu_gravel', whole(4.6 + 1.2 * (YY == a), 1))
    b = np.round(np.interp(XX, *zip(*near)))
    slope = np.interp(XX + 1.5, *zip(*near)) - np.interp(XX - 1.5, *zip(*near))
    T.put((YY >= b) & (YY <= foot), 'nu_cliff', whole(3.4 - 1.6 * (slope > 0.2) + 1.2 * (slope < -0.2) + 0.8 * (YY == b) - 0.8 * (YY == foot), 1))


def beach(T, top, seed=5):
    """A gravel beach from the row `top`, climbing to a low bank on the right where the tent stands: wet and dark along the water, then level broken bands of stones, quiet enough for a dog to stand out."""
    edge = top + np.round(0.9 * (vn(XX, 0 * XX, 7.0, seed) - 0.35) - np.interp(XX, [36, 46, 63], [0, 3.4, 4.6]))
    on = YY >= edge
    q = YY - edge
    s = 3.4 + 0.5 * (vn(XX / 2.6, YY, 2.2, seed) > 0.60) + 0.5 * (vn(XX / 2.2, YY, 1.5, seed + 3) > 0.80) - 0.5 * (vn(XX / 2.6, YY, 2.2, seed + 1) > 0.70)
    T.put(on, 'nu_char_beach', whole(np.where(q < 2, 2.8, s), 2))
    T.put(on & (YY == edge) & (vn(XX, 0 * XX, 3.0, seed + 2) > 0.3), 'nu_white', 6.0)


def turf(T, pts, seed=4):
    """A low mat of gold and green tundra inside the hand-laid corners `pts`, ragged at its edge."""
    on = poly(pts, 2.4 * (vn(XX, YY * 1.7, 2.2, seed) - 0.5))
    n = vn(XX / 2.2, YY, 1.7, seed + 1)
    T.put(on, 'nu_tundra', whole(4.6 + 1.2 * (n > 0.62) - 1.2 * (n < 0.3), 1))
    T.put(on & (vn(XX / 2.4, YY, 2.0, seed + 2) > 0.60), 'nu_gold', whole(4.6 + 1.4 * (n > 0.5), 1))


def stones(T, where):
    """A few low beach stones: (column, row, width), lit on top and to the left, shaded under and to the right."""
    for x, y, w in where:
        for i in range(w):
            T.dot(x + i, y, 'nu_char_beach', 2.0)
            T.dot(x + i, y - 1, 'nu_char_beach', 7.4 - 1.6 * (i >= w / 2))
            if 0 < i < w - 1 and w > 3:
                T.dot(x + i, y - 2, 'nu_char_beach', 8.2 - 1.2 * (i >= w / 2))


# ---- the camp

def tent(T, y):
    """A canvas wall tent at an angle: its gable with the dark open door to the sun on the left, its long side in half shade on the right; y: the row of its level ridge, which is whole."""
    T.put(poly(((54.4, y + 9.4), (63.6, y + 8.6), (63.6, y + 15.6), (54.4, y + 17.5))), 'nu_canvas', 4.0)
    T.put(poly(((49.6, y - 0.5), (60.6, y - 0.5), (65.0, y + 9.5), (54.4, y + 10.5))), 'nu_canvas', 5.4)
    for x in (57, 61):                                                     # soft folds in the roof
        line(T, x - 2, y + 4, x + 1, y + 9, 'nu_canvas', 5.0)
    T.put((YY == y) & (XX >= 50) & (XX <= 60), 'nu_canvas', 7.4)
    for x in range(55, 64):
        T.dot(x, y + 10, 'nu_canvas', 2.6)
    T.put(poly(((50.0, y - 0.6), (54.5, y + 10.0), (54.5, y + 17.5), (45.5, y + 16.5), (45.5, y + 9.4))), 'nu_canvas', 8.4)
    T.put(poly(((50.2, y + 3.6), (53.5, y + 17.5), (47.2, y + 17.0))), 'nu_canvas', 0.4)


def guys(T, y):
    """Two pale guy lines, behind everything else of the camp: from the near eave down to its peg on the left, and from the far end of the ridge down past the panel's edge."""
    line(T, 45, y + 9, 42, y + 18, 'nu_canvas', 4.6)
    line(T, 61, y, 64, y + 5, 'nu_canvas', 4.6)


def stove_pipe(T, y):
    """The thin pipe of the stove inside, through the far slope of the roof."""
    for j in range(6):
        T.dot(58, y - 1 - j, 'nu_steel', 5.8)
        T.dot(59, y - 1 - j, 'nu_steel', 2.6)
    T.dot(58, y - 6, 'nu_steel', 3.4)


SITTER = {
    'rest': ['..hhhh....', '.HHHHHH...', '.kkssss...', '.kssses...', '.kzsssss..', '..zsss....', '.ccccc....', 'cccccccSmm', 'cccCCCCSmm', 'bcccccc...', 'btttttttt.', 'bbtqqqttt.', 'bb....ttt.', 'bb....uuuu'],
    'half': ['..hhhh....', '.HHHHHH...', '.kkssss...', '.kssses...', '.kzsssss..', '..zsss.mm.', '.cccccSmm.', 'ccccccCC..', 'cccccCC...', 'bccccc....', 'btttttttt.', 'bbtqqqttt.', 'bb....ttt.', 'bb....uuuu'],
    'sip': ['..hhhh....', '.HHHHHH...', '.kkssss...', '.ksssesmm.', '.kzsssSmm.', '..zsssSC..', '.ccccccC..', 'ccccccCC..', 'cccccc....', 'bccccc....', 'btttttttt.', 'bbtqqqttt.', 'bb....ttt.', 'bb....uuuu'],
}
SITTER_INK = dict(h=('nu_plum', 6.2), H=('nu_plum', 4.6), k=('nu_hair', 1.0), s=('nu_skin', 6.0), S=('nu_skin', 6.6), z=('nu_skin', 4.8), e=('nu_hair', 3.0), c=('nu_teal', 4.6), C=('nu_teal', 2.8), m=('nu_house_red', 4.6), t=('nu_denim', 3.2),
                  q=('nu_denim', 2.0), u=('nu_steel', 1.8), b=('nu_wood', 4.4))
KETTLE = ['..hhh.', '.h...h', 's.WKk.', 'sWKKKk', '.WKKKk', '.KKKkk', '.OOOOo', '.OrrOo', '.OOOoo', '.l...l']
KETTLE_INK = dict(h=('nu_steel', 1.0), s=('nu_steel', 8.0), W=('nu_white', 8.6), K=('nu_steel', 7.6), k=('nu_steel', 5.0), O=('nu_rust', 2.2), o=('nu_rust', 1.0), r=('nu_window', 6.2), l=('nu_steel', 1.0))


def steam(T, x, y, p):
    """One narrow curl of steam over the spout (x, y): a bending line of small puffs that climb, pale against the dark door, thinner as they rise."""
    for i in range(9):
        u = i / 8
        c = math.floor(x + 1.5 + 0.9 * math.sin(2 * math.pi * (i / 11 - p / 8)) * (0.4 + u) + 0.5)
        T.dot(c, y - i, 'nu_mist', 5.6 - 3.6 * u)                          # near the door's own tone: white zigzags on it are cracks
        if i in (2, 3, 4):
            T.dot(c + 1, y - i, 'nu_mist', 3.2 - 1.4 * u)


# ---- the rack and the fish

def rack(T, plan):
    """One level pole on two pairs of slanting legs; each pair meets at the pole in an A with no bar between."""
    y, foot, apex, spread = plan['pole'], plan['feet'], plan['apex'], plan['spread']
    for a in apex:
        for side, tone, low in ((1, 2.6, foot - 2), (-1, 5.4, foot)):
            for r in range(y + 1, low + 1):
                c = math.floor(a + side * spread * (r - y) / (foot - y) + 0.5)
                T.dot(c, r, 'nu_wood', tone + 1.4 * (side < 0))
                T.dot(c + 1, r, 'nu_wood', tone - 1.4)


def pole(T, plan):
    y, (x0, x1) = plan['pole'], plan['span']
    T.put((YY == y) & (XX >= x0) & (XX <= x1), 'nu_wood', whole(6.6 + 1.0 * (vn(XX, 0 * XX, 4.0, 3) > 0.5), 1))
    T.put((YY == y + 1) & (XX >= x0) & (XX <= x1), 'nu_wood', 2.6)


def fillet(T, x, top, long, wide, at, lean=0.0, sway=0.0, skin=1, light=0.0, tilt=0):
    """One fillet hanging from the row `top`, its left column at x: narrow at the tail, full from a third of the way down, blunt and uneven at its end. Close cuts cross the flesh every third or fourth row (at: where they start; tilt: 1 when they slant) and
    nick its free edge; a thin edge of silver skin runs down one side (skin: 1 right, -1 left, 0 none)."""
    cuts = {math.floor(at + 3.4 * i) for i in range(9)}
    for j in range(long):
        u = j / (long - 1)
        w = max(2, wide - (u < 0.12) - (u < 0.28) - (u > 0.86) - (j == long - 1))
        off = math.floor(x + lean * u + sway * max(0.0, u - 0.25) / 0.75 + 0.5) + (wide - w) // 2
        for i in range(w):
            rim = w > 2 and (i == w - 1 if skin > 0 else i == 0 if skin < 0 else False)
            nick = i == (w - 1 if skin < 0 else 0)
            scored = j > 1 and (j - tilt * (i > w / 2)) in cuts
            if rim:
                T.dot(off + i, top + j, 'nu_bird', 7.4 - 1.4 * scored + 0.5 * light)
            elif scored:
                T.dot(off + i, top + j, 'nu_char', (4.4 if nick else 3.0) + 0.7 * light)
            else:
                T.dot(off + i, top + j, 'nu_char', 5.2 + 1.8 * nick + 0.9 * (0.3 < u < 0.85) - 0.8 * (j == long - 1) + light)


TAILS = (['x..x.', 'xxxx.', '.Xx..'], ['.x..x', '.xxxx', '..Xx.'], ['x..xx', 'xxxx.', '.xX..'], ['x.x..', 'xxx..', '.Xx..'])


def char(T, y, fish, sway=0.0):
    """One split char over the pole on the row y: two fillets joined at the tail, the far one half behind the near one and darker, the small tail fin standing on the pole. fish: (column, near fillet (rows, width, first cut, lean, tilt), far fillet (columns
    to the side, rows, width, first cut, lean), the side its skin is on, tail)."""
    x, (l1, w1, f1, n1, t1), (dx, l2, w2, f2, n2), skin, tail = fish
    fillet(T, x + dx, y + 1, l2, w2, f2, n2, sway, skin=0, light=-1.7)
    fillet(T, x, y, l1, w1, f1, n1, sway, skin=skin, tilt=t1)
    T.sprite(TAILS[tail], x + (w1 - 5) // 2 + (dx > 1), y - 1, dict(x=('nu_char', 3.4), X=('nu_char', 2.0)))


# ---- the animals, each facing left

DOG = {
    'stand': [
        '...d.d.............',
        '..dgdg........ggg..',
        '..wgggd......gWWgg.',
        '.Wewggd.....gW.Wgg.',
        'nWWWggdddddddgWWg..',
        '.WWWwgdddddddddg...',
        '...WWwggdddddddgg..',
        '...WWWwggggggggggw.',
        '...WWWWwgggggggggw.',
        '....WWWWwwwwwgggww.',
        '....WW.Ww...wwwwww.',
        '....WW.Ww...WW.ww..',
        '....WW.Ww....WW.ww.',
        '...WWWWww...WWWwww.'],
    'trot1': [
        '...d.d.............',
        '..dgdg........ggg..',
        '..wgggd......gWWgg.',
        '.Wewggd.....gW.Wgg.',
        'nWWWggdddddddgWWg..',
        '.WWWwgdddddddddg...',
        '...WWwggdddddddgg..',
        '...WWWwggggggggggw.',
        '...WWWWwgggggggggw.',
        '...WWWWWwwwwwgggww.',
        '..WW...ww...wwwwww.',
        '.WW....ww..WWw..ww.',
        'WW......w..WW....ww',
        '........ww.WWW....w'],
    'trot2': [
        '...d.d.............',
        '..dgdg........ggg..',
        '..wgggd......gWWgg.',
        '.Wewggd.....gW.Wgg.',
        'nWWWggdddddddgWWg..',
        '.WWWwgdddddddddg...',
        '...WWwggdddddddgg..',
        '...WWWwggggggggggw.',
        '...WWWWwgggggggggw.',
        '....WWWWwwwwwgggww.',
        '....wwWW....wwwWW..',
        '....w.WW....ww.WW..',
        '...ww..WW..ww...WW.',
        '........WW......WW.'],
    'bark': [
        '.nW..d.d...........',
        '..WWegdg......ggg..',
        'nr.WWggd.....gWWgg.',
        '.WWWWggd....gW.Wgg.',
        '..WWWgddddddd.WWgg.',
        '...WWgdddddddddgg..',
        '...WWwggdddddddgg..',
        '...WWWwggggggggggw.',
        '...WWWWwgggggggggw.',
        '....WWWWwwwwwgggww.',
        '....WW.Ww...wwwwww.',
        '....WW.Ww...WW.ww..',
        '....WW.Ww....WW.ww.',
        '...WWWWww...WWWwww.'],
    'watch': [
        '.nW..d.d...........',
        '..WWegdg......ggg..',
        '..WWWggd.....gWWgg.',
        '.WWWWggd....gW.Wgg.',
        '..WWWgddddddd.WWgg.',
        '...WWgdddddddddgg..',
        '...WWwggdddddddgg..',
        '...WWWwggggggggggw.',
        '...WWWWwgggggggggw.',
        '....WWWWwwwwwgggww.',
        '....WW.Ww...wwwwww.',
        '....WW.Ww...WW.ww..',
        '....WW.Ww....WW.ww.',
        '...WWWWww...WWWwww.'],
    'sit': [
        '....d.d.......',
        '...dgdg.......',
        '...wgggd......',
        '..Wewggd......',
        '.nWWWggdd.....',
        '..WWWwgdd.....',
        '....WWwgdd....',
        '....WWWwgdd...',
        '....WWWwggdd..',
        '....WWWWwgggd.',
        '....WWWwwwgggg',
        '....WW.WwWwggg',
        '....WW.WwWWwgg',
        '...WWWWwWWWWw.'],
    'turn': [
        '...d..d.gg.',
        '..dggggdgWg',
        '..wgggggggW',
        '.Wewwgggggg',
        'nWWWwgggdg.',
        '.WWwggggdg.',
        '..WWwggddg.',
        '..WWWwgggg.',
        '..WWWwgggg.',
        '...WWWwgww.',
        '...WWwWww..',
        '...WW.Www..',
        '...WW.Www..',
        '..WWWWWww..'],
}
DOG_INK = dict(d=('nu_bird', 3.4), g=('nu_bird', 5.2), W=('nu_bear', 7.8), w=('nu_bear', 4.4), e=('nu_bird', 0.4), n=('nu_bird', 0.4), r=('nu_char', 2.0))
# the tail of the sitting dog, low behind it and then raised: (first column, rows)
WAG = {0: ['.....', '.....', '.....', 'ggg..', 'wWWWg'], 1: ['..gg.', '..Wgg', '.gWW.', 'ggW..', 'w....']}


def dog(T, x, foot, pose, flip=False, wag=0):
    rows = DOG[pose]
    wide = max(map(len, rows))
    T.sprite([r.ljust(wide, '.') for r in rows], x, foot, DOG_INK, flip=flip)
    if pose == 'sit':
        T.sprite(WAG[wag], x + 13, foot, DOG_INK)


GULL = {
    'glide': ['ggg.......', '.ggg..ggg.', 'k.ggWWg.gg', '..wWWWWo.k', '...ww.....'],
    'beat': ['...WWg....', '.ggWWWWo..', 'ggwWWW.gg.', 'g..ww...gg', 'k........k'],
    'flare': ['k.......k.', 'gg.....gg.', '.gg...gg..', '..ggWWgWo.', '...gWWWw..', '...wWWy...', '..ww......'],
    'stand': ['..WWW....', '.WeWW....', 'oyWWW....', '..WWWgg..', '..WWggggg', '..WWWgggk', '...WWWw.k', '....y.y..', '...yy.yy.'],
    'look': ['.oWW.....', '..WeWW...', '...WWW...', '..WWWgg..', '..WWggggg', '..WWWgggk', '...WWWw.k', '....y.y..', '...yy.yy.'],
}
GULL_INK = dict(W=('nu_bird', 9.4), w=('nu_bird', 7.0), g=('nu_bird', 5.2), k=('nu_bird', 1.4), o=('nu_house_yellow', 5.0), y=('nu_house_yellow', 4.0), e=('nu_bird', 1.0))


def gull(T, x, foot, pose, flip=False):
    T.sprite(GULL[pose], x, foot, GULL_INK, flip=flip)


def shade(T, P, dog_at):
    """The long shadows of a low sun on the left: each falls to the right and a little toward us, two steps down the ground's own ramp, its far end worn away."""
    R, x, foot, d = P['rack'], dog_at[0] - 3 * (dog_at[1] in ('sit', 'turn')), P['dog'], P['down']
    dark = np.zeros((N, N), bool)
    for a in R['apex']:
        for c, r in ((a - R['spread'], R['feet']), (a + R['spread'], R['feet'] - 2)):
            dark |= (XX > c + 1) & (XX < c + 17) & (np.abs(YY - r - 0.12 * (XX - c)) <= 0.55)
    for c, r, long, tall in ((x + 15, foot + 0.6, 11, 1.7), (54, 43.4 + d, 6, 1.2), (P['stander'][0] + 8, P['stander'][1], 5, 0.9)):
        dark |= np.hypot((XX - c) / long, (YY - r - 0.08 * (XX - c)) / tall) + 0.35 * (vn(XX / 1.6, YY, 1.8, 7) - 0.5) < 1
    ground = np.isin(T.name, [T.index(n) for n in ('nu_char_beach', 'nu_tundra', 'nu_gold')])
    T.step = np.where(dark & ground, np.maximum(T.step - 1.6, 1.4), T.step)


# ---- the picture. The face is the art version moved down, with a shorter rack: `down` is the rows everything beyond the rack moves by.

PLAN = {
    True: dict(
        down=3, sky=[(0, 0.25), (4, 1.0), (10, 2.5), (15, 5.0), (20, 7.5), (25, 8.75)], glow=(-4, 20, 24, 1.4, 0.5),
        rack=dict(pole=16, feet=60, span=(0, 47), apex=(5, 42), spread=6.5),
        fish=((6, (18, 4, 3, 0, 1), (3, 14, 3, 4, 0), 1, 0), (14, (15, 4, 4, 0, 0), (-1, 19, 3, 3, 0), 1, 1), (19, (20, 5, 3, 0, 0), (3, 15, 3, 4, 0.4), 1, 2), (27, (16, 4, 3, -0.6, 1), (2, 19, 3, 5, 0), -1, 0),
              (33, (13, 4, 4, 0, 1), (1, 16, 3, 3, 0), 1, 3), (39, (18, 4, 3, 0, 0), (-1, 14, 3, 5, 0), 1, 2)),
        stander=(54, 62), dog=52,
        flier=[(3, 6, 'glide'), (3, 6, 'glide'), (5, 6, 'glide'), (8, 7, 'glide'), (12, 8, 'glide'), (16, 10, 'glide'), (20, 11, 'glide'), (23, 12, 'flare'), (23, 12, 'flare'), (25, 10, 'beat'), (29, 8, 'flare'), (34, 5, 'beat'), (40, 4, 'glide'), (48, 3, 'glide'),
               (57, 3, 'glide')],
        back=[(-6, 3, 'glide'), (-4, 4, 'glide'), (-2, 5, 'glide'), (1, 6, 'glide')]),
    False: dict(
        down=10, sky=[(0, 0.5), (5, 1.0), (19, 1.25), (24, 2.75), (27, 5.0), (30, 7.5), (33, 9.0)], glow=(-4, 28, 24, 1.2, 0.5),
        rack=dict(pole=28, feet=61, span=(0, 47), apex=(5, 42), spread=6.0),
        fish=((6, (13, 4, 3, 0, 1), (3, 10, 3, 4, 0), 1, 0), (14, (11, 4, 4, 0, 0), (-1, 14, 3, 3, 0), 1, 1), (19, (15, 5, 3, 0, 0), (3, 11, 3, 4, 0.4), 1, 2), (27, (12, 4, 3, -0.6, 1), (2, 14, 3, 5, 0), -1, 0),
              (33, (10, 4, 4, 0, 1), (1, 12, 3, 3, 0), 1, 3), (39, (14, 4, 3, 0, 0), (-1, 11, 3, 5, 0), 1, 2)),
        stander=(53, 63), dog=59,
        flier=[(0, 9, 'glide'), (0, 9, 'glide'), (0, 10, 'glide'), (0, 11, 'glide'), (0, 13, 'glide'), (0, 16, 'glide'), (0, 19, 'glide'), (0, 22, 'flare'), (0, 22, 'flare'), (0, 19, 'beat'), (-1, 16, 'flare'), (-2, 12, 'beat'), (-4, 9, 'glide'), (-6, 6, 'glide')],
        back=[(-6, 6, 'glide'), (-5, 7, 'glide'), (-3, 8, 'glide'), (-2, 9, 'glide')]),
}


def cast_dog(p):
    """The dog at the pose p: (first column, drawing, turned to the right, tail). It stands guard, trots two steps after the gull and barks once, then turns back to its place, sits with a wag and stands up again."""
    run = {4: (16, 'trot1', 0, 0), 5: (14, 'trot2', 0, 0), 6: (12, 'trot1', 0, 0), 7: (12, 'stand', 0, 0), 8: (12, 'bark', 0, 0), 9: (12, 'bark', 0, 0), 10: (12, 'watch', 0, 0), 11: (12, 'watch', 0, 0), 12: (12, 'stand', 0, 0), 13: (15, 'turn', 0, 0),
           14: (14, 'trot1', 1, 0), 15: (17, 'trot2', 1, 0), 16: (22, 'turn', 1, 0)}
    if p in run:
        return run[p]
    if 17 <= p < 28:
        return 18, 'sit', 0, int(p in (20, 21, 24, 25))
    return 18, 'stand', 0, 0


def cast_mug(p):
    return 'half' if p in (18, 23) else 'sip' if 18 < p < 23 else 'rest'


def breeze(p, i):
    """How far the fish `i` hangs out of line at the pose p: one slow breath of air goes along the rack from left to right, then is gone before the loop ends."""
    return 1.0 if 0 <= p - (20 + 1.2 * i) < 4 else 0.0


def scene(art, p=0):
    P = PLAN[art]
    d = P['down']
    T = Tones()
    sky(T, P['sky'], P['glow'])
    hills(T, [(x, y + d) for x, y in ((0, 18), (9, 17), (20, 18.4), (33, 17), (44, 18), (63, 16.6))], [(x, y + d) for x, y in ((0, 19), (7, 18.4), (14, 20.4), (24, 21), (30, 19.6), (36, 19), (43, 20.4), (52, 19), (63, 17.6))], 21 + d)
    sound(T, [(22 + d, 4.6), (24 + d, 3.8), (27 + d, 3.2), (31 + d, 2.6), (34 + d, 2.4)])
    dashes(T, [(y + d, a, b, s + 0.6 * (s > 5.5) * math.sin(2 * math.pi * p / BEATS + y)) for y, a, b, s in ((22, 6, 12, 7.4), (23, 0, 8, 5.4), (25, 5, 12, 6.4), (26, 24, 31, 4.6), (27, 0, 7, 5), (29, 30, 40, 4), (30, 8, 14, 4.8), (31, 14, 24, 3.8))])
    beach(T, 33 + d)
    turf(T, [(x, y + d) for x, y in ((34, 36), (41, 32), (47, 30), (66, 29), (66, 37), (54, 38), (44, 38), (36, 38))])
    turf(T, [(x, y + d) for x, y in ((-2, 53), (4, 54), (9, 58), (16, 61), (20, 66), (-2, 66))], 9)
    on = (np.hypot((XX - 52.5) / 8.0, (YY - 38 - d) / 6.4) + 0.3 * (vn(XX, YY, 2.5, 2) - 0.5) < 1) & (YY > 31 + d) & np.isin(T.name, [T.index(n) for n in ('nu_tundra', 'nu_gold', 'nu_char_beach')])
    T.put(on, 'nu_char_beach', 5.0)
    stones(T, [(x, y + d, w) for x, y, w in ((30, 37, 3), (3, 41, 4), (36, 60, 5), (60, 49, 4), (28, 56, 3))])
    shade(T, P, cast_dog(p))
    uncross(T)
    guys(T, 16 + d)
    stove_pipe(T, 16 + d)
    tent(T, 16 + d)
    T.sprite(SITTER[cast_mug(p)], 54, 43 + d, SITTER_INK, flip=True)
    T.sprite(KETTLE, 48, 43 + d, KETTLE_INK)
    steam(T, 49, 33 + d, p)
    x, pose, right, wag = cast_dog(p)
    dog(T, x, P['dog'], pose, bool(right), wag)
    rack(T, P['rack'])
    pole(T, P['rack'])
    for i, fish in enumerate(P['fish']):
        char(T, P['rack']['pole'], fish, breeze(p, i))
    gull(T, *P['stander'], 'look' if 7 < p < 16 else 'stand')
    way = P['flier'] + [None] * (BEATS - len(P['flier']) - len(P['back'])) + P['back']
    if way[p]:
        gull(T, *way[p], flip=not art and p > 9 and p < 20)
    return T


def frame_at(p, art):
    im = np.zeros((N, N, 3))
    scene(art, p).lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'char rack')


if __name__ == '__main__':
    skies = {'low sun': [(y, pk.shade('nu_day', s)) for y, s in PLAN[False]['sky'][1:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
