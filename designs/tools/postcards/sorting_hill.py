"""sorting-hill: in the rail yard at North Platte at blue hour, single freight cars roll down a low hill by themselves, each onto its own track, while a worker points the way with a lantern; Nebraska, for 24 March 2028, on a 64x64 LED panel.

The picture. We stand beside the yard. On the left a low bank carries one rail line over its crest against the last light; at its foot the line opens like the branches of a tree into shining tracks that run toward us. Strings of cars stand there: teal tank cars, brick-red box cars with small ochre hoppers full of stone between them, one pale grey-blue covered hopper, and grey strings far off. Three signals with one lamp each stand by the slope, at the near switches and, on a tall post clear of every passing car, behind the tracks. On a path in front, clear of every track, stands a worker with a hard hat and an orange vest, one hand on the hip, a lantern in the other.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). Each car comes up to the crest, waits, creeps forward by a pixel and back as if it were looking, and rolls down. The worker points the lantern at its track first and the lamps turn green. The tank car runs up to the tank cars, and that string gives one pixel. The small hopper stops short of its string. Worker and lantern lean toward it; nothing happens. Then the heavy box car comes down the same track, meets it, and pushes it home. The worker lifts the lantern and bows.

How the loop closes. No car vanishes in view. Every string is drawn on out of the picture at its far end, as strings are in a yard: the near one by a box car and a hopper before the small car comes, the teal one by a tank car after its own has arrived. Each track gathers its own pattern, box car and hopper by turns or only tank cars, so a string that has gained a car and moved on by a car looks as it did before. The worker, still pointing, straightens up; the next tank car stands on the crest.

The face. Clock and date stand on plain blue-hour sky with the light text pair. The crest is at row 35, so the tallest car's roof is at row 28; nothing changes above that. The art version lifts the yard by nine rows and adds three soft bands of cloud and more ground.

Facts, each from a page that was read. The visitors' tower at North Platte: mounds of 34 feet for eastbound and 20 feet for westbound trains; four cars a minute roll gently into any of 114 bowl tracks; 3,000 cars are sorted a day and 14,000 handled in 24 hours. Nebraska Public Media: the cars are parted near the crest and roll on by gravity; four miles an hour or less is best for coupling. Wikipedia on the yard: the same heights, 49 and 65 bowl tracks, 200 tracks in all; on standard gauge: 1,435 mm. A car builder's data sheets: a box car 58 feet 2 inches over the couplers and 17 feet high, an open hopper 45 feet and 13 feet 10 inches, a tank car 59 feet 3.5 inches over the pulling faces. CDC: men 68.9 and women 63.5 inches tall on average. A hand lantern in the collection of Morehead State University: 7.25 inches high, 15 with the handle up.

Sizes. The yard is 0.70 to 0.76 px to the metre along the cars in the middle and a seventh less on the crest: a box car 13.4 px, a tank car 13, a hopper 9.6, before they are turned and shortened by the view. The worker stands near us at about 13 px to the metre: 23 px with the hat; the lantern is 6 px with its handle, 0.38 m being 5.

Where it departs from them. Cars are drawn 1.8 to 1.9 times as high as their length asks for, and the rails about twice as wide apart, so that they can be seen. The hill of 6 to 10 m would be 4 to 7 px; it is 5, but its slope is much shorter than the real one, which runs over hundreds of metres. Cars run and couple several times as fast as in life, to fit the story into a loop. Six tracks stand for more than a hundred. A real yard sorts by destination, not by kind of car, has retarders beside the rails, and sets its switches from a tower: the worker with the lantern belongs to the picture, not to the page. Whole strings are pulled when a train is made up, not a car's length at a time.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'sorting-hill'
FRAMES, SPEED = 48, 200
META = {"title": "The Sorting Hill", "category": "creative",
        "description": "Blue hour in the huge rail yard at North Platte, Nebraska. Single freight cars roll down a low hill by themselves, and each glides off onto its own shining track. A worker with a lantern points the way like a conductor. Then one small car stops short, and everybody waits for the next, heavier one to nudge it home. "
                       "#railyard #nebraska #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'ne_farbank': pk.make_ramp(['#26284A', '#444668', '#686684', '#9486A0', '#C6A8B2', '#F2D8CC']),
    'ne_spiredusk': pk.make_ramp(['#1C2A58', '#3E4680', '#74629A', '#B87EA0', '#F0AE9C', '#FFE4C0']),
    'ne_yucca': pk.make_ramp(['#18243A', '#34485A', '#5E7264', '#96A078', '#CCCA9C', '#F4F0D2']),
    'ne_yardblue': pk.make_ramp(['#0E1838', '#1E3464', '#3C5A92', '#7288B4', '#B2B8CC', '#F0E6D8']),
    'ne_railshine': pk.make_ramp(['#141A30', '#303E5C', '#5C6E8E', '#98A8BC', '#D2DADC', '#FFFCEE']),
    'ne_yardstone': pk.make_ramp(['#161830', '#2E304A', '#4E5068', '#7C7A88', '#B8AC9E', '#F2DEB6']),
    'ne_boxcar': pk.make_ramp(['#1E1228', '#4A2230', '#803C38', '#B46A50', '#DEA484', '#FAE2C6']),
    # ---- carried over through Ohio's opener from earlier series, colours unchanged
    'ne_elmbark': pk.make_ramp(['#1A1826', '#38323E', '#625A58', '#94897A', '#C8BCA0', '#F0E8CC']),
    'ne_skindeep': pk.make_ramp(['#1C0E22', '#42222E', '#6E3E38', '#A0654E', '#D29C7A', '#F8DABC']),
    'ne_greenglass': pk.make_ramp(['#08302A', '#0E5C3C', '#2C9450', '#70C470', '#B8E69A', '#F6FAD6']),
    'ne_wallochre': pk.make_ramp(['#4A2848', '#8A4838', '#CA8430', '#EEB44E', '#FADA8C', '#FFF4D0']),
    'ne_sailcloth': pk.make_ramp(['#46588E', '#7E94BE', '#B4C6DC', '#E2E6E6', '#F8F2E2', '#FFFEF6']),
    'ne_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'ne_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'ne_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'ne_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'ne_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'ne_amberlamp': pk.make_ramp(['#2A2038', '#6A3A30', '#BC6A24', '#F4A030', '#FFD27A', '#FFF6D8']),
    'ne_orange': pk.make_ramp(['#5A1E24', '#A63E1E', '#E0681C', '#F89028', '#FFBE5C', '#FFECB8']),
})
# drawn in quarter steps
FINE = ('ne_spiredusk', 'ne_yardblue',)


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


# ---- the plan. Every track is a curve on the panel in the rows of the face version; the art version lifts the yard and shows more of it in front
LIFT = {True: 9, False: 0}                                                    # how many rows higher the yard lies on the art version
FLAT = .5                                                                     # the ground is seen this much foreshortened: a step away from us is half a step on the panel
TRUNK = ((-24, 42.0), (-8, 38.0), (0, 35.9), (4, 35.1), (12, 35.3), (19, 36.9), (28, 39.7))
TRACK = {'far': TRUNK + ((38, 41.3), (52, 41.9), (90, 42.2)),
         'mid': TRUNK + ((37, 43.2), (47, 46.0), (58, 47.8), (90, 50.0)),
         'near': TRUNK + ((36, 44.8), (45, 50.4), (56, 55.0), (68, 58.2), (90, 62.0)),
         'side': TRUNK + ((34, 45.4), (43, 53.0), (54, 59.6), (66, 65.0), (90, 73.0)),
         'front': TRUNK + ((33, 45.6), (40, 54.4), (48, 63.4), (58, 73.0), (90, 98.0)),
         'last': TRUNK + ((31, 45.4), (34, 54.4), (37, 63.4), (41, 76.0))}
FOOT = 22                                                                     # the column where the slope ends


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


def along(a, b, r):
    """The pixels within r of the line from a to b."""
    ax, ay = a
    dx, dy = b[0] - ax, b[1] - ay
    t = np.clip(((XX + .5 - ax) * dx + (YY + .5 - ay) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
    return np.hypot(XX + .5 - ax - t * dx, YY + .5 - ay - t * dy) <= r


def size(y):
    """How large things stand at a row of the face version, 1 in the middle of the yard."""
    return .86 + .02 * (y - 35)


def curve(points):
    """A smooth line through the points, one place every quarter of a column: columns, rows, and the way along the ground up to each, counted in pixels of size 1."""
    px, py = (np.array(v, float) for v in zip(*points))
    m = np.gradient(py, px)
    x = np.arange(px[0], px[-1], .25)
    i = np.clip(np.searchsorted(px, x, side='right') - 1, 0, len(px) - 2)
    h = px[i + 1] - px[i]
    t = (x - px[i]) / h
    y = (py[i] * (1 + 2 * t) * (1 - t) ** 2 + m[i] * h * t * (1 - t) ** 2 + py[i + 1] * t * t * (3 - 2 * t) - m[i + 1] * h * t * t * (1 - t))
    dy = np.diff(y) / np.where(x[1:] < FOOT, 1, FLAT)
    s = np.concatenate([[0], np.cumsum(np.hypot(np.diff(x), dy) / size(y[1:]))])
    return x, y, s


WAY = {k: curve(v) for k, v in TRACK.items()}


def at(track, s):
    x, y, d = WAY[track]
    return np.interp(s, d, x), np.interp(s, d, y)


def place(track, col):
    """How far along its track a column of the panel lies."""
    x, _, d = WAY[track]
    return float(np.interp(col, x, d))


# ---- the cars. length, width, height from the rail, all in pixels at size 1; what each is made of
CARS = {'tank': (13.0, 3.2, 6.6), 'box': (13.4, 3.4, 7.6), 'hopper': (9.6, 4.2, 5.4), 'covered': (12.0, 3.4, 6.2)}
PAINT = {'tank': 'ne_cloth_teal', 'box': 'ne_boxcar', 'hopper': 'ne_wallochre', 'covered': 'ne_denim'}
GAP = 1.1


def skin(kind, a, c, L, H):
    """The step of a car's own ramp on its side at a (along, from the middle) and c (above the rail); -1 where there is nothing."""
    if kind == 'tank':
        v = (c - 1.5) / (H - 2.1)
        e = np.abs(a) / (L / 2)
        on = (v > 0) & (v < 1) & (e < 1 - .24 * np.abs(2 * v - 1) ** 2)
        t = np.select([v > .8, v > .55, v > .28], [6.6, 5.2, 4.0], 3.0)
        t = np.where((np.abs(a) < 1.3) & (v >= .99), 6.0, t)
        dome = (np.abs(a + .8) < 1.5) & (v >= 1) & (c < H + .3)
        sill = (c > 1.0) & (c <= 1.9) & (e < .8)
        return np.where(on, t, np.where(dome, 6.2, np.where(sill, 1.6, -1)))
    if kind == 'box':
        on = (c > 1.2) & (c <= H) & (np.abs(a) <= L / 2)
        door = np.abs(a - .4) < 1.9
        t = np.where(door, 4.6, 5.4)
        t = np.where(c > H - 1.1, 7.4, t)
        t = np.where(c < 2.2, 3.4, t)
        return np.where(on, t, -1)
    if kind == 'hopper':
        reach = np.where(c > 3.0, L / 2, L / 2 - (3.0 - c) * 1.5)
        on = (c > 1.2) & (c <= H) & (np.abs(a) <= reach)
        t = np.where(np.floor(a + 20) % 3 < 1, 3.6, 4.4)
        t = np.where(c > H - 1.1, 6.6, t)
        t = np.where(c < 2.4, 2.6, t)
        return np.where(on, t, -1)
    # a covered hopper: smooth pale sides, a closed roof, and two bays below that narrow toward the rail
    bay = np.abs(np.abs(a) - 2.2) < .5 + .8 * (c - 1.2)
    on = (c <= H) & (np.abs(a) <= L / 2) & ((c > 2.8) | (c > 1.2) & bay)
    t = np.select([c > H - 1.0, c > 2.8], [9.0, 6.6], 4.2)
    return np.where(on, t, -1)


