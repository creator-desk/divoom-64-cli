"""heron-treetops: great blue herons on stick nests high in bare white sycamores over the Cuyahoga, one landing with a branch much too long for the nest, a neighbour who draws it over to its own heap, and a walker on the towpath looking up; Ohio, for 11 March 2029, on a 64x64 LED panel.

The picture. We look out at the height of the nests. White crooked limbs climb out of the picture on both sides, flat dark bundles of sticks lie in their forks, and slim blue-grey herons with pale faces, folded necks and dagger bills stand on them. Behind, the colony goes on in two depths: a few larger trees with bundles of twigs in their forks and herons on them, necks up, drawn in or bills down, and beyond them paler threads of trunks with small nests that fade into the haze. A breath of warm light comes from low on the right. Below lie the wooded far bank, the river, a bank of dead grass and dry reeds, and the towpath, which narrows toward the right behind the wide foot of the near trunk. There, small between the feet of two paler sycamores, somebody in a marigold jacket and a knitted cap stands and looks up.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). A heron glides in with a branch longer than itself. Its mate ducks as the long end sweeps over; the tip catches on the limb, the bird turns its head away and back to bring the branch round, and together they lay it on the nest, where it sticks out on both sides. They stretch their necks and point their bills at the sky. Behind them the neighbour bends down, takes the end and draws the branch over to its own nest in two long pulls. Its heap is full of branches much too long: now one knows from where. The pair look down at an empty rim, the thief looks the other way, and the first bird flies off for another. The walker's head follows from the arrival to the leaving, and out of the pocket one hand goes up to the brow.

How the loop closes. The thief treads the branch down into its heap by one row, where it lies on top as the longest branch of the first frame does. The first bird has left at the right and comes back there with the next one, its mate waiting for it with a drawn-in neck.

The face. The clock and the date stand on plain haze with the dark text pair on `oh_earlyhaze` from step 1.4 down; nothing changes at columns 10-54 above row 28. The bird comes in low, under the date. The art version lifts the nests by nine rows and fills the haze above them with the rest of the colony.

Facts, each from a page that was read. The National Park Service on the herons of the Cuyahoga Valley: four feet tall, a span of nearly seven feet; males return in early February and females two to three weeks later; nest building is best seen from early March to early April; the male gathers a stick and gives it to the female, who adds it to the nest; nests are typically in trees of 30 to 70 feet; the colony at Bath Road had 176 nests in 2003, and the newest one can be seen from the Towpath Trail near Stone Road. The Conservancy for Cuyahoga Valley National Park: the trees at Bath Road are strong sycamores that look out over the river, and every March the nests are counted. Audubon's field guide: 1.0 to 1.4 m long, a span of 1.7 to 2.0 m, a black stripe on a whitish head, nests 20 to 60 feet up and sometimes well above 100. Minnesota Public Radio, on another colony: males still waiting for a mate steal sticks out of a neighbour's nest. A cache page of Geocaching on nesting herons: nests about a metre across, sticks also taken from neighbouring nests. Ohio's public library network, What Tree Is It: sycamores reach 80 to 100 feet and more with trunks of three to eight feet, mottled brown and creamy white, along streams and floodplains.

Sizes. The near birds share one scale of about 14 px to the metre: a standing heron is 17 px with its neck raised, a flying one 20 px from bill to toes, the nest 22 px across the bundle, the branch 23 px, 1.6 m. The walker is 11 px high, both arm bones 2.7 px in every pose.

Where it departs from them. A nest is 1.6 m wide here, more than the metre usually given, so that two birds have room on it. The near wing in flight is 17 px, 1.2 m, a little over half a span. At the birds' own distance the walker would be 24 px; it stands far below and beyond them. The far bank and the path are drawn as seen from the ground, not from above. The whole visit takes ten seconds; in life a bird needs minutes for one stick. That the thief already has a mate, and that a stolen branch is this long, are the picture's own.

New here for the series: `heron` with its necks in `NECK`, `flier` and `settle` with both wings in `WINGS`, `perched`, `limb` for crooked white boughs, `nest`, `branch` with `hold` and `WOOD`, `far_tree` with `far_nest` and `BIRD`, and `back_trees`, for a colony in haze, `walker` with `elbow` and `arm`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'heron-treetops'
FRAMES, SPEED = 48, 200
META = {"title": "Heron Treetops", "category": "nature",
        "description": "Early March haze over the Cuyahoga in Ohio. Great blue herons stand on stick nests high in bare white sycamores. One lands with a branch much too long for the nest, turns it this way and that, and lays it down with its mate. While the two admire each other, the neighbour quietly draws it over to its own heap. A walker on the towpath looks up. "
                       "#greatblueheron #ohio #pixelart"}
# the series' text pair for pale skies
TEXT = ("#0A1844", "#4A0C28")

pk.register_ramps({
    # ---- new in this series
    'oh_cavesand': pk.make_ramp(['#35283C', '#665054', '#987A6A', '#C6A788', '#E8D2AE', '#FFF6E0']),
    'oh_farwood': pk.make_ramp(['#2C3E48', '#4A6066', '#6E8584', '#96A8A2', '#BECAC0', '#E6EAE0']),
    'oh_meltpool': pk.make_ramp(['#142430', '#2C4650', '#4C6C74', '#7E9A9C', '#B4C8C4', '#EEF4EC']),
    'oh_maplebark': pk.make_ramp(['#1E1A2A', '#443C44', '#70665F', '#A0948A', '#CEC2AC', '#F4ECD6']),
    'oh_leaflitter': pk.make_ramp(['#20162A', '#46323A', '#745448', '#A48060', '#D2B48C', '#F4E6C8']),
    'oh_wingyellow': pk.make_ramp(['#4E2E16', '#9A6414', '#DC9E1C', '#FACA3C', '#FFE888', '#FFFBDC']),
    'oh_earlyhaze': pk.make_ramp(['#5A7090', '#8A9CB0', '#B6C0C2', '#DAD8C8', '#F2E8D0', '#FFFBEE']),
    'oh_sycamore': pk.make_ramp(['#3A3E48', '#6A6C6A', '#9E9C8E', '#CECAB6', '#F0ECDA', '#FFFFF6']),
    'oh_heronblue': pk.make_ramp(['#161E34', '#344460', '#5C7090', '#8E9EB4', '#C6CED2', '#F6F6EE']),
    # ---- carried over through the Netherlands's opener from earlier series, colours unchanged
    'oh_elmbark': pk.make_ramp(['#1A1826', '#38323E', '#625A58', '#94897A', '#C8BCA0', '#F0E8CC']),
    'oh_skindeep': pk.make_ramp(['#1C0E22', '#42222E', '#6E3E38', '#A0654E', '#D29C7A', '#F8DABC']),
    'oh_floodbrown': pk.make_ramp(['#1C1C24', '#3A3830', '#665C44', '#988A66', '#C6BC9A', '#F0EAD2']),
    'oh_marigold': pk.make_ramp(['#5A1E34', '#A8441E', '#E8820E', '#FFB220', '#FFD860', '#FFF4B8']),
    'oh_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'oh_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'oh_marshstraw': pk.make_ramp(['#382C34', '#685442', '#9C8252', '#C8AC70', '#E6D09C', '#FAF0D0']),
})
# drawn in quarter steps
FINE = ('oh_earlyhaze', 'oh_floodbrown',)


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

    def isa(self, *names):
        return np.isin(self.name, [self.index(n) for n in names])


def box(x0, y0, x1, y1):
    """The pixels from column x0 to x1 and row y0 to y1, all four included."""
    return (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)


def sky_steps(stops, rows):
    """The sky's step at each row, from (row, step) stops."""
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])


