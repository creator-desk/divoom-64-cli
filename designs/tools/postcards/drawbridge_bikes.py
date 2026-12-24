"""drawbridge-bikes: a white wooden drawbridge stands wide open, dozens of cyclists wait before it, and what they wait for is one very small rowing boat; the Netherlands, for 30 April 2029, on a 64x64 LED panel.

The picture. Late afternoon, a big blue sky with one giant cloud, a low green far bank, slate-blue water. The eye stands on the near bank, a little above the heads. In front, whole and from the side, two bicycles: a city bicycle whose rider carries a cello in its case on the back, and a cargo bike with a crate of two puppies in the box and an older rider with grey hair. Behind them the others go back into depth, as coats, heads and two handlebars, to the hinge of the bridge; a child stands beside the crate. Beyond them the boat crosses the water, in no hurry.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The boat has come through under the raised deck and goes to the left. All heads follow it. In the middle of the water the rower lifts the oars clear, turns the face to the crowd and lets the boat run; a puppy has its paws on the edge of the crate to see better. The oars dip again. The boat is well past, and the deck starts down: every head turns to the bridge. The boat leaves on the left and the water is empty; but the deck stops half way and goes up again, and a moment later the next small boat puts its bow into the picture on the right.

How the loop closes. In view. There is never more than one boat on the water. The next one is at the first one's place when the loop is round; the deck stands at its steepest, the oars are at the same stroke, and the heads follow the boat once more. The boats are all hired out at one place, so they look alike.

The face. The same crowd at the same place, a lower eye, and the bridge farther off at the right edge, so that clock and date stand in the dark pair on plain blue. Nothing changes at columns 10-54 above row 28. The bridge is turned a little more to us there and opens less far, 54 degrees and down to 42, and of the balance only the near arm, its rod and its weight are drawn: so posts, arm and deck stand clear of each other, fewer lines cross the boat behind them, and the deck stays inside the panel.

How the bridge is drawn. In metres: the deck turns about a hinge at the foot of the posts, the balance about a pivot right above it, and a rod joins the two at the same distance from both, so that deck and balance keep one angle at every moment. Hinge, pivot and rod are then turned into columns and rows for both sides of the bridge.

Facts, each from a page or document that was read. Wikipedia in Dutch on the ophaalbrug: the deck hangs on the lower hinge, above it stands a portal that carries the turning balance, a weight hangs at its one end and the tip of the deck at the other, and deck and balance turn in parallel; the weight is sometimes split in two, one on each arm, as here. The journal Bruggen of the Nederlandse Bruggenstichting, on unusual drawbridges: opening angles of 84 and 75 degrees, and in the past a balance with short front arms whose rod took hold just past the middle of the deck, which is the kind drawn here. The province of Flevoland's table of bridges and locks: openings of 4.7 to 11 m. The manufacturer Bakfiets.nl on its long cargo bike: 253 cm. The dealer Thomann on two cello cases: 135 and 138.5 cm high, 51 and 53.5 cm wide. Wikipedia on dinghies: ships' boats of 3.7 to 4.9 m; on oars: under 2 m for small dinghies, 2.5 to 3 m for racing.

Sizes. The front row stands at 12 px to the metre: a wheel is 9 px, 0.75 m; 13 px between the axles, 1.08 m; the city bicycle is 22 px long, 1.83 m; the cargo bike 31 px, 2.6 m; the cello case 15 px, 1.25 m; a rider 21 px, 1.75 m. The bridge stands farther off, at 3.0 px to the metre in the art version and 1.95 on the face: the deck 8 m, 24 and 16 px; the posts 6.4 m, 19 and 12 px. In the art version it opens to 64 degrees and comes down to 49. The boat is 17 px long.

Where it departs from them. Heads are about twice life, or no face could be read, and the puppies' heads about three times. The boat would be 5.7 m at the scale of the bridge in the art version and 8.7 m on the face: a quarter larger, and nearly twice as large, as a boat of 4.5 m, and the rower in it twice, or nobody would see who rows. The bridge opens less far than a real one, so that the slant shows. It moves in seconds, faster than a real one. The water is broader than the bridge is long: the bridge spans the mouth of a side canal at the right, and its landing on the other side lies outside the picture. No handrail is drawn on the raised deck: at this scale it closes the gap between deck and post. The height of the posts is an estimate; no page that was read gives one. No single bridge is meant.

New for the series here: `bridge` (from metres, for any angle), `boat` with a rower in five poses, `crowd` with `gaze` (each head follows a moving thing, turned away from us while it passes behind; the puppies keep their profile), `citybike`, `pup`, and the sky pair of nl_bigsky and nl_onecloud on a built face.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'drawbridge-bikes'
FRAMES, SPEED = 48, 200
META = {"title": "Bridge Open", "category": "creative",
        "description": "Late afternoon in the Netherlands, and a white wooden drawbridge stands wide open. Dozens of cyclists wait with one foot on the ground, one with a cello, one with a crate of puppies, and every head follows the reason: one very small rowing boat, in no hurry at all. At last it is past and the deck starts down. Then the next one comes. "
                       "#netherlands #cycling #pixelart"}
# the series' text pair for this light
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
    # ---- new in this series
    'nl_hardstone': pk.make_ramp(['#222A3E', '#465068', '#727E8E', '#A4AEB0', '#D6D8CC', '#FAF6E6']),
    'nl_tangerine': pk.make_ramp(['#4A1024', '#98300E', '#DA560A', '#FF8214', '#FFB65C', '#FFEAC8']),
    'nl_amber': pk.make_ramp(['#5A240E', '#AA5606', '#EE940A', '#FFC024', '#FFDE7E', '#FFF7D8']),
    'nl_vermilion': pk.make_ramp(['#460C2C', '#9A2432', '#E64A30', '#FF7A58', '#FFB69C', '#FFE8DC']),
    'nl_elmgreen': pk.make_ramp(['#0E2C2E', '#275838', '#568A38', '#96BE48', '#CEE286', '#F6FAD4']),
    'nl_nightblue': pk.make_ramp(['#0A1028', '#162650', '#28467E', '#4C76AE', '#96B4D2', '#E6EEF0']),
    'nl_hullwhite': pk.make_ramp(['#3E4468', '#707898', '#A6ACB8', '#D8D6CC', '#F6F0DE', '#FFFDF2']),
    'nl_skinrose': pk.make_ramp(['#361A30', '#70403E', '#AC6C5E', '#DC9E8A', '#F8CDB8', '#FFF0E2']),
    'nl_skindeep': pk.make_ramp(['#1C0E22', '#42222E', '#6E3E38', '#A0654E', '#D29C7A', '#F8DABC']),
    'nl_bigsky': pk.make_ramp(['#1A3E86', '#3266B4', '#5890D0', '#8EBAE2', '#C6DCEA', '#F4F4EC']),
    'nl_tulipyellow': pk.make_ramp(['#4A3A12', '#947214', '#E0B41A', '#FFDC38', '#FFEE92', '#FFFBE0']),
    'nl_punshade': pk.make_ramp(['#0A2226', '#18443A', '#3A6E46', '#74A05C', '#BCD086', '#F4F6CC']),
    'nl_gatesteel': pk.make_ramp(['#1C2638', '#3C4C62', '#66788A', '#98A6AE', '#CCD2CE', '#F6F4E8']),
    'nl_clinker': pk.make_ramp(['#301A2C', '#643A3A', '#9A5E4C', '#C48C6E', '#E6C0A0', '#FCEEDA']),
    'nl_diketurf': pk.make_ramp(['#1A2E30', '#385242', '#667C50', '#9CA66E', '#D2CE9E', '#F6F0D6']),
    'nl_slatewater': pk.make_ramp(['#101C36', '#24405E', '#466C88', '#7C9CAE', '#BCCED2', '#F2F6EE']),
    'nl_blackiron': pk.make_ramp(['#0C0A14', '#221C24', '#40363A', '#6E5E58', '#AE9884', '#F0DEC2']),
    'nl_rosebloom': pk.make_ramp(['#3A0C2A', '#7C1C44', '#C23E62', '#EC7C8E', '#FCBABA', '#FFEEE6']),
    'nl_onecloud': pk.make_ramp(['#56628E', '#8A90AE', '#BCB8C0', '#E8D8C4', '#FFF0D0', '#FFFCEE']),
    'nl_bridgewhite': pk.make_ramp(['#465278', '#7A84A2', '#B0B2B8', '#E2D6C2', '#FEF0D4', '#FFFCF0']),
    # ---- carried over through Mississippi's opener from earlier series, colours unchanged
    'nl_haywood': pk.make_ramp(['#241C2E', '#483A46', '#766260', '#A28C7C', '#CEB89A', '#F6E4C0']),
    'nl_varnish': pk.make_ramp(['#2E1626', '#6A3226', '#AE622C', '#DC9640', '#F6CC7C', '#FFF2CC']),
    'nl_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'nl_dog': pk.make_ramp(['#22142A', '#4E2E30', '#885436', '#BC8656', '#E8C89C', '#FFF8E6']),
    'nl_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'nl_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'nl_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'nl_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'nl_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'nl_marshstraw': pk.make_ramp(['#382C34', '#685442', '#9C8252', '#C8AC70', '#E6D09C', '#FAF0D0']),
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


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


def along(a, b, r):
    """The pixels within r of the line from a to b."""
    ax, ay = a
    dx, dy = b[0] - ax, b[1] - ay
    t = np.clip(((XX + .5 - ax) * dx + (YY + .5 - ay) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
    return np.hypot(XX + .5 - ax - t * dx, YY + .5 - ay - t * dy) <= r


def elbow(a, b, bone, side=1):
    """The joint of a limb of two equal bones between its two ends; the build stops when the end is out of reach."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    far = max(np.hypot(dx, dy), .1)
    assert far <= 2 * bone + .05, ('out of reach', a, b, round(float(far), 1))
    out = side * np.sqrt(max(bone ** 2 - far ** 2 / 4, 0)) / far
    return (a[0] + b[0]) / 2 - dy * out, (a[1] + b[1]) / 2 + dx * out