def car(T, kind, track, s, up):
    """One car with its middle at s along a track: side, end, roof and wheels, as a box seen a little from above; `up` is how many rows the yard is lifted."""
    L, W, H = CARS[kind]
    D = L * .56                                                               # from truck to truck
    (x1, y1), (x0, y0) = at(track, s + D / 2), at(track, s - D / 2)
    if x0 > 76 or x1 < -12:
        return
    x, y = (x0 + x1) / 2, (y0 + y1) / 2
    e = np.array([(x1 - x0) / D, (y1 - y0) / D])
    flat = float(np.clip((x - 14) / 14, 0, 1))                                # on the hill the fall of the rail is height, not depth
    g = np.array([x1 - x0, (y1 - y0) / FLAT * flat])
    g /= np.hypot(*g)
    ramp = PAINT[kind]
    # a car is stiff: on the crest it stays level until its rail falls by two rows over its length, then all of it tilts
    way, sag = e, 0.0
    level = x < FOOT and abs(e[1]) * L < 2
    if level:
        e = np.array([e[0], 0.0])
        sag = y - np.floor(y - .56) - .86                                     # it rides on whole rows, so that its shape holds
        y -= sag
        x = np.floor(x) + .5
    k = size(y)
    n = np.array([-g[1], g[0] * FLAT]) * k                                    # one step across the track, toward us
    slope = x < 34                                                            # on its way down: one unbroken line of light along the top
    y = y - up
    px, py = XX + .5 - x, YY + .5 - y

    def joined(on):
        return on & (shifted(on, 1, 0) | shifted(on, -1, 0) | shifted(on, 0, 1)) if slope else on

    def solve(ox, oy, u, v):
        d = u[0] * v[1] - u[1] * v[0]
        qx, qy = px - ox, py - oy
        return (qx * v[1] - qy * v[0]) / d, (u[0] * qy - u[1] * qx) / d
    vert = np.array([0.0, -k])
    # what lies under the car: a dark strip on the ground
    a, b = solve(0, sag, way, n)
    T.put((np.abs(a) < L / 2) & (np.abs(b) < W / 2 + .3), 'ne_yardstone', .8)
    # the end that faces us
    o = e * L / 2 * (.98 if kind != 'tank' else .9)
    if g[1] > .2 and kind != 'tank':
        b, c = solve(*o, n, vert)
        on = (np.abs(b) <= W / 2) & (c > (1.3 if kind == 'box' else 3.0)) & (c <= H)
        T.put(on, ramp, 4.2 if kind == 'covered' else 2.8)
    # the roof, or what one sees of an open top
    if kind != 'tank':
        a, b = solve(*(vert * H), e, n)
        on = joined((np.abs(a) <= L / 2) & (np.abs(b) <= W / 2))
        if kind == 'hopper':
            T.put(on, ramp, 5.6)
            stones = 5.2 + .5 * (np.floor(a + 20) % 2)
            T.put(on & (np.abs(a) <= L / 2 - 1.0) & (b > 1.9 - W / 2), 'ne_yardstone', stones)
            a, c = solve(0, 0, e, vert)                                       # the load stands a little above the rim in the middle
            T.put(joined((np.abs(a) <= L / 2 - 2.4) & (c > H) & (c <= H + 1.6)), 'ne_yardstone', stones + 1.0)
        else:
            T.put(on, ramp, 6.6 if kind == 'box' else 7.8)
    # the side
    o = n * W / 2 if kind != 'tank' else n * .6
    a, c = solve(*o, e, vert)
    if level and kind == 'tank':                                              # the frame below the barrel
        T.put((c > .4) & (c <= 1.9) & (np.abs(a) < L * .4), ramp, 1.6)
    t = skin(kind, a, c, L, H)
    if slope and kind != 'tank':
        t = np.where((t >= 0) & (t > 6.5), 5.4 if kind == 'box' else 4.4, t)
        t = np.where((t >= 0) & ~shifted(t >= 0, 0, 1), 7.4 if kind == 'box' else 6.6, t)
    elif slope:
        shell = joined((t >= 0) & (c <= H - .6))
        rim = shell & ~shifted(shell, 0, 1)
        dome = shifted(rim & (np.abs(a + .8) < 1.5), 0, -1)
        dome |= shifted(dome, -1, 0) & shifted(shell, 1, 0)
        t = np.where(shell, np.where(rim & (np.abs(a) < L / 2 - 1.2), 6.6, np.minimum(t, 5.2)), np.where(dome, 6.2, -1))
    T.put(t >= 0, ramp, np.maximum(t, 0))
    # two trucks with two wheels each, on the near rail
    for m in (-1, 1):
        a0 = m * L * .33
        gap = round(sag + way[1] * a0) if level else 0                                        # a truck follows the rail under a level body
        T.put((np.abs(a - a0) < 1.9) & (c > -gap / k) & (c <= 1.35), 'ne_railshine', 1.2)
        for q in (-1, 1):
            wx, wy = x + o[0] + e[0] * (a0 + q * 1.2), y + o[1] + e[1] * (a0 + q * 1.2) + gap - .5 * k
            T.dot(np.floor(wx), np.floor(wy), 'ne_railshine', 4.0)