# ---- the plan of each version

# main: the nest where the branch lands (middle column, row of its top, half its width); heap: the neighbour's; walk: the column and foot row of the walker; bank: the row where the far bank's woods end and the river begins
PLAN = {True: dict(stops=[(0, 1.2), (12, 2.0), (26, 3.0), (34, 3.8), (42, 4.4)], main=(32, 39, 11), heap=(7, 35, 8), walk=(52, 57), wood=41, river=46, bank=51),
        False: dict(stops=[(0, 1.4), (12, 1.8), (25, 2.5), (31, 3.0), (41, 4.0)], main=(31, 48, 11), heap=(6, 44, 8), walk=(52, 59), wood=45, river=50, bank=54)}


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


def along(a, b, r):
    """The pixels within r of the line from a to b."""
    ax, ay = a
    dx, dy = b[0] - ax, b[1] - ay
    t = np.clip(((XX + .5 - ax) * dx + (YY + .5 - ay) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
    return np.hypot(XX + .5 - ax - t * dx, YY + .5 - ay - t * dy) <= r


# ---- haze, far trees and ground
def sky(T, art):
    """Haze from dove grey to cream, with a breath of warm light low on the right."""
    s = sky_steps(PLAN[art]['stops'], YY)
    y = PLAN[art]['wood'] - 3
    s = s + 2.0 * np.exp(-((XX - 62) / 20.0) ** 2 - ((YY - y) / 9.0) ** 2)
    T.put(YY >= 0, 'oh_earlyhaze', whole(s, 4))


def limb(T, pts, name='oh_sycamore', tone=7.0, lit=1.6, seed=1, low=99):
    """A crooked limb through (column, row, width) points: white, its right side in the light and its left in shade; below row `low` the bark is mottled with olive patches."""
    near = np.full((N, N), 9.0)
    off = np.zeros((N, N))
    for (ax, ay, aw), (bx, by, bw) in zip(pts, pts[1:]):
        dx, dy = bx - ax, by - ay
        ll = max(1e-6, dx * dx + dy * dy)
        t = np.clip(((XX + .5 - ax) * dx + (YY + .5 - ay) * dy) / ll, 0, 1)
        ex, ey = XX + .5 - ax - t * dx, YY + .5 - ay - t * dy
        w = (aw + (bw - aw) * t) / 2
        d = np.hypot(ex, ey) / np.maximum(w, .5)
        take = d < near
        off[take] = ((ex * .85 - ey * .5) / np.maximum(w, .5))[take]
        near = np.minimum(near, d)
    on = near <= 1
    s = tone + lit * np.clip(off, -1, 1)
    patch = vn(XX / 2.2, YY / 3.1, 1.0, seed) - .05 * np.clip(low + 12 - YY, 0, 12)
    s = np.where((patch > .52) & (YY > low), s - 2.6, s)
    T.put(on, name, whole(s, 2))
    return on


def wood(T, art):
    """The far bank: bare woods in haze over the river."""
    P = PLAN[art]
    top = P['wood'] - 1.5 * vn(XX / 11.0, 0 * XX, 1.0, 5) - 2.6 * vn(XX / 1.5, 0 * XX, 1.0, 7)
    T.put(YY >= top, 'oh_farwood', whole(4.6 - .24 * (YY - P['wood'] + 4) + .9 * (vn(XX / 1.3, YY / 5.0, 1.0, 9) - .5), 2))


def ground(T, art):
    """The river with the haze in it, the near bank under dead grass with dry reeds along its edge, and the towpath, which comes from the lower left and narrows toward the right."""
    P = PLAN[art]
    r, b = P['river'], P['bank']
    T.put(YY >= r, 'oh_meltpool', whole(3.9 + 1.8 * (vn(XX / 7.0, YY * 1.4, 1.0, 13) - .5) + .45 * (YY - r) + .8 * np.exp(-((XX - 58) / 14.0) ** 2), 2))
    T.put(box(0, r, 63, r), 'oh_farwood', 1.8)
    f = P['walk'][1]
    edge = b + np.round(2.6 * (vn(XX / 6.0, 0 * XX, 1.0, 21) - .4))
    T.put(YY >= edge, 'oh_floodbrown', whole(3.5 - .05 * (YY - b) + .9 * (vn(XX / 9.0, YY / 2.6, 1.0, 22) - .5) + .5 * (YY == edge), 2))
    for x in range(N):                                                        # reeds and twigs, in loose clumps
        if _hash(x, 3, 29) < .8 * float(vn(x / 5.0, 0, 1.0, 31)) - .02:
            y = float(edge[0, x])
            T.put(box(x, y - np.floor(1 + 3.4 * _hash(x, 5, 29)), x, y), 'oh_floodbrown', 3.5 + whole(1.6 * _hash(x, 7, 29), 2))
    mid = f + .4 + .1 * np.maximum(52 - XX, -8)
    path = np.abs(YY - mid) < 1.3 + .035 * (52 - XX)
    T.put(path & (YY > edge + 1), 'oh_cavesand', whole(4.6 + .7 * (vn(XX / 6.0, YY / 1.2, 1.0, 23) - .5), 2))


# The trees of the colony that still show their nests: column, foot, top, and the nests as (column, row, how the bird stands or None, which way it faces: 0 right, 1 left, 2 right without ever turning, beside the clock); the last word says that the trunk is seen down to the bank
FAR = {True: ((12, 46, -4, ((6, 13, 'up', 0), (19, 8, 'in', 0), (9, 3, 'down', 0)), 0),
              (33, 46, -6, ((40, 12, 'up', 0), (28, 6, 'up', 1)), 0),
              (46, 53, -2, ((50, 8, 'down', 1),), 1),
              (61, 54, 20, (), 1)),
       False: ((8, 46, 0, ((5, 11, 'up', 0), (12, 20, 'in', 2)), 0),
               (45, 56, 28, (), 1),
               (61, 57, 30, (), 1))}
# and those behind them, paler and smaller: column, top, and the nests as (column, row, bird or not)
BACK = {True: ((16, 0, ((15, 15, 1),)), (22, -3, ((25, 1, 1), (23, 14, 1))), (30, 2, ((31, 12, 1),)), (38, -2, ((37, 4, 1), (36, 15, 1), (43, 5, 1), (46, 15, 1))), (55, 4, ((53, 14, 1), (54, 3, 0)))),
        False: ((16, 2, ((14, 4, 1), (15, 13, 1))), (30, 36, ()), (55, 2, ((48, 7, 1), (50, 15, 1), (48, 22, 1), (54, 3, 0))))}
BIRD = {'up': ['..Wyy', '..n..', '..n..', '.Bn..', 'BBB..', 'B.l..'],
        'in': ['..Wyy', '.Bn..', 'BBB..', 'B.l..'],
        'down': ['..nn.', '.Bn.W', 'BBB.y', 'B.l.y']}
PALE = dict(W=('oh_heronblue', 8.0), y=('oh_marshstraw', 7.0), n=('oh_heronblue', 6.8), B=('oh_heronblue', 5.0), l=('oh_maplebark', 5.5))


def far_nest(T, x, y, seed, bough):
    """A bundle of twigs in a fork, its top on row y: three uneven rows, one stick poking out."""
    side = 1 if x > bough else -1
    n, t = 'oh_sycamore', 4.5
    limb(T, [(bough + .5, y + 7, 1.2), (x + .5 - side, y + 2.5, 1.1)], n, t, 0)
    T.put(along((x + .5, y + 3), (x + 3.5 * side + .5, y - 2.5 - seed % 2), .5), n, t)
    rows = (['.aabaab', 'babaabb', '.abbab.'], ['.abaab.', 'aabbaba', '.babaa.', '..b.a..'], ['ababaa.', 'baabaab', '..bab.b'])[seed % 3]
    T.sprite(rows, x - 3, y + len(rows) - 1, dict(a=('oh_maplebark', 5.8), b=('oh_maplebark', 5.0)), seed % 2 == 1)
    T.put(along((x - 1.5 * side, y + 1.5), (x + 4.2 * side + .5, y + seed % 3 - 1.0), .45), 'oh_maplebark', 5.0)


def far_tree(T, k, x, foot, top, nests, p):
    """A sycamore of the same wood farther off, almost lost in the haze, with nests in its forks and herons on most of them; now and then one turns round."""
    limb(T, [(x + .5, foot + 1, 4.0), (x - .4, foot - 5, 2.6), (x + 2.2, top + 19, 2.0), (x - .6, top + 9, 1.3), (x + .5, top, .9)], 'oh_sycamore', 4.5, 0, k)
    for i, (nx, ny, how, left) in enumerate(nests):
        far_nest(T, nx, ny, 2 * k + i, x)
        if how:
            turned = left < 2 and (p + 11 * i + 7 * k) % BEATS < 9
            T.sprite(BIRD[how], nx - 2, ny - 1, PALE, (left == 1) != turned)


def back_trees(T, art):
    """The farthest crowns: a thread of a trunk, small pale bundles, a slip of a bird on most."""
    f = PLAN[art]['wood']
    for x, top, nests in BACK[art]:
        T.put(along((x + .5, top), (x + 1.5, f), .5), 'oh_sycamore', 3.8)
        for i, (nx, ny, bird) in enumerate(nests):
            T.put(along((x + .8, ny + 4), (nx + .5, ny + 1), .5), 'oh_sycamore', 3.8)
            o = i % 2
            T.put(box(nx - 1, ny, nx + 2, ny) | box(nx - o, ny + 1, nx + 2 - o, ny + 1), 'oh_maplebark', 6.4)
            if bird:
                T.put(box(nx, ny - 1, nx + 1, ny - 1), 'oh_heronblue', 5.6)
                T.dot(nx + 1 - o, ny - 2, 'oh_heronblue', 6.8)


# ---- nests
def nest(T, x, top, half, deep, seed):
    """A flat bundle of sticks, seen from the side: long strokes that lean a little this way and that over a dark heart, loose ends standing out on both sides."""
    d = ((XX + .5 - x) / half) ** 2 + (np.maximum(YY - top, 0) / deep) ** 2
    on = (d <= 1.05) & (YY >= top)
    on |= (YY == top - 1) & (np.abs(XX + .5 - x) < half - 1) & (_hash(XX, 0, seed + 40) > .72)        # ends that stand up from the rim
    T.put(on, 'oh_elmbark', whole(.8 + 1.6 * (YY < top), 2))
    S = Tones()
    for i in range(5 * deep):
        cx, cy = x + (2 * _hash(i, 1, seed) - 1) * half * .8, top + deep * i / (5 * deep - 1.0) + .3
        long, lean = half * (.2 + .32 * _hash(i, 2, seed)), (_hash(i, 3, seed) - .5) * 1.3
        S.put(along((cx - long, cy + lean * long), (cx + long, cy - lean * long), .45), 'oh_elmbark', whole(1.6 + 3.2 * _hash(i, 4, seed), 2))
    m = on & (S.step >= 0)
    T.put(m, 'oh_elmbark', S.step)
    for a, b, c, e in ((-half - 2, -1, -half + 4, 1), (half - 4, 1, half + 2, 0), (-half - 1, 2, -half + 5, 1), (half - 4, 2, half + 1, 3)):
        T.put(along((x + a + .5, top + b + .5), (x + c + .5, top + e + .5), .5), 'oh_elmbark', 2.4)


# ---- herons, written as letters, facing right. W white of the head, k the black stripe behind the eye, y the bill, n neck, m its shaded back, B back and wing, b its lit edge, D flight feathers, l legs
HERON = dict(W=('oh_heronblue', 9.2), k=('oh_heronblue', 1.4), e=('oh_heronblue', 0), y=('oh_wingyellow', 3.2), n=('oh_heronblue', 7.4), m=('oh_heronblue', 5.8), B=('oh_heronblue', 3.8), b=('oh_heronblue', 5.2), D=('oh_heronblue', 1.8), l=('oh_maplebark', 2.2))
BODY = ['....BBb',
        '..BBBBb',
        '.BBBBBb',
        'BBBBBb.',
        'DDBBB..',
        'DDD.l.l',
        'D...l.l',
        '....l.l',
        '...ll.l']
# head and neck: the rows, the column of their left edge and the row of their last line, both counted from the upper left corner of the body
NECK = {'high': (['..WWW...', 'kkkeWyyy', '.k.WWy..', '...mn...', '...mnn..', '....mnn.', '....mnn.', '...mnn..'], 2, -1),
        'fold': (['..WWW...', 'kkkeWyyy', '...WWy..', '..mmnn..', '..mnnn..'], 2, -1),
        'duck': (['...WWW...', '.kkkeWyyy', '..mmWWy..', '..mnnn...'], 2, 0),
        'up': (['.....y', '.....y', '....Wy', '..keWW', '..kWW.', '..mn..', '..mn..', '..mnn.', '...mn.', '..mnn.'], 2, -1),
        'back': (['...WWW..', 'yyyWekkk', '..yWW.k.', '...nm...', '..nnm...', '...nnm..', '...mnn..', '..mnn...'], 2, -1),
        'mid': (['.....WWW...', '...kkkeWyyy', '..mnnnWWyy.', '.mnnnn.....'], 4, 1),
        'lean': (['.nn.........', '..nnn.......', '...mnn......', '....mnn.....', '.....mnWW...', '.....kkkWW..', '.......keWy.', '........Wyyy', '..........yy'], 6, 9),
        'draw': (['.nnnn.....', '..mnnnWW..', '....kkkWW.', '......keWy', '.......Wyy', '.........y'], 5, 5),
        'tuck': (['.nnWW...', 'mnkkWW..', '...keWy.', '....Wyyy'], 5, 4),
        'low': (['.mnnn..', 'mn..nn.', '....nWW', '...kkeW', '...k.Wy', '.....yy', '.....y.', '.....y.'], 3, 6)}


def rows_at(T, rows, x, y, flip=None):
    """Letters with their upper left corner at (x, y); flip: the column round which they are mirrored."""
    for j, row in enumerate(rows):
        for i, c in enumerate(row):
            if c in HERON:
                T.dot(x + i if flip is None else 2 * flip - x - i, y + j, *HERON[c])


def heron(T, x, foot, neck='high', flip=False, fluff=0):
    """A standing heron, its feet on row `foot`; x: the left column of the body. Flipped, it faces left on the same seven columns."""
    y = foot - len(BODY) + 1
    f = x + 3 if flip else None
    rows_at(T, BODY, x, y, f)
    if fluff:                                                                 # breast and back shaken out by a pixel
        rows_at(T, ['.....', '.....n', 'B.....n', '......n'] if fluff == 1 else ['..B....', '.B....n', 'B......n', 'B.....n', '.....n'], x, y, f)
    rows, dx, last = NECK[neck]
    rows_at(T, rows, x + dx, y + last - len(rows) + 1, f)


PERCH = {True: (57, 15), False: (57, 19)}                                       # the nest up in the right limb: its left column and row
SIDE = ['...WW...', '.yyWekk.', '...Wn...', '...nm...', '..nn....', '..nbBB..', '...bBBB.', '....BBD.', '...l.lDD', '...l.l..']
SIDE_BACK = ['...WW...', '.kkeWyy.', '...nW...'] + SIDE[3:]


def perched(T, art, p):
    """One more, a little farther off and paler, on a small nest in the right limb; it looks round now and then."""
    x, y = PERCH[art]
    nest(T, x + 4.5, y, 5, 3, 8)
    L = {k: (n, s if k == 'k' else s + .7) for k, (n, s) in HERON.items()}
    T.sprite(SIDE_BACK if 9 <= p < 17 or 23 <= p < 30 else SIDE, x, y - 1, L)


# in the air, facing left. fly: the neck folded back as a bulge before the breast, the legs trailing; off: springing off, the neck still stretched, the legs hanging back
FLY = {'fly': (['..WWW...............',
                'yyeWkkk.............',
                '.yyWmmBBBB..........',
                '...nnnmBBBBBB.......',
                '....nnnBBBBBBBD.....',
                '......nBBBBBDDllllll',
                '.................ll.'], 7),
       'off': (['...WWW............',
                'yyyeWkkk..........',
                '..yyWnn...........',
                '.....nnnmBB.......',
                '......nnnBBBBB....',
                '........nBBBBBBD..',
                '.........BBBBBDDl.',
                '............BDD.ll',
                '.................ll'], 9)}
# the wings in each stroke, letter by letter, the shoulder in the first column on the row given: w coverts, s the shaded inner flight feathers, D the dark outer flight feathers, a narrow edge behind the raised wing
WINGS = {'glide': ((['......wwww.......', '....wwwwwwww.....', '..wwwwwwwwwwDD...', '.wwwwwwwwwssDDDD.', 'wwwwwwwsssDD.DDDD', 'wwwwssss...DDD.DD', '.sssss......DD..D', '..ss.........D...'], 4),
         (['...wwww.....', '..wwwwwwDD..', '.wwwwwsDDDD.', '.wwwwss.D.DD', 'wwwww.....D.', '.www........'], 6)),
         'up': ((['..........wwwDD..', '.......wwwwwwwsDD', '.....wwwwwwwwsDD.', '....wwwwwwwwsD...', '...wwwwwwwwwsD...', '...wwwwwwwwsD....', '..wwwwwwwwwsD....', '..wwwwwwwsD......', '.wwwwwwwwsD......', 'wwwwwwwsD........', 'wwwwwsD..........', '.wwsD............'], 10),
         (['..wwwDD.', '.wwwwwDD', '.wwwwwD.', '.wwwwsD.', '.wwwwD..', 'wwwwwD..', 'wwwwD...', 'wwww....', '.www....'], 9)),
         'down': ((['wwwwwwww.......', 'wwwwwwwwwww....', '.swwwwwwwwwwD..', '..ssswwwwwwwDD.', '....ssssswwwDDD', '......sssswDDD.', '........ssDDDD.', '..........DD.DD', '...........D...'], 0),
         (['wwww...', 'wwwww..', '.wwwws.', '..wwssD', '...ssDD', '....DD.'], 0)),
         'land': ((['...DD.DD.....', '.DDDDDDDD....', 'D..DDDwwwwD..', '..DD.wwwwwwD.', '......wwwwwws', '......wwwwwws', '.....wwwwwwss', '...wwwwwwwss.', '.wwwwwwwwsss.', 'wwwwwwwsss...', 'wwwwwsss.....', '.wss.........'], 10),
         (['DD.D....', '.DDDD...', 'D.DDww..', '...wwww.', '...wwww.', '...wwww.', '..wwww..', '.wwww...', 'wwww....', 'www.....'], 9)),
         'half': ((['......www....', '....wwwwwwD..', '..wwwwwwwsDD.', '.wwwwwwwssDDD', 'wwwwwwwssDD.D', 'wwwwwsssDDD..', '.wwwsss.D.D..', '..sss........'], 4),
         (['...wwDD.', '..wwwDDD', '.wwww.D.', 'www.....', 'ww......'], 4))}


def wing(T, rows, up, at, flip, tones):
    """One wing by its letters, the shoulder at `at`; flip: it points to the left."""
    T.sprite(rows, at[0] - (len(rows[0]) - 1 if flip else 0), at[1] - up + len(rows) - 1, {k: ('oh_heronblue', s) for k, s in zip('wsD', tones)}, flip)


NEAR, OTHER = (5.0, 3.0, 1.6), (3.6, 2.6, 2.0)                                 # the tones of the near and of the far wing


def flier(T, x, y, stroke, flip=False, how='fly'):
    """The flying heron: x, y the tip of its bill. Flipped, it flies to the right."""
    rows, dx = FLY[how]
    at = (x + (-dx if flip else dx), y + (3 if how == 'fly' else 4))
    near, far = WINGS[stroke]
    wing(T, *far, (at[0] + (2 if flip else -2), at[1]), flip, OTHER)
    rows_at(T, rows, x, y - 1, x if flip else None)
    wing(T, *near, at, flip, NEAR)


def settle(T, x, foot, stroke, legs=0):
    """The heron as it touches down, facing left: upright, the wings cupped behind and over it. legs: rows it hangs above the nest, both feet reaching for it."""
    y = foot - len(BODY) + 1 - legs
    at = (x + 3, y + 1)
    near, far = WINGS[stroke]
    wing(T, *far, (at[0] - 2, at[1]), False, OTHER)
    f = x + 3
    rows_at(T, BODY[:5] + (['DD.l.l.', '...l.l', '...l.l', '....l.l'] if legs else BODY[5:]), x, y, f)
    rows, dx, last = NECK['fold']
    rows_at(T, rows, x + dx, y + last - len(rows) + 1, f)
    wing(T, *near, at, False, NEAR)


# ---- the branch
def branch(T, a, b):
    """The branch from its thick end a to its thin end b, a little crooked, with two short side twigs that point along it: fresh brown wood, warmer than the old grey sticks of the nests."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    m = (a[0] + .45 * dx - .03 * dy, a[1] + .45 * dy + .04 * abs(dx))
    T.put(along(a, m, .8), 'oh_leaflitter', 3.8)
    T.put(along(m, b, .55), 'oh_leaflitter', 4.6)
    for u, v in ((.7, -1), (.84, 1)):
        q = (a[0] + u * dx, a[1] + u * dy)
        T.dot(q[0] + .08 * dx, q[1] + .08 * dy + 1.2 * v, 'oh_leaflitter', 4.6)


def hold(at, deg, back, long=23):
    """Both ends of the branch held at a point: `back` columns of it behind the bill, the rest before it, raised by deg toward the left."""
    c, s = np.cos(np.radians(deg)), np.sin(np.radians(deg))
    return ((at[0] + back * c, at[1] + back * s), (at[0] - (long - back) * c, at[1] - (long - back) * s))


# ---- who does what, by pose. The main nest is the origin
AIR = {29: (25, -12, 'down'), 30: (20, -12, 'glide'), 31: (15, -12, 'up'), 0: (10, -12, 'glide'), 1: (4, -13, 'down')}
AWAY = {24: (25, -12, 'glide'), 25: (30, -12, 'up'), 26: (36, -13, 'glide')}
HE = {4: 'fold', 7: 'back', 8: 'fold', 9: 'low', 11: 'fold', 13: 'high', 15: 'up', 17: 'high', 18: 'fold', 19: 'low', 21: 'fold'}       # the one who brings
SHE = {0: 'fold', 1: 'duck', 6: 'fold', 9: 'low', 11: 'fold', 12: 'high', 13: 'up', 16: 'high', 19: 'fold', 20: 'low', 22: 'back', 25: 'high', 31: 'fold'}
THIEF = {0: 'high', 9: 'fold', 11: 'mid', 13: 'lean', 14: 'draw', 15: 'tuck', 16: 'lean', 17: 'low', 18: 'fold', 19: 'low', 21: 'fold', 22: 'back', 28: 'high'}
# the branch, from the moment both have it: its thick end and its thin end
WOOD = {9: ((12, -1), (-10, -9)), 10: ((13, 0), (-11, -6.6)), 11: ((13, .4), (-11, -1.6)),
        14: ((5.5, -.4), (-17, -8.4)), 15: ((2, -.4), (-20, -9.6)), 16: ((2, -.4), (-20.5, -5.6)), 17: ((-4, -1.4), (-26, -8.8)), 18: ((-9, -3), (-31, -5.4)), 19: ((-12, -4.6), (-35, -5.4))}


def carried(p):
    """The branch at pose p: its two ends from the main nest, or None when it is away or part of the heap."""
    if p in AIR:
        x, y, _ = AIR[p]
        return hold((x + 1, y + 2.0), 28, 8)
    if p in (2, 3):
        return hold((3, -13.5), 18, 4)
    if p < 6:
        return hold((3, -12.5), 17, 4)
    if p < 9:
        return {6: hold((2.5, -12), 58, 4, 11), 7: hold((10, -15), 160, 4, 12), 8: hold((2.5, -12), 32, 4, 14)}[p]
    return at_pose(WOOD, p) if p < 21 else None


# ---- the walker, seen from the side, facing right: h hair, s skin, e eye, c coat, d its shaded side, t trousers, b boots, k a knitted cap
WHO = dict(h=('oh_hair', .6), s=('oh_skindeep', 6.0), e=('oh_hair', 1.0), k=('oh_denim', 4.4), c=('oh_marigold', 4.0), d=('oh_marigold', 2.8), t=('oh_denim', 2.0), b=('oh_hair', 1.0), u=('oh_denim', 1.0))
HEAD = {'ahead': ['.kkk.', 'kkkkk', 'hsses', 'hssss'], 'up': ['.kkk.', 'kkkkk', 'ksses', 'hssss']}               # looking up, only the back of the cap sinks by a row
COAT = ['.ccc.', '.cccd', '.cccd', '.cccd']
LEGS = {'stand': ['.tut.', '.tut.', '.bbbb'], 'step': ['.tuu.', 'tt.uu', 'bb.bb']}
BONES = (2.7, 2.7)                                                            # shoulder to elbow, elbow to hand
REACH = {'shade': (2.9, -1.9), 'pocket': (1.1, 2.4)}                          # the hand from the shoulder; the elbow lies behind a hand in the pocket and before a raised one


def elbow(a, c, side):
    """Where two bones of fixed length meet between shoulder a and hand c."""
    u, v = BONES
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = float(np.hypot(dx, dy))
    if not abs(u - v) < d < u + v:
        raise ValueError(f'out of reach: {d:.2f} px')
    k = (u * u - v * v + d * d) / (2 * d)
    h = side * float(np.sqrt(u * u - k * k))
    return a[0] + k * dx / d - h * dy / d, a[1] + k * dy / d + h * dx / d


def arm(T, a, how, way):
    """The near arm: a sleeve lighter than the coat with a bend at the elbow; the cuff at the pocket, or the flat hand laid to the brow. way: 1 facing right, -1 left."""
    x, y = REACH[how]
    c = (a[0] + way * x, a[1] + y)
    e = elbow(a, c, way)
    n, s = WHO['c']
    for u, v in ((a, e), (e, c)):
        for t in np.linspace(0, 1, 7):
            T.dot(np.floor(u[0] + t * (v[0] - u[0])), np.floor(u[1] + t * (v[1] - u[1])), n, s + 1.8)
    hx, hy = np.floor(c[0]), np.floor(c[1])
    if how == 'pocket':
        T.dot(hx, hy, n, 8.0)                                                 # only the cuff shows
    else:
        T.dot(hx, hy, WHO['s'][0], 7.0)
        T.dot(hx - way, hy, WHO['s'][0], 7.0)
    return e


LOOKS = {0: (-1, 'up', 'stand', 'pocket'), 16: (-1, 'up', 'stand', 'shade'), 21: (-1, 'ahead', 'stand', 'pocket'), 23: (-1, 'up', 'stand', 'pocket'),
         25: (1, 'up', 'step', 'pocket'), 26: (1, 'up', 'stand', 'shade'), 31: (-1, 'up', 'step', 'pocket')}


def walker(T, art, p):
    x, foot = PLAN[art]['walk']
    way, head, legs, how = at_pose(LOOKS, p)
    T.lift(box(x - 1, foot + 1, x + 4, foot + 1) & T.isa('oh_cavesand'), -1.6)
    T.sprite(HEAD[head] + COAT + LEGS[legs], x, foot, WHO, way < 0)
    arm(T, (x + 2.5, foot - 5.5), how, way)


def scene(p, art):
    p %= BEATS
    P = PLAN[art]
    T = Tones()
    sky(T, art)
    back_trees(T, art)
    for k, t in enumerate(FAR[art]):
        if not t[4]:
            far_tree(T, k, *t[:4], p)
    wood(T, art)
    ground(T, art)
    for k, t in enumerate(FAR[art]):
        if t[4]:
            far_tree(T, k, *t[:4], p)
    mx, my, mh = P['main']
    hx, hy, hh = P['heap']
    walker(T, art, p)
    # the near trees
    limb(T, [(mx, 66, 15), (mx + 1, 61, 9), (mx + 2, my + 11, 5.6), (mx, my + 5, 4)], low=my + 6, seed=4)
    limb(T, [(mx, my + 7, 3.6), (mx - 10, my + 1, 2.4), (mx - 13, my - 5, 1.8), (mx - 12, my - 11, 1.2), (mx - 14, my - 17, 1.0)], seed=5)
    limb(T, [(mx + 1, my + 7, 3.6), (mx + 13, my + 1, 2.6), (mx + 17, my - 8, 2.2), (mx + 23, my - 15, 1.8), (mx + 27, my - 25, 1.5), (mx + 21, my - 38, 1.1), (mx + 23, my - 50, 1.0)], seed=6)
    limb(T, [(-3, 66, 13), (-1, 60, 8), (1, hy + 13, 5), (3, hy + 6, 3.4), (-1, hy - 8, 2.4), (1, hy - 22, 1.8), (0, hy - 44, 1.2)], low=hy + 8, seed=8)
    perched(T, art, p)
    nest(T, hx, hy, hh, 8, 5)
    for a, b in (((11, 3.6), (-11, 1)), ((-9, 6.4), (10, 5)), ((12, .6), (-10, -.2))):                                      # branches much too long, all of them from somewhere
        branch(T, (hx + a[0] + .5, hy + a[1]), (hx + b[0] + .5, hy + b[1]))
    b = carried(p)
    ends = b and [(mx + x + .5, my + y + .5) for x, y in b]
    if ends and p > 13:
        branch(T, *ends)
    for a, b in (((-6, 1.5), (-3, 4)), ((2, 4.5), (5, 1.6)), ((-1, 7), (1, 4.4)), ((7, 5), (9, 2.6)), ((-1, 1.6), (1.4, -.8)), ((5, .4), (7.4, 2.4))):                       # old twigs stuck across them
        T.put(along((hx + a[0], hy + a[1]), (hx + b[0], hy + b[1]), .45), 'oh_elmbark', 3.6)
    look = at_pose(THIEF, p)
    heron(T, hx - 4 + {13: 3, 14: 1, 16: 3, 17: 1}.get(p, 0), hy - 1, look)
    nest(T, mx, my, mh, 5, 3)
    x0 = mx + 5
    heron(T, mx - 11, my - 1, at_pose(SHE, p), fluff={27: 1, 28: 2, 29: 1}.get(p, 0))
    if 12 < p < 18:
        branch(T, *ends)
        heron(T, hx - 4 + {13: 3, 14: 1, 16: 3, 17: 1}.get(p, 0), hy - 1, look)
    if ends and p < 6:
        branch(T, *ends)
    if p in AIR:
        x, y, k = AIR[p]
        flier(T, mx + x, my + y, k)
    elif p in AWAY:
        x, y, k = AWAY[p]
        flier(T, mx + x, my + y, k, True)
    elif p == 23:
        flier(T, mx + 24, my - 13, 'up', True, 'off')
    elif p in (2, 3):
        settle(T, x0, my - 1, 'land' if p == 2 else 'half', 2 if p == 2 else 0)
    elif p < 23:
        heron(T, x0, my - 1, at_pose(HE, p), p != 22)
    if ends and (p in AIR or 5 < p < 13):
        branch(T, *ends)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'heron treetops')


if __name__ == '__main__':
    skies = {'early haze': [(y, pk.shade('oh_earlyhaze', float(sky_steps(PLAN[False]['stops'], y)))) for y in range(0, 28, 3)]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
