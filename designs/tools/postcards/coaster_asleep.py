"""coaster-asleep: a great white wooden roller coaster before the season, one worker with a lamp on the lift hill, and four gulls that ride in the parked train; the Ohio shore of Lake Erie, for 11 March.

The picture. A straight lift hill climbs from the left to a rounded top, drops steeply and starts on a second, lower hill that runs out of the picture. White timber stands under it: a few posts, long braces that lean one way in each panel, fading toward the ground. Behind lies the grey lake with a rim of old ice. In front, large, three open cars of a faded teal train stand at the platform, their lap bars down. The platform's globe lamp is dark; the only warm light is the worker's.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The worker climbs the stairs beside the track, one hand on the rail, the lamp low. A gust comes off the lake, and the gulls throw their wings up like riders at the top of the hill. The one in the last car is late: it is alone with its wings up when the others have folded theirs, and its neighbour looks round. The worker has turned at the noise and lifts the lamp toward the train, then comes down some steps to see. By then four gulls look straight ahead as if nothing had happened, and the front one shakes itself.

How the loop closes. The worker has walked down exactly the steps climbed before, turns, and goes on up. At both turns the lamp stays in the hand on the downhill side and the other hand keeps the rail. The gust has blown out, every wing is folded, and the train has not moved.

The face. The hill is lower and stands below row 28; clock and date are on plain dawn sky in the light text pair, and nothing changes behind them.

The hour. It is the half hour before sunrise, not after it: at pale dawn neither text pair is safe, and white timber and a small lamp are lost on a pale sky. On the slate of early dawn both show, and the sky still turns pearl grey over the water.

Facts, each from a page that was read. Wikipedia, on a wooden out-and-back coaster of 1964 on this shore: 78 feet high, a drop of 72 feet, a chain lift, trains of four cars with riders two across in three rows. Roller Coaster DataBase, on another wooden coaster: a steepest angle of 55 degrees, lap bars. WCPO Cincinnati: crews walk the wooden track on foot every day before the gates open, from about 6 in the morning, and rebuild parts in the off-season. The blog of a park farther along the lake: a daily walk at 6, with the lift hill last, walked downward, on a narrow catwalk. Coaster101: handrails, stairs and catwalks are examined too. WXYZ Detroit: the largest park of this shore opened on 9 May in 2026. timeanddate.com: at Sandusky the sun rises at 6:48 on 11 March 2028, civil twilight begins at 6:20. Wikipedia, on Lake Erie: ice used to close it to ships from December to early April; the U.S. National Ice Center, on 2018: the western basin cleared after late February while ice stayed along the southern shore into April. Wikipedia, on the ring-billed gull: 43 to 54 cm long, a wingspan of 105 to 117 cm, white head and underparts, silver grey back, black wing tips, yellow bill with a black ring.

Sizes. The hill is 31 px from ground to top on the art version, 1.3 px to the metre for a hill of 24 m, and 14 px on the face. The lift climbs at 34 degrees on the art version and 27 on the face. The train is nearer to us and has a scale of its own: a car is 23 px long, a gull 10 px long and 7 px high above the car's side.

Where it departs from them. The worker is 11 px, 4.8 times life beside the art version's hill, or there would be a dot with a light. The gulls are about three times life beside the train. A car shows two rows of seats and not three. The bill's black ring is smaller than a pixel. The iris is yellow in life and a dark pixel here. The stairs have one step where the real ones have ten or more.

New here: the ramps `oh_greydawn`, `oh_greylake`, `oh_shorerime`, `oh_oldteal`, `oh_gullgrey`, `oh_wintersand` and `oh_oldgrass`; the track as one smooth curve `curve` with `stroke`; `coaster`, `stairs` and `rail`; `gull` in five poses; `arm` with two bones of one length.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'coaster-asleep'
FRAMES, SPEED = 48, 200
META = {"title": "Coaster Asleep", "category": "creative",
        "description": "Lake Erie in March, before the season. A great white wooden coaster stands empty, a worker with a lamp climbs the lift hill, and gulls sit in the parked train. A gust comes off the lake and up go the wings, one a moment too late. "
                       "#lakeerie #rollercoaster #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'oh_furnace': pk.make_ramp(['#48101E', '#A82C14', '#F06410', '#FFA02C', '#FFDC78', '#FFFCE2']),
    'oh_coasterwood': pk.make_ramp(['#343C54', '#646C80', '#949A9E', '#C2C2B8', '#E6E2D2', '#FEFCF0']),
    'oh_greydawn': pk.make_ramp(['#343A4C', '#555D6E', '#7F8692', '#B0AFAD', '#DCD2C2', '#FAF0DC']),
    'oh_oldteal': pk.make_ramp(['#142A38', '#234E5A', '#3E7E82', '#74ACA6', '#B2D2C6', '#EEF6EA']),
    'oh_gullgrey': pk.make_ramp(['#161A2A', '#3E4658', '#76808E', '#AEB6BC', '#E4E6E2', '#FFFFFA']),
    'oh_greylake': pk.make_ramp(['#1C2638', '#354255', '#56667A', '#8393A2', '#B6C1C8', '#F0F0E8']),
    'oh_shorerime': pk.make_ramp(['#34405A', '#5C6C86', '#8C9CB0', '#B6C2CC', '#DCE2E0', '#FBFAF2']),
    'oh_wintersand': pk.make_ramp(['#24222C', '#45403F', '#6E665A', '#9A8E78', '#C8BCA0', '#F0E8D0']),
    'oh_oldgrass': pk.make_ramp(['#28262A', '#4C463C', '#786C50', '#A6966E', '#CFC096', '#F2E8CA']),
    # ---- carried over through the Netherlands's opener from earlier series, colours unchanged
    'oh_elmbark': pk.make_ramp(['#1A1826', '#38323E', '#625A58', '#94897A', '#C8BCA0', '#F0E8CC']),
    'oh_skindeep': pk.make_ramp(['#1C0E22', '#42222E', '#6E3E38', '#A0654E', '#D29C7A', '#F8DABC']),
    'oh_tulipyellow': pk.make_ramp(['#4A3A12', '#947214', '#E0B41A', '#FFDC38', '#FFEE92', '#FFFBE0']),
    'oh_gatesteel': pk.make_ramp(['#1C2638', '#3C4C62', '#66788A', '#98A6AE', '#CCD2CE', '#F6F4E8']),
    'oh_blackiron': pk.make_ramp(['#0C0A14', '#221C24', '#40363A', '#6E5E58', '#AE9884', '#F0DEC2']),
    'oh_cranberry': pk.make_ramp(['#1E0A1E', '#4A1230', '#821C3C', '#BE3448', '#E87A78', '#FCD0C4']),
    'oh_greystone': pk.make_ramp(['#282A44', '#504E60', '#7E7878', '#ACA294', '#D6CAB0', '#F8EED2']),
    'oh_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'oh_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
})
# drawn in quarter steps
FINE = ('oh_greydawn',)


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


# ---- the plan of each version
# track: nodes (column, row, slope) of the smooth curve; posts: columns of the timber posts; lift: the columns with stairs and a rail; far: the lake's horizon; shore, land: where ice and ground begin
PLAN = {True: dict(track=[(-6, 38, -2 / 3), (33, 12, -2 / 3), (39, 9.6, 0), (47, 24, 2.5), (54, 35.4, 0), (63, 29, -.8), (70, 25, 0)], lift=(-3, 34), start=19,
                   posts=(6, 15, 23, 32, 40, 46, 57), far=31, shore=38, land=41, foot=58),
        False: dict(track=[(-6, 54, -1 / 2), (34, 34, -1 / 2), (40, 32, 0), (47, 39.6, 1.6), (53, 43.2, 0), (61, 38.6, -.75), (70, 35, 0)], lift=(-3, 35), start=9,
                    posts=(6, 15, 23, 32, 40, 46, 57), far=39, shore=43, land=46, foot=60)}


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


# ---- the coaster
def curve(art):
    """The track as a dense row of points with its normals: straight up the lift, a rounded top, a steep drop and the start of a second hill."""
    X, Y = [], []
    q = PLAN[art]['track']
    for (x0, y0, m0), (x1, y1, m1) in zip(q, q[1:]):
        t = np.linspace(0, 1, 160, endpoint=False)
        h = x1 - x0
        X.append(x0 + h * t)
        Y.append((1 + 2 * t) * (1 - t) ** 2 * y0 + t * (1 - t) ** 2 * h * m0 + t * t * (3 - 2 * t) * y1 + t * t * (t - 1) * h * m1)
    x, y = np.concatenate(X), np.concatenate(Y)
    dx, dy = np.gradient(x), np.gradient(y)
    n = np.hypot(dx, dy)
    return x, y, -dy / n, dx / n


def stroke(x, y):
    """The pixels of a curve one pixel wide, without doubled corners."""
    pts = []
    for a, b in zip(np.floor(x).astype(int), np.floor(y).astype(int)):
        if not pts or pts[-1] != (a, b):
            pts.append((a, b))
    out = []
    for i, q in enumerate(pts):
        if out and i + 1 < len(pts) and abs(pts[i + 1][0] - out[-1][0]) == 1 and abs(pts[i + 1][1] - out[-1][1]) == 1:
            continue
        out.append(q)
    return out


def coaster(T, art):
    P = PLAN[art]
    x, y, nx, ny = curve(art)
    top = np.full(N, 99.0)
    for a, b in stroke(x, y):
        if 0 <= a < N:
            top[a] = min(top[a], b)
    fade = lambda v: 6.4 - 2.6 * np.clip((v - top.min() - 6) / (P['land'] - top.min() - 6), 0, 1)
    posts = P['posts']
    for i, (a, b) in enumerate(zip((-4,) + posts, posts + (68,))):            # long braces, all of one panel leaning one way
        rise = 1.15 * (b - a)
        for v in np.arange(P['land'] - (1 if i % 2 else 5), 0, -11):
            for c in range(max(a + 1, 0), min(b, N)):
                u = (c - a) / (b - a)
                y0, y1 = (v - rise * u, v - rise * (u + 1 / (b - a))) if i % 2 else (v - rise * (1 - u), v - rise * (1 - u - 1 / (b - a)))
                T.put((XX == c) & (YY >= round(min(y0, y1))) & (YY < max(round(max(y0, y1)), round(min(y0, y1)) + 1)) & (YY > top[c] + 2) & (YY < P['land']), 'oh_coasterwood', whole(fade(YY) - 1.0, 2))
    for i, a in enumerate(posts):
        T.put((XX == a) & (YY > top[a] + 1) & (YY < P['land'] + 1), 'oh_coasterwood', whole(fade(YY) + (.5 if i % 2 else 0), 2))
    for d, s in ((2, 6.0), (1.5, 6.0), (.6, 8.2), (1, 8.2)):                                         # the pale beam under the track
        for a, b in stroke(x + d * nx, y + d * ny):
            T.dot(a, b, 'oh_coasterwood', s)
    for a, b in stroke(x, y):
        T.dot(a, b, 'oh_elmbark', 1.6)


def stair(art, x):
    """The row of the walkway beside the track at a column."""
    x0, y0, m = PLAN[art]['track'][0]
    return y0 + m * (x + .5 - x0)


def stairs(T, art):
    a, b = PLAN[art]['lift']
    run = 3 if art else 4
    for x in range(max(0, a), b + 1):
        y = int(np.floor(stair(art, x // run * run + run / 2 - .5)))
        T.dot(x, y + 1, 'oh_coasterwood', 9.4)
        T.dot(x, y + 2, 'oh_coasterwood', 7.0 if x % run else 5.4)
    for x in range(max(0, a), b + 1):
        T.dot(x, np.floor(stair(art, x)), 'oh_elmbark', 1.6)


def grip(art, x):
    """The row of the handrail at a column."""
    return int(np.floor(stair(art, x))) - 4


def rail(T, art, posts):
    """The handrail: beside the stairs, on over the top and down to the track again. Its few posts stand on the track's side, behind the worker."""
    first, end = (0, 44) if art else (4, 45)
    x, y, _, _ = curve(art)
    for a, b in stroke(x, y - 4):
        if first <= a <= end:
            if not posts:
                T.dot(a, b, 'oh_coasterwood', 5.6)
            elif a % 9 == 1 and a < 33:
                for j in range(1, 4):
                    T.dot(a, b + j, 'oh_coasterwood', 4.6)


