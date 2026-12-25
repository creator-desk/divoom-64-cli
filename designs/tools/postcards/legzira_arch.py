"""legzira-arch: two walkers and their dog cross the bar of evening light under the last arch of Legzira, and the dog meets its own shadow; for the Morocco series, held for 11 May 2029, on a 64x64 LED panel.

The picture. One huge arch of red rock grows out of the cliff on the left and stands with its other foot alone on the sand, spread at the base, sky and sea on its outer side. Its beds lie nearly level and run on from the cliff through the crown into the free foot. The sun stands low over the Atlantic in the opening. The wet sand mirrors what is behind it: dark rock on both sides, and between them the opening, as one long bar of light with soft edges.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). Two people walk along the beach, and in the bar of light long shadows start at their feet. The dog behind them puts its nose into the light, and something with very long legs stands on the sand under it. It steps back into the shade: gone. It goes in after all, lifts a paw, and the giant lifts one; it bows to play and wags, and the giant bows and wags. One of the walkers has turned round and beckons. A wave slides in, wets the dog's feet and washes the giant away in glitter. The dog looks for it, then runs after the others.

How the loop closes. The three leave on the left. The wave draws back, its glitter goes and the sand lies smooth again, and the two and the dog come along the beach from the right, the side they came from, as on any evening. The sea is back at its low line just before the first of them reaches the light.

The face. The light text pair stands on the calm dark rock over the opening, whose crown is under the date. The outer edge of the rock runs down the right side beyond the last digit, with the sky behind it, so that it is an arch and no cave. On the art version the crown of the opening is eleven rows higher and the arch shows its whole upper edge. Beach, people, dog and sea are the same in both.

Facts. The Natural Arch and Bridge Society: there were two arches; the one with an estimated span of 60 feet fell on 23 September 2016, the larger one with an estimated span of 90 feet still stands, about ten kilometres north of Sidi Ifni. The image library of the European Geosciences Union: mainly sandstone and mudstone. World Beach Guide: red sandstone, and one can walk under the arch at low tide, with care not to be cut off when the sea comes back. tide-forecast.com: spring tides at Sidi Ifni rise and fall by nearly three metres.

Sizes. The walkers are 12 px high, 7 px to the metre; the dog is 5 px at the shoulder, 0.7 m, a tall one. The foot of the arch is farther off, at 2.5 px to the metre by the height of the horizon; its opening is 28 px wide, about 11 m, two fifths of its span in life, which would be wider than the picture. The shadows are half as long again as those who cast them, the dog's 11 px to its own 7, laid on the sand head down; with a sun as low as this one they would be longer.

Where it departs from them. No source found gives the height of the arch. In May the sun sets a little north of west, almost straight out to sea, so that it shines through the arch only aslant; here it stands in the middle of the opening. Shadows end at the water, and the walkers' are softer than the dog's, so that the eye goes to the dog. The arch that fell is not shown.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'legzira-arch'
FRAMES, SPEED = 48, 200
META = {"title": "The Last Arch", "category": "nature",
        "description": "Two walkers and their dog cross the bar of evening light under the last great arch of Legzira, near Sidi Ifni in Morocco. The dog steps into the sun and a giant stands at its feet. It steps back: gone. It steps in, lifts a paw and bows to play, and the giant does it all too, until the Atlantic slides in and wipes it off the sand. "
                       "#morocco #beach #dog #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'ma_jutesack': pk.make_ramp(['#3E2C3A', '#745648', '#B08E68', '#DABE90', '#F4E2BC', '#FFF8E2']),
    'ma_skinwheat': pk.make_ramp(['#321E28', '#6C4430', '#AC7648', '#D8A470', '#F2CC9C', '#FFEED4']),
    'ma_skincoffee': pk.make_ramp(['#1A1018', '#3A241E', '#64422C', '#94694A', '#C89C76', '#F2D6B4']),
    'ma_vatbark': pk.make_ramp(['#241410', '#4C2C1C', '#7E4E2E', '#B07C50', '#DCB088', '#F8E4CA']),
    'ma_archrock': pk.make_ramp(['#240E1E', '#581E2A', '#9A3A2E', '#DC6E3A', '#FEB05E', '#FFECB0']),
    'ma_sunhaze': pk.make_ramp(['#465A84', '#8488A4', '#D4A290', '#F6B66C', '#FEDC90', '#FFFAE2']),
    'ma_goldsand': pk.make_ramp(['#34263E', '#684450', '#A06650', '#E09A58', '#FACC84', '#FFF2CC']),
    # ---- carried over through North Carolina's opener from earlier series, colours unchanged
    'ma_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'ma_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'ma_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'ma_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
})
# drawn in quarter steps
FINE = ('ma_archrock', 'ma_sunhaze',)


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

    def lay(self, im):
        """Colour it over im."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]

    def copy(self):
        out = Tones()
        out.step, out.name, out.names = self.step.copy(), self.name.copy(), list(self.names)
        return out