# ---- the plan of each version. hy: the horizon; bank: the near bank's edge; W: the boat's waterline; the bridge: scale in px to the metre, the foot of the near post, the angle of the road to the picture
PLAN = {True: dict(hy=26, bank=40, W=37, s=3.0, slim=0, foot=(46.5, 41.0), yaw=16, sky=[(0, 3.4), (12, 4.2), (26, 5.8)]),
        False: dict(hy=33, bank=42, W=38, s=1.95, slim=.25, foot=(53.5, 44.8), yaw=30, sky=[(0, 4.4), (12, 4.6), (25, 4.9), (33, 5.8)])}

# ---- the sky with its one cloud: (middle, row of the middle, half width, half height)
CLOUD = {True: [(2, 16, 10, 10), (14, 12, 10, 10), (25, 17, 7, 6), (32, 20, 5, 3), (-4, 15, 8, 9), (9, 19, 15, 5)],
         False: [(-3, 23, 9, 12), (6, 30, 9, 5), (18, 31, 9, 3), (30, 32, 9, 2.4)]}


def sky(T, art):
    P = PLAN[art]
    T.put(YY < P['hy'], 'nl_bigsky', whole(np.interp(YY, *zip(*P['sky'])), 4))
    base = P['hy'] - 4
    S = np.full((N, N), -1.0)
    for i, (cx, cy, w, h) in enumerate(CLOUD[art]):
        x, y = XX + .5 - cx, YY + .5 - cy
        a = np.arctan2(y, x)
        r = np.hypot(x / w, y / h) / (1 + .05 * np.sin(5 * a + i) + .04 * np.sin(9 * a + 2 * i))
        lit = 8.2 - 2.6 * np.clip((x / w + 1.5 * y / h + .2) / 1.6, 0, 1.4)       # the low sun stands to the left
        S = np.where(r < 1, np.maximum(lit, np.where(S < 0, 0, S - .7)), S)
    t = np.clip((YY - base + 7) / 5, 0, 1)                                     # the flat base lies in one even shade
    S = np.where(S >= 0, S * (1 - t) + t * np.interp(YY, [base - 5, base], [6.4, 3.4]), S)
    T.put((S >= 0) & (YY <= base), 'nl_onecloud', whole(S, 1))