# ---- lake, shore and ground
def country(T, art, p):
    P = PLAN[art]
    f = P['far']
    stops = ((0, 1.6), (12, 2.3), (f - 9, 4.0), (f, 6.0)) if art else ((0, 1.2), (26, 2.1), (f - 7, 3.4), (f, 6.0))
    T.put(YY >= 0, 'oh_greydawn', whole(np.interp(YY, *zip(*stops)), 4))
    free = ~np.isin(XX, [a + i for a in (2, *P['posts']) for i in (-1, 0, 1)])         # no light line touches a post, or the two make a cross
    slow = p // 4 % 8                                                         # the light lines creep one pixel at a time
    T.put(YY >= f, 'oh_greylake', whole(np.interp(YY, (f, P['shore']), (4.0, 2.8)) + 1.0 * (vn((XX + slow * (YY % 2 * 2 - 1)) / 5, YY * 1.7, 1.0, 5) > .66) * free, 2))
    gust = at_pose(GUST, p)
    if gust:                                                                  # the gust roughens the water
        T.put(free & (YY > f) & (YY < P['shore'] + 1) & (vn((XX + 5 * p) / 5, YY * 1.7, 1.0, 46) > .7), 'oh_greylake', 6.0)
    ice = P['shore'] + np.round(2.4 * (vn(XX / 6, 0 * XX, 1.0, 8) - .3))
    T.put(YY >= ice, 'oh_shorerime', whole(6.2 - 1.3 * (YY - ice) + 1.0 * (vn(XX / 3, YY, 1.0, 9) - .5), 2))
    land = P['land'] + np.round(1.4 * (vn(XX / 7, 0 * XX, 1.0, 18) - .5))
    T.put(YY >= land, 'oh_wintersand', whole(2.9 + .9 * (vn(XX / 9 + YY / 6, YY / 4, 1.0, 12) - .5), 2))
    T.put((YY >= land) & (vn(XX / 8 - YY / 5, YY / 4, 1.0, 33) > .55) & (XX > 4), 'oh_oldgrass', whole(2.3 + .8 * (vn(XX / 5 + YY / 3, YY / 3, 1.0, 34) - .5), 2))      # old grass, pressed flat
    T.put((YY > land + 1) & (vn(XX / 6.5, YY / 1.6, 1.0, 71) > .74), 'oh_shorerime', whole(3.6 + 1.4 * vn(XX / 3, YY, 1.0, 72), 2))      # the last snow in the grass


