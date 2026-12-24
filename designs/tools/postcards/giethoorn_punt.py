"""giethoorn-punt: a flat wooden boat slides past a thatched farmhouse in Giethoorn, from under one small bridge to the next, and while the ducks in front of its bow scatter, a postal worker on the path catches up with it and hands a letter down; the Netherlands, for 29 April 2028, on a 64x64 LED panel.

The picture. Late morning in soft green shade. A narrow dark green canal lies between lawns. On the far bank stands a low brick farmhouse under a deep roof of combed reed with a sewn ridge cap; its windows and its door are unlike and off the middle, and the upper half of the door is open. A brick path runs along the water and hops over a side ditch on a small arched bridge, the one bridge that is whole in the picture. At the left and the right edge two higher bridges come up from the path and over the canal toward us, so that their middles lie outside the frame. The punt is long, low and flat, pointed at both ends. A punter in red stands at the stern with a pole, a passenger in blue sits near the bow. On the art version one lawn behind the ditch lies in the sun, and so does the near bank, with marsh marigolds.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). No road leads to the house, so the boat is the post. The punt glides in at the left. A postal worker with a letter comes down off the left bridge behind the passenger and hurries along the path, but the boat is as quick. Then a mallard hen with four ducklings comes the other way, one duckling in front of her. The bow frightens them: the small ones dart off to all sides and the hen looks round for them. The punter leaves the pole trailing in the water and lets the boat glide until they are past. That is just long enough for the letter to catch up: the postal worker bends down, the passenger reaches up, and the letter changes hands. The ducks find each other again beside the boat, the last one hurrying after the others as the postal worker did, and the punter pushes off.

How the loop closes. Everything that comes in also goes out, and only the frame cuts it. The boat slides out at the right under the second bridge, the letter in the passenger's hand; the postal worker walks over the small bridge and up over the high one with empty hands; the ducks swim out at the left in their old order. The next round brings the next letter. Frame 0 shows the letter changing hands.

The face. The same picture eleven rows lower, with a lower roof and without the near bank. The clock and the date stand on a plain wall of leaves in deep shade with the light text pair: shade is the light of this picture, and a pale sky would have taken it away. Nothing changes at columns 10-54 above row 28. Where the postal worker's head comes higher than that, on the two high bridges, it is outside those columns.

Facts, each from a page or report that was read. Wikipedia in Dutch on Giethoorn: the punter of the village is about 6.30 m long and at most 1.45 m wide and is moved with a pole; more than 176 bridges; the only way through the old village by land is a path for walking and cycling; a film of 1942 shows the postman there in a small boat. Wikipedia on punts: the Dutch punter has a pointed bow and stern; a normal pole is 3.7 to 4.9 m long. The municipality of Steenwijkerland's traffic decision for the Dorpsgracht: the canal is up to about 6 m wide and some bridges leave only about 3.10 m. The municipality's design guide for the protected village: the path along the canal crosses the ditches on small planks, the fixed wooden bridges over the canal are built high to let boats through, nearly all farmhouses are thatched. A zoning plan there for a new thatched building: eaves at most 2.5 m, ridge at most 8.5 m. Audubon on the mallard: 50 to 65 cm long, the female mottled brown with an orange bill, and she leads her ducklings from the nest within a day.

Sizes. People in the boat, at about 12 px to the metre: the punter is 21 rows from the crown to the floor of the boat, the lower ones hidden by its side. The pole is 36 px, 3 m, of which 23 to 28 px are above the water. The hen is 8 px, 0.67 m. The path lies farther off, at about 8.5 px to the metre: the postal worker is 15 rows. The farmhouse stands behind its lawn at about 2.9 px to the metre: 32 px, 11 m, wide and on the art version 25 rows, 8.6 m, high.

Where it departs from them. The punt is 46 px, 3.8 m by the size of its people: about three fifths of a real one, so that it is whole in the picture. Heads are 7 rows, more than twice life. The farmhouse is small for its distance, and on the face its roof is little more than half as high as on the art version. The pole is shorter than a normal one. No page with the height of these bridges in metres could be opened, and none with the length of a duckling: the ducklings are 4 px and larger than life.

New for the series here: `highbridges` (a bridge that comes toward us and leaves the picture at a corner), `footbridge`, `hop`, `climb`, `farmhouse` with combed thatch, a punt as `hull`, `pole`, `mirrored`, `ducks` that scatter and gather by a table of ways.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'giethoorn-punt'
FRAMES, SPEED = 48, 200
META = {"title": "Village without a Road", "category": "creative",
        "description": "No road leads to this house in Giethoorn, so the boat is the post. Late one morning a flat wooden punt slides past the thatched farmhouse, and a postal worker hurries after it along the path, over one small bridge after another. It is the ducks that help: five of them scatter before the bow, the punter lifts the pole and lets the boat glide, and a letter catches up. "
                       "#giethoorn #netherlands #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'nl_canal': pk.make_ramp(['#050F16', '#0C2426', '#1C4640', '#40786A', '#92BAA6', '#E8F2DE']),
    'nl_quaybrick': pk.make_ramp(['#1A1220', '#38222C', '#64383A', '#9A5E50', '#CE9A7C', '#F4DEC2']),
    'nl_hardstone': pk.make_ramp(['#222A3E', '#465068', '#727E8E', '#A4AEB0', '#D6D8CC', '#FAF6E6']),
    'nl_amber': pk.make_ramp(['#5A240E', '#AA5606', '#EE940A', '#FFC024', '#FFDE7E', '#FFF7D8']),
    'nl_vermilion': pk.make_ramp(['#460C2C', '#9A2432', '#E64A30', '#FF7A58', '#FFB69C', '#FFE8DC']),
    'nl_elmgreen': pk.make_ramp(['#0E2C2E', '#275838', '#568A38', '#96BE48', '#CEE286', '#F6FAD4']),
    'nl_elmbark': pk.make_ramp(['#1A1826', '#38323E', '#625A58', '#94897A', '#C8BCA0', '#F0E8CC']),
    'nl_hullwhite': pk.make_ramp(['#3E4468', '#707898', '#A6ACB8', '#D8D6CC', '#F6F0DE', '#FFFDF2']),
    'nl_skinrose': pk.make_ramp(['#361A30', '#70403E', '#AC6C5E', '#DC9E8A', '#F8CDB8', '#FFF0E2']),
    'nl_skindeep': pk.make_ramp(['#1C0E22', '#42222E', '#6E3E38', '#A0654E', '#D29C7A', '#F8DABC']),
    'nl_tulipyellow': pk.make_ramp(['#4A3A12', '#947214', '#E0B41A', '#FFDC38', '#FFEE92', '#FFFBE0']),
    'nl_punshade': pk.make_ramp(['#0A2226', '#18443A', '#3A6E46', '#74A05C', '#BCD086', '#F4F6CC']),
    'nl_thatch': pk.make_ramp(['#262030', '#4E4244', '#7E6C5A', '#B09C7A', '#DCCCA2', '#FAF2D2']),
    'nl_clinker': pk.make_ramp(['#301A2C', '#643A3A', '#9A5E4C', '#C48C6E', '#E6C0A0', '#FCEEDA']),
    'nl_slatewater': pk.make_ramp(['#101C36', '#24405E', '#466C88', '#7C9CAE', '#BCCED2', '#F2F6EE']),
    # ---- carried over through Mississippi's opener from earlier series, colours unchanged
    'nl_haywood': pk.make_ramp(['#241C2E', '#483A46', '#766260', '#A28C7C', '#CEB89A', '#F6E4C0']),
    'nl_varnish': pk.make_ramp(['#2E1626', '#6A3226', '#AE622C', '#DC9640', '#F6CC7C', '#FFF2CC']),
    'nl_paint_blue': pk.make_ramp(['#121C4A', '#20407C', '#3A6CAE', '#6C9CC8', '#AACADC', '#ECF2E8']),
    'nl_paint_green': pk.make_ramp(['#0E2430', '#1A4A3E', '#32744E', '#649E62', '#AACA8C', '#EAF2CE']),
    'nl_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'nl_dog': pk.make_ramp(['#22142A', '#4E2E30', '#885436', '#BC8656', '#E8C89C', '#FFF8E6']),
    'nl_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'nl_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'nl_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'nl_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'nl_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
})
# drawn in quarter steps
FINE = ('nl_punshade',)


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

# rows. W: the waterline of the boat, everything on the far bank hangs on it; ridge, span: top of the farmhouse's roof and its ends; wall: rows of brick under it; sky: the wall of leaves behind (row, step); lawn: the first row of the near bank, if it shows
PLAN = {True: dict(W=47, ridge=8, span=(5, 37), wall=7, sky=[(0, 3.0), (14, 3.6), (30, 3.2)], lawn=59),
        False: dict(W=58, ridge=29, span=(9, 34), wall=5, sky=[(0, 1.8), (12, 2.4), (25, 3.0), (31, 3.2)], lawn=70)}
PATH = 13                                                                     # the soles of those who walk on the far bank stand so many rows over the waterline
EDGE = 10                                                                     # and there the canal begins


def at_pose(table, p):
    return table[max(q for q in table if q <= p)]


def stack(T, B, dx=0, dy=0):
    """Lay the painted pixels of B over T, moved by whole pixels, keeping ramp and step."""
    on = B.step >= 0
    m = shifted(on, dx, dy)
    for i, n in enumerate(B.names):
        k = shifted(on & (B.name == i), dx, dy)
        if k.any():
            T.put(k, n, np.where(m, _slid(B.step, dx, dy), 0))


def _slid(a, dx, dy):
    return np.roll(a, (dy, dx), (0, 1))


def along(a, b, r):
    """The pixels within r of the line from a to b."""
    ax, ay = a
    dx, dy = b[0] - ax, b[1] - ay
    t = np.clip(((XX + .5 - ax) * dx + (YY + .5 - ay) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
    return np.hypot(XX + .5 - ax - t * dx, YY + .5 - ay - t * dy) <= r


def elbow(a, b, bone, side=1):
    """The elbow of an arm of two equal bones between shoulder and hand; the build stops when the hand is out of reach."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    far = max(np.hypot(dx, dy), .1)
    assert far <= 2 * bone + .05, ('out of reach', a, b, round(float(far), 1))
    out = side * np.sqrt(max(bone ** 2 - far ** 2 / 4, 0)) / far
    return (a[0] + b[0]) / 2 - dy * out, (a[1] + b[1]) / 2 + dx * out