def country(T, art):
    """The far bank: a low green line, a few trees and roofs in haze; the canal; the near bank with its clinker road."""
    P = PLAN[art]
    hy, bank = P['hy'], P['bank']
    T.put((YY >= hy) & (YY < bank), 'nl_slatewater', whole(np.interp(YY, [hy, hy + 3, bank], [5.0, 4.2, 3.4]), 2))
    tops = 1.0 + .9 * np.sin(XX / 4.1 + 1) + .8 * np.sin(XX / 1.9)
    T.put((YY < hy) & (YY >= hy - np.clip(np.round(tops), 1, 3)), 'nl_punshade', whole(3.4 + .8 * (vn(XX, YY, 2.0, 3) > .6), 2))
    T.put(box(0, hy, 63, hy), 'nl_diketurf', 5.0)
    T.put(box(0, hy + 1, 63, hy + 1), 'nl_slatewater', 3.0)
    x0 = P['foot'][0] + 1
    edge = bank + np.maximum(0, np.round((XX - x0) * .45))                     # past the hinge the bank turns toward us, and the water with it
    T.put(YY >= bank, 'nl_slatewater', 3.2)
    T.put(YY >= edge, 'nl_clinker', 1.6)
    T.put((YY >= edge) & (YY < edge + 1), 'nl_hardstone', 5.6)
    T.put((YY >= edge - 2) & (YY < edge) & (XX > x0), 'nl_hardstone', 2.4)


