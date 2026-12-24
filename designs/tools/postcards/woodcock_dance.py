"""woodcock-dance: a small round woodcock bobs beside a pool of pink light, spirals up into the dusk until it is a speck, and flutters down like a leaf onto the spot it left, while three watchers lying in the grass follow it with their heads; the sky dance of the American woodcock over a wet field in Ohio, for 6 March 2029, on a 64x64 LED panel.

The picture. We lie low at the edge of a wet field and look west, toward the last light. The sky runs from deep blue down to a pink band behind bare trees and far low hills. In the dark grass lie small mirrors of water, and one larger pool at the right holds the whole colour of the sky. On the trodden bank before it stands the bird. At the left three people lie on their fronts in a dry patch of last year's grass, one behind another, all seen from the side and turned to the bird: the chest propped on the forearms, the legs stretched out behind, now and then a shin bent up from the knee. Farthest a man in blue-green with a yellow hat, before him a grey-haired woman in a violet jacket, nearest a child in red with a bobble on the hat.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The bird bobs with its whole body, lifts a foot, crouches and springs up. It climbs from side to side, smaller at every turn, and the three faces lift after it, the child's first, with its mouth open. Where it is only a speck the man loses it: he turns the other way and looks at the evening star instead. The bird tumbles down in a zigzag with its wings tipped, he finds it again when it is nearly back, and it lands beside them with both wings half open. Feet and heads are still.

How the loop closes. The bird lands on the very spot it left, in the crouch from which it sprang, and stands up. The last poses are the first one, and then it bobs again.

The face. The clock and the date stand on plain dusk sky with the light text pair on `oh_lastpink` steps up to 3.2, which stay dark down to row 24; the pink comes in a narrow band below. Nothing changes at columns 10-54 above row 28: the bird makes its turns low over the field and climbs in the free strip at columns 55-63, out of the top and back. The art version opens the pink higher, with thin bars of cloud, and lets the bird use the whole right half of the sky.

Facts, each from a page that was read. The Pennsylvania Game Commission: 10 to 12 inches long, a bill of about two and a half inches, mottled russet and brown with a beige breast, a dark crown with gold bars, a short tail, bare feet of grey to flesh colour, large eyes far back and high on the head; it flies up 200 to 300 feet and comes spiralling or zigzagging down. Audubon magazine: the display begins 15 to 20 minutes after sunset, the wide spirals grow steeper and smaller, and the bird returns to the exact spot where it began; watchers should keep a reasonable distance and stay inconspicuous. Ohio Cooperative Living: the birds come back to Ohio in late February and early March, show against the western evening sky and use open meadows with low cover near moist thickets; April is the best month. Metroparks Toledo: March and April over the meadows of northwest Ohio, up to 300 feet. Interlochen Public Radio: people knelt about five yards from the bird. Wikipedia: the call is a buzzy note, the flight 50 to 100 yards high. Timeanddate: on 6 March 2027 the sun sets in Columbus at 6:29 pm and civil twilight ends at 6:56 pm, so a dance that begins a quarter of an hour after sunset still has light in the west.

Sizes. The heads of the watchers are 8 px high, the child's 7, about 35 px to the metre where they lie. A bird 0.28 m long would be 10 px there; it is 16 px, 1.6 times life, as it stands nearer to us and carries the story. In the air it is drawn at about 9, 5 and 3 px.

Where it departs from them. A climb of 60 to 90 m would leave the panel at once, so its height is told by the size of the bird. The whole flight takes six seconds here. The bill is 6 of 16 px, longer than in life, where it is a quarter of the whole length. That watchers lie down is the picture's own idea, and so is the dry patch in a wet field; the pages only ask them to keep low, and from where they lie the last light is behind them. The watchers have large heads on short bodies, between three and four heads from the hair to the shoes, so that three faces can be read. The bird's calls are left to the tune.

New here for the series: `woodcock` with its hand-drawn sizes in `BIRD`, `BIG` and `FLY`, its way through the air in `AIR`; `watcher`, `head` and `arm` for people who lie on their fronts, seen from the side, with `dry_grass` and `tufts` around them; `pool`, `brush` and `field` for a wet meadow at dusk.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'woodcock-dance'
FRAMES, SPEED = 48, 200
META = {"title": "Sky Dance", "category": "nature",
        "description": "Dusk over a wet field in Ohio in March. A small round woodcock with a very long bill bobs beside a pool of pink light, springs up and spirals into the last glow until it is a speck. Three watchers lying in the grass follow it with their heads, and one loses it and looks the wrong way. Then it flutters down like a leaf and lands on the very spot it left. "
                       "#woodcock #ohio #pixelart"}
# the light one of the series' text pairs
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'oh_maplebark': pk.make_ramp(['#1E1A2A', '#443C44', '#70665F', '#A0948A', '#CEC2AC', '#F4ECD6']),
    'oh_coasterwood': pk.make_ramp(['#343C54', '#646C80', '#949A9E', '#C2C2B8', '#E6E2D2', '#FEFCF0']),
    'oh_lastpink': pk.make_ramp(['#1C2650', '#3E3E76', '#785A92', '#C47E9A', '#F4B29C', '#FFE8C4']),
    'oh_wetfield': pk.make_ramp(['#141C2A', '#2C3636', '#505442', '#86805C', '#C4AE8C', '#F2DCCC']),
    'oh_woodcock': pk.make_ramp(['#1E1420', '#4A2E28', '#845634', '#BC8A54', '#E4C08C', '#FCEED0']),
    'oh_wingyellow': pk.make_ramp(['#4E2E16', '#9A6414', '#DC9E1C', '#FACA3C', '#FFE888', '#FFFBDC']),
    # ---- carried over through the Netherlands's opener from earlier series, colours unchanged
    'oh_skinrose': pk.make_ramp(['#361A30', '#70403E', '#AC6C5E', '#DC9E8A', '#F8CDB8', '#FFF0E2']),
    'oh_skindeep': pk.make_ramp(['#1C0E22', '#42222E', '#6E3E38', '#A0654E', '#D29C7A', '#F8DABC']),
    'oh_tulipred': pk.make_ramp(['#42081E', '#8E1228', '#D8242C', '#F85A44', '#FFA48C', '#FFE2D4']),
    'oh_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'oh_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'oh_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'oh_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
})
# drawn in quarter steps
FINE = ('oh_lastpink',)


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


# ---- the plan of each version. Both share the ground; the sky, its trees and the bird's way up differ
H = 30                                                                        # the row where the field begins
STOPS = {True: [(0, .6), (8, 1.6), (15, 3.0), (21, 4.6), (26, 6.4), (30, 7.8)],
         False: [(0, .8), (12, 1.6), (24, 3.2), (26, 5.6), (28, 7.4), (30, 8.0)]}


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


def along(a, b, r):
    """The pixels within r of the line from a to b."""
    ax, ay = a
    dx, dy = b[0] - ax, b[1] - ay
    t = np.clip(((XX + .5 - ax) * dx + (YY + .5 - ay) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
    return np.hypot(XX + .5 - ax - t * dx, YY + .5 - ay - t * dy) <= r


# ---- sky and brush
def sky(T, art):
    s = sky_steps(STOPS[art], YY)
    T.put(YY >= 0, 'oh_lastpink', whole(s, 4))
    if art:                                                                   # thin bars of cloud that hold the last light from below
        for x, y, a in ((14, 17, 9), (7, 18, 6), (25, 21, 8), (17, 22, 5), (4, 25, 5)):
            on = box(x - a, y, x + a, y)
            T.put(on & (np.abs(XX - x) < a - 1.5 * vn(XX / 2, YY, 1.0, 5)), 'oh_lastpink', whole(sky_steps(STOPS[art], y) + 1.4, 4))
    T.dot(5, 7 if art else 4, 'oh_lastpink', 10)                              # one steady evening star


TREES = {True: ((3, 18, 1), (9, 22, 2), (60, 19, 5), (37, 22, 4), (49, 23, 7)), False: ((2, 21, 1), (8, 25, 2), (61, 24, 5), (37, 24, 4), (49, 24, 7))}


def brush(T, art):
    """A line of bare brush with a few bare trees above it, low on the horizon."""
    x = XX[0]
    top = H - .5 - (2.6 if art else 1.8) * vn(x / 6.5, 0 * x, 1.0, 3) ** 1.5
    haze = top - 1.0 - (1.6 if art else .6) * vn(x / 3.0, 0 * x, 1.0, 5)
    T.put((YY >= np.round(haze)[None, :]) & (YY <= H), 'oh_lastpink', 4.0)    # the thin tips of the twigs let the sky through
    T.put((YY >= np.round(top)[None, :]) & (YY <= H), 'oh_maplebark', whole(1.2 + .5 * vn(XX / 2.5, YY, 1.0, 4), 2))
    for x0, up, seed in TREES[art]:
        for y in range(up, H):
            T.dot(x0 + (y < up + 3) * (1 if seed % 2 else -1), y, 'oh_maplebark', 1.2 + .5 * (y < up + 3))
        for i, y in enumerate(range(up + 4, H - 1, 2)):                       # limbs that leave the trunk one after the other and curve up
            side = 1 if (i + seed) % 2 else -1
            for k in range(1, 3 + round(1.6 * _hash(i, seed, 2))):
                T.dot(x0 + side * k, y - round(.75 * k + .1 * k * k), 'oh_maplebark', 1.4 + .3 * k)


# ---- the wet field
def field(T, art):
    d = (YY - H) / (63 - H)
    s = 2.5 - .9 * d + 1.5 * (vn(XX / (3 + 6 * d), YY / (.8 + 1.2 * d), 1.0, 12) - .5) + .7 * (vn(XX / 11, YY / 5, 1.0, 13) - .5)
    T.put(YY > H, 'oh_wetfield', whole(s, 2))
    for x, y, a in ((50, 34, 5), (59, 37, 5), (39, 38, 3), (62, 33, 3)):       # small mirrors farther off, tapering
        for row, u, w in ((0, 1, a), (1, -1, a - 2)):
            T.put(box(x + u - w, y + row, x + u + w, y + row), 'oh_lastpink', 5.75 - .5 * row)
    for i in range(46):                                                       # tufts: short blades that lean apart
        x, y = 64 * _hash(i, 1, 21), H + 4 + (59 - H) * _hash(i, 2, 22) ** .8
        t = 1.6 + 1.7 * _hash(i, 3, 23)
        big = 1 + 2 * (y - H) / 33
        for dx, h in ((-1, .7), (0, 1.2), (1, .9)):
            for k in range(int(round(big * h)) + 1):
                T.dot(x + dx * (1 + (k > 1)), y - k, 'oh_wetfield', t + .5 * k)


def pool(T):
    """Standing water that mirrors the sky: brightest far off, violet toward us; grass grows into it from all sides."""
    x = XX[0]
    far = 46.4 - .8 * vn(x / 5.0, 0 * x, 1.0, 31) + .12 * np.maximum(46 - x, 0) ** 1.6
    left = 40.5 + 3.0 * np.abs((YY - 51) / 6.0) ** 2 + 2.6 * (_hash(0 * YY, YY // 2, 32) - .5)
    on = (YY >= np.round(far)[None, :]) & (XX >= left)
    T.put(shifted(on, -1, 0) | shifted(on, 0, -1) | on, 'oh_wetfield', 1.0)
    T.put(on, 'oh_lastpink', whole(np.interp(YY, (45, 49, 53, 58), (7.8, 7.0, 5.6, 4.0)) - .7 * (vn(XX / 7.0, YY * 1.3, 1.0, 33) > .68), 4))
    T.put(on & (YY <= np.round(far)[None, :] + (vn(x / 2.6, 0 * x, 1.0, 37) > .45)), 'oh_lastpink', 3.2)      # the far bank's own dark, mirrored
    e = 58.0 + 1.6 * (vn(x / 3.0, 0 * x, 1.0, 35) - .5) + 1.0 * (x < 44)        # the bank the bird dances on: trodden grass
    T.put((YY >= np.round(e)[None, :]) & (XX > 36), 'oh_wetfield', whole(3.2 - .35 * (YY - 58) + 1.2 * (vn(XX / 2.2, YY, 1.0, 36) - .5), 2))
    for x0, y0, h, l in ((63, 60, 11, -1), (61, 60, 7, -1), (62, 60, 8, 1), (42, 59, 5, 1), (41, 59, 4, -1), (44, 48, 4, 1), (43, 48, 3, -1), (59, 46, 3, 1), (58, 46, 2, -1)):   # rushes at the edge
        for k in range(h):
            T.dot(x0 + l * (k > h - 3), y0 - k, 'oh_wetfield', 2.0 + .3 * k)


# ---- the woodcock, facing left. k ink, d dead leaf, b brown, u buff, p pale breast, i bill, e eye, w glint, g leg
BIRD = ['.......dukd......',
        '......bdubudd....',
        '.....bbbbweubd...',
        '.....ibbbeeubdd..',
        '...iiipbbbbbkbdd.',
        'iii...ppbbkbubbd.',
        '.....ppppbbdbbkd',
        '.....pppppbubbdk',
        '......ppbpbbdbdt',
        '.......ppppbpbdd.']
LEG = {'stand': ['..........g.g....', '..........g.g....', '.........gg.gg...'], 'raise': ['..........g.g....', '.........g..g....', '............gg...']}


def legend(up=0.0):
    W = 'oh_woodcock'
    return dict(k=(W, 1.0), d=(W, 2.4 + up), b=(W, 4.0 + up), u=(W, 6.4 + up), p=(W, 7.4 + up), i=(W, 1.2), e=(W, 0), w=(W, 9.5), g=('oh_skinrose', 3.4), t=(W, 5.4), o=(W, 5.4 + up), W=(W, 3.6 + up), x=(W, 7.0 + up))


FLY = {  # facing left, for each size by hand: wing up, wing down, and banked with a wing on either side
    8: {'up': ['......oo.', '..d..WWo.', '..dd.WWo.', '...dWWb..', '.ibebbbbt', 'i..xxxb..'],
        'down': ['..bbbb...', '.ibebbbbt', 'i..xWWb..', '....WWo..', '....Woo..'],
        'bank': ['......oo.', '.....WWo.', '..bbbWW..', '.ibebbxt.', 'i..WWx...', '..oWW....', '..oo.....']},
    5: {'up': ['..oo.', '..WWo', '.bWWb', 'ixxb.'], 'down': ['.bbb.', 'ixxbt', '..WW.', '...o.'], 'bank': ['...oo', '.bWW.', 'ixxt.', '.Wo..']},
    3: {'up': ['..o', 'xx.'], 'down': ['xx.', '..o'], 'bank': ['.o.', 'xxo']},
}
BIG = {'spring': ['.......dukd......',
                  '......bdubudd....',
                  '.....bbbbweubd...',
                  '.....ibbbeeubdd..',
                  '...iiipbbbbbkbdd.',
                  'iii...pppWWWWbbdd',
                  '.....ppppWkWWWbdt',
                  '......pppWWkWWo..',
                  '.......ppoWWkWo..',
                  '.........oWWWoo..',
                  '..........ooo....',
                  '...........g.g...',
                  '............g.g..'],
       'flare': ['.......dukd.......',
                 '......bdubudd.....',
                 '.....bbbbweubd....',
                 '.....ibbbeeubd....',
                 '...iiipbbbbkbd....',
                 'iii..dppbbbbbdWWd.',
                 '...dWWdppbbbdWWkWd',
                 '..oWkWdpppbbdWkWWo',
                 '.ooWWWdppppbdWWWoo',
                 '..o.oo.dpppd.oo.o.',
                 '........ppp.......',
                 '........g.g.......',
                 '.......g.g........']}

SPOT = (46, 60)                                                               # the left column and the foot row of the standing bird
GROUND = {0: 'stand', 1: 'bob', 2: 'stand', 3: 'raise', 4: 'bob', 5: 'crouch', 6: None, 28: 'crouch', 29: 'stand'}
# in the air, by pose: middle column, middle row, size, facing (1 right), wing
AIR = {True: {7: (55, 40, 8, 1, 'down'), 8: (58, 34, 8, 1, 'up'), 9: (51, 29, 8, 0, 'down'), 10: (43, 25, 8, 0, 'up'), 11: (47, 20, 5, 1, 'down'), 12: (53, 17, 5, 1, 'up'), 13: (49, 14, 5, 0, 'down'), 14: (45, 11, 5, 0, 'up'),
              15: (48, 8, 3, 1, 'down'), 16: (50, 6, 3, 1, 'up'), 17: (48, 4, 3, 0, 'down'), 18: (47, 4, 3, 0, 'up'), 19: (48, 5, 3, 1, 'bank'), 20: (51, 9, 5, 1, 'bank'), 21: (55, 13, 5, 1, 'up'), 22: (49, 17, 5, 0, 'bank'), 23: (42, 21, 8, 0, 'up'),
              24: (49, 27, 8, 1, 'bank'), 25: (57, 32, 8, 1, 'up'), 26: (50, 39, 8, 0, 'bank')},
       False: {7: (55, 41, 8, 1, 'down'), 8: (58, 36, 8, 1, 'up'), 9: (51, 33, 8, 0, 'down'), 10: (55, 30, 5, 1, 'up'), 11: (60, 26, 5, 1, 'down'), 12: (58, 22, 5, 0, 'up'), 13: (57, 18, 5, 0, 'down'), 14: (60, 14, 5, 1, 'up'), 15: (61, 10, 3, 1, 'down'), 16: (59, 6, 3, 0, 'up'), 17: (58, 2, 3, 0, 'down'),
               19: (59, 1, 3, 1, 'bank'), 20: (61, 6, 3, 1, 'up'), 21: (58, 11, 5, 0, 'bank'), 22: (60, 17, 5, 1, 'up'), 23: (57, 23, 5, 0, 'bank'), 24: (59, 30, 5, 1, 'up'), 25: (50, 34, 8, 0, 'bank'), 26: (57, 41, 8, 1, 'up')}}


def woodcock(T, art, p):
    x, foot = SPOT
    how = at_pose(GROUND, p)
    if how:
        T.lift(box(x + 5, foot + 1, x + 14, foot + 1), -1.2)
        low = {'bob': 1, 'crouch': 2}.get(how, 0)
        T.sprite(LEG['raise' if how == 'raise' else 'stand'][low:], x, foot, legend())
        T.sprite(BIRD, x, foot - 3 + low, legend())
    elif p in (6, 27):
        T.sprite(BIG['spring' if p == 6 else 'flare'], x, foot - (5 if p == 6 else 3), legend(.2))
    elif p in AIR[art]:
        u, v, size, right, wing = AIR[art][p]
        rows = FLY[size][wing]
        T.sprite(rows, u - len(rows[0]) // 2, v + len(rows) // 2, legend(1.4 if size < 8 else 1.0), flip=bool(right))


# ---- the watchers, on their fronts, seen from the side and facing the bird. x: the column of the near elbow, y: the ground row, trunk and leg: lengths in columns
WHO = {'man': dict(x=22, y=42, trunk=11, leg=10, h=('oh_hair', 2.4), s=('oh_skindeep', 4.8), hat=('oh_wingyellow', 4.4), c=('oh_cloth_teal', 4.6), t=('oh_maplebark', 4.4), b=('oh_maplebark', 6.0)),
       'woman': dict(x=32, y=51, trunk=11, leg=11, h=('oh_coasterwood', 5.6), s=('oh_skinrose', 6.0), hat=None, c=('oh_cloth_plum', 4.8), t=('oh_denim', 4.2), b=('oh_maplebark', 5.4)),
       'child': dict(x=29, y=62, trunk=8, leg=8, h=('oh_hair', 2.0), s=('oh_skinrose', 4.8), hat=('oh_denim', 4.6), c=('oh_tulipred', 4.2), t=('oh_denim', 4.8), b=('oh_coasterwood', 6.0))}
BONE = {'woman': (4.2, 4.6), 'man': (4.2, 4.6), 'child': (3.6, 4.1)}           # shoulder to elbow, elbow to hand


def arm(T, who, far):
    """The upper arm comes down from the shoulder to the elbow on the ground, the forearm lies forward from there with the hand at its end. The far arm lies a row behind, one step darker."""
    C = WHO[who]
    u, v = BONE[who]
    n, s = C['c']
    e = (C['x'] + .5 + far, C['y'] - far)
    a = (e[0] - u * .28, e[1] - u * .96)
    c = (e[0] + v, e[1])
    T.put(along(a, e, .9), n, s + (-.7 if far else .7))
    T.put(along(e, (c[0] - 1.2, c[1] + .3), .85), n, s + (-.4 if far else 1.5))
    x, y = int(c[0]) - 1, C['y'] - far
    T.put(box(x, y - 1, x + 1, y) | box(x + 2, y, x + 2, y), C['s'][0], C['s'][1] - (1.2 if far else 0))
    if not far:
        T.put(box(x, y - 1, x + 1, y - 1), C['s'][0], C['s'][1] + .8)
    return a, e, c


def head(T, who, look):
    """Seven columns by eight rows in profile, facing right (toward the bird) or left. A lifted face stands a row higher, its eye a row higher still, and shows its throat."""
    C = WHO[who]
    side, up, dx = look
    h, s = C['h'], C['s']
    if up:
        rows = ['.HHHHH.', 'HHHHHHH', 'hhSSSeS', 'hhaSSSn', 'hhSSSSS', 'hSSSSmm', '.SSSSSS', '.NNN...']
    else:
        rows = ['.HHHHH.', 'HHHHHHH', 'HHHHHHH', 'hhSSSSS', 'hhSSSeS', 'hhaSSSn', 'hhSSSmm', '.SSSSSS']
    if who == 'child':                                                        # a smaller head: one row less, and a bobble at the back of the hat; looking up, its mouth falls open
        rows = ['oHHHH..', 'oHHHHHH', 'hhSSSeS', 'hhacSSn', 'hSScSMM', '.SSSSSS', '.NNN...'] if up else ['oHHHH..', 'oHHHHHH', 'HHHHHHH', 'hhSSSeS', 'hhaSSSn', 'hSSSSmm', '.SSSSSS']
    T.sprite(rows, C['x'] + dx, C['y'] - 3, dict(o=('oh_coasterwood', 6.4), H=C['hat'] or h, h=h if C['hat'] else (h[0], h[1] - .8), S=s, e=('oh_hair', .4), a=(s[0], s[1] - .8), n=(s[0], s[1] + .8), c=(s[0], s[1] + .8),
                                                 M=(s[0], s[1] - 2.4), m=(s[0], s[1] - 1.0), N=(s[0], s[1] - 1.4)), flip=side < 0)


# where each looks, by pose: (1 right or -1 left, face lifted or not, the head's own shift in columns)
LOOK = {'woman': {0: (1, 0, 0), 8: (1, 1, 0), 14: (1, 1, -1), 21: (1, 1, 0), 27: (1, 0, 0)},
        'man': {0: (1, 0, 0), 7: (1, 1, 0), 13: (1, 1, -1), 15: (-1, 1, -2), 24: (1, 1, 0), 27: (1, 0, 0)},
        'child': {0: (1, 0, 0), 6: (1, 1, 0), 12: (1, 1, -1), 22: (1, 1, 0), 26: (1, 0, 0)}}
# the far shin, by pose: 0 flat on the ground, 1 half raised, 2 upright from the knee
KICK = {'woman': {0: 0, 3: 1, 4: 2, 7: 1, 8: 0, 16: 1, 17: 2, 20: 1, 21: 0}, 'man': {0: 0, 9: 1, 10: 2, 13: 1, 14: 0, 23: 1, 24: 2, 28: 1, 29: 0}, 'child': {0: 2, 2: 1, 3: 2, 5: 1, 6: 0, 11: 1, 12: 2, 14: 1, 15: 2, 18: 1, 19: 0, 27: 1, 28: 2}}


def dry_grass(T):
    """Last year's grass, dry and pressed flat where they lie: a soft patch in the wet field, its blades all lying one way."""
    d = ((XX + .5 - 18) / 28.0) ** 2 + ((YY + .5 - 50) / 17.0) ** 2 + .5 * (vn(XX / 4.0, YY / 2.5, 1.0, 51) - .5)
    s = 3.75 + 1.5 * (vn((XX - .6 * YY) / 1.5, YY / 4.0, 1.0, 52) - .5) - .8 * np.clip((d - .6) / .4, 0, 1)
    T.put((d < 1) & (YY > H + 2) & T.isa('oh_wetfield'), 'oh_wetfield', whole(s, 2))