# ---- the far bank
def leaves(T, on, name, base, seed, spread=1.6, size=2.2):
    """Leaves as soft clumps, lit from above: quiet tones in half steps."""
    T.put(on, name, whole(base + spread * (vn(XX / size, YY / (size * .7), 1.0, seed) - .5), 2))


def backdrop(T, art):
    P = PLAN[art]
    W = P['W']
    T.put(YY >= 0, 'nl_punshade', whole(sky_steps(P['sky'], YY), 4))
    foot = W - PATH - 2                                                       # the lawn behind the path
    if art:
        leaves(T, YY < foot, 'nl_punshade', 3.0, 3, 2.0, 3.4)
        for x, y, a, b, s in ((47, 5, 9, 5, 5.6), (57, 11, 8, 5, 5.0), (60, 1, 7, 4, 6.2), (41, 1, 6, 3, 4.8), (3, 4, 6, 6, 4.2), (24, 1, 8, 3, 4.4)):      # sun in the crowns
            d = np.hypot((XX + .5 - x) / a, (YY + .5 - y) / b)
            on = d < 1 - .5 * vn(XX / 1.6, YY / 1.3, 1.0, 7)
            T.put(on & (YY < foot), 'nl_elmgreen', whole(np.clip(s - 1.6 * (YY - y) / b + 1.6 * (vn(XX / 1.7, YY / 1.3, 1.0, 9) - .5) - 1.0, 2, 7), 2))
        T.put((XX > 41 + 4 * vn(0 * XX + 2, YY / 2.0, 1.0, 13)) & (YY >= foot - 13) & (YY <= foot), 'nl_elmgreen', whole(4.3 + .9 * (vn(XX / 5, YY * 1.5, 1.0, 12) - .5), 2))      # the one lawn in the sun
        leaves(T, box(40, foot - 15, 63, foot - 12) & (YY > foot - 15 + 2 * vn(XX / 2, 0 * XX, 1.0, 14)), 'nl_punshade', 1.6, 15)
        T.put(box(52, 2, 54, foot - 11), 'nl_elmbark', whole(3.4 - .7 * (XX - 53), 2))
    else:
        leaves(T, (YY >= 29 + np.round(2.5 * vn(XX / 3.0, 0 * XX, 1.0, 16))) & (YY < foot + 1), 'nl_punshade', 2.6, 3, 1.4, 3.0)
    T.put((YY >= foot - 1) & (YY < W - EDGE), 'nl_punshade', whole(3.3 + .8 * (vn(XX / 4, YY * 1.7, 1.0, 21) - .5), 2))