def shifted(mask, dx, dy):
    """A mask moved by whole pixels (dx right, dy down), nothing wrapping round."""
    out = np.zeros_like(mask)
    h, w = mask.shape
    ys, xs = slice(max(0, dy), min(h, h + dy)), slice(max(0, dx), min(w, w + dx))
    yo, xo = slice(max(0, -dy), min(h, h - dy)), slice(max(0, -dx), min(w, w - dx))
    out[ys, xs] = mask[yo, xo]
    return out


# ---- the plan. Beach, people, dog and sea stand on the same rows in both versions; only the arch and the sky differ
HORIZON, BASE, FOOT = 41, 45, 52                                              # the sea's far edge, the foot of the arch, the row on which people and dog stand
SUN = (31.0, 36.0)
#        the opening, from its left foot over the crown to its right foot, and the outer edge of the rock from the left over the top to the free foot
HOLE = {False: ((15, 47), (13.6, 42), (11.8, 39), (12.8, 35.6), (15.8, 33.4), (19.6, 32.8), (23.6, 30.8), (29, 30.0), (32, 28.7), (34.4, 28.2), (38, 28.8), (41.4, 31.4), (42.4, 34.6), (41.6, 37), (42.6, 40), (41.4, 43.4), (39.6, 47)),
        True: ((15, 47), (13.8, 42), (11.8, 37), (12.8, 32), (15.4, 28), (17.6, 24.4), (22.6, 21), (28, 20.0), (31.4, 18.2), (34.4, 17.6), (38, 18.4), (41.4, 22), (42.4, 27), (41.6, 31.6), (43, 36), (42, 40.4), (40.6, 43.6), (39.6, 47))}
EDGE = {False: ((-2, -2), (62, -2), (61.6, 5), (59.4, 9), (59.8, 15), (57.8, 19), (57.6, 24), (55.4, 28), (55.4, 32), (53.4, 35), (53, 38.6), (54.6, 42), (57, 44.4), (59.4, 47), (-2, 47)),
        True: ((-2, 1.6), (5, 2), (9, 4.4), (17, 4), (21, 2.4), (30, 2.6), (34, 5.4), (43, 6), (46.4, 9.6), (50, 11), (53.4, 16), (53.2, 21), (55.4, 26), (54.2, 32), (53.4, 37), (55.4, 41), (57.6, 44), (59.4, 47), (-2, 47))}
#         the rock's step by row where it is calm, and how strong its beds are
ROCK = {False: ((0, 12, 25, 30, 38, 46), (1.9, 2.1, 2.4, 2.9, 3.3, 2.8)), True: ((0, 8, 18, 30, 40, 46), (3.9, 3.6, 3.2, 3.0, 3.0, 2.6))}


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


def inside(points):
    """The pixels whose middle lies inside a closed outline."""
    on, x, y = np.zeros((N, N), bool), XX + .5, YY + .5
    for (a, b), (c, d) in zip(points, points[1:] + points[:1]):
        if b != d:
            on ^= ((b > y) != (d > y)) & (x < (c - a) * (y - b) / (d - b) + a)
    return on