def ripples(T, art, p):
    P = PLAN[art]
    for i in range(11):
        y = P['hy'] + 3 + i * 3 % (P['bank'] - P['hy'] - 3)
        x = (i * 23 + 7 + (p + 3 * i) // 8 % 4 * 1) % 70 - 3
        T.put(box(x, y, x + 3 + i % 3, y) & T.isa('nl_slatewater'), 'nl_slatewater', 5.0)


# ---- the bridge, worked out in metres: u along the road, w across it, z up. The deck turns about the hinge at the foot of the posts, the balance about a pivot right above it; a rod joins them, so that all four sides stay parallel
DECK, ROD, POST, TAIL, WIDE = 8.0, 5.4, 6.4, 3.9, 3.6


def bridge(T, art, deg):
    P = PLAN[art]
    thin = P['slim']
    s, yaw, a = P['s'], np.radians(P['yaw']), np.radians(deg if art else 54 + (deg - OPEN) * .8)

    def at(u, w, z):
        return P['foot'][0] + s * (u * np.cos(yaw) - w * np.sin(yaw)), P['foot'][1] - s * (z + .16 * (u * np.sin(yaw) + w * np.cos(yaw)))

    def turn(r, w, z):
        return at(r * np.cos(a), w, z + r * np.sin(a))
    white, steel = 'nl_bridgewhite', 'nl_gatesteel'
    # far frame, deck, near frame
    for w in (WIDE, 0):
        dim = 2.6 if w else 0
        if not w:
            T.put(poly([turn(0, 0, 0), turn(DECK, 0, 0), turn(DECK, WIDE, 0), turn(0, WIDE, 0)]), 'nl_haywood', whole(5.4 + .8 * (np.mod((P['foot'][1] - YY) / s / np.sin(a), 1.6) < .8), 2))
            T.put(along(at(0, 0, POST - .3), at(0, WIDE, POST - .3), .6), white, 5.6)
            T.put(along(turn(0, 0, 0), turn(DECK, 0, 0), .6), white, 7.6)
        if art or not w:                                                       # far off, on the face, only the near arm and rod are drawn
            x, y = turn(ROD, w, POST)                                          # the rod, upright at every angle
            T.put(box(x // 1, y // 1, x // 1, turn(ROD, w, 0)[1] - .5), steel, 3.4)
        T.put(along(at(0, w, -.6), at(0, w, POST), .95 - thin) if art else box(at(0, w, 0)[0] // 1, at(0, w, POST)[1] // 1, at(0, w, 0)[0] // 1, 46), white, 7.0 - dim)    # the post
        if art or not w:
            T.put(along(turn(-TAIL, w, POST), turn(ROD, w, POST), .8 - thin), white, 8.0 - dim)
            x, y = (int(round(v)) for v in turn(-TAIL, w, POST))               # the weight: a plain block, lit from the left
            T.put(box(x - 2, y - 2, x + art, y + 1 + art), steel, 4.4 - dim / 2)
            T.put(box(x - 2, y - 2, x - 2, y + 1 + art), steel, 6.6 - dim / 2)


# ---- the crowd. All face right, toward the bridge; a head can also turn away from us to the water, or look back to the left
def ink(skin, hair, ramp='nl_skin', locks='nl_hair', **more):
    return dict(h=(locks, hair), H=(locks, hair + 1.2), s=(ramp, skin), n=(ramp, skin + .7), m=(ramp, skin - .9), e=('nl_hair', 0), **more)


CURLS = {'R': ['.hhhh..', 'hhHHhh.', 'hhhhss.', 'hhsses.', 'hhssssn', '.hsmms.', '..ssss.'],
         'B': ['..hhhh.', '.hhHHhh', '.hhhhhh', '.hhhhhh', '.hhhhhh', '..hhhh.', '..ssss.']}
GREY = {'R': ['..hhh..', '.hHHhh.', 'hhhhss.', 'hhsses.', 'hhssssn', 'h.smms.', '..ssss.'],
        'B': ['...hhh.', '..hHHhh', '..hhhhh', '.shhhhs', '..hhhhs', '..shhs.', '..ssss.']}
MID = {'R': ['.hhhh.', 'hhHHhh', 'hhsses', 'hssssn', '.ssmm.', '.ssss.'],
       'B': ['.hhhh.', 'hhHHhh', 'hhhhhh', 'hhhhhh', '.hhhh.', '.ssss.']}
TAILED = {'R': ['..hhhh.', 'hhhHHhh', 'h.hsses', 'h.ssssn', '..ssmm.', '..ssss.'],
          'B': ['..hhhh.', '.hhHHhh', '.hhhhhh', '.hhhhhh', '..hhhh.', '..shhs.']}
KID = {'R': ['.hhhh.', 'hhHHhh', 'hhsses', '.ssssn', '.ssmm.', '..sss.'],
       'B': ['.hhhh.', 'hhHHhh', 'hhhhhh', 'shhhhs', '.hhhh.', '..ss..']}
SMALL = {'R': ['.hhh', 'hhhh', 'hhes', '.sss'], 'B': ['.hhh', 'hhhh', 'hhhh', '.sss']}


def head(T, rows, x, foot, who, way):
    """x: the middle column. way: R right, L left, B turned away."""
    r = rows['B' if way == 'B' else 'R']
    n = len(r[0])
    T.sprite(r, x - n // 2, foot, who, way == 'L')


ARMS = {}
BONE = 3.7


def arm(T, who, a, c, side, cloth, skin, dim=0.0):
    """An arm of two bones of one length: a sleeve to the wrist and a hand wider than the wrist."""
    e = elbow(a, c, BONE, side)
    ARMS.setdefault(who, set()).add(round(float(np.hypot(e[0] - a[0], e[1] - a[1]) + np.hypot(c[0] - e[0], c[1] - e[1])), 1))
    on = along(a, e, .8) | along(e, c, .7)
    fold = shifted(on, 0, 1) & ~on & T.isa(cloth[0]) & (dim == 0)
    T.lift(fold, -1.4)
    T.put(on, cloth[0], cloth[1] - dim)
    x, y = int(np.floor(c[0])), int(np.floor(c[1]))
    T.put(box(x, y, x + 1, y + 1), skin[0], skin[1] + .4 - dim)
    return e


FOOT = 63                                                                     # the ground's row under the front wheels


def wheel(T, x, r, dim=0.0):
    y = FOOT + 1 - r
    d = np.hypot(XX + .5 - x, YY + .5 - y)
    T.put((d <= r) & (d > r - 1.1), 'nl_blackiron', 1.2 + dim)
    T.put(d < .75, 'nl_hardstone', 6)


def citybike(T, x, paint):
    """A Dutch city bicycle: x its rear axle, 13 px between the axles, a low frame, a raised bar."""
    y = FOOT + 1 - 4.5
    f = x + 13
    wheel(T, x, 4.5)
    wheel(T, f, 4.5)
    crank = (x + 5, y + .5)
    for a, b in (((x, y), crank), (crank, (x + 3, y - 5)), (crank, (f - 2, y - 5)), ((f - 2.4, y - 7), (f, y))):
        T.put(along(a, b, .55), *paint)
    T.put(box(x + 1, y - 7, x + 5, y - 6.5), 'nl_blackiron', 1.4)
    T.put(along((f - 2.6, y - 8), (f - 5, y - 8), .5), 'nl_blackiron', 1.4)


def legs(T, hip, foot, pedal, cloth, shoe):
    """One foot flat on the ground, the other on the pedal."""
    knee = elbow(hip, pedal, 4.4, -1)
    T.put(along(hip, knee, 1.1) | along(knee, pedal, .9), cloth[0], cloth[1] - 1.4)
    T.put(box(pedal[0] - 1, pedal[1], pedal[0] + 1, pedal[1]), shoe[0], shoe[1] - 1.5)
    T.put(along(hip, (foot, FOOT - 1), 1.2), *cloth)
    T.put(box(foot - 1, FOOT, foot + 1, FOOT), *shoe)


def body(T, x, y, foot, cloth, half=3):
    on = box(x - half, y, x + half - 1, foot) & ~((YY == y) & ((XX == x - half) | (XX == x + half - 1)))
    T.put(on, *cloth)
    T.put(on & (YY == y), cloth[0], cloth[1] + .8)
    T.put(on & (XX == x - half), cloth[0], cloth[1] + .6)
    return on


CASE = ['...cc...',
        '...cc...',
        '...cc...',
        '...cc...',
        '..cCcc..',
        '.cCcccc.',
        '.cCcccd.',
        '..cCcd..',
        '..cCcd..',
        '.cCcccd.',
        'cCcccccd',
        'cCcccccd',
        'cCcccccd',
        'ccccccdd',
        '.ccccdd.']
PUP = ['..bbb.', '.EEbeb', '.EEbww', '.EbwwN', '.bbbw.']
FUR = [dict(b=('nl_dog', 7.4), E=('nl_dog', 4.2), w=('nl_dog', 9.2), e=('nl_hair', 0), N=('nl_hair', .4)),
       dict(b=('nl_dog', 5.6), E=('nl_dog', 2.6), w=('nl_dog', 9.0), e=('nl_hair', 0), N=('nl_hair', .4))]


def pup(T, x, foot, way, fur):
    T.sprite(PUP, x, foot, FUR[fur], way == 'L')


def gaze(x, cx, p):
    """Where somebody at column x looks when the boat is at column cx."""
    if p >= 15 + (63 - x) // 22:                                              # the deck moves: all look at the bridge, and then at the next boat
        return 'R'
    return 'R' if cx > x + 8 else 'L' if cx < x - 8 else 'B'


# (middle column, chin's row, head, skin, hair, coat)
COATS = [('nl_cloth_plum', 4), ('nl_amber', 5), ('nl_denim', 4.4), ('nl_vermilion', 4.4), ('nl_elmgreen', 4), ('nl_cloth_teal', 4.4), ('nl_rosebloom', 4.6), ('nl_hullwhite', 5.4), ('nl_nightblue', 4.4), ('nl_tulipyellow', 4.6)]
HAIR = [('nl_hair', .3), ('nl_hair', 4.4), ('nl_hair', 1.6), ('nl_cloth_teal', 5.4), ('nl_hair', 7.6), ('nl_marshstraw', 5.4), ('nl_hair', 3.0), ('nl_vermilion', 4.4), ('nl_hair', .6)]      # hair, and two in a cap
SKINS = [('nl_skin', 5.8), ('nl_skindeep', 4.8), ('nl_skinrose', 6.0), ('nl_skindeep', 5.8), ('nl_skin', 5.0)]
# those farther back: (middle column, chin's row, skin, hair, coat); along the road to the hinge they grow smaller
TINY = [(10, 42, 0, 3, 7), (19, 42, 1, 2, 0), (29, 42, 2, 5, 6), (39, 42, 3, 0, 2), (48, 42, 0, 3, 2), (56, 44, 4, 7, 5)]
REAR = [(1, 42, 1, 0, 7), (15, 42, 2, 5, 2), (25, 42, 3, 0, 4), (35, 42, 0, 1, 8), (44, 42, 2, 5, 0), (52, 42, 1, 0, 2), (61, 45, 0, 4, 8)]
# (middle column, chin's row, head, skin, step, hair, coat); under each of the heads farther back lies the gap between two of these
MIDDLE = [(22, 47, MID, 'nl_skinrose', 6.2, ('nl_marshstraw', 5.6), ('nl_vermilion', 4.6)), (29, 47, TAILED, 'nl_skin', 6.0, ('nl_hair', .3), ('nl_denim', 5.6)),
          (45, 47, MID, 'nl_skindeep', 5.4, ('nl_hair', .3), ('nl_elmgreen', 3.0)), (52, 47, MID, 'nl_skinrose', 6.0, ('nl_marshstraw', 5.6), ('nl_cloth_plum', 3.4))]


def crowd(T, p, cx):
    for x, y, who, hat, coat in TINY:
        T.put(box(x - 1, y + 1, x + 1, 52), COATS[coat][0], COATS[coat][1] - 1.2)
        T.put(box(x - 1, y - 2, x + 1, y), *SKINS[who])
        T.put(box(x - 1, y - 2, x + 1, y - 2) | box(x - 1, y - 1, x - 1, y - 1), *HAIR[hat])
    for x, y, who, hat, coat in REAR:
        body(T, x, y + 1, 52, (COATS[coat][0], COATS[coat][1] - 1.2), 3)
        ramp, skin = SKINS[who]
        head(T, SMALL, x, y, ink(skin, HAIR[hat][1], ramp, HAIR[hat][0]), gaze(x, cx, p))
    for x, y, rows, ramp, skin, hair, coat in MIDDLE:
        T.put(box(x - 3, y + 1, x + 3, 54), *coat)                             # level shoulders
        T.put(box(x - 3, y + 1, x + 3, y + 1), coat[0], coat[1] + .8)
        head(T, rows, x, y, ink(skin, hair[1], ramp, hair[0]), gaze(x, cx, p))
    # the brick under them, plain, so that the wheels in front show; a few legs and the shade of the crowd
    T.put(YY >= 54, 'nl_clinker', np.where(YY < 56, 3.0, 4.6))
    for x in (1, 26, 29, 47):
        T.put(box(x, 54, x + 1, 60), 'nl_denim', 2.4)
        T.put(box(x, 61, x + 2, 61), 'nl_blackiron', 2)
    for x, y in ((24, 51), (31, 52)):                                          # two of their handlebars, each with a bell
        T.put(box(x + 2, y + 1, x + 2, 57), 'nl_hardstone', 4.4)
        T.put(box(x, y, x + 3, y), 'nl_blackiron', 1.2)
        T.dot(x + 1, y - 1, 'nl_hardstone', 8)
    # a child beside the crate
    body(T, 61, 54, 59, ('nl_amber', 5.0))
    T.put(box(59, 60, 60, 61) | box(62, 60, 63, 61), 'nl_denim', 2.4)
    head(T, KID, 61, 53, ink(6.4, 3.0, 'nl_skinrose'), gaze(60, cx, p))
    # the rider with the cello
    way = gaze(14, cx, p)
    skin = ('nl_skindeep', 4.8)
    coat = ('nl_tulipyellow', 4.4)
    arm(T, 'cellist far', (15, 51.5), (21.4, 52.4), 1, coat, skin, 1.2)
    citybike(T, 9.5, ('nl_cloth_teal', 5.0))
    legs(T, (13, 56), 15, (17, 61), ('nl_denim', 4.4), ('nl_hullwhite', 7))
    body(T, 14, 49, 55, coat)
    T.sprite(CASE, 3, 55, dict(c=('nl_rosebloom', 3.0), C=('nl_rosebloom', 5.4), d=('nl_rosebloom', 1.8)))
    head(T, CURLS, 14, 48, ink(skin[1], .3, skin[0]), way)
    arm(T, 'cellist', (13.5, 51.5), (20, 53), 1, coat, skin)
    # the cargo bike
    y = FOOT + 1
    wheel(T, 33.5, 4.0)
    wheel(T, 58.0, 3.0)
    paint = ('nl_nightblue', 5.0)
    T.put(along((33.5, y - 4), (46, y - 3), .6) | along((38, y - 3), (36, y - 10), .55) | along((42, y - 3), (43, y - 11), .55) | along((54, y - 6), (58, y - 3), .55), *paint)
    T.put(box(33, y - 11, 37, y - 11), 'nl_blackiron', 1.4)
    T.put(box(41, y - 12, 44, y - 12), 'nl_blackiron', 1.4)
    skin = ('nl_skin', 6.0)
    coat = ('nl_cloth_teal', 3.4)
    arm(T, 'carrier far', (38, 51.5), (43.5, 51), 1, coat, skin, 1.4)
    pup(T, 45, 53, gaze(48, cx, p), 0)                                         # both turn at once, and never their backs
    up = 3 <= p < 15
    pup(T, 51, 52 if up else 53, gaze(48, cx, p), 1)
    T.put(poly([(44, 56), (57, 56), (55, 62), (45, 62)]), 'nl_nightblue', 4.4)
    T.put(box(44, 56, 56, 56), 'nl_nightblue', 6.4)
    T.put(box(44, 54, 56, 54), 'nl_marshstraw', 7.0)                          # the crate: two slats and a gap
    T.put(box(44, 55, 56, 55), 'nl_marshstraw', 4.0)
    if up:
        T.put(box(51, 53, 52, 54) | box(54, 53, 55, 54), 'nl_dog', 9.0)
    legs(T, (36, 55), 38, (39.5, 60), ('nl_haywood', 3.4), ('nl_blackiron', 2))
    body(T, 37, 49, 54, coat)
    head(T, GREY, 37, 48, ink(skin[1], 7.6, skin[0]), gaze(37, cx - (4 if cx < 36 else 0), p))
    arm(T, 'carrier', (36.5, 51.5), (42.5, 52), 1, coat, skin)


# ---- the rowing boat. x: the column of the thwart, W the waterline; it goes to the left and the rower faces right
ROWER = {'catch': dict(lean=1, arm=[(1, -6), (2, -5), (3, -5), (4, -4)], blade=(-6, 1)),
         'pull': dict(lean=0, arm=[(1, -6), (1, -5), (2, -4), (3, -5)], blade=(1, 1)),
         'end': dict(lean=-1, arm=[(0, -6), (-1, -5), (0, -4), (1, -4)], blade=(7, 1)),
         'back': dict(lean=0, arm=[(0, -6), (1, -5), (2, -4), (3, -4)], blade=(0, -1)),
         'rest': dict(lean=0, arm=[(1, -6), (0, -5), (1, -4), (2, -4)], blade=(9, -1))}


def boat(T, x, W, how):
    R = ROWER[how]
    far, near = ('nl_paint_cream', 5.6), ('nl_paint_cream', 8.4)
    hand = R['arm'][-1]
    bx, by = R['blade']
    T.put(along((x + bx + .5, W + by - 4 + .5), (x + 2.5, W - 3.5), .5), *far)
    T.put(box(x - 7, W - 2, x + 7, W - 2) | box(x - 6, W - 1, x + 6, W - 1) | box(x - 5, W, x + 5, W) | box(x - 8, W - 3, x - 7, W - 3), 'nl_varnish', 3.6)
    k = R['lean']
    T.put(box(x - 1 + k, W - 6, x + 1 + k, W - 5) | box(x - 1, W - 4, x + 1, W - 3), 'nl_tangerine', 5.4)
    T.sprite(['.hhh.', 'hhhhh', 'heseh', 'hsssh'] if how == 'rest' else ['.hhh.', 'hhhh.', 'hses.', '.sss.'], x - 2 + k, W - 7, ink(6.0, 3.0))      # at rest the face is turned to us
    T.put(box(x - 8, W - 3, x + 8, W - 3) & ~box(x - 1, W - 3, x + 1, W - 3), 'nl_paint_cream', 7.4)
    for i, (dx, dy) in enumerate(R['arm']):
        T.put(box(x + dx, W + dy, x + dx, W + dy), *(('nl_skin', 6.6) if i == 3 else ('nl_tangerine', 7.0)))
    T.put(along((x + hand[0] + .5, W + hand[1] + .5), (x + 2.5, W - 2.5), .5) | along((x + 2.5, W - 2.5), (x + bx + .5, W + by + .5), .5), *near)
    T.put(box(x + hand[0], W + hand[1], x + hand[0], W + hand[1]), 'nl_skin', 6.6)
    T.put(box(x + bx - 1, W + by, x + bx + 1, W + by), 'nl_paint_cream', 9.0)
    T.put(box(x + 9, W, x + 12, W) & T.isa('nl_slatewater'), 'nl_slatewater', 6.6)


STROKE = ['catch', 'pull', 'end', 'back']
START = 8                                                                     # frame 0 shows this pose
HOW = STROKE * 2 + ['catch', 'pull', 'end'] + ['rest'] * 4 + STROKE * 2 + ['back'] + STROKE * 2
# the boat's column at each pose: slow on the way back of the oars. It has left on the left before the next one, on its way in from pose 25, shows its bow on the right
WAY = [54, 52, 48, 45, 43, 41, 37, 34, 32, 30, 26, 23, 21, 19, 18, 17, 15, 11, 7, 5, 3, -1, -4, -7, -10, 74, 70, 67, 65, 63, 59, 56]
OPEN = 64
ANGLE = {0: OPEN, 15: 63, 16: 61, 17: 58, 18: 55, 19: 52, 20: 50, 21: 49, 24: 50, 25: 52, 26: 55, 27: 58, 28: 61, 29: 63, 30: OPEN}


def scene(p, art):
    p = (p + START) % BEATS
    P = PLAN[art]
    T = Tones()
    sky(T, art)
    country(T, art)
    ripples(T, art, p)
    cx = WAY[p]
    boat(T, cx, P['W'], HOW[p])
    bridge(T, art, at_pose(ANGLE, p))
    crowd(T, p, cx)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'drawbridge')


if __name__ == '__main__':
    skies = {'blue': [(y, pk.shade('nl_bigsky', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