# ---- the story in poses. s is where the middle of a car stands
LEN = {k: v[0] for k, v in CARS.items()}
TOPS = place('mid', 6.5)                                                      # a car that waits on the crest
END = {'mid': place('mid', 50.0), 'near': place('near', 57.0)}                # where the string of a track begins when it has been drawn on
PAIR = LEN['hopper'] + LEN['box'] + 2 * GAP
ONE = LEN['tank'] + GAP
SMALL = END['near'] - GAP - LEN['hopper'] / 2                                 # where the small car and the heavy one come to rest at last
HEAVY = END['near'] - 2 * GAP - LEN['hopper'] - LEN['box'] / 2
LAST = END['mid'] - GAP - LEN['tank'] / 2
SHORT = 10.0                                                                   # how much too short the small car stops
START = TOPS - 26


def tween(p, *keys):
    ps, vs = zip(*keys)
    return float(np.interp(p, ps, vs))


def yard(p):
    """Every car that stands or rolls at pose p: (kind, track, s)."""
    out = []
    drawn = tween(p, (0, 0), (2, 0), (11, PAIR - 1), (27, PAIR - 1), (28, PAIR))
    s = END['near'] - PAIR + drawn
    for i in range(6):
        k = 'hopper' if i % 2 else 'box'
        out.append((k, 'near', s + LEN[k] / 2))
        s += LEN[k] + GAP
    drawn = tween(p, (0, 0), (12, 0), (13, 1), (18, 1), (27, ONE))
    s = END['mid'] - 1 + drawn
    out.append(('covered', 'side', place('side', 59.0)))
    for i in range(5):
        out.append(('tank', 'mid', s + LEN['tank'] / 2))
        s += ONE
    # the tank car, and the next one on its way up
    out.append(('tank', 'mid', tween(p, (0, TOPS), (1, TOPS + 1), (2, TOPS), (4, TOPS + 5), (7, TOPS + 18), (10, LAST - 6), (11, LAST - 3), (12, LAST - 1), (13, LAST), (18, LAST), (27, LAST + ONE - 1))))
    if p >= 28:
        out.append(('tank', 'mid', tween(p, (27, START), (31, TOPS))))
    # the small car
    if 5 <= p:
        out.append(('hopper', 'near', tween(p, (5, START), (8, TOPS), (9, TOPS + 1), (10, TOPS), (12, TOPS + 6), (14, TOPS + 16), (16, SMALL - SHORT - 4), (17, SMALL - SHORT - 1), (18, SMALL - SHORT), (24, SMALL - SHORT), (25, SMALL - 6.5), (26, SMALL - 3.5), (27, SMALL - 1), (28, SMALL))))
    if 14 <= p:
        out.append(('box', 'near', tween(p, (14, START), (17, TOPS), (18, TOPS + 1), (19, TOPS), (21, TOPS + 7), (24, HEAVY - SHORT), (25, HEAVY - 6.5), (26, HEAVY - 3.5), (27, HEAVY - 1), (28, HEAVY))))
    return out