def sky(T):
    """Gold haze over the sea, brightest round the sun, which is a plain low disc."""
    far = np.hypot((XX + .5 - SUN[0]) / 1.35, YY + .5 - SUN[1])
    T.put(YY < HORIZON, 'ma_sunhaze', whole(np.interp(YY, (0, 10, 20, 31, 40), (.4, 1.6, 3.0, 4.4, 5.4)) + np.interp(far, (2, 5, 10, 18), (2.4, 1.6, .7, 0)), 4))
    T.put(np.hypot(XX + .5 - SUN[0], YY + .5 - SUN[1]) < 3.2, 'ma_sunhaze', 10)


def rock(T, art):
    hole = inside(HOLE[art])
    ragged = (vn(XX / 2.4, 0 * XX, 1.0, 3) - .5) * 2.4                        # the foot of the rock is no ruled line
    on = inside(EDGE[art]) & ~hole & (YY < BASE + 1 + ragged)
    beds = YY + .8 * np.sin(XX / 9.0) + .05 * XX                              # beds that lie almost level and run on from the cliff through the crown into the free leg
    t = np.interp(YY, *ROCK[art])
    much = np.interp(YY, (24, 32), (.5, 1.0)) if not art else 1.0
    t = t + much * (1.9 * (vn(beds * 0, beds / 2.3, 1.0, 7) - .5) + 1.0 * (vn(XX / 7.0, beds / 1.2, 1.0, 9) - .5))
    T.put(on, 'ma_archrock', whole(t, 4 if not art else 2))
    near = np.hypot(XX - SUN[0], YY - SUN[1])
    wall = [on & (shifted(hole, -k, 0) | shifted(hole, 1 - k, 0) | shifted(hole, 0, -max(1, k - 1))) for k in (4, 3, 2, 1)]      # the inner wall on the cliff's side and under the crown, which looks at the sun
    for w, up in zip(wall, (3.4, 4.2, 5.2, 6.4) if art else (2.8, 3.4, 4.4, 5.8)):
        T.put(w & (YY < 44), 'ma_archrock', whole(up + .8 * (vn(beds * 0, beds / 1.6, 1.0, 7) - .5) + np.interp(near, (8, 24), (.9, -.7)), 2))
    T.put(on & shifted(hole, 1, 0), 'ma_archrock', whole(np.interp(near, (8, 24), (6.4, 4.4)), 2))
    out = ~inside(EDGE[art])
    T.put(on & (YY < 46) & shifted(out, -2, 0), 'ma_archrock', whole(np.interp(YY, (4, 34), (3.2, 4.4)), 2))      # the sun catches the outer edge over the sea, most of all low down
    T.put(on & (YY < 46) & shifted(out, -1, 0), 'ma_archrock', whole(np.interp(YY, (4, 34), (4.2, 5.8)), 2))
    if art:
        T.put(on & shifted(out, 0, 1) & (XX < 50), 'ma_archrock', 4.6)
    for x, y, w in ((3, 47, 4), (9, 46, 3), (59, 47, 3)):                      # blocks that have come down
        T.put((abs(XX - x) <= w / 2) & (YY >= y - 1) & (YY <= y), 'ma_archrock', 2.4)
        T.put((abs(XX - x) < w / 2 - .4) & (YY == y - 1), 'ma_archrock', 3.8)
    return on


# ---- the beach: wet sand that mirrors what stands behind it: dark rock on both sides, the bright opening between
def bar():
    """How much of the light lies on each pixel of the sand, 0 to 1: soft at both sides, no two rows alike."""
    wob = 1.6 * (vn(YY / 1.7, YY * 0, 1.0, 21) - .5)
    left, right = 15.4 + wob - .10 * (YY - 46), 40.6 + 1.8 * (vn(YY / 1.5, YY * 0, 1.0, 22) - .5) + .10 * (YY - 46)
    return np.clip(np.minimum(XX + .5 - left, right - XX - .5) / 4.0 + .5, 0, 1) * (YY >= BASE)


