"""engine-test: a rocket engine roars on its test stand beyond the pines, and two egrets lift from the canal while a third stays and fishes; near the Mississippi coast, for 27 February 2028, on a 64x64 LED panel.

The picture. A soft grey-gold afternoon. Well back over a dark line of pines stands a tall pale-grey tower with open bays and a crane's short arm. Low in it hangs the bell of one engine, and from it a slim white-gold flame goes down onto a sloping steel deflector, which turns it to the left. There a long low cloud of white steam rolls out over the trees, warm where the flame lights it. In front lies a quiet canal between banks of brown grass, with three white egrets.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). A curl of steam comes out, the flame lights and the cloud swells, all in silence for the birds. A good two seconds later the sound reaches the canal: ripples shiver on it, two egrets look up, crouch and leap. The third has heard it before. It stays hunched until the others are away, then has the fishing to itself, takes a small silver fish and swallows it.

How the loop closes. The two leave at the left edge, pass small over the far bank to the right and come in again at the right edge, large. The engine has stopped by then, and the cloud thins and drifts off puff by puff. They land one after the other where they stood, and the next curl of steam comes out. Frame 0 lies in the middle of the roar, so the seam is an ordinary step. The canal has more than one fish.

The face. The same scene with a lower stand at the right and a lower cloud: clock and date stand in the dark text pair on plain sky, and nothing changes above row 28 between columns 10 and 54.

Facts, each from a page that was read. The space agency's fact sheet on the A-1 test stand in Hancock County: the stand is 158 feet high above ground, holds one engine upright with its thrust downward, water cools a flame deflector that turns the exhaust out of the stand, and the steam forms a billowing cloud often mistaken for smoke. The same agency on its tugboats: a canal system of seven and a half miles leads past the stands. Wikipedia on the centre: a wide buffer zone lies around it. Mississippi Forestry Commission: slash pine 60 to 100 feet, longleaf and loblolly 80 to 100. Wikipedia on the great egret: 80 to 104 cm long, up to 1 m tall, bill yellow, legs black, neck drawn in when it flies. Everglades National Park: the same bill, legs and neck, and it feeds along waterways. Arizona Highways: about two wingbeats a second.

Sizes. The tower is 28 px high without its crane on the face and 37 px on the art version, 0.58 and 0.77 px to the metre. The near egrets stand 14 px high and are 12 px long from bill to tail, about 14 px to the metre, which fits birds close to a low bank and a stand far behind them.

Where it departs from them. The pines are at most 9 px on the face and 13 px on the art version; at the distance of the stand they would be 11 to 23, and nearer ones more: they are cut down so that the cloud and the flame stay in view. The two egrets on the far side are 7 px long, about twice their size there. The wings beat at 0.8 a second. A test of minutes is told in five seconds. The tower is our own simple shape, with one slant in each bay; it carries no marks, and no rocket stands in it.

Set here for the series: the dark text pair on a built sky of ms_greygold; `pine`, `pines`, `puffs`, `steam`, and the egrets of `FLY`, `STAND` and `SMALL`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'engine-test'
FRAMES, SPEED = 48, 200
META = {"title": "Engine Test", "category": "creative",
        "description": "Beyond the pines near the Mississippi coast a rocket engine is held down on its test stand and lit. It roars for a few seconds, a long white cloud of steam rolls out over the trees, and when the sound reaches the canal the egrets are up and away. All but one, who has heard it before and now has the fishing to itself. "
                       "#rocketengine #mississippi #egret #pixelart"}
# the series' dark text pair, for grey-gold afternoons
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
    # ---- new in this series
    'ms_carngold': pk.make_ramp(['#3C1C30', '#80481E', '#C8861C', '#F2B830', '#FFE07C', '#FFF8D0']),
    'ms_greygold': pk.make_ramp(['#5E6C86', '#8A96A2', '#B4B6AE', '#D8CAA4', '#F0DEAC', '#FFF4D4']),
    'ms_deltafield': pk.make_ramp(['#2C2034', '#54403E', '#82644A', '#B08E60', '#D8BC88', '#F6E6BE']),
    'ms_darkpine': pk.make_ramp(['#0A1A26', '#14323A', '#28504A', '#4E7658', '#92A270', '#E2DCA6']),
    'ms_enginesteam': pk.make_ramp(['#5A6884', '#8E9AAC', '#BEC2C2', '#E2DCCE', '#F8F0DC', '#FFFCF0']),
    'ms_hotflame': pk.make_ramp(['#6A1C1A', '#C2441A', '#F68420', '#FFC24A', '#FFECA0', '#FFFEEE']),
    # ---- carried over through Mexico's opener from earlier series, colours unchanged
    'ms_swan': pk.make_ramp(['#40507E', '#7C8CB4', '#B2BCD0', '#DEDEDE', '#F6F0E2', '#FFFDF4']),
    'ms_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
})
# drawn in quarter steps
FINE = ('ms_greygold',)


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


def sky_steps(stops, rows):
    """The sky's step at each row, from (row, step) stops."""
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])


