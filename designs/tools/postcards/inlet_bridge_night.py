"""inlet-bridge-night: an angler on the rocks of an inlet at night, a rod bent like a hoop, and the catch is another fisher's hat; one of the Delaware series, held for the week of 28 May 2029, on a 64x64 LED panel.

The picture. Night at the Indian River Inlet. Across the whole width stands the great cable-stayed bridge: two pairs of slender posts, each with a fan of stays to both sides, all in soft blue light, and a thin deck with a few small warm lamps. The same blue lies once more in the water, a soft column under every post and the fans as broken level strokes. The water runs from right to left. In front, on the dark blocks of the jetty, a stout bareheaded man of fifty with a black beard and a yellow oilskin jacket holds a rod in both hands; a small lantern stands on the stone beside him.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). He waits. The tip of the rod nods, then the rod bends hard; he is pulled forward, leans back, sets a foot against a block and reels, and rings spread where the line goes in. Something pale and round comes up: a soft hat with a light band, hooked by the brim. He holds it at eye height while the water runs out of it, and looks at it. He takes it off the hook and puts it on. It fits. Then a gust comes from the left: it bows the line and roughens a patch of the water, and lifts the hat off his head.

How the loop closes. The hat flies over the rod, comes down on the water at the right and the current carries it left, toward the line, until it goes under. In the first frame he is bareheaded again and the line is out, and what bites next has just been seen going down beside it. The hat was never his: he had none when it came up.

The face. The towers stand further apart and lower, so that the clock and the date have the plain night sky between them; the rod works below the deck, before dark water. Nothing at columns 10 to 54 above row 28 ever changes.

Facts, each from a page that was read. The encyclopedia's article on the bridge: four towers of 247.5 feet (75.4 m) above the sea, a main span of 950 feet (290 m), 45 feet (14 m) of clearance, 152 stays, no piers in the water because the current had scoured the inlet to more than 100 feet. WHYY: 76 lamps light the stays and 16 the outer faces of the towers, in soft blue, which disturbs migrating birds less than white. The Fisherman: anglers fish the rocks of this inlet at night in the running tide; the rocks are slippery and unforgiving. Offshoreblue's guide to the inlets: a current of about 2 knots that sometimes pulls the buoys under. Delaware's transport department gives 249 feet for the towers (seen in a search summary of its fact sheet, not in the sheet itself).

Sizes. The man: 10 px to the metre, 18 rows for 1.75 m with his boots. The rod shows 15 to 16 px above his upper hand and about 21 in all, which is 2 m; The Fisherman calls 10 feet (3 m) the commonest surf rod, so it is a third short to stay clear of the bridge. The hat is 7 to 8 px wide, about twice life size, or it would not be seen to be a hat.

Where it departs from them. The bridge is compressed: in the art version the towers rise 25 rows over the deck and stand 38 columns apart, where true proportion would ask for well over a hundred. Four stays stand for thirty-eight at each tower, and both sides are drawn alike. The rocks lie lower and flatter than the real jetty. The line is out again without a cast being shown.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'inlet-bridge-night'
FRAMES, SPEED = 48, 200
META = {"title": "Blue Bridge", "category": "creative",
        "description": "Night at the Indian River Inlet in Delaware. The cables of the great bridge glow soft blue and once more, broken, in the running water. A man fishes from the jetty rocks. The rod bends like a hoop, he braces a foot, he reels, and up comes the catch of the night: another fisher's hat. It fits him well, until the next gust. "
                       "#delaware #bridge #fishing #night #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'dl_moonbay': pk.make_ramp(['#080C18', '#162236', '#34485E', '#6E8698', '#BAC8CA', '#F6F4E2']),
    'dl_darkshell': pk.make_ramp(['#14110F', '#342A20', '#5C4A34', '#8C7654', '#C2B08C', '#F0EAD6']),
    'dl_blueglow': pk.make_ramp(['#070C22', '#10245A', '#2850A8', '#5C90E0', '#A6CCF8', '#EEFAFF']),
    # ---- carried over through Indiana's opener from earlier series, colours unchanged
    'dl_skinchestnut': pk.make_ramp(['#241620', '#503226', '#855836', '#B4855A', '#DCB488', '#FAE2C2']),
    'dl_hardstone': pk.make_ramp(['#222A3E', '#465068', '#727E8E', '#A4AEB0', '#D6D8CC', '#FAF6E6']),
    'dl_seaglaze': pk.make_ramp(['#0E3240', '#1E5E60', '#3E9484', '#7CC0A4', '#C0E2C4', '#F8FAE4']),
    'dl_friedgold': pk.make_ramp(['#44200E', '#8A4A16', '#C88028', '#ECB050', '#FCDC96', '#FFF6D6']),
    'dl_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'dl_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'dl_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'dl_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'dl_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'dl_cedar': pk.make_ramp(['#0E1826', '#1E3434', '#365240', '#5C7450', '#94A076', '#DCDCBC']),
})
# drawn in quarter steps
FINE = ('dl_moonbay', 'dl_blueglow',)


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


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


BLUE, STONE = 'dl_blueglow', 'dl_hardstone'
# ---- sky, bridge and water. Everything that differs between the versions stands in this table
PLAN = {False: dict(water=(2.5, 2.0, 1.4), sky=((0, 1.4), (12, 2.2), (25, 2.8), (35, 3.4)), top=14, gap=4, deck=32, bank=35, posts=((5, 8), (55, 58)), reach=(4, 8, 12, 16)),
        True: dict(water=(3.0, 2.6, 2.2), sky=((0, 1.6), (14, 2.4), (24, 3.0), (31, 3.5)), top=3, gap=5, deck=28, bank=31, posts=((11, 14), (49, 52)), reach=(4, 7, 10, 13))}


def bridge(T, art):
    q = PLAN[art]
    T.put(YY <= q['bank'], BLUE, whole(np.interp(YY, *zip(*q['sky'])), 4))
    lit = np.zeros((N, N))
    for a, b in q['posts']:
        for x, side in ((a, -1), (b, 1)):
            for i, r in enumerate(q['reach']):
                foot, y0 = q['deck'], q['top'] + 1 + (len(q['reach']) - 1 - i) * q['gap']
                for y in range(int(y0), foot):                         # one pixel in each row, or a short level step
                    x0, x1 = (x + side * r * max(0, (y + o - y0)) / (foot - y0) for o in (0, .99))
                    lit[(YY == y) & (XX >= min(round(x0), round(x1))) & (XX <= max(round(x0), round(x1)))] = 1
    T.put(lit > 0, BLUE, whole(np.interp(YY, (q['top'], q['deck']), (6.2, 5.0)), 4))
    T.put(YY == q['deck'], BLUE, 4.6)                                 # the lit edge of the deck, its dark side below
    T.put(YY == q['deck'] + 1, BLUE, 1.0)
    for a, b in q['posts']:
        for x, top, step in ((a, q['top'], 7.6), (b, q['top'] + 1, 6.8)):
            T.put((XX == x) & (YY >= top) & (YY < q['deck']), BLUE, step)
            T.put((XX == x) & (YY > q['deck']) & (YY <= q['bank']), BLUE, 1.6)
    for x in LAMPS[art]:
        T.dot(x, q['deck'], 'dl_friedgold', 6.6)
    # the far bank, low and dark
    T.put((YY == q['bank']) & ((XX < q['posts'][0][1] + 4) | (XX > q['posts'][1][0] - 4)), BLUE, .4)


LAMPS = {False: (20, 27, 35, 43), True: (3, 22, 29, 36, 60)}


def water(T, p, art):
    q = PLAN[art]
    w = YY > q['bank']
    T.put(w, BLUE, whole(np.interp(YY, (q['bank'] + 1, q['bank'] + 5, 63), q['water']), 4))
    # the current: level strokes that all slide to the left; odd rows twice as fast as even ones, each closing after a whole lap of 32 or 16 columns
    fast = YY % 4 == 1
    u = np.where(fast, (XX + p) % 32, (XX + p // 2) % 16)
    k = _hash(YY, 0, 3) * 32
    run = .5 + np.where(fast, .3 * np.sin((u + k) * np.pi * 6 / 32) + .25 * np.sin((u + 2 * k) * np.pi * 10 / 32), .3 * np.sin((u + k) * np.pi / 8) + .25 * np.sin((u + 3 * k) * np.pi / 4))
    rows = YY % 2 == 1
    run = np.where((XX > 11) & (XX < 28) & (YY > 39) & (YY < 52), 0, run)      # calm water behind the man
    T.put(w & rows & (run > .74), BLUE, whole(np.interp(YY, (q['bank'], 63), (q['water'][0] + 1, q['water'][2] + 1.3)), 4))
    # the bridge upside down: a soft column under each post, and the fan as broken strokes, narrower the deeper it goes
    down = (YY - q['bank']) / 1.0
    deep = (q['deck'] - q['top']) * (.72 if art else .8)
    for a, b in q['posts']:
        half = q['reach'][-1] * (1 - down / deep)
        mid = (a + b) / 2
        off = np.abs(XX - mid) - (b - a) / 2
        fan = w & (down > 0) & (off <= half) & (down < deep)
        T.put(fan & rows & (run > .4), BLUE, whole(6.2 - 2.4 * down / deep - .9 * np.clip(off / np.maximum(half, 1), 0, 1), 4))
        for x in (a, b):
            lean = np.round(.62 * np.sin(YY * .45 + p * np.pi / 16))
            col = w & ((YY < 40) | (XX > 28) | (XX < 12)) & (down < deep + 3) & (XX == x + lean)
            beside = (np.roll(col, 1, 1) | np.roll(col, -1, 1)) & w & ~col     # no stroke crosses a column
            T.put(beside, BLUE, whole(np.interp(YY, (q['bank'] + 1, q['bank'] + 5, 63), q['water']), 4))
            T.put(col, BLUE, whole(7.0 - 3.8 * down / (deep + 3), 4))


# ---- the rocks of the jetty: big blocks, each (outline, step); a lit edge on top
FOOT = 58
BLOCKS = (((-2, 53), (6, 51), (11, 54), (12, 66), (-2, 66)), ((8, 59), (23, 59), (24, 66), (8, 66)), ((22, 56), (27, 56), (29, 59), (30, 66), (22, 66)),
          ((29, 58), (35, 58), (39, 61), (40, 66), (29, 66)), ((38, 62), (45, 61), (48, 66), (38, 66)), ((-2, 61), (7, 60), (10, 66), (-2, 66)), ((55, 61), (60, 59), (66, 60), (66, 66), (53, 66)))
TONES = (1.7, 2.2, 2.6, 2.0, 1.4, 1.4, 1.5)


def rocks(T):
    for pts, step in zip(BLOCKS, TONES):
        on = poly(pts)
        up = on & ~np.roll(on, 1, 0)
        left = on & ~np.roll(on, -1, 1)
        T.put(on, 'dl_darkshell', whole(step + .5 * (vn(XX, YY * 1.5, 3.5, 4) - .5), 2))
        T.put(left, 'dl_darkshell', .6)
        T.put(up, BLUE, 3.6)
    d = np.hypot((XX - 32) / 9.0, (YY - 57) / 5.0) + .25 * (vn(XX, YY, 2.5, 9) - .5)
    stone, top = T.name == T.index('dl_darkshell'), (T.name == T.index(BLUE)) & (T.step == 3.6)
    T.put(top & (d < 1), 'dl_darkshell', whole(np.interp(d, (0, 1), (7.2, 4.2)), 2))
    T.lift(stone & (d < 1), whole(1.8 * (1 - d), 2))


# ---- the man. All drawn looking right
HAT = {'c': ('dl_seaglaze', 5.0), 'C': ('dl_seaglaze', 6.2), 'd': ('dl_seaglaze', 3.8), 'w': ('dl_paint_cream', 7.6), 'v': ('dl_paint_cream', 5.6), 'g': ('dl_seaglaze', 4.4)}
HATS = {'worn': ['..cCC..', '.dcCCC.', '.vwwww.', 'ggcCCCg'], 'hung': ['...CCC..', '..cCCCgg', '.cwwwwg.', 'ggggg...'],
        'back': ['..CCC...', 'ggCCCC..', '.gwwwwc.', '...ggggg'], 'low': ['..cCC..', '.vwwww.'], 'float': ['..cCC..', '.vwwww.', 'ggcCCCg']}
MAN = {'h': ('dl_hair', .8), 'H': (BLUE, 4.6), 'b': ('dl_hair', 1.4), 'B': ('dl_hair', 3.0), 's': ('dl_skinchestnut', 5.6), 'S': ('dl_skinchestnut', 4.6), 'e': ('dl_hair', 0),
       'j': ('dl_cloth_yellow', 3.6), 'J': ('dl_cloth_yellow', 4.6), 'Y': ('dl_cloth_yellow', 5.6), 'r': (BLUE, 5.2),
       'p': ('dl_denim', 3.4), 'q': ('dl_denim', 2.2), 'o': ('dl_cedar', 5.6), 'O': ('dl_cedar', 4.2)}
HEAD = ['.Hhhh..',
        'Hhhhhh.',
        'hhhsss.',
        '.hhses.',
        '.Sbssss',
        '.Sbbss.',
        '.bbbbBB',
        '..bbbBB',
        '...bbB.']
TRUNK = ['.rjJJJJJ.',
         'rjjJJJJY.',
         'rjjJJJJJY',
         'rjjJJJJJY',
         'rjjJJJJJY',
         '.jjjJJJJ.']
LEGS = {'stand': ['.qqq.ppp.', '.qqq.ppp.', '.qqq.ppp.', '.qqq.ppp.', '.OOO.ooo.', '.OOOOoooo'],
        'brace': ['.qqqpppp..', '.qqq.pppp.', 'qqq...ppoo', 'qqq....ooo', 'OOO.......', 'OOOO......']}
BONE = 3.6


def limb(T, s, h, far):
    """An arm of two bones of one length from shoulder s to hand h; the elbow hangs below."""
    (sx, sy), (hx, hy) = s, h
    d = np.hypot(hx - sx, hy - sy)
    if d > 2 * BONE + .01:
        raise ValueError(f'hand out of reach: {d:.2f}')
    k = np.sqrt(max(0, BONE ** 2 - d * d / 4)) / max(d, .01)
    e = ((sx + hx) / 2 - (hy - sy) * k, (sy + hy) / 2 + (hx - sx) * k)
    dark, step = (3.0, 4.2) if far else (2.4, 6.8)
    way = [(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t) for a, b in ((s, e), (e, h)) for t in np.linspace(0, 1, 9)]
    if not far:
        for x, y in way:
            for i, j in ((-1, 0), (0, 2), (1, 2), (-1, 1)):
                if T.name[int(np.clip(round(y) + j, 0, 63)), int(np.clip(round(x) + i, 0, 63))] == T.index('dl_cloth_yellow'):
                    T.dot(round(x) + i, round(y) + j, 'dl_cloth_yellow', dark)
    for x, y in way:
        for i, j in ((0, 0), (1, 0), (0, 1), (1, 1)):
            T.dot(round(x) + i, round(y) + j, 'dl_cloth_yellow', step)
    return e


def fist(T, h, far):
    x, y = round(h[0]), round(h[1])
    for i, j in ((0, 0), (1, 0), (2, 0), (0, 1), (1, 1), (2, 1), (1, 2)):
        T.dot(x + i, y + j, 'dl_skinchestnut', (4.8 if far else 5.8) - .8 * (j == 2))


#        a pose of the man: how far he leans back at the shoulders, his legs, the two hands from his place (near one at the reel, far one above it), the rod's angle at the hands and how far it bends
BODY = {'calm': dict(lean=0, legs='stand', far=(12, -12), a=52, bend=26),
        'nod': dict(lean=0, legs='stand', far=(12, -12), a=52, bend=52),
        'jerk': dict(lean=1, legs='stand', far=(12, -11), a=50, bend=95),
        'tug': dict(lean=-1, legs='stand', far=(10.5, -12), a=62, bend=125),
        'pull': dict(lean=-2, legs='brace', far=(9.5, -12), a=72, bend=150),
        'pull2': dict(lean=-3, legs='brace', far=(8.5, -12), a=78, bend=150),
        'lift': dict(lean=-2, legs='brace', far=(9, -12), a=80, bend=135),
        'rise': dict(lean=-1, legs='stand', far=(10, -12), a=73, bend=112),
        'show': dict(lean=0, legs='stand', far=(10.6, -12), a=74, bend=100),
        'near': dict(lean=0, legs='stand', far=(10.6, -12), a=84, bend=112),
        'don': dict(lean=0, legs='stand', far=(11, -12), a=56, bend=14),
        'worn': dict(lean=0, legs='stand', far=(12, -12), a=52, bend=20)}
MX = 13
GRIP, ROD = 4.2, 15.5


def rod_of(k):
    """The rod of a pose as points: butt, lower hand, upper hand, tip. The bend gathers toward the tip."""
    a = np.radians(k['a'])
    fx, fy = MX + k['far'][0], FOOT + k['far'][1]
    low = (fx - np.cos(a) * GRIP, fy + np.sin(a) * GRIP)
    n = 73
    s = np.linspace(0, 1, n)
    ang = a - np.radians(k['bend']) * s ** 1.5
    xs = np.concatenate([[fx], fx + np.cumsum(np.cos(ang[1:])) * ROD / (n - 1)])
    ys = np.concatenate([[fy], fy - np.cumsum(np.sin(ang[1:])) * ROD / (n - 1)])
    return low, xs, ys


def thin(pts):
    """A path of pixels without corners, so that a slope is one pixel wide."""
    out = []
    for q in pts:
        q = (int(round(q[0])), int(round(q[1])))
        if out and out[-1] == q:
            continue
        out.append(q)
        while len(out) > 2 and max(abs(out[-1][0] - out[-3][0]), abs(out[-1][1] - out[-3][1])) <= 1:
            del out[-2]
    return out


def tackle(T, k, end, sag=0.0):
    """Rod and line. end: where the line ends."""
    low, xs, ys = rod_of(k)
    a = np.radians(k['a'])
    fx, fy = xs[0], ys[0]
    line = thin([(xs[-1] + (end[0] - xs[-1]) * t + sag * 4 * t * (1 - t), ys[-1] + (end[1] - ys[-1]) * t) for t in np.linspace(0, 1, 80)])
    for x, y in line[:-1]:                                              # no stroke of the water crosses the line
        for i in (x - 1, x + 1):
            if 0 <= i < N and T.name[y, i] == T.index(BLUE) and y > 33:
                T.dot(i, y, BLUE, 2.2)
    for x, y in line:
        T.dot(x, y, 'dl_moonbay', 6.6)
    butt = [(low[0] - np.cos(a) * 1.6 + (fx - low[0] + np.cos(a) * 1.6) * t, low[1] + np.sin(a) * 1.6 + (fy - low[1] - np.sin(a) * 1.6) * t) for t in np.linspace(0, 1, 20)]
    for i, (x, y) in enumerate(thin(butt + list(zip(xs, ys)))):
        T.dot(x, y, 'dl_friedgold', 6.4 if i > 7 else 5.0)
    return low


def man(T, name, crank=0, hand=None, hat=False, end=(45, 50), sag=0.0):
    """The man with his rod. hand: where the near hand is when it is not at the reel."""
    k = BODY[name]
    ln = k['lean']
    P = Tones()
    sh = lambda up: ln * up / 8.0
    P.sprite(LEGS[k['legs']], MX, FOOT, MAN)
    for i, row in enumerate(TRUNK):
        P.sprite([row], MX + round(sh(6 - i)), FOOT - 11 + i, MAN)
    s1, s2 = (MX + 3 + sh(6), FOOT - 10), (MX + 6 + sh(6), FOOT - 10)
    far = (MX + k['far'][0], FOOT + k['far'][1])
    F = Tones()
    limb(F, s2, (far[0] - .5, far[1]), True)
    lay(T, F)
    lay(T, P)
    low = tackle(T, k, end, sag)
    H = Tones()
    H.sprite(HEAD, MX + 1 + round(sh(8)), FOOT - 9, MAN)
    lay(T, H)
    fist(T, (far[0] - 1, far[1] - 1), True)
    for i, j in ((1, 1), (2, 1), (1, 2)):                               # the reel: a small steel drum under the rod
        T.dot(low[0] + i, low[1] + j, 'dl_steel', 6)
    h = hand or (low[0] - 1 + (0, .6, 0, -.6)[crank % 4], low[1] - .5 + (-.6, 0, .6, 0)[crank % 4])
    limb(T, s1, h, False)
    fist(T, h, False)
    if hat:
        T.sprite(HATS['worn'], MX + 1 + round(sh(8)), FOOT - 16, HAT)


def lay(T, P):
    for y, x in zip(*np.nonzero(P.step >= 0)):
        T.dot(x, y, P.names[P.name[y, x]], P.step[y, x])


def lamp(T, x, foot):
    """A small lantern on the rock: ring, cap, glass, foot."""
    for i, row in enumerate(('.h.', 'ccc', 'gGg', 'gGg', 'kkk')):
        for j, ch in enumerate(row):
            if ch != '.':
                T.dot(x - 1 + j, foot - 4 + i, *{'h': ('dl_steel', 5.0), 'c': ('dl_steel', 4.4), 'k': ('dl_steel', 2.4), 'g': ('dl_friedgold', 6.0), 'G': ('dl_friedgold', 8.4)}[ch])


RING = (('.www.', 'w...w', '.www.'), ('...vvvvv...', '.vv.....vv.', 'v.........v', '.vv.....vv.', '...vvvvv...'))


def rings(T, x, y, which):
    """Rings on the water round the place where the line goes in: a small one, a wide one."""
    for i in which:
        T.sprite(RING[i], x - len(RING[i][0]) // 2, y + len(RING[i]) // 2, {'w': (BLUE, 5.2), 'v': (BLUE, 4.0)})


#        the gust: how many columns it bows the line at each pose
GUST = {26: 1.2, 27: 2.0, 28: 2.0, 29: 1.2}
STORY = {0: 'calm', 5: 'nod', 6: 'jerk', 7: 'tug', 8: 'pull', 9: 'pull2', 11: 'pull', 13: 'lift', 15: 'rise', 16: 'show', 19: 'near', 21: 'don', 22: 'worn', 30: 'calm'}
WX, WY = 45, 50


def scene(p, art):
    T = Tones()
    bridge(T, art)
    water(T, p, art)
    if p in GUST:                                                     # and roughens the water in one patch that runs to the right
        x = 9 * (p - 26) + 20
        for y, a, b in ((39, 0, 7), (41, 4, 12), (43, -2, 5), (45, 3, 9)):
            clear = np.all([np.abs(XX - c) > 2 for pair in PLAN[art]['posts'] for c in pair], axis=0)
            T.put((YY == y) & (XX >= x + a) & (XX <= x + b) & clear, BLUE, 4.4)
    rocks(T)
    lamp(T, 32, 57)
    name = at_pose(STORY, p)
    k = BODY[name]
    _, xs, ys = rod_of(k)
    end, hatxy, hat = (WX, WY), None, 22 <= p < 27
    if p < 6 or p > 21:
        T.put((YY == WY) & (np.abs(XX - WX) <= 1), BLUE, 4.6)
    if 6 <= p < 15:
        rings(T, WX, WY, (0,) if p % 2 or p == 6 else (1,))
    if p in (11, 12):
        hatxy = ('low', WX - 3, WY + 1)
        end = (WX, WY)
    if p in (13, 14):
        end = (round(xs[-1]), WY - (4 if p == 13 else 6))
        hatxy = ('hung', end[0] - 7, end[1] + 3)
    if 15 <= p < 21:
        end = (round(xs[-1]), 43 if p < 19 else 44)
        hatxy = ('hung', end[0] - 7, end[1] + 3)
    hand = {20: (MX + 8.6, FOOT - 11.6), 21: (MX + 8.6, FOOT - 13.4), 28: (MX + 9.8, FOOT - 11.6)}.get(p)
    if p == 21:
        end = (round(xs[-1]) + 1, round(ys[-1]) + 5)
    man(T, name, crank=p if 7 <= p < 15 else 0, hand=hand, hat=hat, end=end, sag=GUST.get(p, 0))
    if p == 21:
        hatxy = ('worn', MX + 8, FOOT - 14)
    if p in (27, 28, 29, 30, 31):
        hatxy = {27: ('hung', 22, 37), 28: ('back', 40, 37), 29: ('worn', 49, 45), 30: ('float', 51, 51), 31: ('low', 48, 51)}[p]
    if hatxy:
        T.sprite(HATS[hatxy[0]], hatxy[1], hatxy[2], HAT)
    if 14 <= p < 20:
        for i, x in enumerate((-2, 1, 3)):
            y = hatxy[2] + 1 + (p * 2 + i * 3) % 5
            T.dot(end[0] + x, y, BLUE, 6.6)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'night at the inlet')


if __name__ == '__main__':
    skies = {'night in blue light': [(y, pk.shade(BLUE, s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