BAR = bar()


def beach(T):
    T.put(YY >= HORIZON, 'ma_sunhaze', whole(np.interp(YY, (41, 43, 44, 50), (.4, 1.0, 1.8, 1.4)), 4))
    open_right = np.clip((XX + .5 - 56 - .25 * (YY - 46) - 5 * vn(YY / 1.3, 0 * YY, 1.0, 25)) / 5.0, 0, 1)        # beyond the free leg the sand mirrors the sky again
    dark = np.interp(YY, (45, 50, 63), (2.0, 2.5, 3.1)) + .7 * (vn(XX / 7.0, YY / 1.1, 1.0, 23) - .5)
    lit = np.interp(YY, (45, 52, 63), (8.0, 7.2, 6.4)) + .9 * (vn(XX / 5.0, YY / 1.05, 1.0, 24) - .5) + np.interp(abs(XX - SUN[0]), (0, 3, 8), (1.0, .4, 0))
    T.put(YY >= BASE, 'ma_goldsand', whole(dark + (lit - dark) * BAR + 2.4 * open_right, 2))


# ---- the sea: it slides in from the right and from behind the arch, and draws back
LOWEST = ((0, 15, 17, 43, 45, 57, 64), (44, 44, 45, 45, 45, 45.4, 46.6))
HIGHEST = ((0, 6, 14, 26, 40, 64), (45, 49, 57, 64, 67, 69))
#      pose of the story: how far in the water stands
TIDE = {0: .46, 1: .36, 2: .27, 3: .19, 4: .12, 5: .06, 6: 0, 18: .05, 19: .12, 20: .20, 21: .28, 22: .37, 23: .48, 24: .60, 25: .72, 26: .83, 27: .92, 28: .88, 29: .78, 30: .67, 31: .56}


#        where the light ends in the sheet, row by row from BASE down: one sheet lies over both, so its two colours mesh in level dashes
LEFT = (18, 16, 19, 15, 17, 20, 16, 14, 18, 15, 19, 17, 14, 16, 20, 15, 18, 16, 19)
MARGIN = (0, 2, 4, 0, 3, 5, 2, 0, 4, 2, 5, 0, 2, 3, 5, 0, 3, 2, 4)              # how far the sheet reaches beyond it on the left
RIGHT = (40, 43, 38, 42, 39, 37, 42, 44, 40, 37, 39, 43, 41, 38, 44, 42, 37, 40, 38)
OUT = ((47, 45, 3), (49, 41, 4), (50, 47, 2), (53, 46, 3), (54, 40, 3), (55, 43, 4), (57, 47, 3), (58, 42, 3), (60, 45, 2), (61, 40, 4), (63, 43, 3))      # gold out in the blue: row, first column, length
IN = ((46, 36, 3), (48, 37, 3), (51, 36, 4), (52, 39, 3), (53, 34, 3), (56, 36, 4), (57, 34, 2), (59, 37, 4), (62, 35, 3), (48, 20, 2), (51, 18, 3), (54, 20, 3), (57, 17, 3), (60, 19, 2))      # blue-grey in the gold


STANDS = range(17, 25)                                                         # while somebody stands beside the light: no blue at the beckoning hand