def farmhouse(T, art):
    """A low brick farmhouse under a deep roof of reed: the thatch comes down over the wall like a thick quilt; windows and door unlike, off the middle."""
    P = PLAN[art]
    (x0, x1), top = P['span'], P['ridge']
    base = P['W'] - PATH - 2
    eave = base - P['wall']
    T.put(box(x0 + 2, eave, x1 - 2, base), 'nl_quaybrick', whole(3.8 - .5 * (np.mod(YY, 2) == 0) + .6 * (_hash(np.floor((XX + 2 * np.mod(YY, 2)) / 3), YY, 4) - .5), 2))
    # the roof: hipped, straight in its slopes, combed reed from ridge to eave, a sewn ridge cap, a thick eave that lifts over the big window
    h = eave - top
    v = np.clip((YY - top) / h, 0, 1)
    left, right = x0 + 10 * (1 - v), x1 - 8 * (1 - v)
    low = eave + np.where((XX >= x0 + 6) & (XX <= x0 + 10), 0, 1)
    roof = (YY >= top) & (YY <= low) & (XX >= np.round(left)) & (XX <= np.round(right)) & ~((YY == low) & ((XX <= x0) | (XX >= x1)))
    comb = _hash(XX, np.floor((YY + 3 * _hash(XX, 0 * XX, 5)) / 5), 31)
    T.put(roof, 'nl_thatch', whole(4.0 - .7 * v + .8 * (comb - .5) - 1.3 * (XX > right - 1 - 5 * v), 2))
    T.put(roof & (YY >= low - 1), 'nl_thatch', whole(3.0 - 1.4 * (YY >= low), 2))
    T.put(roof & (YY <= top + 2 - (np.mod(XX, 4) == 1)), 'nl_thatch', whole(5.8 - .7 * (YY - top), 2))
    c = x1 - 11                                                               # the chimney
    T.put(box(c, top - 3, c + 2, top), 'nl_quaybrick', whole(4.6 - .6 * (XX - c), 2))
    T.put(box(c, top - 3, c + 2, top - 3), 'nl_hardstone', 5.0)
    y = eave + 2
    b = base if P['wall'] < 7 else base - 1
    for u, wide in ((x0 + 6, 4), (x0 + 13, 2)) + (((x1 - 5, 1),) if art else ()):              # panes: a pale frame below, dark glass with one lighter corner
        T.put(box(u, y, u + wide, b - 1), 'nl_slatewater', 1.8)
        T.put(box(u, y, u, y), 'nl_slatewater', 5.0)
        T.put(box(u, b, u + wide, b), 'nl_hullwhite', 4.6)
    d = x1 - 9                                                                # the door, green, its upper half open
    T.put(box(d, y - 1, d + 2, base), 'nl_paint_green', 3.4)
    T.put(box(d, y - 1, d + 2, y), 'nl_quaybrick', .6)


