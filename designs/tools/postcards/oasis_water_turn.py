"""oasis-water-turn: a girl races the water from bed to bed in a palm grove near Skoura, and a frog on a leaflet wins, for 14 May 2028, on a 64x64 LED panel.

The picture. Morning under date palms. Two old trunks, rough with the stumps of cut fronds, stand at the sides, thinner ones fade into the shade behind them, and the sun comes down to the ground in patches. Between low earth banks lie three beds of unlike size with one crop each: low lucerne in flower, tall barley, tufts of mint. In front of them an earth channel runs across the picture, dug by hand and crooked, with grass and stones along its edge, with a short ditch aslant into every bed. The farmer, a dark-skinned man with a straw hat, an ochre shirt and rolled blue trousers, stands where the channel is stopped with a clod of earth. The girl has two short plaits, a turquoise shirt and violet trousers.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses; the loop opens in the middle of the race). It is this family's turn. The farmer lifts the clod out with both hands and lays it on the bank, and the water goes: a dark tongue through the dust with a bright rim, blue water behind it. The frog rides on a palm leaflet just behind the rim. The girl lets the water pass her and runs after it. At the barley the water has a wide bed to fill and waits, and she gets ahead. She is first at the last bed, turns round and waves the others on. They come: the frog floats past behind her heels and hops onto the bank on her other side. When she turns back it is sitting there. It has won, and she jumps.

How the loop closes. The turn is over. The farmer sets the clod back, and the channel falls dry behind it from the left to the right. The frog follows the water home, along the empty channel and over the clod, and so it is in front of her on the way back too. The beds drink: the water draws in from the edges, the soil stays dark, and then it pales from the edges inward. The leaflet has gone with the last water; the next one comes down from the left and stops at the clod, and the frog sits down on it. The girl puts one foot forward. What takes some days until the next turn takes two seconds here.

The face. The light text pair stands on the plain shade under the crowns, dark down to row 27; the near trunks and the tips of their fronds keep to the outer nine columns, and the patches of sun lie below row 34 and never move. The garden and everybody in it are the same as on the art version, five rows lower. The art version shows the crowns, cut by the upper edge, and those of the grove behind.

Facts, each from a page that was read. Wikipedia on Skoura: a network of canals is fed by khettaras, tunnels that bring water from the foothills, and by dams on the rivers; the owners of the land take turns to receive the water. A manual of the Japan International Cooperation Agency on the khettaras of the eastern Atlas: nearly all channels on the farms are plain earth; farmers turn the water into a plot by filling earth into the channel, on the day and hour of their water right; every oasis there floods small divided plots by turns. Wageningen University, a thesis on a Moroccan seguia: the word for a share of water is the word for a hoe, the flow that one farmer can guide. Wikipedia on oases, quoting a bulletin of the United States Department of Agriculture from 1906: small plots of vegetables, barley and alfalfa (lucerne) beneath the trees. FAO, date palm cultivation: up to 20 m high, fronds of 3 to 6 m, the trunk rough for years with the bases of old fronds. NParks, Singapore: trunks 40 to 60 cm thick, often broader at the foot. Wikipedia on the Sahara frog: green or brown, in oasis pools and irrigation canals, and an exceptional female from Morocco measured 10.45 cm.

Sizes, at 12 px to the metre. The farmer is 21 px with his hat, the girl 14 px. The trunks are 5 to 7 px, 40 to 60 cm. The water in the channel is 2 to 4 rows, some 15 to 35 cm. The beds are 16 to 18 px wide, about 1.5 m, smaller than most real ones, so that three of them fit. The clod is 7 px, 60 cm, about twice as large as one man would lift with ease. A frog of 8 cm would be one pixel; it is 6 by 4, six times too large, or nobody could tell that it is one.

Where it departs from them. The pages say that the channel is stopped with earth, not that it is one clod with grass on it. No page read names the crops of Skoura itself, mint in particular, or their state in May, and none gives the size of a bed there.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'oasis-water-turn'
FRAMES, SPEED = 48, 200
META = {"title": "Our Turn for the Water", "category": "nature",
        "description": "A palm grove near Skoura in Morocco, in the morning. It is our turn for the water: a farmer lifts a clod of earth out of the channel and it runs from bed to bed, lucerne, barley, mint. A girl races it along the bank and is first at the last bed. She turns round to see how far behind the others are. Behind her back a frog floats past on a palm leaflet. "
                       "#morocco #oasis #frog #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'ma_damask': pk.make_ramp(['#5A1644', '#9E2E68', '#DE5E92', '#F896B6', '#FFCAD4', '#FFF2EE']),
    'ma_barleygreen': pk.make_ramp(['#12343A', '#265C46', '#528C50', '#94BC60', '#D2DE92', '#F8F8D4']),
    'ma_jutesack': pk.make_ramp(['#3E2C3A', '#745648', '#B08E68', '#DABE90', '#F4E2BC', '#FFF8E2']),
    'ma_mustard': pk.make_ramp(['#38281C', '#6E4A18', '#B07E1E', '#DCAE42', '#F2D88E', '#FFF6DC']),
    'ma_skinchestnut': pk.make_ramp(['#241620', '#503226', '#855836', '#B4855A', '#DCB488', '#FAE2C2']),
    'ma_skincoffee': pk.make_ramp(['#1A1018', '#3A241E', '#64422C', '#94694A', '#C89C76', '#F2D6B4']),
    'ma_mintsprig': pk.make_ramp(['#0C3A30', '#18684A', '#3A9C64', '#80C88C', '#C4E8BC', '#F4FEEC']),
    'ma_workshopdim': pk.make_ramp(['#14141E', '#2C2830', '#504644', '#84745E', '#C6B08A', '#F8ECD0']),
    'ma_palmshade': pk.make_ramp(['#0C2024', '#1A3E34', '#345E40', '#6A8648', '#BCBE6C', '#F6F0B8']),
    'ma_palmfrond': pk.make_ramp(['#163630', '#305C44', '#5E8852', '#9AB266', '#D6DC98', '#FAFADA']),
    'ma_straitblue': pk.make_ramp(['#0C2E5E', '#185488', '#3482B2', '#74B2CC', '#BCDEE0', '#F4FCF4']),
    'ma_wetclod': pk.make_ramp(['#26161E', '#50302A', '#865440', '#BA805A', '#E4B68A', '#FBE8C8']),
    'ma_walnutcrown': pk.make_ramp(['#0E2A20', '#1E4A2E', '#3C6E38', '#729A4A', '#B4CA7C', '#EEF4CC']),
    # ---- carried over through North Carolina's opener from earlier series, colours unchanged
    'ma_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'ma_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'ma_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'ma_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
})
# drawn in quarter steps
FINE = ('ma_workshopdim', 'ma_palmshade',)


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


# ---- the plan, in the rows of the face version; the art version lifts the garden and everybody in it, and opens the crowns above
LIFT = {False: 0, True: 5}
FOOT, HERS = 55, 53                                                           # the rows on which he and she stand; she keeps to the upper side of the bank
START = 6                                                                     # the moment of the story at which the loop opens


def at_pose(table, s):
    """What a table of (first moment: state) says at moment s."""
    return table[max(q for q in table if q <= s)]


def between(table, s):
    """A number that runs evenly between the moments of a table."""
    k = sorted(table)
    return float(np.interp(s, k, [table[q] for q in k]))


# ---- the grove: plain dark shade above, and below it the far trunks and the ground behind the garden
SHADE = {False: ((0, 12, 25, 31, 37, 42), (.6, 1.2, 2.2, 4.0, 5.4, 6.0)), True: ((0, 8, 16, 24, 31, 38), (1.0, 1.6, 2.2, 3.2, 4.4, 5.2))}
#       centre and half axes of a patch of sun on the ground, in the rows of the face version
SUN = ((15, 38, 7, 2.6), (30, 37, 5, 1.8), (41, 38, 8, 2.4), (10, 47, 6, 4.6), (23, 46, 6.5, 4.4), (27, 51, 7, 2.4), (41, 45, 8, 5), (47, 51, 6, 2.2), (57, 47, 6, 3.8), (14, 54, 8, 2.2), (34, 55, 10, 2), (54, 55, 9, 2.2), (5, 62, 6, 1.6), (27, 62, 7, 1.4), (49, 62, 8, 1.5))


def sunlit(up):
    """1 where the sun comes through the crowns, 0 in the shade, .5 along the edges."""
    y = YY + up
    on = np.zeros((N, N))
    for cx, cy, a, b in SUN:
        d = ((XX - cx) / a) ** 2 + ((y - cy) / b) ** 2 + 1.1 * (vn(XX / 2.3, y / 1.6, 1.0, 7) - .5)
        on = np.maximum(on, np.where(d < .8, 1.0, np.where(d < 1.15, .5, 0)))
    return on


def far(T, art, up, sun):
    y = YY + up
    T.put(YY >= 0, 'ma_palmshade', whole(np.interp(YY, *SHADE[art]), 4))
    # the ground behind the garden: grass and low plots in shade and sun
    edge = np.round(34.4 + .8 * np.sin(XX / 5.0) + .9 * vn(XX / 3.0, 0 * XX, 1.0, 4))
    T.put(y >= edge, 'ma_barleygreen', whole(3.2 + 1.4 * (vn(XX / 1.4, y / 1.7, 1.0, 5) - .5) + 2.4 * sun + .8 * (y == edge), 2))
    T.put(((XX - 11) / 5.5) ** 2 + ((y - 40.5) / 4.5) ** 2 + .7 * (vn(XX / 2.0, y / 2.0, 1.0, 43) - .5) < 1, 'ma_barleygreen', whole(1.9 + 1.0 * vn(XX / 1.6, y / 1.2, 1.0, 41), 2))                     # a bush in the shade, behind his raised hand
    for x0, w, lean, foot, tone in ((13, 2, -.05, 38, 2.0), (20, 1, .06, 36, 2.8), (26, 3, .03, 38, 1.6), (38, 1, -.04, 36, 2.8), (44, 2, .05, 38, 1.8), (50, 1, 0, 36, 2.6)):
        x = x0 + lean * (foot - y)
        on = (y <= foot) & (XX >= np.round(x)) & (XX < np.round(x) + w)
        shade = np.interp(YY, *SHADE[art])
        fade = np.clip((y - (18 if art else 28)) / (14.0 if art else 6.0), 0, 1)
        on &= fade > .05
        T.put(on, 'ma_palmshade', whole(shade + np.minimum(0, tone - shade) * fade, 4))


# ---- the near date palms: rough trunks, and crowns that the upper edge cuts
def trunk(T, foot, top, w0, w1, seed, lean, up):
    y = YY + up
    t = (foot[1] - y) / float(foot[1] - top[1])
    c = np.round(foot[0] + (top[0] - foot[0]) * t + lean * np.sin(np.pi * t))
    # the stumps of old fronds sit like scales, each with a lit lip and shade under it
    u = XX - c + 30
    col, a = np.floor(u / 2.0), np.mod(u, 2.0)
    v = y + 40 + 2 * np.mod(col, 2) + np.round(1.2 * _hash(col, np.floor(y / 9.0), seed))
    row, b = np.floor(v / 4.0), np.mod(v, 4.0)
    rim = np.round(.9 * _hash(np.floor((y + 1) / 2.0), 0 * y + (XX > c), seed + 1))
    half = np.round((w0 + (w1 - w0) * np.clip(t * 1.6, 0, 1)) / 2 + 1.4 * np.clip(1 - t * 8, 0, 1)) + rim
    on = (np.abs(XX - c + .5) <= half) & (y <= foot[1]) & (t <= 1)
    v = (XX - c) / np.maximum(half, 1)
    T.put(on, 'ma_workshopdim', whole(3.9 - 1.3 * v + .8 * (_hash(col, row, seed + 2) - .5) + 1.1 * (b < 1) - 1.2 * (b >= 3) - .3 * a, 2))


def frond(T, x, y, reach, droop, side, tone, ramp='ma_palmfrond'):
    """One frond that arches out of the crown: a rib, and leaflets that hang from it in unlike lengths."""
    n = int(reach * 2.2)
    for i in range(n + 1):
        t = i / n
        u, v = x + side * reach * t, y - droop[0] * np.sin(np.pi * min(1, t * 1.12) * .62) + droop[1] * t ** 2.3
        ln = 3.6 * np.sin(np.pi * min(1, .16 + .9 * t)) ** .8
        for j in range(int(round(ln)) + 1):
            T.dot(u - side * .35 * j + side * .5 * t * j, v + j, ramp, tone + (1.4 if j == 0 else 0) - .5 * j - .8 * (i % 3 == 1))


CROWNS = {False: (((-1, 1), ((9, (1, 8), 1, 2.4), (8, (3, 3), 1, 3.2))), ((62, 0), ((8, (0, 9), -1, 2.6), (6, (2, 4), -1, 3.4)))),
          True: (((-1, 6), ((17, (3, 9), 1, 3.0), (13, (6, 3), 1, 4.2), (9, (0, 10), 1, 2.2))), ((61, 4), ((20, (2, 9), -1, 2.8), (16, (5, 2), -1, 4.0), (10, (0, 11), -1, 2.0), (6, (2, 8), 1, 3.4))),
                 ((31, -5), ((13, (1, 7), 1, 1.8), (12, (0, 9), -1, 1.8))))}


FAR_CROWNS = ((27, 9, 10, 3.6), (46, 6, 9, 3.4), (14, 4, 8, 3.0))                 # those of the grove behind, on the art version only: column, row, reach, tone


def grove(T):
    for x, y, r, tone in FAR_CROWNS:
        for reach, droop, side in ((r, (1, 6), 1), (r - 1, (0, 8), -1), (r - 3, (4, 2), 1), (r - 2, (3, 3), -1), (r - 6, (0, 9), 1)):
            frond(T, x, y, reach, droop, side, tone, 'ma_palmshade')


# ---- the garden: three beds of unlike size between low earth banks, and the channel in front of them
#     left edge at the front and at the back, right edge likewise, back row, the gap in the bank, the crop
BEDS = {'lucerne': ((14, 18), (31, 33), 44, 22), 'barley': ((35, 37), (50, 48), 40, 41), 'mint': ((54, 52), (72, 66), 42, 57)}
FRONT = 52                                                                    # the last row of the beds


def bed(name, up):
    (l0, l1), (r0, r1), back, _ = BEDS[name]
    y = YY + up
    t = (FRONT - y) / float(FRONT - back)
    w = .8 * np.sin(y / 1.9 + l0) + .5 * np.sin(y / 3.1)
    top = back + np.round(.8 * np.sin(XX / 3.7 + l0))
    front = FRONT + np.round(.6 * np.sin(XX / 4.3 + l0))
    return (XX >= np.round(l0 + (l1 - l0) * t + w)) & (XX <= np.round(r0 + (r1 - r0) * t + w)) & (y >= top) & (y <= front)


def inward(on):
    """How many pixels each place of a mask lies inside its edge."""
    out, m = np.zeros((N, N)), on.copy()
    while m.any():
        out += m
        m = m & shifted(m, 1, 0) & shifted(m, -1, 0) & (shifted(m, 0, 1) | (YY == 0)) & shifted(m, 0, -1)
    return out


#       moment: how far the water has run into a bed from its gap; then how far it has sunk in from the edges, and how far the soil has dried
FILL = {'lucerne': {3: 0, 9: 27}, 'barley': {7: 0, 13: 27}, 'mint': {13: 0, 18: 26}}
SINK = {'lucerne': {21: 0, 25: 6}, 'barley': {22: 0, 26: 6}, 'mint': {23: 0, 27: 6}}
DRY = {'lucerne': {25: 0, 30: 8}, 'barley': {25.6: 0, 30.6: 8}, 'mint': {26: 0, 31: 8}}
HEAD_AT = {1: 17, 2: 21, 3: 25, 4: 30, 5: 35, 6: 40, 7: 44, 10: 44, 11: 47, 12: 51, 13: 55, 14: 59, 15: 63, 16: 68}      # the front of the water in the channel
TAIL_AT = {21: 17, 22: 24, 23: 31, 24: 38, 25: 45, 26: 52, 27: 59, 28: 68}                                               # and where the last of it is, once the clod is back


def steps(table):
    """A line that rises or falls by a pixel at uneven distances: table is ((from column, row), ...)."""
    return np.array([[v for x0, v in table if x0 <= x][-1] for x in range(N)], float)[None, :] * np.ones((N, 1))


#       first and last row of the water in the channel, dug by hand
BANK = steps(((0, 58), (8, 59), (17, 58), (26, 59), (37, 58), (47, 59), (58, 58)))
EDGE = steps(((0, 61), (5, 60), (13, 61), (21, 60), (33, 61), (42, 60), (51, 61), (60, 60)))
#       the glints: column, row under the far bank, length, step, and how many rows its tail lies lower; no two alike side by side
GLINTS = ((2, 1, 4, 5.6, 0), (9, 2, 1, 9.0, 0), (13, 1, 2, 6.0, 1), (20, 2, 4, 5.4, 0), (27, 1, 1, 6.4, 0), (31, 2, 2, 5.8, 0), (36, 1, 4, 5.6, 1), (43, 2, 1, 6.0, 0), (47, 1, 2, 9.0, 0), (53, 2, 4, 5.8, 0), (59, 1, 1, 6.0, 0))


def glints(T, on, row, s):
    """Short lights that drift down with the water, two columns a moment, once across the picture in a loop."""
    for x, r, n, step, fall in GLINTS:
        u = np.mod(XX - x - 2 * int(s), N)
        T.put(on & (u < n) & (row == r + fall * (u >= n / 2.0)), 'ma_straitblue', step)


def ground(T, up, s, sun):
    """The banks, the path, the beds' soil and all the water at moment s."""
    y = YY + up
    grain = vn(XX / 2.2, y / 1.1, 1.0, 9) - .5
    earth = y >= np.round(np.where(XX < 14, FRONT - .4 + .7 * np.sin(XX / 5.0), 47 + .8 * np.sin(XX / 2.0)))
    for name in BEDS:                                                                         # low banks round every bed, lit along the top
        on = bed(name, up)
        rim = (shifted(on, 1, 0) | shifted(on, -1, 0) | shifted(on, 0, 1)) & (y > 47)
        T.put(rim, 'ma_wetclod', whole(5.0 + .4 * grain + 1.0 * sun, 2))
    T.put(earth, 'ma_wetclod', whole(7.0 + .8 * grain + 1.6 * sun - 1.4 * (y < 49), 2))
    for name, (_, _, _, gap) in BEDS.items():
        on = bed(name, up)
        cut = (np.abs(XX - gap - np.round((55 - y) * .9)) <= 1) & (y > FRONT - 2) & (y < BANK)             # the opening in the bank, aslant as the water runs
        on = on | cut
        e = inward(on | (y > FRONT) & on)
        d = np.hypot(XX - gap, (y - 54) * 1.5) + 2.6 * (vn(XX / 2.4, y / 2.0, 1.0, 13) - .5)
        dry = 4.2 + .8 * grain + 1.2 * sun
        r, sunk, dried = between(FILL[name], s), between(SINK[name], s), between(DRY[name], s)
        T.put(on, 'ma_wetclod', whole(dry, 2))
        if name == 'lucerne':                                                                                      # low seedlings on the dry soil where she waits
            T.put(on & (XX > 23) & (y < FRONT - 1), 'ma_walnutcrown', whole(2.4 + 1.4 * vn(XX / 1.3, y / 2.0, 1.0, 45), 2))
        T.put(on & ~shifted(on, 0, 2) & (y < FRONT - 5), 'ma_barleygreen', whole(3.0 + 1.6 * sun, 2))            # grass on the bank behind
        if r > 0:
            wet = on & (d < r) & ~(e <= dried - 1 + 1.4 * grain)
            T.put(wet, 'ma_wetclod', whole(2.4 + .8 * sun + .5 * grain, 2))
            half = wet & (e <= dried + .6) & (dried > 0)
            T.put(half, 'ma_wetclod', whole(3.8 + 1.0 * sun, 2))
            pool = on & (d < r - 2.4) & (e > sunk - .4 + 1.2 * grain) & (sunk < 6)
            T.put(pool, 'ma_straitblue', whole(6.0 - .09 * (FRONT - y) + .6 * sun + .5 * (vn(XX / 5.0, y / 1.0, 1.0, 31) - .5), 2))
            T.put(pool & (np.mod(XX - s // 2 + 5 * np.mod(y * 7, 3), 17) < 1 + np.mod(y, 2)) & (sun > .6) & (y > 47), 'ma_straitblue', 7.0)
    channel(T, up, s, sun)


def channel(T, up, s, sun):
    y = YY + up
    row, on = y - BANK, (y >= BANK) & (y <= EDGE)
    head, tail = between(HEAD_AT, s), between(TAIL_AT, s)
    dust = whole(5.4 + .9 * (vn(XX / 2.0, y, 1.0, 17) - .5) + .8 * sun, 2)
    T.put(on, 'ma_wetclod', dust)
    T.put(row == -1, 'ma_wetclod', whole(3.2 + .8 * sun, 2))
    nose = np.where(row == 0, 1, 0)                                           # a rounded tongue
    run = on & (XX <= head - nose) & (XX >= 14) & (s > 1)
    gone = run & (XX < tail + 1.0 * np.sin(row * 2)) & (s >= 21)
    paled = np.clip(s - 24 - XX / 16.0, 0, 3)
    T.put(run, 'ma_wetclod', whole(2.6 + .4 * sun - .6 * (XX < head - 3), 2))
    T.put(gone, 'ma_wetclod', whole(2.4 + paled * 1.1 + .4 * sun, 2))
    if s >= 29:
        T.put(gone & (paled >= 3), 'ma_wetclod', dust)
    T.put(run & ~gone & (XX < head - 3 + (row == 1)), 'ma_straitblue', 1.6)
    blue = (run & ~gone & (XX < head - 6 + (row == 1))) | (on & (XX < 14))
    T.put(blue, 'ma_straitblue', whole(4.0 + .5 * sun - 1.6 * (row == 0), 2))          # the far bank's shade lies on the first row
    glints(T, blue, row, s)
    edge = run & ~gone & (XX > head - nose - 1) & (s < 16)
    T.put(edge, 'ma_straitblue', whole(6.0 + 3.0 * (row == 1), 2))                                          # the glittering rim of the tongue
    # the bank on our side, in the shade, with some grass
    T.put(y > EDGE, 'ma_wetclod', whole(4.8 + .8 * (vn(XX / 2.4, y, 1.0, 19) - .5) + 1.8 * sun, 2))
    T.put(y == EDGE + 1, 'ma_wetclod', whole(6.0 + 1.4 * sun, 2))


# ---- the crops, upright in their beds, drawn from the back to the front
def tuft(T, x, foot, h, ramp, step):
    """A few upright stalks from one foot, the middle one the tallest."""
    for dx, k in ((-1, h - 2 + (x + foot) % 2), (0, h), (1, h - 1 - (x + foot) % 3 // 2)):
        for j in range(k):
            T.dot(x + dx * (1 + (j > 2 and h > 5)), foot - j, ramp, step + 3.4 * j / h - .6 * (dx == 1) - 1.0 * (j == 0))


#       the loose rows of tufts that stand in the water: foot, height, columns
ROWS = {'lucerne': ((46, 3, (15, 19, 24, 29, 32)), (49, 4, (17, 22, 28, 31, 35)), (51, 3, (24,)), (52, 4, (15, 20, 29, 33))),
        'barley': ((50, 4, (35, 40, 46, 50)), (52, 5, (37, 43, 48)))}


def crops(T, up, sun):
    lit = lambda x, y: sun[int(np.clip(round(y - up), 0, N - 1)), int(np.clip(round(x), 0, N - 1))]
    rnd = lambda a, b: float(_hash(a, b, 23))
    for name in BEDS:
        on = bed(name, up)
        inside = lambda x, y: 0 <= x < N and 0 <= y - up < N and on[y - up, x]
        if name == 'barley':                                                  # tall and close, open in front
            for x in range(28, 56):
                if inside(x, 46):
                    top, g = 35 + int(rnd(x, 61) * 3.2), rnd(x, 7)
                    for y in range(top, 48):
                        T.dot(x, y - up, 'ma_barleygreen', 6.0 - .32 * (y - top) + 1.2 * lit(x, y) - 1.5 * g + 1.0 * (y < top + 2))
                    if g > .55:                                              # ears of the nearer ones, lower down
                        for j in range(3):
                            T.dot(x, top + 4 + int(rnd(x, 62) * 3) + j - up, 'ma_barleygreen', 6.4 - .6 * j + .8 * lit(x, 42))
        elif name == 'lucerne':                                               # low, in three uneven rows with the soil between them
            for x, top in ((12, 45), (13, 44), (14, 43), (15, 43), (16, 44)):     # grass on the bank at its left end
                for y in range(top, 48):
                    T.dot(x, y - up, 'ma_barleygreen', 4.6 - .55 * (y - top) + .5 * (x % 2))
            for x in range(12, 36):
                f, clump = 42 + int(round(.7 * np.sin(x / 2.9))), rnd(x // 2, 0) * .7 + rnd(x, 0) * .3
                if (inside(x, f) or 14 < x < 34) and clump >= .16:
                    h, g = 3 + (clump > .4), 1.5 * lit(x, f)
                    for j in range(h):
                        T.dot(x, f - j - up, 'ma_walnutcrown', 2.4 + (3.0 * j / (h - 1)) + g * (j > 0) - .8 * (x % 3 == 0))
                    if x < 26 and rnd(x, 3) < .3:
                        T.dot(x, f - h - up, 'ma_cloth_plum', 6)
        else:
            for x, f, k in ((50, 45, 0), (55, 44, 1), (60, 45, 0), (52, 48, 1), (58, 48, 1), (63, 49, 1), (54, 52, 1), (60, 52, 1)):
                g = 1.5 * lit(x + 2, f - 2)
                T.sprite([['..GG..', '.gGGg.', 'gGggGG', 'ggdgGg', '.dgdd.'], ['.GG...', 'gGGgG.', 'ggdGGg', '.ddgd.'], ['..G.G.', '.GGgGg', 'gGggGg', 'dgggdd', '.dddd.']][k], x, f - up,
                         {'g': ('ma_mintsprig', 3.0 + g), 'G': ('ma_mintsprig', 4.6 + g), 'd': ('ma_mintsprig', 1.2)})
        x0, x1, low, ramp = {'lucerne': (13, 38, 43, 'ma_walnutcrown'), 'barley': (33, 38, 49, 'ma_barleygreen'), 'mint': (49, 64, 45, 'ma_mintsprig')}[name]
        for y in range(BEDS[name][2] - 1, low + 5):                           # the leaves close up towards the back
            for x in range(x0, x1):
                if y <= low + 4 * (name == 'mint' and x < 53) and 0 <= x < N and T.step[y - up, x] < 0:
                    T.dot(x, y - up, ramp, 2.4 + 1.8 * rnd(x, y // 3))
        for f, h, columns in ROWS.get(name, ()):
            for x in columns:
                tuft(T, x, f - (f < 50 and x * 7 % 5 < 2) - up, h + (x % 3 == 0), 'ma_walnutcrown' if name == 'lucerne' else 'ma_barleygreen', 3.3 + 1.2 * lit(x, f) + .8 * (name == 'barley'))


def verge(T, up):
    """Grass on our side of the channel, in the shade, in unlike tufts."""
    for x, h, k in ((1, 3, 0), (4, 2, 1), (11, 2, 0), (18, 3, 1), (21, 2, 0), (33, 2, 1), (36, 3, 0), (39, 2, 0), (46, 2, 1), (54, 3, 0), (57, 3, 1), (62, 2, 0)):
        for i, (dx, lean, dh) in enumerate(((0, -1, 0), (1, 0, 1), (2, 1, 0), (3, 1, -1))):
            for j in range(h + dh + (2 if up else 0)):
                T.dot(x + dx + round(lean * j / 3.0), 63 - j, 'ma_barleygreen', 1.6 + .8 * j + .5 * ((i + k) % 2))
    for x, y in ((8, 61), (29, 62), (52, 62)):                                # tufts and stones that reach over the water's edge
        tuft(T, x, y - up, 4, 'ma_barleygreen', 2.4)
    for x, y, rows in ((17, 62, ['.gG.', 'dggG']), (43, 62, ['.gG', 'dgg'])):
        T.sprite(rows, x, y - up, {'d': ('ma_workshopdim', 2.2), 'g': ('ma_workshopdim', 4.4), 'G': ('ma_workshopdim', 6.4)})


# ---- things: the clod, the leaflet, the frog
CLOD = ['..G.g..',
        '.gGggG.',
        '.EgEegg',
        'eEeeEed',
        'eeedeed',
        '.dddd..']


def clod(T, x, foot):
    T.sprite(CLOD, x, foot, {'g': ('ma_barleygreen', 4.4), 'G': ('ma_barleygreen', 6.6), 'E': ('ma_wetclod', 4.8), 'e': ('ma_wetclod', 3.6), 'd': ('ma_wetclod', 2.0)})


FROG = {'sit': ['..geg.', '.gGGGG', 'LLdGcc', 'LLLd.g'],
        'leap': ['...geg', '.gGGGG', 'LLgGc.', 'L..g..']}


def frog(T, x, foot, how, turn):
    rows = [r[::-1] for r in FROG[how]] if turn else FROG[how]
    T.sprite(rows, x, foot, {'g': ('ma_mintsprig', 3.8), 'G': ('ma_mintsprig', 5.2), 'L': ('ma_mintsprig', 6.8), 'd': ('ma_mintsprig', .6), 'e': ('ma_hair', 0), 'c': ('ma_barleygreen', 9)})


def leaflet(T, x, y):
    for i, (dy, c) in enumerate(((-1, 5.0), (0, 6.4), (0, 7.2), (0, 7.2), (0, 7.2), (0, 6.4), (0, 6.4), (0, 5.6), (-1, 5.0))):
        T.dot(x + i, y + dy, 'ma_palmfrond', c)


# ---- people, 12 pixels to the metre: each is drawn facing right on a sheet of its own, the middle of the hips on column 32, the soles on row 60
X0, Y0 = 32, 60
WHO = {'farmer': dict(s=('ma_skincoffee', 4.8), m=('ma_skincoffee', 4.0), e=('ma_hair', 0), b=('ma_hair', .6), H=('ma_jutesack', 8.2), h=('ma_jutesack', 6.0), v=('ma_jutesack', 4.4),
                      c=('ma_mustard', 4.8), C=('ma_mustard', 6.0), D=('ma_mustard', 3.6), j=('ma_denim', 3.4), J=('ma_denim', 2.2), k=('ma_hair', 1.6), K=('ma_hair', 4.2), S=('ma_skincoffee', 3.8)),
       'girl': dict(s=('ma_skinchestnut', 5.2), m=('ma_skinchestnut', 4.4), e=('ma_hair', 0), y=('ma_hair', .6), Y=('ma_hair', 1.8), r=('ma_damask', 5.6),
                    c=('ma_cloth_teal', 5.4), C=('ma_cloth_teal', 7.2), D=('ma_cloth_teal', 3.6), j=('ma_cloth_plum', 3.4), J=('ma_cloth_plum', 2.2), k=('ma_hair', 1.6), K=('ma_hair', 4.2))}
BONE = {'farmer': 2.8, 'girl': 1.8}                                           # both bones of an arm
SHANK = 3.6                                                                   # both bones of the farmer's leg
FARMER_HEAD = ['..HHHH...', '.HHHHHh..', 'hHHHHHHHh', '.bsssss..', '.bssses..', '..ssssss.', '..ssmms..', '..sssss..']
GIRL_HEAD = ['..yYYy..', '.yyyyyy.', '.yyysss.', '.yysses.', '..ssssss', '..ssmm..', '...sss..']


def joint(a, c, bone, side):
    """The elbow or knee between a and c for two bones of one length; side: 1 to the right of the way from a to c, -1 to the left."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = float(np.hypot(dx, dy))
    if d > 2 * bone + 1e-6:
        raise ValueError(f'{c} is out of reach of {a}: {d:.2f} px for two bones of {bone}')
    h = float(np.sqrt(max(0, bone ** 2 - d * d / 4))) * side
    return (a[0] + c[0]) / 2 - dy / (d or 1) * h, (a[1] + c[1]) / 2 + dx / (d or 1) * h


def along(a, b, r):
    """The pixels within r of the line from a to b."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = np.clip(((XX - a[0]) * dx + (YY - a[1]) * dy) / (dx * dx + dy * dy or 1), 0, 1)
    return np.hypot(XX - a[0] - t * dx, YY - a[1] - t * dy) <= r


def arm(S, who, a, to, far, side=1, under=False):
    """A sleeve from shoulder a to the wrist at a + to, and a hand beyond it."""
    C, bone = WHO[who], BONE[who]
    c = (a[0] + to[0], a[1] + to[1])
    b = joint(a, c, bone, side)
    dx, dy = c[0] - b[0], c[1] - b[1]
    wave = who == 'farmer' and -dy > abs(dx)
    r = 1.0 if wave else .72 if who == 'farmer' else .6
    on = along(a, b, r) | along(b, c, r)
    if not far:                                                               # the arm's own shade parts it from the shirt behind
        S.put((shifted(on, 1, 0) | shifted(on, 0, 1)) & under, C['D'][0], C['D'][1] + .3)
    S.put(on, *C['D' if far else 'C'])
    x, y = int(np.floor(c[0] + .5)), int(np.floor(c[1] + .5))
    if who == 'girl':
        S.dot(x + round(dx / bone), y + round(dy / bone), C['s'][0], C['s'][1] - .5 * far)
        S.dot(x, y, C['s'][0], C['s'][1] - .5 * far)
        return
    if wave:
        S.sprite(['.ss', '.ss', 'sss'], x - 1, y - 1, C)                      # the open hand, its thumb towards him
        return
    down = abs(dy) > abs(dx)
    sy, sx = (1 if dy > 0 else -1), (1 if dx > 0 else -1)
    for i, j in (((0, sy), (1, sy), (0, 2 * sy)) if down else ((sx, 0), (sx, 1), (2 * sx, 0))):
        S.dot(x + i, y + j, C['s'][0], C['s'][1] - .5 * far)


#       hip and shoulder from the sole's middle, feet (near, far), the head from the shoulder, wrists from the shoulder with the side of the elbow
FARMER = {'stand': dict(hip=(0, -7), neck=(0, -12), feet=(-1, 1), head=(0, 0), near=((-2.0, 5.0), 1), far=((-1.6, 5.1), 1)),
          'cheer': dict(hip=(0, -7), neck=(1, -12), feet=(-1, 1), head=(-2, 0), near=((4.3, -1.5), 1), far=((-3.6, 4.2), 1)),
          'reach': dict(hip=(-2.6, -4.6), neck=(2, -7.2), feet=(-2, 1), head=(1, 1), near=((4.0, 3.8), 1), far=((4.6, 3.0), 1)),
          'half': dict(hip=(-2, -6), neck=(2, -10), feet=(-2, 1), head=(1, 1), near=((4.0, 3.8), 1), far=((4.6, 3.0), 1)),
          'lift': dict(hip=(-1, -7), neck=(1.4, -11.4), feet=(-1, 1), head=(1, 0), near=((4.8, 2.6), 1), far=((5.2, 1.8), 1))}
STANCE = ['.jjJJ', '.jjJJ', '.jjJJ', '.jjJJ', '.ss.S', '.ss.S', '.kkkKK']


def farmer(T, x, foot, pose, held=None):
    S, C, P = Tones(), WHO['farmer'], FARMER[pose]
    hip = (X0 + P['hip'][0], Y0 + P['hip'][1])
    neck = (X0 + P['neck'][0], Y0 + P['neck'][1])
    arm(S, 'farmer', (neck[0] + (-.6 if pose == 'cheer' else .8), neck[1] + .4), P['far'][0], True, P['far'][1])
    if pose in ('stand', 'cheer'):
        S.sprite(STANCE, X0 - 2, Y0, C)
    for u, far in () if pose in ('stand', 'cheer') else ((P['feet'][1], True), (P['feet'][0], False)):
        a, c = (hip[0] + (.8 if far else -.4), hip[1] + .4), (X0 + u, Y0 - 1)
        k = joint(a, c, SHANK, -1)
        tone = C['J' if far else 'j']
        S.put(along(k, c, .6), C['s'][0], C['s'][1] - .8 * far)
        m = (k[0] + (c[0] - k[0]) * .3, k[1] + (c[1] - k[1]) * .3)
        S.put(along(a, k, 1.05) | along(k, m, .9), *tone)
        S.put((YY == Y0) & (XX >= np.round(X0 + u)) & (XX <= np.round(X0 + u) + 2), *C['K' if far else 'k'])
    S.put(along(hip, neck, 2.05), *C['c'])
    hx, hy = int(round(neck[0] - 4 + P['head'][0])), int(round(neck[1] - 2 + P['head'][1]))
    S.sprite(FARMER_HEAD, hx, hy, C)
    lay_over(T, S, x, foot, False)
    if held:
        clod(T, *held)
    S = Tones()                                                                # the near arm lies over what he holds
    arm(S, 'farmer', (neck[0] - .4, neck[1] + .6), P['near'][0], False, P['near'][1], along(hip, neck, 2.05))
    lay_over(T, S, x, foot, False)


#       the girl's legs, hem on row 56, soles on row 60: k is the foot, J the far leg
LEGS = {'ready': ['..jjj...', '.jj.jj..', '.j...j..', 'J....j..', 'kk...kk.'],
        'a': ['..jjj...', '.JJ.jj..', 'JJ...jj.', 'k.....j.', '......kk'],
        'b': ['..jjj...', '..Jjj...', '.JJ.j...', '.k..j...', '....kk..'],
        'c': ['..jjj...', '..jjJJ..', '.jj..JJ.', 'jj....J.', 'k.....kk'],
        'd': ['..jjj...', '..jJJ...', '.jj.J...', '.k..J...', '....kk..'],
        'stand': ['..jjj...', '..j.J...', '..j.J...', '..j.J...', '..kkKK..'],
        'step': ['..jjj...', '..jjJ...', '.jj.J...', '.j..JJ..', '.kk..kk.']}
#       wrists from the shoulder: near, far, each with the side of its elbow; the plaits; the lean
GIRL = {'ready': (((3.0, 1.4), 1), ((-3.2, 1.1), 1), 0, 1), 'a': (((-3.2, .9), 1), ((3.2, -.4), 1), 1, 1), 'b': (((-3.0, 1.5), 1), ((3.0, 1.1), 1), 2, 1), 'c': (((3.2, -.4), 1), ((-3.2, .9), 1), 1, 1), 'd': (((3.0, 1.1), 1), ((-3.3, .9), 1), 2, 1),
        'call': (((3.4, -.8), 1), ((-2.9, 1.9), 1), 0, 0), 'come': (((3.0, 1.2), 1), ((-2.9, 1.9), 1), 0, 0), 'rest': (((-2.2, 2.6), 1), ((2.0, 2.6), -1), 0, 0), 'oh': (((-3.2, .8), 1), ((3.2, .6), 1), 1, 0),
        'step1': (((2.9, 1.5), 1), ((-2.6, 2.0), 1), 0, 0), 'step2': (((-2.6, 2.0), 1), ((2.9, 1.5), 1), 0, 0)}
PLAITS = (['..y.', '..y.', '..r.', '....'], ['..yy', '.y..', 'r...', '....'], ['...y', '.yy.', '.r..', '....'])


def girl(T, x, foot, legs, arms, turn, up=0):
    S, C = Tones(), WHO['girl']
    near, far, plait, lean = GIRL[arms]
    a = (X0 + lean + .2, Y0 - 7.4)
    arm(S, 'girl', (a[0] + (.6 if far[0][0] > 0 else -.6), a[1]), far[0], True, far[1])          # the far shoulder goes with its arm
    S.sprite(LEGS[legs], X0 - 3, Y0, C)
    for j, q in enumerate((lean, lean, 0, 0)):
        S.sprite(['Dccc'], X0 - 2 + q, Y0 - 8 + j, C)
    shirt = (S.step >= 0) & (YY >= Y0 - 8) & (YY <= Y0 - 5)
    S.sprite(GIRL_HEAD, X0 - 4 + lean, Y0 - 9, C)
    S.sprite(PLAITS[plait], X0 - 6 + lean, Y0 - 7, C)
    arm(S, 'girl', a, near[0], False, near[1], shirt)
    lay_over(T, S, x, foot - up, turn)


def lay_over(T, S, x, foot, turn):
    """Put a sheet over the picture: its column 32 on column x, its row 60 on row `foot`."""
    ys, xs = np.nonzero(S.step >= 0)
    for y, u in zip(ys, xs):
        T.dot(x + (X0 - u if turn else u - X0), foot + y - Y0, S.names[S.name[y, u]], S.step[y, u])


# ---- what happens, moment by moment
FARMER_AT = {0: 'reach', 2: 'half', 3: 'lift', 4: 'half', 5: 'stand', 14: 'cheer', 18: 'stand', 19: 'half', 20: 'lift', 21: 'reach', 22: 'stand', 30: 'half', 31: 'reach'}
CLOD_AT = {0: (12, 59), 2: (13, 56), 3: (13, 52), 4: (13, 55), 20: (13, 52), 21: (12, 59)}
#       column, legs, arms, turned to the left, rows off the ground
GIRL_AT = {0: (30, 'ready', 'ready', 0, 0), 4: (30, 'c', 'a', 0, 0), 5: (31, 'd', 'b', 0, 0), 6: (32, 'a', 'c', 0, 1), 7: (35, 'b', 'd', 0, 0), 8: (39, 'c', 'a', 0, 1), 9: (43, 'd', 'b', 0, 0), 10: (46, 'a', 'c', 0, 0),
           11: (48, 'stand', 'rest', 1, 0), 12: (48, 'stand', 'call', 1, 0), 13: (48, 'stand', 'come', 1, 0), 14: (48, 'stand', 'call', 1, 0), 15: (48, 'stand', 'come', 1, 0), 16: (48, 'stand', 'rest', 0, 0), 17: (48, 'ready', 'oh', 0, 2), 18: (48, 'stand', 'oh', 0, 0), 19: (48, 'stand', 'rest', 0, 0), 23: (48, 'stand', 'rest', 1, 0),
           24: (45, 'step', 'step1', 1, 0), 25: (42, 'stand', 'step2', 1, 0), 26: (39, 'step', 'step2', 1, 0), 27: (36, 'stand', 'step1', 1, 0), 28: (33, 'step', 'step1', 1, 0), 29: (31, 'stand', 'step2', 1, 0), 30: (30, 'step', 'step2', 1, 0), 31: (30, 'stand', 'rest', 0, 0)}
#       the frog: column, row of its feet, how, turned to the left
FROG_AT = {14: (54, 56, 'leap', 0), 15: (57, 55, 'sit', 0), 21: (57, 55, 'sit', 1), 22: (50, 59, 'leap', 1), 23: (43, 60, 'sit', 1), 24: (36, 59, 'leap', 1), 25: (30, 60, 'sit', 1), 26: (25, 58, 'leap', 1), 27: (20, 60, 'sit', 1), 28: (13, 53, 'leap', 1), 29: (6, 59, 'sit', 1), 31: (6, 59, 'sit', 0)}


def floats(s):
    """First column of the leaflet that rides at the front of the water, and of the next one, which comes down behind the clod."""
    ride = between(HEAD_AT, s) - 13 if s > 1 else 4
    return ride if s < 17 else None, min(4, -8 + 3 * (s - 24)) if s >= 24 else None


_STILL = {}


def scene(p, art):
    s = (p + START) % BEATS
    up = LIFT[art]
    if art not in _STILL:
        T, sun = Tones(), sunlit(up)
        far(T, art, up, sun)
        if art:
            grove(T)
        crop = Tones()
        crops(crop, up, sun)
        _STILL[art] = T, sun, crop
    T, sun, crop = _STILL[art]
    T = T.copy()
    ground(T, up, s, sun)
    trunk(T, (2, 47), (-1, -8), 5, 4.4, 61, .8, up)
    trunk(T, (59, 44), (62, -8), 6.4, 5.4, 71, -1.6, up)
    for (x, y), fronds in CROWNS[art]:
        for reach, droop, side, tone in fronds:
            frond(T, x, y, reach, droop, side, tone)
    ys, xs = np.nonzero(crop.step >= 0)
    for y, x in zip(ys, xs):
        T.dot(x, y, crop.names[crop.name[y, x]], crop.step[y, x])
    verge(T, up)
    x, y = at_pose(CLOD_AT, s)
    farmer(T, 6, FOOT - up, at_pose(FARMER_AT, s), (x, y - up))
    girl(T, at_pose(GIRL_AT, s)[0], HERS - up, *at_pose(GIRL_AT, s)[1:])
    for u in floats(s):
        if u is not None:
            leaflet(T, int(round(u)), 60 - up)
    if s < 14:
        frog(T, int(round(floats(s)[0])) + 2, 59 - up, 'sit', 0)
    else:
        x, y, how, turn = at_pose(FROG_AT, s)
        frog(T, x, y - up, how, turn)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the water')


if __name__ == '__main__':
    skies = {'under the palms': [(y, pk.shade('ma_palmshade', s)) for y, s in ((0, .6), (12, 1.2), (25, 2.2))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