# ---- the ground
STOPS = ((0, 1.0), (12, 1.6), (25, 3.0), (28, 4.2), (32, 6.2), (37, 8.4))


FARSTRINGS = ((34, 38, 2, 3.8), (39, 44, 3, 3.2), (45, 48, 2, 4.0), (50, 55, 3, 3.4), (56, 57, 2, 3.0), (58, 63, 2, 3.8))
FARLIGHTS = (37, 43, 62)


def ground(T, art):
    up = LIFT[art]
    row = YY + up if art else YY
    stops = STOPS if not art else ((0, 1.2), (9, 2.0), (17, 3.6), (23, 6.0), (28, 8.4))
    s = sky_steps(stops, YY)
    T.put(YY >= 0, 'ne_yardblue', whole(s, 4))
    for x0, x1, y in ((6, 41, 13), (30, 63, 17), (0, 17, 20)) if art else ():  # three long soft bands of cloud
        T.put((np.abs(XX - (x0 + x1) / 2) < (x1 - x0) / 2 - 3 * np.abs(YY - y)) & (np.abs(YY - y) < 2), 'ne_yardblue', whole(s + .5, 4))
    f = row
    warm = (f >= 35) & (f < 40)
    T.put(warm, 'ne_spiredusk', whole(np.interp(f, (35, 39), (6.6, 8.4)), 4))
    for x0, x1, h, t in FARSTRINGS:                                           # strings of cars far off, on the tracks beyond
        T.put(box(x0, 40 - h - up, x1, 40 - up), 'ne_farbank', t)
        T.put(box(x0, 40 - h - up, x1, 40 - h - up), 'ne_farbank', t + 1.0)
    for x in FARLIGHTS:
        T.dot(x, 41 - up, 'ne_amberlamp', 6.0)
    T.put(f >= 40, 'ne_yardstone', whole(np.interp(f, (40, 64), (3.4, 2.2)) + .7 * (vn(XX / 5.0, YY * 1.4, 1.0, 5) - .5), 2))
    # the hill: a low bank that carries the rail
    x, y, _ = WAY['mid']
    top = np.interp(XX + .5, x, y)
    T.put((f + .5 >= top) & (f < 41 + (28 - XX) * .25) & (XX < 28), 'ne_yucca', whole(1.6 + .7 * (vn(XX / 3.0, YY * 1.4, 1.0, 9) - .5), 2))
    for name, t, two in (('far', 4.4, 0), ('mid', 5.6, 1), ('last', 4.8, 1), ('side', 4.8, 1), ('front', 6.0, 1), ('near', 6.6, 1)):
        rail(T, name, t, two, up)