def mesh(p):
    """How much of the light lies on each pixel of the sheet, 0 to 1."""
    on = np.zeros((N, N))
    for j, (a, b) in enumerate(zip(LEFT, RIGHT)):
        on[BASE + j, a:b] = 1
        on[BASE + j, a], on[BASE + j, b - 1] = .75, .75
    for table, v in ((OUT, .8), (IN, .25)):
        for y, x, n in table:
            if x < 30 and p in STANDS:
                continue
            x += ((p + 2) // 4 + y) % 2                                             # they sway by a pixel
            on[y, x:x + n] = v
    return on


def water(T, p, land):
    """Lay the sheet of water over the sand. Returns where it lies."""
    w = at_pose(TIDE, p)
    wob = 5.0 * (vn(XX / 8.0, 0 * XX, 1.0, 31) - .5) + 1.6 * (vn(XX / 2.6, 0 * XX, 1.0, 37) - .5)
    front = np.round(np.interp(XX, *LOWEST) * (1 - w) + np.interp(XX, *HIGHEST) * w + wob * min(1, 4 * w))
    light = mesh(p)
    edge = np.zeros(N) + 99
    edge[BASE:] = np.array(LEFT) - np.array(MARGIN) * (p not in STANDS)
    sheet = (YY >= BASE) & (YY < front) & ~land & (XX >= edge[:, None])
    thin = np.clip((front - YY) / 5.0, 0, 1)                                  # only near its edge the sand shows through
    T.put(sheet & ((thin > .5) | (vn(XX / 3.0, YY / 1.05, 1.0, 38) < thin + .2)), 'ma_sunhaze', whole(1.0 + 4.1 * light + 1.8 * np.clip((XX - 55 - 5 * vn(YY / 1.2, 0 * YY, 1.0, 39)) / 5.0, 0, 1) + (.5 + .5 * light) * (vn(XX / 7.0 + p * .15, YY / 1.05, 1.0, 32) - .5), 2))
    T.put(sheet & (light > .9) & (YY % 2 == 0) & (thin > .3) & (vn(XX / 1.7, YY + p // 3 * 5, 1.0, 42) > .60), 'ma_sunhaze', 8.4)      # and in the light it glitters
    coming = 18 <= p <= 27
    foam = (YY == front) & (YY >= BASE + 2) & ~land & (XX > 21) & (coming or w > .2) & (vn(XX / 2.2, 0 * XX + p // 3, 1.0, 33) > (.28 if coming else .5))
    if p in HOUND:                                                            # no white line through the dog, only in front of its feet and behind it
        foam &= (abs(XX - HOUND[p][0]) > 7) | (YY > FOOT)
    T.put(foam, 'ma_cloth_white', 8.4 if coming else 6.6)
    return sheet


def swell(T, p):
    """The far edge of the sea: short bright lines that wander."""
    sea = (T.name == T.index('ma_sunhaze')) & (YY >= HORIZON) & (YY < BASE)
    T.put(sea & (YY == 42) & (vn(XX / 3.0 - (p // 4) * .33, YY, 1.0, 35) > .62), 'ma_sunhaze', 2.6)
    T.put(sea & (YY == 44) & (vn(XX / 3.4 + 3, YY + (p + 4) // 8 % 4, 1.0, 36) > .38), 'ma_cloth_white', 8.0)
    for y, a, b in ((41, 29, 32), (42, 27, 31), (43, 29, 34)):                # the sun on the water, a broken stroke that sways by a pixel
        T.put(sea & (YY == y) & (XX >= a + (p // 4 + y) % 2) & (XX < b + (p // 4 + y) % 2), 'ma_sunhaze', 8.6)


# ---- the people, 7 pixels to the metre, drawn facing right on a sheet of their own
WHO = {'her': dict(h=('ma_cloth_teal', 5.0), H=('ma_cloth_teal', 6.8), s=('ma_skinwheat', 5.4), c=('ma_cloth_white', 7.4), d=('ma_cloth_white', 4.6), l=('ma_denim', 4.0), k=('ma_denim', 2.8), b=('ma_hair', 2.4)),
       'him': dict(h=('ma_hair', .8), H=('ma_hair', 2.2), s=('ma_skincoffee', 5.0), c=('ma_cloth_teal', 5.6), d=('ma_cloth_teal', 3.8), l=('ma_vatbark', 2.4), k=('ma_vatbark', 1.4), b=('ma_hair', 1.0))}
HEAD = {'her': ['.HHH.', 'hhHss', 'hhHss', 'hhhH.'], 'him': ['.HhH.', 'hhhhs', 'Hhsss', '.hsss']}
#        an arm from the shoulder, pixel by pixel: shoulder, elbow, wrist, hand. Two steps aslant and one straight in every pose, 3.83 px
ARM = {'fore': ((0, 0), (0, 1), (1, 2), (2, 3)), 'aft': ((0, 0), (-1, 1), (-2, 2), (-2, 3)), 'up': ((1, 0), (2, 1), (3, 1), (4, 0)), 'down': ((1, 0), (2, 1), (3, 1), (4, 2))}
for _n, _a in ARM.items():
    if abs(sum(float(np.hypot(c - a, d - b)) for (a, b), (c, d) in zip(_a, _a[1:])) - 3.83) > .01:
        raise ValueError(f'the arm {_n} has another length')
#        far leg, near leg: feet as columns from the hip; the arms, far and near
GAIT = {'a': (-2, 3, 'fore', 'aft'), 'b': (0, 1, None, 'aft'), 'c': (3, -2, 'aft', 'fore'), 'd': (1, 0, None, 'aft'), 'stand': (0, 1, None, 'aft'), 'up': (0, 1, 'aft', 'up'), 'down': (0, 1, 'aft', 'down')}
X0 = 30


def leg(T, x, foot, C, shoe):
    for j in range(3):
        T.dot(X0 + x * (j + 1) / 4 + (.0 if x >= 0 else .01), FOOT - 3 + j, *C)
    T.dot(X0 + x, FOOT, *shoe)
    T.dot(X0 + x + 1, FOOT, *shoe)


def person(T, who, how):
    """One walker over column X0, 12 px tall: head 4 rows, trunk 4, legs 4."""
    C = WHO[who]
    a, b, far, near = GAIT[how]
    top = FOOT - 7
    dim = lambda c, by: (c[0], c[1] - by)
    if far:
        for i, j in ARM[far][:-1]:
            T.dot(X0 + i, top + j, *dim(C['d'], .8))
        T.dot(X0 + ARM[far][-1][0], top + ARM[far][-1][1], *dim(C['s'], .8))
    leg(T, a, FOOT, C['k'], dim(C['b'], .6))
    leg(T, b, FOOT, C['l'], C['b'])
    for j in range(4):
        for i in (-1, 0, 1):
            T.dot(X0 + i, top + j, *C['c'])
    if who == 'her':                                                          # a long shirt, one row lower and wider at the hem
        for i in (-1, 0, 1):
            T.dot(X0 + i, top + 4, *C['c'])
    for i, j in ARM[near][:-1]:
        T.dot(X0 + i, top + j, *C['d'])
    T.dot(X0 + ARM[near][-1][0], top + ARM[near][-1][1], *C['s'])
    T.sprite(HEAD[who], X0 - 2, top - 1, C)


# ---- the dog, facing left
DOG = {'go0': ['..ee......b', '.sksb.....b', 'nmssbbbbbb.', '..mssbbbbs.', '..msssssss.', '..s.s..s.s.', '.s...s.s..s'],
       'go1': ['..ee......b', '.sksb....b.', 'nmssbbbbbb.', '..mssbbbbs.', '..msssssss.', '...ss...ss.', '..s..s..s.s'],
       'stand': ['..ee......b', '.sksb.....b', 'nmssbbbbbb.', '..mssbbbbs.', '..msssssss.', '...s.s..s.s', '...s.s..s.s'],
       'look': ['..........b', '.........b.', '.eebbbbbbb.', '.sksbbbbbs.', '.smssssssss', 'nm.s.s..s.s', '...s.s..s.s'],
       'paw': ['..ee......b', '.sksb.....b', 'nmssbbbbbb.', '..mssbbbbs.', 's.msssssss.', '.ss..s..s.s', '.....s..s.s'],
       'bow0': ['.........bb', '.......bb..', '......bbbb.', '.ee.bbbbss.', '.sksbbssss.', 'nmssss..s.s', '.ssss...s.s'],
       'bow1': ['.......b...', '.......b...', '......bbbb.', '.ee.bbbbss.', '.sksbbssss.', 'nmssss..s.s', '.ssss...s.s'],
       'run0': ['...........', '..ee.....bb', '.sksbbbbbb.', 'nmssbbbbbs.', '..mssssssss', '.ss......ss', 's..........'],
       'run1': ['...........', '..ee.....bb', '.sksbbbbbb.', 'nmssbbbbbs.', '..msssssss.', '....ss.ss..', '...s....s..']}
FUR = {'s': ('ma_jutesack', 4.0), 'm': ('ma_jutesack', 7.0), 'b': ('ma_vatbark', 2.0), 'e': ('ma_vatbark', 1.4), 'k': ('ma_hair', .4), 'n': ('ma_hair', .4)}


#        its giant, drawn upright; it is laid on the sand head down, its first column four left of the dog's
TALL = {'head': ['....#.............', '..####...........#', '######...........#', '...####.........#.', '....############..', '.....##########...'],
        'low': ['................#.', '................#.', '....#..........#..', '..#############...', '##############....'],
        'stand': ['.....##......##...', '.....##......##...', '......##....##....', '.......#.#..#.#...', '.......#.#..#.#...'],
        'go0': ['.....##......##...', '....###......###..', '....#..#....#..#..', '....#...#...#...#.', '.....#...#..#..#..'],
        'go1': ['.....##......##...', '.....###.....##...', '.....#.#....#.#...', '.....#..#...#.#...', '......#..#..#.#...'],
        'paw': ['.....##......##...', '...####......##...', '..##..##....##....', '..#....#....#.#...', '.......#....#.#...'],
        'bow0': ['................##', '..............##..', '.........######...', '........#######...', '....#...#######...', '..####.####..##...', '#########....##...', '...#####....#.#...', '....##......#.#...', '....#.......#.#...', '....#####...#.#...']}
TALL['bow1'] = ['............#.....', '............#.....'] + TALL['bow0'][2:]
GIANT = {how: TALL['head'] + TALL[how] for how in ('stand', 'go0', 'go1', 'paw')} | {how: TALL[how] for how in ('bow0', 'bow1')}
GIANT['look'] = TALL['low'] + ['...##.##########..'] + TALL['stand']


# ---- the story, pose by pose: column of the hip or of the dog's middle, how, does it look to the right
START = 11                                                                    # the pose of the story at which the film begins
STRIDE = 'abcd'


def him(p):
    if p < 17:
        return 66 - 3 * p, STRIDE[p % 4], 0
    if p < 25:
        return 15, {18: 'up', 19: 'up', 20: 'down', 21: 'up', 22: 'up', 23: 'down', 24: 'up'}.get(p, 'stand'), 1
    return 15 - 3 * (p - 24), STRIDE[p % 4], 0


def her(p):
    if p >= 29:
        return 66 - 3 * (p - 29), STRIDE[p % 4], 0
    if p < 17:
        return 57 - 3 * p, STRIDE[(p + 1) % 4], 0
    if p < 24:
        return 6, 'stand', 1
    return 6 - 3 * (p - 23), STRIDE[p % 4], 0


HOUND = {4: (67, 'go0'), 5: (64, 'go1'), 6: (61, 'go0'), 7: (58, 'go1'), 8: (55, 'go0'), 9: (52, 'go1'), 10: (49, 'go0'), 11: (43, 'go1'), 12: (40, 'look'), 13: (40, 'look'), 14: (47, 'stand'), 15: (47, 'look'), 16: (42, 'go0'),
         17: (38, 'go1'), 18: (34, 'go0'), 19: (30, 'paw'), 20: (30, 'paw'), 21: (30, 'bow0'), 22: (30, 'bow1'), 23: (30, 'bow0'), 24: (30, 'look'), 25: (30, 'look'), 26: (25, 'run0'), 27: (20, 'run1'), 28: (15, 'run0'), 29: (10, 'run1'), 30: (6, 'run0'), 31: (1, 'run1'), 0: (-5, 'run0'), 1: (-10, 'run1')}


#        drops thrown up by the running feet: column from the dog's middle, rows from the ground
SPLASH = {26: ((6, -1), (8, -3), (-5, 0)), 27: ((5, -2), (7, 0), (9, -1)), 28: ((6, 0), (8, -2), (-6, -1)), 29: ((6, -1), (9, 0))}


def cast(shade, S, x, deep):
    """The long shadow of a sheet whose foot stands over column x: thrown toward us from the feet, away from the sun, softer with distance. shade: how many steps darker each pixel gets; where two shadows meet the deeper one counts."""
    solid = S.step >= 0
    for r in range(FOOT + 1, N):
        d = r - FOOT
        src = int(round(FOOT - (d - 1) / 1.5))
        if src < 0:
            continue
        wide = 1 + .035 * d
        u = np.round((np.arange(N) - x - .045 * (x - SUN[0]) * d) / wide + x).astype(int)
        hit = (u >= 0) & (u < N) & solid[src, np.clip(u, 0, N - 1)]
        shade[r, hit] = np.maximum(shade[r, hit], 4.4 * np.interp(d, (1, 4, 11), deep))


def giant(shade, how, x):
    """The dog's own shadow: another dog, half as long again and on long legs."""
    on = Tones().sprite(GIANT[how][::-1], x - 9, FOOT + len(GIANT[how]), {'#': ('ma_hair', 0)})
    shade[on] = np.maximum(shade, np.interp(YY, (FOOT + 1, FOOT + 11), (4.2, 3.8)))[on]


def lay_over(T, S):
    """Put a sheet over the picture."""
    for i, name in enumerate(S.names):
        on = (S.name == i) & (S.step >= 0)
        T.put(on, name, S.step)


def cut(S, dx, flip):
    """A sheet mirrored about column X0 and moved by dx."""
    out = Tones()
    out.names = list(S.names)
    ys, xs = np.nonzero(S.step >= 0)
    u = (2 * X0 - xs if flip else xs) + dx
    ok = (u >= 0) & (u < N)
    out.step[ys[ok], u[ok]], out.name[ys[ok], u[ok]] = S.step[ys[ok], xs[ok]], S.name[ys[ok], xs[ok]]
    return out


_STILL = {}


def scene(p, art):
    p = (p + START) % BEATS
    if art not in _STILL:
        T = Tones()
        sky(T)
        beach(T)
        _STILL[art] = T, rock(T, art)
    T, land = _STILL[art][0].copy(), _STILL[art][1]
    swell(T, p)
    wet = water(T, p, land)
    L, shade = [], np.zeros((N, N))
    for who, (x, how, right) in (('her', her(p)), ('him', him(p))):
        S = Tones()
        person(S, who, how)
        L.append((cut(S, x - X0, not right), x, (1, .5, .42)))
    if p in HOUND:
        x, how = HOUND[p]
        for i, j in SPLASH.get(p, ()):
            T.dot(x + i, FOOT + j, 'ma_cloth_white', 8.6)
        S = Tones()
        S.sprite(DOG[how], X0 - 5, FOOT, FUR)
        L.append((cut(S, x - X0, False), x, None))
        if 10 < p < 24 and x < 47:                                            # one step back into the shade and it is gone
            giant(shade, how, x)
    for S, x, deep in L:
        if deep and not 24 <= p <= 31:                                        # by then the water glitters under everybody's feet
            cast(shade, S, x, deep)
    dry = ~wet & (T.name == T.index('ma_goldsand')) & (YY > FOOT)               # only on sand, and only where the light lies
    T.step[dry] -= (shade * BAR)[dry]
    for S, *_ in L:
        lay_over(T, S)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'legzira arch')


if __name__ == '__main__':
    skies = {'the rock behind the clock': [(y, pk.shade('ma_archrock', s)) for y, s in ((0, 1.7), (12, 2.0), (25, 2.6))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