GUST = {0: 0, 10: 1, 17: 0}
STREAKS = ((70, .30, 5), (84, .62, 4), (96, .12, 4), (108, .78, 6), (118, .45, 4))


def streaks(T, art, p):
    """Fine snow blown in from the lake: a few short level dashes that cross from right to left."""
    P = PLAN[art]
    if at_pose(GUST, p):
        for x, h, long in STREAKS:
            a = x - 12 * (p - 9)
            y = round((14 if art else 29) + h * (P['land'] + 5 - (14 if art else 29)))
            run = [a + i for i in range(long) if min(abs(a + i - b) for b in P['posts']) > 1]          # it passes behind the posts with a gap on each side
            for c in run if len(run) > 2 else ():
                T.dot(c, y, 'oh_shorerime', 6.4 if c < a + long - 2 else 5.0)


# ---- the station and the train
def station(T, art):
    f = PLAN[art]['foot']
    T.put(box(0, f - 12, 63, f), 'oh_elmbark', 1.7)
    T.put(box(0, f - 12, 63, f - 12), 'oh_elmbark', 4.4)
    T.put(box(0, f + 1, 63, 63), 'oh_wintersand', 1.4)                        # ballast in shadow
    for i, x in enumerate(range(-2, 64, 6)):                                  # the ends of the ties, four pixels of timber to two of gap, right under the rail
        T.put(box(x, f + 2, x + 3, f + 4), 'oh_wintersand', 4.4 + .5 * (i * 5 % 3 - 1))
    T.put(box(0, f + 1, 63, f + 1), 'oh_gatesteel', 6.6)                      # the rail, under the wheels