def rail(T, name, t, two, up):
    """The two shining rails of a track, a step or two apart on the panel as the ground turns."""
    x, y, _ = WAY[name]
    q = np.arange(x[0], x[-1], .05)
    y = np.interp(q, x, y)
    gx, gy = np.gradient(q), np.gradient(y) / FLAT
    d = np.hypot(gx, gy)
    for side, tone in ((-1, t - 1.4), (1, t)) if two else ((0, t),):
        w = side * .95 * size(y) * np.clip((q - 26) / 10, 0, 1)
        for x0, u, v in zip(q, q - gy / d * w, y + gx / d * FLAT * w - up):
            if x0 > (31 if name == 'far' else 28) or name == 'mid':
                T.dot(np.floor(u), np.floor(v), 'ne_railshine', 7.4 if x0 < 26 else tone)


# ---- the signals: a short post with one round-cornered head and one lamp
LAMPS = {'hill': (22, 44), 'mid': (35, 40), 'near': (28, 55)}
GO = {'hill': ((1, 6), (9, 14), (18, 23)), 'mid': ((1, 11),), 'near': ((9, 16), (18, 28))}
POST = {'far': ['kkk', 'kLk', 'kkk', '.p.', '.p.'], 'high': ['kkk', 'kLk', 'kkk'] + ['.p.'] * 7,
        'close': ['.kk.', 'kLLk', 'kLLk', 'kkkk', '.pp.', '.pp.', '.pp.']}


