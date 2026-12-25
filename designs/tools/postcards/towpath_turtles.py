"""towpath-turtles: painted turtles bask nose to tail on one slanting log in the old canal beside the Potomac; one climbs on at the low end, everybody is moved up, and the one at the top falls in; for the held week of the Maryland series, 1 May 2029, on a 64x64 LED panel.

The picture. Noon in early May. A still green canal lies under trees; along its far bank runs the flat pale towpath with patches of sun on it. In front one long pale log slants out of the water, broken off at its upper end, and five painted turtles sit on it nose to tail, all looking up the log. There is no room left.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). A small head comes up at the low end and looks along the full row. Then the sixth hauls itself out and pushes. The push goes up the log one turtle a pose, two pixels each: neck up, eyes open, one after another. The one in the middle is fast asleep with its chin on the bark; it is moved like the rest and does not wake. The one at the top has nowhere to go. It looks down, tips over, shows its yellow belly and plops in, and the next one looks after it. Now there is a free place at the top and it travels down the log as each moves up. In the meantime a soft dark turtle, head in front and one leg out on either side in turn, swims back below the log, the other way, to the low end.

How the loop closes. The turtle that falls is the turtle that climbs. Everybody has moved up by one place, and whoever takes a place looks as the one before did, because the look belongs to the place: wet and dark at the bottom, dry and lighter further up, and a pixel larger, since the log comes toward us. The middle place is the sleepy one: the sleeper wakes one place further up and wonders, and the turtle now in the middle lays down its head. So the last pose is the first one again, with everybody one place on.

The face. The light text pair stands on the shade under the trees, bottle green and plain, between two trunks; the brambles start under the date and nothing up there moves. Bank, path, log and turtles are whole below it. The art version lowers the wall of shade: a calm roof of leaves with four large clumps in the sun, trunks, and between them the wide river, grey-blue under a thin misty far bank; log and turtles stand six rows higher with more water in front.

Facts, each from a page that was read. National Park Service, Chesapeake and Ohio Canal: basking turtles are a frequent sight all along the canal, on logs and rocks; the eastern painted turtle has an olive-brown to black shell and yellow to red stripes on head, neck and limbs; reptiles warm their bodies with energy from the sun; the canal is 60 to 80 feet wide by section, and many watered parts are only 2 to 3 feet deep; the towpath was 12 feet wide and is 7 in some places now. Maryland Department of Natural Resources, field guide, on the midland form of the same species: 4 1/2 to 7 inches long, black head with bright yellow marks behind the eyes, red spots and yellow borders along the edge of a smooth, flattened shell; the most noticeable basking turtle there, seen from April to September on fallen logs; the belly of the eastern form is plain yellow to orange. University of Michigan, Animal Diversity Web: they bask in large groups on logs, as many as fifty on one, some on top of others. University of Ottawa, a study of basking groups: painted turtles gather where there is more room to bask, basking is critical for their warmth above all when the water is cold, and quarrels between basking turtles are often recorded.

Sizes, at about 50 px to the metre in front. Shells 7 and 8 px long, 14 to 16 cm, for 11 to 18 in life; the log 54 px, a little over a metre. The far bank stands some twenty metres behind and is drawn by eye: the path is two rows.

Where it departs from them. The yellow stripe of the neck is one pixel wide and the red edge is two touches in front and two in shade behind, or neither would be seen. The eye is one pale pixel, larger than life, because the story needs to show who is awake. How exactly a row gives way when one more climbs on is our own invention.

Set here: the ramps `md_canalnoon` and `md_turtleback`, an olive-black shell that stays apart from the green water at full size; `turtle` with a stiff shell and feet that find the bark, `HEAD`, and `WAY`, the column of every shell by pose.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'towpath-turtles'
FRAMES, SPEED = 48, 200
META = {"title": "Full Log", "category": "nature",
        "description": "Noon on the old canal beside the Potomac in Maryland, and painted turtles bask nose to tail on one slanting log with no room left. One more hauls itself up at the low end and pushes. The push goes along the row, the one in the middle is moved without waking up, and the one at the top falls in with a plop. It swims back under the green water, looks along the full row, and climbs. "
                       "#maryland #canal #turtle #spring #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'md_stillbay': pk.make_ramp(['#1C3E50', '#3C6C7C', '#7AA6AE', '#B3CFCC', '#DCE8DA', '#FFF9E2']),
    'md_crabred': pk.make_ramp(['#521410', '#982410', '#DA4418', '#F67A38', '#FFB47A', '#FFECD0']),
    'md_stillgreen': pk.make_ramp(['#0E2C24', '#1E4C36', '#44764A', '#7EA45E', '#BCCE8C', '#F0F4CE']),
    'md_canalnoon': pk.make_ramp(['#0A2A2C', '#164A42', '#307558', '#60A47E', '#AED2A4', '#ECF6D2']),
    'md_turtleback': pk.make_ramp(['#181A12', '#32321A', '#605A2A', '#A08E46', '#DCC884', '#F8EEC4']),
    # ---- carried over through Missouri's opener from earlier series, colours unchanged
    'md_youngleaf': pk.make_ramp(['#0E4A36', '#2C7E3A', '#62AC3C', '#A6D24E', '#DEEE84', '#FAFFD2']),
    'md_golddust': pk.make_ramp(['#3C2636', '#704A48', '#AC7A58', '#DEB072', '#F8DCA0', '#FFF6DA']),
    'md_elmbark': pk.make_ramp(['#1A1826', '#38323E', '#625A58', '#94897A', '#C8BCA0', '#F0E8CC']),
    'md_greens': pk.make_ramp(['#0C2428', '#1A4A30', '#388040', '#74B050', '#BCD880', '#F0F8CC']),
    'md_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
})
# drawn in quarter steps
FINE = ('md_stillbay', 'md_stillgreen', 'md_canalnoon')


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


# ---- the plan, in the rows of the face version; the art version lifts the far bank and the log by different amounts
BANK = {False: 32, True: 23}                                                 # the first row of water at the far bank
LIFT = {False: 0, True: 6}                                                   # how much higher log, turtles and rings stand
BASE, TIP = 6, 60                                                            # where the log leaves the water, and its broken end
WET = 56                                                                     # the row of the water at the low end


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


def top(x):
    """The row on which feet stand at column x of the log (face version)."""
    return 53 - int(np.floor(x / 8.0))


# ---- the far bank: a wall of trees in shade, the towpath with the sun on it, the bank's edge
WALL = ((0, .4), (12, 1.0), (25, 1.8))
WALL_ART = ((0, 1.0), (10, 2.0), (18, 3.0))
TRUNKS = {False: ((2, 3), (58, 2)), True: ((3, 3), (14, 1), (24, 2), (37, 1), (46, 3), (59, 2))}
#        boughs of the face version: middle, row, half width, half height, step
BOUGHS = ((62, 24, 7, 4, 2.8), (0, 25, 6, 3, 2.6))
#        the art version's crowns: where they end below, and the clumps the sun reaches
CROWNS = ((9, 9, 12, 4.4), (30, 10, 11, 4.4), (50, 9, 12, 4.6), (64, 8, 7, 5))
SUNLIT = ((7, 4, 8.5, 3.0), (27, 2, 6.5, 2.8), (45, 4, 9.0, 3.2), (63, 2, 5.5, 2.8))


def bough(T, x, y, a, b, step):
    """A bough of leaves: an uneven oval, the sun on its upper edge, shade below."""
    rag = 1.1 * vn(XX + 3 * x, YY * 1.6, 2.2, 6) + .45
    r = np.hypot((XX - x) / a, (YY - y) / b)
    on = r < rag
    on &= shifted(on, 1, 0) | shifted(on, -1, 0) | shifted(on, 0, 1) | shifted(on, 0, -1)     # no leaf on its own in the air
    high = (y - YY) / b
    T.put(on, 'md_greens', whole(step - .3 + 1.5 * high + 1.2 * (vn(XX, YY, 1.8, x + 9) - .5), 2))
    T.put(on & ~shifted(on, 0, 1), 'md_youngleaf', whole(step + .8 + 1.4 * (vn(XX, YY, 2.2, x) > .55), 2))


def crowns(T):
    """The trees over the path as one calm roof of shade, with a few large clumps in the sun."""
    edge = vn(XX, YY * 1.3, 2.2, 6) - .5
    roof = YY < 10
    for x, y, a, b in CROWNS:
        roof |= np.hypot((XX - x) / a, (YY - y) / b) < 1 + .16 * edge
    T.put(roof, 'md_greens', whole(np.interp(YY, (0, 5, 9, 13), (3.2, 2.8, 2.0, 1.4)) + .8 * (vn(XX, YY * 1.5, 6.0, 9) - .5) * (YY < 9), 2))
    for x, y, a, b in SUNLIT:                                                # each clump is a mound: light above and to the left, half shade below
        T.put(np.hypot((XX - x) / a, (YY - y) / b) < 1 + .5 * edge, 'md_greens', 3.8)
        T.put(np.hypot((XX - x + .6) / a, (YY - y + .8) / b) < .82 + .5 * edge, 'md_youngleaf', 3.2)
        T.put(np.hypot((XX - x + 1.4) / a, (YY - y + 1.4) / b) < .5 + .4 * edge, 'md_youngleaf', 4.6)


def bank(T, art):
    h = BANK[art]
    T.put(YY < h, 'md_stillgreen', whole(sky_steps(WALL_ART if art else WALL, YY), 4))
    if art:                                                                  # the wide river behind the trees, darker at its foot, and the misty woods on its other side
        T.put((YY >= 8) & (YY < h - 8), 'md_canalnoon', np.where(YY < h - 10, 6.75, 6.25))
        T.put((YY >= h - 8) & (YY < h - 5), 'md_stillbay', np.where(YY < h - 6, 6.0, 5.0))
    for x, w in TRUNKS[art]:
        T.put((XX >= x) & (XX < x + w) & (YY < h - 4), 'md_elmbark', np.where(XX == x, 4.4 if art else 2.8, 2.2 if art else 1.2))
    if not art:                                                              # brambles behind the path, under the date
        T.put((YY < h - 4) & (YY > h - 7.4 + 2.2 * vn(XX, 0 * XX, 2.6, 19)), 'md_greens', whole(2.6 + 1.4 * vn(XX, YY, 1.7, 4), 2))
    if art:
        crowns(T)
    else:
        for b in BOUGHS:
            bough(T, *b)
    # verge, path, bank
    sun = vn(XX, 0 * XX, 6.0, 13)
    T.put(YY == h - 5, 'md_youngleaf', np.where(vn(XX, YY, 1.6, 2) > .55, 2.4, np.where(sun > .45, 4.4, 3.2)))
    T.put((YY >= h - 4) & (YY <= h - 3), 'md_golddust', np.where(sun > .42, 7.4, 5.6) - .8 * (YY == h - 3))
    T.put(YY == h - 2, 'md_youngleaf', np.where(sun > .5, 5.0, 3.8))
    T.put(YY == h - 1, 'md_youngleaf', np.where(vn(XX, YY, 2.0, 7) > .5, 2.0, 1.0))


# ---- the still canal: the trees upside down at the far side, then the light of the open sky on green water
def water(T, art):
    h, up = BANK[art], LIFT[art]
    d = YY - h
    wet = d >= 0
    far = whole(np.interp(d, (0, 1, 3, 6, 11, 18, 31), (1.8, 2.8, 3.8, 5.0, 6.0, 5.4, 4.4)), 4)
    T.put(wet, 'md_canalnoon', far + (.1 if art else .25))
    # the dark of the trees reaches down in soft tongues of unlike length, the trunks inside them
    tongue = 3.0 + 7.0 * vn(XX, 0 * XX, 7.0, 33) + 1.2 * np.sin(YY * 2.1)
    T.put(wet & (d < tongue) & (d > 0), 'md_canalnoon', whole(2.8 + .2 * d, 4))
    T.put((d == 0), 'md_canalnoon', 1.4)
    y = YY + up
    glow = np.exp(-((XX - 36) / 30.0) ** 2 - ((y - 45 + .12 * (XX - 32)) / 6.0) ** 2)
    n = vn(XX, YY * 3.4, 9.0, 17)
    T.lift(wet & (d >= tongue), whole(1.2 * glow, 4))
    T.lift(wet & (d > 6) & (n > .78) & (YY % 3 == 0), .9)


def log(T, art):
    up = LIFT[art]
    y = YY + up
    # upside down in the water, broken by level lines
    mid = 58.5 + .16 * (XX - BASE)
    T.lift((XX >= BASE - 2) & (XX <= TIP) & (np.abs(y - mid) < 1.6 + .5 * np.sin(YY * 2.7)) & (y > WET), -.75)
    # what is under water at the low end
    T.lift((XX < BASE + 3) & (y >= WET) & (y <= WET + 2), -1.0)
    t = np.array([[top(x) for x in range(N)]] * N)
    k = y - t
    on = (XX >= BASE - 3) & (XX <= TIP) & (k >= 1) & (k <= 5) & (y < WET + (XX > BASE + 4))
    ragged = (XX == TIP) & ((k == 1) | (k > 3)) | (XX == TIP - 1) & (k == 5)
    bark = np.select([k == 1, k == 2, k == 3, k == 4], [8.0, 7.2, 6.0, 4.4], 2.6)
    grain = vn(XX, k * 3.0, 3.6, 9)
    T.put(on & ~ragged, 'md_elmbark', whole(bark - 1.2 * ((grain < .30) & (k > 1)) + .8 * ((grain > .72) & (k < 4)), 2))
    T.put(on & ~ragged & (XX >= TIP - 1) & (k > 1), 'md_golddust', np.where(k < 4, 7.4, 5.0))
    # a bright line where the water touches it
    T.put((y == WET) & (XX >= 1) & (XX < BASE + 5) & (XX != 5), 'md_canalnoon', 8.0)


# ---- a painted turtle, always facing up the log. The shell is one stiff piece; the legs reach down to the bark, wherever it is
#        shells by length: k dark, K a step lighter, s the sun on the back, r the red-orange edge, u the edge in shade, f a foot, b the yellow belly
SHELL = {7: ['..KsK..', '.KssKk.', 'KkkKkKk', 'kkKkkKk', '.uukrrf'],
         8: ['..KssK..', '.KssKKk.', 'KkkKkkKk', 'kkKkkKkk', '.uukkrrf']}
#        heads: rows, column from the shell's front end, rows above the shell's lowest
HEAD = {'rest': (['.gg.', '.geg', 'gygg', 'gg..'], 0, 1), 'up': (['.gg.', '.geg', '.ygg', 'gyg.', 'gg..'], 0, 1), 'low': (['.gg.', 'ggeg', 'yyg.'], 0, 0), 'down': (['gg..', 'gyg.', '.geg', '.ggg'], 0, -2)}


def ink(eye, dry):
    return {'k': ('md_turtleback', .4 + .3 * dry), 'K': ('md_turtleback', 1.6 + .5 * dry), 's': ('md_turtleback', 4.0 + .6 * dry), 'r': ('md_crabred', 5.4), 'u': ('md_crabred', 2.0),
            'g': ('md_turtleback', .5), 'y': ('md_cloth_yellow', 6.4), 'e': ('md_cloth_yellow', 8.8) if eye else ('md_turtleback', 4.0), 'f': ('md_turtleback', .2), 'b': ('md_cloth_yellow', 7.4)}


def turtle(T, x, size, head, eye, dry, step=0, sink=0, up=0):
    """A turtle with its shell's first column at x; `sink`: rows it still hangs back below the log's end, the rest under water."""
    c = ink(eye, dry)
    low = top(x + 2) - 1 + sink
    S, H = Tones(), Tones()

    def put(to, rows, x0, lift):
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch != '.':
                    to.dot(x0 + i, low - lift - (len(rows) - 1 - j), *c[ch])
    for i in (1 + step, 2 + step, size - 2 - step, size - 1 - step):             # hind foot and front foot, each on the bark
        for r in range(min(low + 1, top(x + i) + sink), top(x + i) + sink + 1):
            S.dot(x + i, r, *c['f'])
    put(S, SHELL[size], x, 0)
    rows, dx, lift = HEAD[head]
    put(H, rows, x + size - 1 + dx, lift)
    above = (YY < WET) | (XX > BASE + 4)
    rim = np.zeros((N, N), bool)                                             # a light edge parts this head from the shell in front
    for dx, dy in ((1, 0), (0, 1), (0, -1), (1, 1)):
        rim |= shifted(H.step >= 0, dx, dy)
    rim = shifted(rim & above & (XX > x + size), 0, -up)
    T.put(rim & T.isa('md_turtleback') & (T.step < 3.4) & (T.step > .3), 'md_turtleback', 4.6)
    for part in (S, H):
        ys, xs = np.nonzero((part.step >= 0) & above)
        for r, u in zip(ys, xs):
            T.dot(u, r - up, part.names[part.name[r, u]], part.step[r, u])


# ---- the one that goes over the end: tipping, then nose down with its belly to the log
TIPS = ['..KK.......', '.KssKk.....', 'KkssKkk....', '.ukkKkKk...', '..fbkkkkk..', '....bbkkrgg', '......fgyeg', '.......ggg.']
FALLS = ['..kK...', '.bkKk..', 'fbkssK.', '.bkssKk', '.bkkKkk', '.bkkkK.', 'fbrkk..', '..ggy..', '..geg..', '...gg..']
#        the ring on the water: rows of a flat oval, bright rim and dark middle
RINGS = [['.wwww.', 'wddddw', '.wwww.'], ['..wwwwww..', 'ww.dddd.ww', '..wwwwww..'], ['...wwwwww...', 'ww........ww', 'w..........w', '..wwwwwwww..']]
FALLCOL = 59                                                                 # where it goes in
SPLASH = 60


def ring(T, x, y, n, bright):
    T.sprite(RINGS[n], x - len(RINGS[n][0]) // 2, y + 1, {'w': ('md_canalnoon', bright), 'd': ('md_canalnoon', 2.6)})


#        the swimmer: head in front to the left, an oval shell, one leg out on either side in turn; soft, seen through the water
SWIM = [['...oo....', '....oo...', '....OOO..', 'oo.OOOOO.', 'oooOOOOO.', '....OOO..', '.........', '.........'], ['.........', '.........', '....OOO..', 'oooOOOOO.', 'oo.OOOOO.', '....OOO..', '....oo...', '...oo....']]


def swimmer(T, x, y, n):
    for j, row in enumerate(SWIM[n]):
        for i, ch in enumerate(row):
            if ch != '.':
                on = (XX == x + i) & (YY == y - 3 + j)
                T.lift(on, -2.2 if ch == 'O' else -1.35)


# ---- what happens, pose by pose. HOME: the five places on the log; who is moved up one place looks like whoever sat there before: larger, because the log comes toward us, and drier
HOME = (10, 20, 30, 40, 50)
SIZE = (7, 7, 8, 8, 8)
DRY = (.1, .5, .8, 1.1, 1.4)
#        the climber and the five: first pose of each column of the shell
WAY = ({3: -2, 5: -1, 6: 1, 20: 3, 21: 5, 22: 7, 23: 9, 24: 10},
       {0: 10, 6: 12, 19: 14, 20: 16, 21: 18, 22: 20},
       {0: 20, 7: 22, 18: 24, 19: 26, 20: 28, 21: 30},
       {0: 30, 8: 32, 18: 34, 19: 36, 20: 38, 21: 40},
       {0: 40, 9: 42, 16: 44, 17: 46, 18: 48, 19: 50},
       {0: 50, 10: 52})
SINKS = {3: 3, 4: 2, 5: 1, 6: 0}
#        heads: None is the look of the place
FACE = ({3: 'up', 6: 'rest', 25: None}, {0: None, 6: 'up', 9: 'rest', 23: None}, {0: None, 7: 'up', 10: 'rest', 26: 'low'}, {0: 'low', 25: 'up', 27: None}, {0: None, 9: 'up', 12: 'rest', 14: 'down', 16: 'rest', 21: 'up'}, {0: 'up', 11: 'down'})
REST = ('rest', 'up', 'low', 'rest', 'up')
OPEN = ({3: 1, 26: 0}, {0: 0, 6: 1, 24: 0}, {0: 0, 7: 1, 25: 0}, {0: 0, 25: 1, 29: 0}, {0: 0, 9: 1}, {0: 1})
SWIMS = {q: (int(round(54 - 4.3 * (q - 17))), int(round(SPLASH + .4 - .1 * (q - 17)))) for q in range(17, 30)}


def row_of(T, p, art):
    up = LIFT[art]
    for i in range(5, -1, -1):
        if i == 0 and p < 3 or i == 5 and p > 12:
            continue
        x = at_pose(WAY[i], p)
        place = max(0, i - 1) if p < 17 else i                               # from pose 17 on everybody counts by the new places
        head = at_pose(FACE[i], p) or REST[place]
        before = at_pose(WAY[i], p - 1) if p - 1 >= min(WAY[i]) else x
        size = 7 if i == 0 and p < 22 else SIZE[place] if p >= 21 or i == 0 else SIZE[max(0, i - 1)]
        turtle(T, x, size, head, bool(at_pose(OPEN[i], p)), DRY[place], step=int(x != before and p % 2), sink=at_pose(SINKS, p) if i == 0 else 0, up=up)


def scene(p, art):
    T = Tones()
    up = LIFT[art]
    bank(T, art)
    water(T, art)
    if p in SWIMS:
        x, y = SWIMS[p]
        swimmer(T, x, y - up, p % 2)
    log(T, art)
    row_of(T, p, art)
    c = ink(True, 1.4)
    if p == 13:
        T.sprite(TIPS, 53, 51 - up, c)
    if p == 14:
        T.sprite(FALLS, 57, 58 - up, c)
    if 15 <= p <= 18:
        ring(T, 58 if p > 15 else FALLCOL, SPLASH - up, min(2, p - 15), (8.6, 8.0, 7.2, 6.2)[p - 15])
    if p in (15, 16):
        for u, v in ((-4, 5), (0, 7), (3, 4)) if p == 15 else ((-5, 3), (0, 4), (4, 2)):
            T.dot(FALLCOL + u, SPLASH - v - up, 'md_canalnoon', 9.6)
    if p in (30, 31, 0, 1, 2):                                              # the small head at the low end
        rows = {30: ['.gg.'], 31: ['.gg.', '.geg'], 0: ['.gg.', '.geg', '.ygg'], 1: ['.gg.', '.geg', '.ygg'], 2: ['.gg.', '.geg', '.ygg', 'gyg.']}[p]
        T.sprite(rows, 1, WET - 1 - up, c)
        T.put((YY == WET - up) & (XX < 7), 'md_canalnoon', 8.0)
        T.put((YY == WET + 1 - up) & (XX > 0) & (XX < 6), 'md_canalnoon', 2.8)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the full log')


if __name__ == '__main__':
    skies = {'the shade under the trees': [(y, pk.shade('md_stillgreen', s)) for y, s in ((0, .4), (24, 1.8))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