# ---- the plan of each version

# stand: left and right column of the tower, its top row; reach: how far the steam rolls; high: how high its puffs climb; sky: (row, step) stops
PLAN = {
    True: dict(stand=(44, 55), top=7, reach=44, high=14.5, crest=20, floor=13, sky=[(0, 1.6), (10, 1.8), (20, 2.4), (30, 3.8), (43, 6.0)]),
    False: dict(stand=(50, 60), top=16, reach=49, high=7.0, crest=29, floor=29, sky=[(0, 1.9), (12, 2.3), (25, 3.4), (33, 4.6), (43, 6.2)]),
}
FOOT = 43                                                                     # row where the stand meets the ground: the horizon
BANK = 48                                                                     # the canal's far edge


def at_pose(table, p):
    return table[max(q for q in table if q <= p)]


def along(a, b, r):
    """The pixels within r of the line from a to b."""
    ax, ay = a
    dx, dy = b[0] - ax, b[1] - ay
    t = np.clip(((XX + .5 - ax) * dx + (YY + .5 - ay) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
    return np.hypot(XX + .5 - ax - t * dx, YY + .5 - ay - t * dy) <= r


# ---- what never moves
def sky(T, art):
    T.put(XX >= 0, 'ms_greygold', sky_steps(PLAN[art]['sky'], YY))
    if art:                                                                   # long thin cloud, a shade lighter than the sky
        for x0, x1, y in ((3, 20, 9), (8, 27, 10), (22, 34, 5), (57, 63, 16)):
            T.lift(box(x0, y, x1, y), .8)


def pine(T, x, foot, tall, step):
    """One pine far off: a thin trunk under a ragged crown that tapers to its top, a little lighter on the right."""
    for j in range(tall):
        y = foot - tall + 1 + j
        u = j / tall
        w = 0 if j == 0 else 1 if u < .34 or u > .78 else 2 if (j + x) % 3 else 1
        T.put(box(x - w, y, x + w, y), 'ms_darkpine', step)
        if w and j % 2:
            T.dot(x + w, y, 'ms_darkpine', step + .9)


def pines(T, x0, x1, foot, tall, step, seed, room=3):
    """A line of pines of unequal height over a dark understorey."""
    T.put(box(x0, foot - tall // 3, x1, foot), 'ms_darkpine', step - .4)
    x = x0
    while x <= x1:
        near = min(1.0, (x1 + 3 - x) / 12)                                    # lower toward the open ground at the right
        pine(T, x, foot, round((.45 + .55 * near) * tall * (.66 + .5 * float(_hash(x, 3, seed)))), step + .5 * float(_hash(x, 7, seed)))
        x += room + int(2.2 * _hash(x, 9, seed))


def stand(T, art):
    """The test stand: a massive tower of solid panels with open bays, one slant in each, both leaning the same way, and a crane's short arm on top. It stands on a broad pier at the right;
    to the left of the pier its foot is open to the air, and there the engine hangs over the deflector."""
    P = PLAN[art]
    a, b = P['stand']
    top = P['top']
    S = 'ms_steel'
    under = FOOT - 9                                                          # the tower's belly, over the flame
    T.put(box(a, top + 3, b, under), S, 7.0)
    T.put(box(b - 3, top + 3, b, under), S, 9.0)                              # the side to the light
    # open bays: the sky shows through
    y = top + 5
    tall = 7 if art else 4
    while y + tall <= under - 3:
        bay = box(a + 2, y, b - 5, y + tall - 1)
        T.put(bay, 'ms_greygold', np.interp(YY, *zip(*P['sky'])) + .3)
        T.put(along((a + 2.5, y + .5), (b - 4.5, y + tall - .5), .6) & bay, S, 5.0)       # rising to the left and paler than the decks: no Z
        T.put(box(a - 1, y + tall, b - 4, y + tall), S, 4.0)                  # a deck, jutting out on the left only
        y += tall + 1
    T.put(box(a + 3, top + 1, b - 1, top + 2), S, 7.8)
    T.put(box(b - 4, top - 1, b - 3, top), S, 4.4)
    T.put(along((b - 3, top - .2), (min(b + 6, 63), top - 3.8), .55), S, 2.8)
    # the pier, and a dark wall just behind the flame
    T.put(box(b - 9, under + 1, b + 1, FOOT + 1), S, 1.2)
    T.put(box(b - 4, under + 1, b + 1, FOOT + 1), S, 7.0)
    T.put(box(b - 2, under + 1, b + 1, FOOT + 1), S, 9.0)
    T.put(box(a - 2, under, b + 1, under), S, 3.2)
    # the deflector: a dark steel slope that turns the jet to the left
    for j, x in enumerate(range(b - 5, a - 3, -1)):
        T.put(box(x, FOOT - max(0, 3 - j), x, FOOT + 1), S, 3.4)


def land(T, art):
    T.put(YY >= FOOT, 'ms_deltafield', 3.0 + .4 * (YY - FOOT) / 5)
    T.lift((YY == FOOT) | (_hash(XX // 3, YY, 4) > .72) & (YY > FOOT) & (YY < BANK), .7)


def canal(T, art, t):
    edge = BANK + (vn(XX, 0, 7, 3) > .55)
    on = YY >= edge
    T.put(on, 'ms_steel', 1.6 + 1.5 * np.clip((YY - BANK) / 13, 0, 1))
    T.put(on & (YY <= edge + 1), 'ms_darkpine', 1.6)                          # the pines and the bank in it
    for y in range(BANK + 3, N, 2):                                           # dull sky in it, as level dashes
        T.lift(on & (YY == y) & (vn(XX, y * 3, 5, 8) > .58), .7)
    if 7 <= t <= 19:                                                          # the sound shivers on it: short dashes that shift every other pose
        for y in range(BANK + 2, N, 3):
            T.lift(on & (YY == y) & ((XX + 3 * (t // 2 % 2) + y * 5) % 9 < 4), 1.0)


def reeds(T, art):
    """Brown grass in the near corners."""
    for x in range(N):
        d = min(x - 0, 63 - x)
        h = 7.0 - d * .95 + 3.0 * (_hash(x, 2, 6) - .5)
        if h > 0:
            T.put((XX == x) & (YY > 63 - round(float(h))), 'ms_deltafield', 3.4 + 2.2 * _hash(x, 3, 6) + 1.2 * (YY < 65 - h))


# ---- the engine
LIT = range(0, 18)                                                            # when steam comes out; the flame burns from 1 to 17


def flame(T, art, t):
    a, b = PLAN[art]['stand']
    m = b - 7
    T.put(box(m, FOOT - 8, m + 1, FOOT - 8), 'ms_steel', 4.6)                 # the bell of the engine, wider at its mouth
    T.put(box(m - 1, FOOT - 7, m + 2, FOOT - 7), 'ms_steel', 6.4)
    if not 1 <= t <= 17:
        return
    s = .5 * (t // 2 % 2)
    F = 'ms_hotflame'
    T.put(box(m - 1, FOOT - 5, m - 1, FOOT - 2), F, 6.0 + s)                  # narrow at the bell, a little wider below
    T.put(box(m + 2, FOOT - 4, m + 2, FOOT - 3), F, 5.0 + s)
    T.put(box(m, FOOT - 6, m + 1, FOOT - 2), F, 9.2 + s)
    # it meets the slope, turns aside and thins out toward the steam
    for j in range(m + 1 - (a - 3)):
        x = m + 1 - j
        T.put(box(x, FOOT - (j < 5), x, FOOT), F, 9.2 - .32 * j - s)


def puffs(art, t):
    """Every puff of steam alive at a pose, oldest first: (x, y, radius, strength). It leaves the deflector fast, slows down, swells and lifts."""
    P = PLAN[art]
    x0 = P['stand'][0]
    out = []
    for e in LIT:
        for twin in range(3):
            age = (t - e) % BEATS
            life = min(19, 22.5 + 6 * _hash(e, twin, 14) - e)                 # after the last one has left they thin out one by one
            if age >= life:
                continue
            u, v = _hash(e, twin, 2), _hash(e, twin, 9)
            run = P['reach'] * (.25 + .3 * twin + .25 * u)
            grow = 1 - np.exp(-(age + .6) / 3.8)
            r = 1.4 + (2.4 + 2.2 * v + (1.4 if art else 0)) * grow
            x = x0 - run * grow - .3 * age + 1
            hump = np.exp(-((x - P['crest']) / (8 if x < P['crest'] else 15)) ** 2)      # steep on one side, long on the other
            y = FOOT + .5 - r * .6 - P['high'] * hump * v * (1 - np.exp(-age / 6)) - .7 * twin * np.exp(-age / 3)
            out.append((x, max(y, P['floor'] + r), r, min(1.0, (life - age) / 7)))
    return out


def steam(im, art, t):
    """The cloud: round puffs, light above and blue grey below, warm where the flame lights them. It fades in quarters."""
    a = PLAN[art]['stand'][0]
    cover = np.zeros((N, N))
    for x, y, r, k in puffs(art, t):
        dx, dy = (XX + .5 - x) / (r * 1.25), (YY + .5 - y) / r
        on = (dx ** 2 + dy ** 2 <= 1) & (YY <= FOOT + 1)
        c = colours('ms_enginesteam', whole(5.7 + 3.1 * (.35 * dx - .8 * dy), 1))
        k = np.ceil(k * 5) / 5
        im[on] += ((c - im) * k)[on]
        cover[on] = np.maximum(cover, k)[on]
    if 1 <= t <= 17:
        w = np.clip(1.15 - np.hypot((XX - a) / 17, (YY - FOOT) / 9), 0, 1) * .8
        w = np.round(w * 4) / 4 * (cover > 0)
        im += (np.array(rgb('#FFD092'), float) - im) * w[..., None]


# ---- egrets, drawn facing left; W white, w the far wing and shade, y bill, k legs, f a small fish
FLY = {
    'up': ('........ww..W..',
           '........wwWWW..',
           '.......wwwWWW..',
           '.......wwWWWW..',
           '......wwWWWW...',
           '......wwWWWW...',
           '...WW..WWWW....',
           'yyyWWWWWWWWW...',
           '....WWWWWWWWkkk',
           '......WWWW.....'),
    'fall': ('...........www.',
             '.........wwwWWW',
             '........wwWWWWW',
             '...WW..WWWWWW..',
             'yyyWWWWWWWWW...',
             '....WWWWWWWWkkk',
             '......WWWW.....'),
    'down': ('...WW..........',
             'yyyWWWWWWWWW...',
             '....WWWWWWWWkkk',
             '.....wwWWWW....',
             '.....wwwWWWW...',
             '......wwWWWW...',
             '.......wwWWW...',
             '.........WW....'),
    'rise': ('.......wwW.....',
             '...WW.wWWWWW...',
             'yyyWWWWWWWWWW..',
             '....WWWWWWWWkkk',
             '......WWWW.WWW.',
             '............WW.'),
    'leap': ('.......ww...WW.',
             '.......www.WWW.',
             '..WW...wwWWWW..',
             'yyWW...wWWWW...',
             '...WW.WWWWW....',
             '....WWWWWWW....',
             '.....WWWWWWW...',
             '.......WWWww...',
             '.......k..k....',
             '........k..k...',
             '.........k..k..'),
    'settle': ('.......www...WW',
               '........wwwWWWW',
               '..WW....wwWWWW.',
               'yyWW....WWWWW..',
               '...W...WWWWW...',
               '...WW.WWWWW....',
               '....WWWWWWW....',
               '.....WWWWWW....',
               '......WWWww....',
               '......k..k.....',
               '.....k..k......',
               '.....k..k......'),
}
LEGS = {'up': 8, 'fall': 5, 'down': 2, 'rise': 3, 'leap': 7, 'settle': 8}       # the row of the body's underside in each, by which they are set
BODY = ('..WWW....',
        '..WWWWW..',
        '...WWWWw.',
        '....WWwww',
        '....k.k..',
        '....k.k..',
        '....k.k..',
        '....k.k..')
STAND = {
    'calm': ('..WW.....', 'yyWW.....', '...WW....', '....W....', '...WW....', '..WW.....') + BODY,
    'look': ('...WW....', '.yyWW....', '....W....', '....W....', '...WW....', '..WW.....') + BODY,
    'hunched': ('..WW.....', 'yyWWW....', '..WWWW...') + BODY[1:],
    'aim': ('.WW......', 'yWWW.....', 'y..WW....', '...WW....') + BODY,
    'stab': ('....WWW..', '..WWWWWW.', '.WW.WWWww', 'WW..WWwww', 'W...k.k..', 'WW..k.k..', 'y...k.k..', '....k.k..'),
    'caught': ('..WW.....', 'yyWW.....', 'f..WW....', 'f...W....', '...WW....', '..WW.....') + BODY,
    'gulp': ('.y.......', '.yW......', '..WW.....', '...WW....', '...WW....', '..WW.....') + BODY,
    'crouch': ('..WW.....', 'yyWW.....', '...WW....', '..WW..www', '..WWWWWw.', '..WWWWWw.', '...WWWww.', '....WWww.', '....k.k..', '....k.k..', '....k.k..'),
}
SMALL = {
    'up': ('...wW..', '..wWW..', 'yWWWWkk'),
    'fall': ('....WW.', 'yWWWWkk', '..WW...'),
    'down': ('yWWWWkk', '..WWW..', '...WW..'),
}
INK = {'W': ('ms_swan', 9.0), 'w': ('ms_swan', 6.2), 'y': ('ms_carngold', 6.0), 'k': ('ms_steel', 0.6), 'f': ('ms_steel', 9.6)}
AIR_INK = dict(INK, k=('ms_steel', 4.4))                                       # the trailing legs a shade lighter, or they are lost before the pines
FAR_INK = dict(INK, W=('ms_swan', 8.0), k=('ms_swan', 5.0))


# ---- the tale, by its own time t, which is 10 at frame 0: 0 the first curl of steam, 1 the flame, 7 the sound reaches the canal, 18 the engine stops, 31 everybody is home
START = 10
FISHER = {0: 'hunched', 19: 'aim', 20: 'stab', 21: 'caught', 23: 'gulp', 25: 'calm', 26: 'look', 28: 'calm', 30: 'hunched'}
# the two that fly: poses on the ground, then {t: (view, column, row of the body's underside)}, their homes at columns 21 and 39
HOME = {'one': (21, 61), 'two': (39, 60)}
GROUND = {'one': {0: 'calm', 6: 'look', 7: 'crouch', 8: '', 31: 'crouch'}, 'two': {0: 'crouch', 1: 'calm', 8: 'look', 9: 'crouch', 10: ''}}
AIR = {'one': {8: ('leap', 20, 56), 9: ('up', 13, 50), 10: ('fall', 7, 47), 11: ('fall', 1, 46), 12: ('down', -8, 42),
               25: ('fall', 60, 50), 26: ('down', 53, 50), 27: ('rise', 46, 50), 28: ('up', 39, 53), 29: ('fall', 31, 54), 30: ('settle', 22, 56)},
       'two': {10: ('leap', 37, 55), 11: ('up', 32, 53), 12: ('fall', 25, 49), 13: ('down', 18, 46), 14: ('rise', 11, 45), 15: ('up', 4, 47), 16: ('fall', -4, 45), 17: ('down', -12, 43),
               28: ('down', 61, 51), 29: ('rise', 54, 52), 30: ('fall', 47, 54), 31: ('settle', 40, 55)}}
FAR = {'one': 17, 'two': 19}                                                  # when each comes round on the far side, small


def birds(T, t):
    """The egrets: one stays, two fly off to the left, pass far away over the far bank to the right and come back in at the right."""
    def feet(x, row):
        T.lift(box(x + 1, row + 1, x + 10, row + 1) & (YY > BANK + 2), 1.1)      # a ring of light round the legs
        T.lift(box(x + 3, row + 1, x + 4, row + 1) | box(x + 7, row + 1, x + 7, row + 1), 2.4)
    for n, off in FAR.items():
        i = (t - off) % BEATS
        if 0 < i < 8:
            T.sprite(SMALL[('up', 'fall', 'down', 'fall')[i % 4]], -7 + 9 * i, 47 - (i % 4 == 0) + (i % 4 == 2), FAR_INK, True)
    for n, (x, row) in HOME.items():
        does = at_pose(GROUND[n], t)
        if does:
            feet(x, row)
            T.sprite(STAND[does], x, row, INK)
        if t in AIR[n]:
            view, x, row = AIR[n][t]
            T.sprite(FLY[view], x, row + len(FLY[view]) - 1 - LEGS[view], INK if view in ('leap', 'settle') else AIR_INK)
    feet(7, 62)
    T.sprite(STAND[at_pose(FISHER, t)], 7, 62, INK)


def scene(p, art):
    t = (p + START) % BEATS
    T = Tones()
    sky(T, art)
    pines(T, 0, 63, FOOT, 8, 4.0, 11)
    im = np.zeros((N, N, 3))
    T.lay(im)
    steam(im, art, t)
    T = Tones()
    land(T, art)
    stand(T, art)
    flame(T, art, t)
    pines(T, 0, PLAN[art]['stand'][0] - 14, FOOT + 3, 11 if art else 8, 1.9, 5)
    canal(T, art, t)
    reeds(T, art)
    birds(T, t)
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'engine test')


if __name__ == '__main__':
    skies = {'grey-gold afternoon': [(r, pk.shade('ms_greygold', s)) for r, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