def footbridge(T, art):
    """The whole one: the path hops over a side ditch on a low arch of planks."""
    W = PLAN[art]['W']
    x0, x1 = DITCH
    mid = (x0 + x1) / 2
    y = W - PATH
    T.put(box(x0 + 1, y - 1, x1 - 1, W - EDGE), 'nl_canal', 2.5)
    rise = np.round(3.4 * np.clip(1 - ((XX - mid) / (mid - x0 + 1.5)) ** 2, 0, 1))
    deck = y + 1 - rise
    span = (XX >= x0 - 1) & (XX <= x1 + 1)
    T.put(span & (YY >= deck) & (YY <= deck + 1), 'nl_haywood', whole(5.6 - 1.8 * (YY - deck), 2))
    rail = deck - 6
    T.put(span & (YY == rail), 'nl_haywood', 4.4)
    for x in (x0 - 1, x0 + 3, x1 + 1):
        T.put((XX == x) & (YY > rail) & (YY < deck), 'nl_haywood', 3.6)


def hop(x):
    """How many rows the planks of the whole bridge lift somebody who walks there."""
    x0, x1 = DITCH
    return int(round(3.4 * max(0, 1 - ((x - (x0 + x1) / 2) / ((x1 - x0) / 2 + 1.5)) ** 2)))


def climb(x):
    """And how many the two high bridges over the canal, which leave the picture at its upper corners."""
    return int(round(np.interp(x, HIGH[0], HIGH[1])))


def highbridges(T, art):
    """The two over the canal, seen by somebody on the near bank: each starts on the path and comes up and over toward us, so its middle lies outside the picture."""
    W = PLAN[art]['W']
    y = W - PATH + 1
    up = np.round(np.interp(XX, HIGH[0], HIGH[1]))
    for on, tone, posts, tall in ((XX <= 10, 4.4, (2, 8), 6), (XX >= 51, 5.2, (52, 57, 62), 7)):
        deck = y - up
        under = on & (YY > deck + 2) & (YY <= W - EDGE)
        T.put(under & (YY > y + 1) & (up > 2), 'nl_canal', 2.5)
        T.put(under & (XX == posts[1] + (2 if tall == 7 else -4)), 'nl_haywood', 2.4)
        T.put(on & (YY >= deck) & (YY <= deck + 2), 'nl_haywood', whole(tone + 1.0 - 1.5 * (YY - deck), 2))
        rail = deck - tall
        T.put(on & (YY >= rail) & (YY <= rail + 1) & ((XX != 10) & (XX != 51)), 'nl_haywood', whole(tone - 1.2 * (YY - rail), 2))
        for x in posts:
            T.put((XX == x) & (YY > rail) & (YY < deck), 'nl_haywood', tone - 1.4)


def bank(T, art):
    W = PLAN[art]['W']
    y = W - PATH
    T.put(box(0, y, 63, y + 1), 'nl_clinker', whole(3.5 - .8 * (YY - y) + .5 * (vn(XX / 2.4, YY, 1.0, 41) - .5), 2))
    T.put(box(0, y + 2, 63, W - EDGE), 'nl_elmbark', whole(2.8 - .7 * (np.mod(XX, 7) == 3) - .4 * (YY - y - 2), 2))