def lamp(T, art):
    f = PLAN[art]['foot'] - 12
    x = 2
    T.put(box(x, f - 8, x, f), 'oh_blackiron', 2.4)
    T.dot(x, f - 13, 'oh_blackiron', 2.4)
    T.put(box(x - 2, f - 11, x + 2, f - 10) | box(x - 1, f - 12, x + 1, f - 9), 'oh_greystone', 4.0)      # a round globe of milk glass, dark: nobody has lit it since autumn
    T.put(box(x - 1, f - 12, x, f - 11), 'oh_greystone', 5.4)


SEATS = (8, 20, 32, 44, 56)


def train(T, art):
    """Three open cars, two rows each, the front one with a rounded nose; the last runs out of the picture."""
    f = PLAN[art]['foot']
    for x in SEATS:                                                           # seat backs, behind the riders
        T.put(box(x - 6, f - 8, x - 5, f - 4), 'oh_oldteal', 2.4)
        T.put(box(x - 6, f - 9, x - 5, f - 9), 'oh_oldteal', 4.4)


def sides(T, art):
    f = PLAN[art]['foot']
    for a, b in ((-9, 13), (15, 37), (39, 62)):
        for x in range(max(a, 0), b + 1):
            u = (x - a) % 12
            hi = f - (6 if u < 2 or u > 9 else 4)
            if b == 62 and x > 57:                                            # the rounded nose
                hi = f - 7 + (1, 0, 0, 1, 3)[x - 58]
            lo = f - 1 if a + 1 <= x <= b - (2 if b == 62 else 1) else f - 2
            for y in range(hi, lo + 1):
                T.dot(x, y, 'oh_oldteal', 7.2 if y == hi else 5.0 if y < lo else 3.4)
    for x in (4, 18, 33, 43, 57):
        T.put(box(x, f - 1, x + 2, f), 'oh_blackiron', 1.6)