def signal(T, name, p, up):
    x, foot = LAMPS[name]
    green = any(a <= p < b for a, b in GO[name])
    T.sprite(POST[{'near': 'close', 'mid': 'high'}.get(name, 'far')], x - 1, foot - up, {'k': ('ne_railshine', 1.0), 'L': ('ne_greenglass', 7.4) if green else ('ne_amberlamp', 6.6), 'p': ('ne_railshine', 3.6)})


# ---- the worker: 23 rows from the boots to the hard hat
SKIN = 'ne_skindeep'
WEAR = {'h': ('ne_paint_cream', 7.0), 'H': ('ne_paint_cream', 8.4), 'd': ('ne_paint_cream', 4.4), 's': (SKIN, 5.6), 'n': (SKIN, 6.4), 'm': (SKIN, 4.8), 'e': ('ne_hair', 0), 'r': ('ne_hair', 1.0), 'v': ('ne_orange', 5.0), 'V': ('ne_orange', 6.4), 'o': ('ne_orange', 3.2),
        'y': ('ne_cloth_yellow', 8.0), 'a': ('ne_sailcloth', 3.4), 'A': ('ne_sailcloth', 4.6), 'k': ('ne_sailcloth', 1.0), 'j': ('ne_denim', 3.6), 'J': ('ne_denim', 4.4), 'i': ('ne_denim', 2.0), 'b': ('ne_elmbark', 4.0), 'M': (SKIN, 6.0), 'c': ('ne_sailcloth', 6.0)}