def water(T, art):
    """Dark green water that holds the shade: broad level patches, no edges."""
    P = PLAN[art]
    on = (YY > P['W'] - EDGE) & (YY < P['lawn'])
    T.put(on, 'nl_punshade', whole(1.5 + 1.1 * (vn(XX / 7.0, YY * 1.3, 1.0, 32) - .5), 2))
    T.put(on & (vn(XX / 6.0, YY * 1.9, 1.0, 37) > .64), 'nl_canal', 3.0)
    if art:                                                                   # the sunny lawn comes back as a few broken strokes
        for x, w, d in ((47, 9, 1), (54, 7, 3), (46, 5, 4), (57, 5, 6), (51, 4, 8)):
            T.put(on & box(x, P['W'] - EDGE + d, x + w, P['W'] - EDGE + d), 'nl_elmgreen', 2.4)


def nearbank(T, art):
    """The near lawn in the sun, with marsh marigolds at the edge."""
    y = PLAN[art]['lawn']
    if y > 63:
        return
    edge = y + np.round(1.4 * vn(XX[0] / 5.0, 0 * XX[0], 1.0, 61))[None, :]
    on = YY >= edge
    T.put(on, 'nl_elmgreen', whole(4.6 + 1.2 * (vn(XX / 3.0, YY / 1.4, 1.0, 62) - .5) - .3 * (YY - y == 0), 2))
    T.put(YY == edge, 'nl_elmgreen', 2.6)
    for x, v in ((4, 2), (9, 3), (24, 3), (27, 2), (45, 3), (58, 2), (61, 3)):
        T.put(box(x, y + v, x + 1, y + v), 'nl_tulipyellow', 6.4)
        T.dot(x, y + v + 1, 'nl_punshade', 2.4)