# tufts of dry grass: column, foot row, blades' height. They stand before the bellies and the shins, never before a face or a hand
TUFTS = {'man': ((16, 44, 4), (5, 44, 3)), 'woman': ((26, 53, 4), (14, 53, 3), (39, 53, 2)), 'child': ((24, 63, 4), (13, 63, 3), (3, 62, 4), (37, 63, 2))}


def tufts(T, who):
    for x, y, h in TUFTS[who]:
        for i, (dx, lean) in enumerate(((-2, -1), (-1, 0), (0, -1), (1, 1), (2, 1))):
            for k in range(max(1, h - abs(dx))):
                T.dot(x + dx + lean * (k > 1), y - k, 'oh_wetfield', 4.1 + .7 * k + .4 * (i % 2))


def watcher(T, who, p):
    """From the shoes to the hands, seen from the side: legs, trunk, arms, head. The chest is propped on the forearms, the belly and the legs lie on the ground."""
    C = WHO[who]
    E, G, trunk, leg = C['x'], C['y'], C['trunk'], C['leg']
    c, t, b = C['c'], C['t'], C['b']
    kid = who == 'child'
    hip, toe = E - trunk, E - trunk - leg
    tall = 6 if kid else 7                                                    # rows from the ground to the top of the shoulder
    T.lift((YY >= G) & (YY <= G + 1) & (XX >= toe) & (XX <= E + 5) & T.isa('oh_wetfield'), -1.2)
    knee = (hip - leg * .42, G - 1.2)
    kick = at_pose(KICK[who], p)
    if kick:                                                                  # the far shin, up from the knee, the shoe at its end with the sole to the sky
        L = leg * (.56 if kid else .43)
        end = (knee[0] - (.75 if kick == 1 else .1) * L, knee[1] - (.66 if kick == 1 else 1.0) * L)
        T.put(along(knee, end, 1.0), t[0], t[1] - .5)
        x, y = int(round(end[0])) - 2, int(np.floor(end[1])) - 1
        T.put(box(x, y, x + 2, y), b[0], b[1] + .8)
        T.put(box(x, y + 1, x + 2, y + 1), b[0], b[1] - .8)
    for x in range(toe, hip + 1):                                             # the near leg: thigh, knee, shin
        top = G - int(round(np.interp(x, (toe, knee[0], hip), (1.0, 2.0, 3.6))))
        for y in range(top, G + 1):
            T.dot(x, y, t[0], t[1] + (.7 if y == top else -.9 if y == G else 0))
    T.put(box(toe - 1, G - 2, toe - 1, G), b[0], b[1] + .8)                     # its shoe, toes down, sole toward us and the left
    T.put(box(toe, G - 2, toe, G), b[0], b[1] - .8)
    arm(T, who, 1)
    for x in range(hip - 1, E + 2):                                           # the jacket: low at the hip, rising to the shoulder; the chest is off the ground before the elbow
        top = G - int(round(np.interp(x, (hip - 1, hip + 3, E - 1, E + 1), (3.6, 4.2, tall, tall - 1))))
        low = G - int(round(np.interp(x, (E - 5, E - 1, E + 1), (0, 1.6, 2.4))))
        for y in range(top, low + 1):
            T.dot(x, y, c[0], c[1] + (.8 if y == top else -1.5 if y >= low - 1 else 0))
    arm(T, who, 0)
    head(T, who, at_pose(LOOK[who], p))


def still(art):
    if art not in _STILL:
        T = Tones()
        sky(T, art)
        brush(T, art)
        field(T, art)
        pool(T)
        dry_grass(T)
        _STILL[art] = T
    return _STILL[art]


_STILL = {}


def scene(p, art):
    p %= BEATS
    T = still(art).copy()
    for w in ('man', 'woman', 'child'):                                       # the farthest first
        watcher(T, w, p)
        tufts(T, w)
    woodcock(T, art, p)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'woodcock dance')


if __name__ == '__main__':
    dusk = {'last pink': [(y, pk.shade('oh_lastpink', float(sky_steps(STOPS[False], y)))) for y in range(0, 25)]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=dusk)
    pk.finish(problems, code)