HEAD = ['..hHHh...',
        '.hhHHHh..',
        '.dhhhhhhh',
        '.rrssss..',
        'rrrsses..',
        'rrrssssn.',
        '..rsmms..',
        '...ssss..']
BODY = ['..vVVVv..',
        '.ovVVVVv.',
        '.ovVVVVv.',
        '.ovvVVvv.',
        '.oyyyyyy.',
        '.ovvVVvv.',
        '..ovvvv..',
        '..jjjjj..']
LEGS = ['..ijjjj..',
        '..ij.jJ..',
        '..ij.jJ..',
        '..ij.jJ..',
        '..ij.jJ..',
        '..ij.jJ..',
        '..bb.bbb.']
BONE = 4.3                                                                    # both bones of both arms
HAND = {'low': (4.6, 4.4), 'mid': (6.4, 1.2), 'high': (6.6, -3.6)}            # the lantern hand, seen from its shoulder
LANTERN = ['.g.', 'g.g', 'kkk', 'LLL', 'LWL', 'kkk']
SWING = (0, 0, 1, 1, 0, 0, -1, -1)
WORK = {0: 'high', 8: 'mid', 15: 'low', 18: 'mid', 28: 'high'}
LEAN = {0: 0, 19: 1, 26: 0, 29: 1}