# ---- the gulls: w white, W shaded white, g grey back, G its shade, k wing tip, y bill, e eye
GULL = dict(w=('oh_gullgrey', 9.4), W=('oh_gullgrey', 7.8), g=('oh_gullgrey', 5.8), G=('oh_gullgrey', 4.6), k=('oh_gullgrey', .6), y=('oh_tulipyellow', 5.6), e=('oh_gullgrey', .4))
BIRD = {'sit': ['.....www...', '....wwewy..', '....www....', '..ggGwww...', '.kggGwwww..', 'kkGggGwww..', 'k.GGggwwW..'],
        'back': ['.....www...', '....ywew...', '.....www...', '..ggGwww...', '.kggGwwww..', 'kkGggGwww..', 'k.GGggwwW..'],
        'low': ['...........', '....www....', '..gwwewy...', '.ggGwwww...', 'kggGgwwww..', 'kkGggGwwww.', 'kkGGggwwWw.'],
        'half': ['.....www...', '....wwewy..', 'k...www...k', 'kGg.www.gGk', '.GggGwGggG.', '..GgwwwgG..', '...wwwww...'],
        'up': ['k.........k', 'kG.......Gk', 'gGG.....GGg', '.gGG...GGg.', '.ggGwwwGgg.', '..ggwwewy..', '...gwwwwg..', '...wwwww...', '...wwwww...', '....wwWw...']}


def gull(T, art, x, how):
    f = PLAN[art]['foot']
    T.sprite(BIRD[how], x - 5, f - 5, GULL)
    T.put(box(x + 1, f - 6, x + 4, f - 6), 'oh_gatesteel', 6.0)                # the lap bar is down


# ---- the worker: h helmet, s skin, c jacket, d its shade, t trousers, b boot
MAN = dict(h=('oh_tulipyellow', 5.6), H=('oh_tulipyellow', 3.6), s=('oh_skindeep', 5.2), c=('oh_cranberry', 4.6), d=('oh_cranberry', 3.4), r=('oh_hair', .8), t=('oh_denim', 3.6), b=('oh_hair', 1.2))
HEAD = {'side': ['hhh..', 'hhhH.', 'rss..', 'rss..'], 'front': ['.hhh.', '.hhh.', '.sss.', '.sss.']}
BONE = 2.12                                                                   # each half of an arm, in pixels
ARMS = {}