def glints(T, art, p):
    """Level glints of green light: each lives for a while, wider and narrower again, at different times."""
    P = PLAN[art]
    a, b = P['W'] - EDGE + 1, min(P['lawn'], N)
    for i in range(22):
        y = a + int((b - a) * _hash(i, 1, 21))
        x = int(N * _hash(i, 2, 21))
        w = at_pose({0: 0, 2: 3, 6: 4, 10: 6, 16: 4, 21: 3, 25: 0}, (p + int(BEATS * _hash(i, 3, 21))) % BEATS)
        if w:
            T.put(box(x - w // 2, y, x - w // 2 + w - 1, y) & T.isa('nl_canal', 'nl_punshade'), 'nl_punshade', 3.0 + .5 * (i % 3 == 0))


# ---- people. Letters: h hair, H lit hair, s skin, n nose, m mouth, e eye
def ink(skin, hair, ramp='nl_skin', locks='nl_hair', **more):
    return dict(h=(locks, hair), H=(locks, hair + 1.3), s=(ramp, skin), n=(ramp, skin + .7), m=(ramp, skin - .9), e=('nl_hair', 0), **more)


PUNTER = ['.hhhh..',
          'hhHHhh.',
          'hhhhss.',
          'hhsses.',
          'hhssssn',
          '.hsmms.',
          '..ssss.']
GREY = ['..hhh..',
        '.hHHhh.',
        'hhhhss.',
        'hhsses.',
        'hhssssn',
        'h.smms.',
        '..ssss.']
POST = ['.cccc.',
        'ccccCC',
        'hhses.',
        'hssssn',
        '.smms.',
        '.ssss.']
BONE = {'big': 4.1, 'small': 3.3}
ARMS = {}                                                                     # the length of every arm drawn, from shoulder to hand


def arm(T, who, a, c, side, cloth, skin, dim=0.0, bone='big', wide=0.0):
    """An arm of two bones of one length: a sleeve to the wrist and a hand of its own shape, wider than the wrist. skin: (ramp, step)."""
    e = elbow(a, c, BONE[bone], side)
    ARMS.setdefault(who, set()).add(round(float(np.hypot(e[0] - a[0], e[1] - a[1]) + np.hypot(c[0] - e[0], c[1] - e[1])), 1))
    upper = along(a, e, (.85 if bone == 'big' else .8) + wide)
    near = max(np.hypot(c[0] - e[0], c[1] - e[1]), .1)
    wrist = (c[0] - .4 * (c[0] - e[0]) / near, c[1] - .4 * (c[1] - e[1]) / near)
    fore = along(e, wrist, .75 + wide)
    fold = shifted(upper | fore, 0, 1) & ~(upper | fore) & T.isa(cloth[0]) & (dim == 0)      # the shade under a sleeve parts it from the shirt
    T.lift(fold, -1.6)
    T.put(fore, cloth[0], cloth[1] - .4 - dim)
    T.put(upper, cloth[0], cloth[1] - dim)
    fist(T, c, skin, dim)
    return e


def fist(T, c, skin, dim=0.0):
    x, y = int(np.floor(c[0])), int(np.floor(c[1]))
    T.put(box(x, y, x + 1, y + 1), skin[0], skin[1] + .5 - dim)


def torso(T, x, y, foot, cloth, half=3):
    """Shoulders and chest from row y down; x: the middle column."""
    on = box(x - half, y, x + half, foot) & ~((YY == y) & (np.abs(XX - x) == half))
    T.put(on, cloth[0], cloth[1])
    T.put(on & (YY == y), cloth[0], cloth[1] + 1.0)
    T.put(on & (XX == x + half), cloth[0], cloth[1] - 1.0)
    return on


def head(T, rows, x, foot, who, flip=False):
    """A head seven wide whose chin stands on row `foot`; x: the middle column of the body under it. Drawn looking right."""
    T.sprite(rows, x - (3 if flip else 2), foot, who, flip)


SK = dict(punter=('nl_skindeep', 5.4), guest=('nl_skinrose', 5.4), post=('nl_skin', 5.4))
RED, SKY, LILAC = ('nl_vermilion', 2.8), ('nl_paint_blue', 3.4), ('nl_cloth_plum', 4.2)


def letter(T, x, y):
    """A letter: a pale envelope, three pixels by two."""
    T.put(box(x, y, x + 2, y + 1), 'nl_paint_cream', 8.4)
    T.dot(x + 1, y + 1, 'nl_paint_cream', 6.0)


# ---- the boat, drawn with its stern at column AT and then moved
AT, LONG = 15, 46
POLE = 36.0                                                                   # length of the pole, wet end included
HOLD = {'plant': (1.5, 57.0, 13.0), 'push': (-3.0, 48.0, 13.0), 'trail': (-8.0, 37.0, 8.0)}         # where it enters the water (columns from the stern), its slope in degrees, how much of it is under water


def pole(how, W):
    """The two ends of the dry part and a way to find the point `d` pixels up from the water."""
    x, turn, wet = HOLD[how]
    u = np.array([np.cos(np.radians(turn)), -np.sin(np.radians(turn))])
    foot = np.array([AT + x, W - .5])
    return foot, foot + u * (POLE - wet), u


def hull(B, W):
    """A Giethoorn punt from the side: long, low and flat, pointed and a little raised at both ends."""
    s = (XX + .5 - AT) / LONG
    lift_ = np.round(3.2 * np.clip((s - .72) / .28, 0, 1) ** 1.7 + 1.6 * np.clip((.16 - s) / .16, 0, 1) ** 1.5)
    top = W - 5 - lift_
    foot = W - 1 - np.round(4.0 * np.clip((s - .84) / .16, 0, 1) ** 1.2 + 2.4 * np.clip((.08 - s) / .08, 0, 1))
    side = (YY >= top) & (YY <= foot) & (s >= 0) & (s <= 1)
    B.put(side, 'nl_varnish', whole(3.4 - .45 * (YY - top - 1), 2))
    B.put(side & (YY == top), 'nl_varnish', 6.4)
    B.put(side & (YY == foot) & (YY > top), 'nl_varnish', .8)


def boat(p, W):
    B = Tones()
    # the passenger, on the front bench
    x, y = AT + 33, W - 10
    skin = SK['guest']
    how = at_pose(GUEST, p)
    back = how in ('look', 'reach', 'take')
    turned = how in ('reach', 'take')
    f = -1 if turned else 1
    far = {'sit': (x + 5.0, y + 3.4), 'look': (x + 5.0, y + 3.4), 'reach': (x + 3.0, y + 4.8), 'take': (x + 3.0, y + 4.8), 'have': (x + 5.6, y + 3.8)}[how]
    arm(B, 'passenger', (x + 1.6 * f + .5, y + 1.6), far, f, SKY, skin, 1.4)
    torso(B, x, y, W - 4, SKY)
    head(B, GREY, x, y - 1, ink(skin[1], 5.6, skin[0]), back)
    # the punter, standing at the stern
    u, v = AT + 6, W - 16
    deep = SK['punter']
    B.put(box(u - 3, v + 7, u - 1, W - 4) | box(u + 1, v + 7, u + 3, W - 4), 'nl_denim', 2.6)
    B.put(box(u - 3, v + 6, u + 3, v + 7), 'nl_denim', 2.8)
    hull(B, W)
    foot, tip, d = pole(at_pose(POLING, p), W)
    hands = [foot + d * q for q in GRIP[at_pose(POLING, p)]]
    arm(B, 'punter', (u + .5, v + 1.6), hands[1], 1, RED, deep, 1.2)
    torso(B, u, v, v + 5, RED)
    head(B, PUNTER, u, v - 1, ink(deep[1], 1.8, deep[0]), False)
    B.put(along(foot, tip, .55) & (YY < W), 'nl_elmbark', 5.4)
    fist(B, hands[1], deep, 0)
    arm(B, 'punter', (u - .6, v + 1.6), hands[0], 1, (RED[0], RED[1] + 1.1), deep)
    # and the near arm of the passenger, over the gunwale
    if turned:
        c = (x - 7.6, y - 1.2)
        arm(B, 'passenger', (x - 1.4, y + 1.6), c, -1, (SKY[0], SKY[1] + .6), skin, wide=.25)
        if how == 'take':
            letter(B, int(c[0]) - 1, int(c[1]) - 2)
    else:
        c = (x + 4.4, y + 3.4) if how == 'have' else (x + 3.4, y + 3.6)
        if how == 'have':
            letter(B, int(c[0]), int(c[1]) - 2)
        arm(B, 'passenger', (x - .6, y + 1.6), c, 1, (SKY[0], SKY[1] + .6), skin)
    return B


def mirrored(T, x, W):
    """What the water keeps of boat, red shirt and blue one: short level strokes in dark tones, three pixels and longer, that thin out downward."""
    wet = T.isa('nl_canal', 'nl_punshade') & (YY >= W)
    for name, step, strokes in (('nl_varnish', 1.0, ((6, 15, 1), (19, 25, 1), (33, 38, 1), (11, 19, 2), (24, 28, 2))), ('nl_clinker', 1.6, ((3, 7, 3), (5, 9, 5))), ('nl_paint_blue', 1.6, ((30, 35, 3), (32, 36, 5)))):
        for a, b, d in strokes:
            T.put(wet & box(x + a, W + d, x + b, W + d), name, step)


# ---- the postal worker
def worker(T, art, p):
    x = at_pose(WALK, p)
    if x is None:
        return
    W = PLAN[art]['W']
    y = W - PATH - hop(x) - climb(x)                                          # the row of the soles
    how = at_pose(POSTS, p)
    skin = SK['post']
    bow = 3 if how == 'bow' else 0
    s = y - 8 + (1 if bow else 0)                                             # the shoulders' row
    c = x + bow
    trousers = ('nl_denim', 3.4)
    if how == 'walk':
        a, b = ((-2, 1), (-1, 0))[p % 2]
        T.put(box(x + a, y - 3, x + a + 1, y) | box(x + b + 1, y - 3, x + b + 2, y - (p % 2 == 0)), *trousers)
    else:
        T.put(box(x - 2, y - 3, x - 1, y) | box(x + 1, y - 3, x + 2, y), *trousers)
    T.put(box(x - 2, y - 4, x + 2, y - 3), *trousers)
    swing = p % 2 == 0
    hand = {'walk': (x + 3.6, s + 3.4) if p in HELD else (x + 3.4, s + 4.6) if swing else (x - .6, s + 5.6), 'bow': (c + 4.6, s + 5.0), 'stand': (x + 2.6, s + 5.4)}[how]
    other = (x + 3.4, s + 5.4) if bow else (x - 1.6, s + 5.4) if swing else (x + 3.2, s + 4.8) if p in HELD or how == 'stand' else (x + 5.0, s + 5.2)
    arm(T, 'postal worker', (c + 1.6, s + 1.4), other, 1, LILAC, skin, 1.4, 'small')
    on = box(c - 2, s, c + 2, s + 4) | (box(x - 1, s + 1, x + 2, s + 3) if bow else box(x - 2, s, x + 2, s))
    T.put(on, *LILAC)
    T.put(on & (YY == s), LILAC[0], LILAC[1] + 1.0)
    # the bag, hanging from the near shoulder: a strap, round corners, a flap with a dark edge
    u, v = (x - 5, s + 2) if bow else (x - 5, s + 4)
    T.put(box(u, v, u + 3, v + 3) & ~((np.abs(XX - u - 1.5) > 1) & (YY == v + 3)), 'nl_dog', 4.2)
    T.put(box(u, v + 1, u + 3, v + 1), 'nl_dog', 2.4)
    T.put(along((c - 1.5, s + .5), (u + 3.5, v + .5), .55), 'nl_dog', 2.8)
    T.sprite(POST, c - 2, s - 1, ink(skin[1], 1.6, skin[0], c=('nl_cloth_teal', 3.0), C=('nl_cloth_teal', 2.0)))
    if p in HELD:
        letter(T, int(hand[0]) + 1, int(hand[1]) - 1)
    arm(T, 'postal worker', (c + .4, s + 1.4), hand, 1, (LILAC[0], LILAC[1] + .8), skin, 0, 'small')


# ---- the ducks, looking left: b brown, d dark brown, l light brown, o bill, e eye, y down, k dark down
HEN = ['.dd.....',
       'obed...d',
       '.bbbddbd',
       '..bdbbb.',
       '...bbb..']
SMALL = ['.yy.',
         'oyyk']
DUCK = dict(b=('nl_dog', 4.4), d=('nl_dog', 3.0), l=('nl_dog', 7.0), o=('nl_amber', 5.4), e=('nl_hair', 0), y=('nl_tulipyellow', 5.4), k=('nl_dog', 3.6))


def ducks(T, art, p):
    W = PLAN[art]['W']
    for way, rows, turned in FLOCK:
        way = way + [(r, way[-1][1] + dx, way[-1][2]) for r, dx in LINE if r > way[-1][0]]
        q = (p - T0) % BEATS
        if q > way[-1][0]:
            continue
        ts = [w[0] for w in way]
        x, y = (int(round(np.interp(q, ts, [w[j] for w in way]))) for j in (1, 2))
        n = len(rows[0])
        T.put(box(x + 1, W + y + 1, x + n, W + y + 1) & T.isa('nl_canal', 'nl_punshade', 'nl_varnish', 'nl_clinker', 'nl_paint_blue') & (YY >= W + 1), 'nl_punshade', 3.4)          # a small wake
        T.sprite(rows, x, W + y, DUCK, q in turned)


# ---- the tale, by pose
DITCH = (36, 46)
HIGH = ([-4, 0, 4, 7, 10, 51, 54, 57, 60, 63, 67], [14, 11, 8, 4, 0, 0, 3, 7, 10, 13, 15])
SAIL = [-46, -40, -34, -28, -23, -18, -14, -11, -8, -5, -3, -1, 1, 3, 4, 5, 6, 7, 8, 10, 12, 14, 17, 20, 23, 25, 27, 30, 33, 40, 49, 58]
POLING = {0: 'trail', 5: 'plant', 7: 'push', 9: 'trail', 20: 'plant', 22: 'push', 24: 'trail'}
GRIP = {'plant': (12.0, 18.5), 'push': (13.0, 19.5), 'trail': (17.0, 23.5)}
GUEST = {0: 'sit', 11: 'look', 14: 'reach', 16: 'take', 18: 'have'}
WALK = {0: None, 4: -1, 5: 2, 6: 5, 7: 8, 8: 11, 9: 13, 10: 15, 11: 17, 12: 20, 13: 22, 14: 23, 18: 26, 19: 29, 20: 32, 21: 36, 22: 39, 23: 42, 24: 45, 25: 48, 26: 51, 27: 54, 28: 57, 29: 60, 30: 63, 31: 67}
POSTS = {0: 'walk', 14: 'bow', 17: 'stand', 18: 'walk'}
HELD = range(0, 16)
T0 = 4                                                                        # the way of each: (poses after T0, left column, rows under the waterline), and when it looks to the right
LINE = [(20, 0), (22, -4), (24, -12), (26, -24), (28, -37), (30, -51), (32, -65)]      # together again: columns gone since pose 20
FLOCK = [([(0, 61, 1), (3, 51, 1), (5, 47, 1), (6, 43, 3), (7, 39, 4), (8, 35, 5), (10, 31, 4), (14, 30, 4)], SMALL, (10, 11, 12)),
         ([(0, 66, 1), (3, 57, 1), (5, 53, 1), (6, 53, 2), (7, 51, 4), (8, 50, 5), (10, 48, 5), (14, 35, 5)], HEN, (7, 8)),
         ([(0, 74, 1), (3, 66, 1), (5, 63, 1), (6, 63, 3), (7, 63, 4), (8, 61, 5), (10, 59, 5), (14, 45, 4)], SMALL, (6, 7)),
         ([(0, 80, 1), (3, 72, 1), (5, 68, 1), (7, 60, 1), (9, 58, 2), (11, 60, 1), (13, 57, 2), (14, 51, 4)], SMALL, (10, 11)),
         ([(0, 86, 1), (5, 74, 1), (10, 66, 2), (13, 64, 3), (17, 58, 4)], SMALL, ())]
START = 15                                                                    # frame 0 shows this pose: the letter changes hands


def still(art):
    if art not in _STILL:
        T = Tones()
        backdrop(T, art)
        farmhouse(T, art)
        bank(T, art)
        water(T, art)
        footbridge(T, art)
        highbridges(T, art)
        _STILL[art] = T
    return _STILL[art].copy()


_STILL = {}


def scene(p, art):
    p = (p + START) % BEATS
    T = still(art)
    W = PLAN[art]['W']
    glints(T, art, p)
    worker(T, art, p)
    mirrored(T, SAIL[p], W)
    stack(T, boat(p, W), SAIL[p] - AT)
    ducks(T, art, p)
    nearbank(T, art)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'giethoorn punt')


if __name__ == '__main__':
    skies = {'green shade': [(y, pk.shade('nl_punshade', s)) for y, s in PLAN[False]['sky'] if y < 28]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