def elbow(who, a, c, bone, side):
    """The elbow between shoulder a and hand c for two bones of one length; side: 1 to the right of the way from a to c, -1 to the left. `who` names the arm in the error."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = float(np.hypot(dx, dy))
    if d > 2 * bone:
        raise ValueError(f'{who}: the hand at {c} is out of reach: {d:.1f} px for two bones of {bone}')
    h = float(np.sqrt(bone ** 2 - d * d / 4)) * side
    return (a[0] + c[0]) / 2 - dy / d * h, (a[1] + c[1]) / 2 + dx / d * h


def arm(T, who, a, c, bone, side, dark=0.0, r=.95):
    """A sleeve from shoulder a to hand c, both bones of one length, the elbow found; `who` names the arm when a hand is out of reach."""
    b = elbow(who, a, c, bone, side)
    on = along(a, b, r) | along(b, c, r)
    T.put(shifted(on, 0, 1) & ~on, 'ne_sailcloth', .4)
    T.put(on, 'ne_sailcloth', 3.4 - dark)
    T.put(on & ~shifted(on, 0, 1), 'ne_sailcloth', 4.4 - dark)
    return b


def worker(T, art, p):
    x, foot = 4, 61 - (3 if art else 0)
    lean, how = at_pose(LEAN, p), at_pose(WORK, p)
    hip = foot - 7
    a = (x + 7.0 + lean, hip - 5.6)
    c = (a[0] + HAND[how][0], a[1] + HAND[how][1])
    # the path along the edge of the yard, and the lantern's light on it
    bend = YY - foot - .07 * np.maximum(0, XX - 15) ** 2 - .8 * (vn(XX / 4.0, 0 * XX, 1.0, 4) - .5)
    path = (bend >= -1) & (bend < 3.6)
    T.put(path, 'ne_yardstone', whole(4.6 + 1.0 * (vn(XX / 2.4, YY, 1.0, 8) - .5) - .8 * (bend >= 2.6), 2))
    T.lift(((XX - 16) / 9) ** 2 + ((YY - foot) / 3.2) ** 2 < 1, 1.0)
    T.lift(((XX - 16) / 5) ** 2 + ((YY - foot) / 2.0) ** 2 < 1, .8)
    T.sprite(LEGS, x, foot, WEAR)
    s = (x + 1.6 + lean, hip - 6.2)
    arm(T, 'far', s, (x + 1.4, hip - .2), BONE, 1, 1.0, .7)                    # the other hand rests on the hip
    T.sprite(BODY, x, hip, WEAR)
    T.sprite(BODY[:4], x + lean, hip - 4, WEAR)
    T.sprite(['MM'], x + 1, hip, WEAR)
    bow = p >= 29
    T.sprite(HEAD, x + lean + bow, hip - 8 + bow, dict(WEAR, e=(SKIN, 3.6)) if bow else WEAR)
    arm(T, 'lantern', a, c, BONE, 1)
    hx, hy = int(c[0]), int(c[1])
    lamp = {'g': ('ne_railshine', 6.0), 'k': ('ne_elmbark', 3.0), 'L': ('ne_amberlamp', 8.0), 'W': ('ne_amberlamp', 9.6)}
    T.sprite(LANTERN[:2], hx, hy + 2, lamp)
    T.sprite(LANTERN[2:], hx + SWING[p % 8], hy + 6, lamp)                      # it swings slowly from its handle
    T.sprite(['MM', 'MM'], hx, hy, WEAR)


def scene(p, art):
    p %= BEATS
    T = Tones()
    ground(T, art)
    signal(T, 'mid', p, LIFT[art])
    for kind, track, s in sorted(yard(p), key=lambda c: at(c[1], c[2])[1]):
        car(T, kind, track, s, LIFT[art])
    for name in ('hill', 'near'):
        signal(T, name, p, LIFT[art])
    worker(T, art, p)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'cars on the hill')


if __name__ == '__main__':
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies={'blue hour': [(y, pk.shade('ne_yardblue', s)) for y, s in STOPS]})
    pk.finish(problems, code)