def arm(T, name, a, c, bend, tone):
    """Shoulder a, hand c: two bones of one length, the elbow solved on the side `bend`; the build stops at a hand out of reach."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = float(np.hypot(dx, dy))
    assert .5 < d <= 2 * BONE + .02, (name, a, c, d)
    h = np.sqrt(max(0, BONE ** 2 - d * d / 4))
    e = (a[0] + dx / 2 - bend * dy / d * h, a[1] + dy / 2 + bend * dx / d * h)
    ARMS.setdefault(name, []).append((a, e, c))
    for (x0, y0), (x1, y1) in ((a, e), (e, c)):
        for u in (0, .5, 1):
            T.dot(np.floor(x0 + (x1 - x0) * u + .5), np.floor(y0 + (y1 - y0) * u + .5), 'oh_cranberry', tone)
    T.dot(c[0], c[1], 'oh_skindeep', 6.2)
    return c


# what the worker does, by pose: steps above the start, face (1 up the hill, -1 down it, 0 toward us), lamp held low or lifted
WALK = {**{p: (p, 1, 'low') for p in range(10)}, 10: (9, 1, 'low'), 14: (9, 0, 'low'), 15: (9, -1, 'low'), 16: (9, -1, 'lift'), 20: (9, -1, 'low'), **{21 + i: (8 - i, -1, 'low') for i in range(9)}, 30: (0, 0, 'low')}


def worker(T, art, p):
    """Eleven rows, on the stairs behind the handrail. Returns the place of the lamp."""
    up, face, how = at_pose(WALK, p)
    x = PLAN[art]['start'] + up
    y = int(np.floor(stair(art, x + 1)))
    walk = p != 0 and face and at_pose(WALK, p - 1)[0] != up and up % 2
    legs = ['.tt.', 't.t.', 'b.b.'] if walk else ['.tt.', '.tt.', '.bb.']
    hand = {('low', 1): (x - 1, y - 2), ('low', -1): (x - 2, y - 5), ('lift', -1): (x - 2, y - 7), ('low', 0): (x - 1, y - 2)}[how, face]
    if face > 0:                                                              # the far arm hangs, the lamp low over the steps
        arm(T, 'far', (x, y - 6), hand, 1, 3.4)
    T.sprite(HEAD['side' if face else 'front'] + [r + '.' for r in ['cccc', 'cccc', 'dccc', '.cc.']] + [r + '.' for r in legs], x - (1 if face < 0 else 0), y, MAN, flip=face < 0)
    if face < 0:                                                              # held out before the chest, or lifted
        arm(T, 'far', (x + 1, y - 6), hand, -1, 5.6)
    return hand, (x, y, face, how)


def near_arm(T, art, who, over=False):
    x, y, face, how = who
    if not face and over:                                                     # toward us: the lamp hangs at one side, clear of the legs
        arm(T, 'far', (x, y - 6), (x - 1, y - 2), 1, 5.0)
    g = {1: x + 4, 0: x + 5, -1: x - 1}[face]
    c = (g, grip(art, g))
    if over:                                                                  # the hand closes over the rail, the sleeve is behind it
        T.dot(*c, 'oh_skindeep', 6.2)
    else:
        arm(T, 'near', ({1: x + 1, 0: x + 3, -1: x}[face], y - 6), c, face or 1, 5.8)


def lantern(T, hand):
    x, y = hand[0] - 1, hand[1]
    T.put(box(x, y + 1, x + 1, y + 2), 'oh_furnace', 8.0)
    T.put(box(x, y + 2, x, y + 2), 'oh_furnace', 6.0)


def glow(im, T, hand):
    """The one warm light: on timber and jacket most, a breath of it in the air."""
    d = np.hypot(XX - hand[0] - .5, YY - hand[1] - 1.5)
    k = np.clip(1 - d / 6.5, 0, 1) ** 1.3 * np.where(T.isa('oh_coasterwood', 'oh_elmbark'), .75, .3)
    k = np.where(T.isa('oh_furnace', 'oh_skindeep', 'oh_tulipyellow'), 0, k)[..., None]
    return im * (1 - k) + np.minimum(255, im * np.array([1.25, .95, .6]) + np.array([90, 48, 0])) * k


# what each gull does, by pose
FLOCK = {8: {0: 'sit', 5: 'back', 9: 'sit', 15: 'half', 16: 'up', 20: 'half', 21: 'sit'},
         32: {0: 'sit', 12: 'half', 13: 'up', 17: 'half', 18: 'sit', 19: 'back', 23: 'sit'},
         44: {0: 'back', 3: 'sit', 12: 'half', 13: 'up', 18: 'half', 19: 'sit', 28: 'back'},
         56: {0: 'sit', 11: 'half', 12: 'up', 17: 'half', 18: 'sit', 24: 'low', 25: 'sit', 26: 'low', 27: 'sit'}}


def scene(p, art):
    p %= BEATS
    T = Tones()
    country(T, art, p)
    streaks(T, art, p)
    coaster(T, art)
    stairs(T, art)
    rail(T, art, True)
    hand, who = worker(T, art, p)
    near_arm(T, art, who)
    rail(T, art, False)
    near_arm(T, art, who, True)
    lantern(T, hand)
    station(T, art)
    lamp(T, art)
    train(T, art)
    for x, does in FLOCK.items():
        gull(T, art, x, at_pose(does, p))
    f = PLAN[art]['foot']
    T.put(box(21, f - 6, 24, f - 6), 'oh_gatesteel', 6.0)                     # and over the one empty seat
    sides(T, art)
    im = np.zeros((N, N, 3))
    T.lay(im)
    return glow(im, T, hand)


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'coaster asleep')


if __name__ == '__main__':
    skies = {'dawn sky': [(y, pk.shade('oh_greydawn', s)) for y, s in ((0, .6), (26, 1.7))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
