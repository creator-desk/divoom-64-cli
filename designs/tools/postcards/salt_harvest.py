"""salt-harvest: sunrise on the flat salt fields near Phetchaburi in Thailand, doubled in an inch of water; three workers in wide woven hats rake, fill and carry, and their doubles work just as hard; in the Thailand series, for 12 April 2028, on a 64x64 LED panel.

The picture. A sheet of still water from edge to edge with the whole sunrise in it, gold under the far shore, then rose, then deep violet blue. A row of white heaps of new salt runs from the near field away to the horizon, six of unlike size, rose white on the side of the dawn and pale blue behind. Three workers, 19 px high, in the wide flat-topped palm-leaf hat called ngob, one new and pale, one over a blue neck cloth, one worn a little further back: at the left one in a faded blue shirt with a long wooden rake; in the middle one in a rose shirt with a wooden shovel; at the right one in an ochre shirt with two baskets on a springing shoulder pole. Each has a double upside down under the feet. No sun disc: the light comes from below the edge of the land. A low mangrove shore and a small salt hut under a pitched palm-leaf roof stand far off.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The rake pushes salt up to the heap, and the board sends a thin wave across the water. One after the other the doubles are shaken out of shape and come together again. The carrier has two full baskets and could go, but looks down and waits until the water is glass again; then a hand goes up to the brim of the hat, the one below does the same, and both walk off.

How the loop closes. The heap gets one layer from each of the two pushes of the rake and loses one to each of the two loads of the shovel, so it stands as high at the end as at the start. The carrier takes both baskets out of the picture at the right, is away for two poses, and comes back with both empty. The filler has a shovelful ready and fills the one that arrives first; the carrier turns round, which brings the other one to the filler, and that one is filled too. In the last pose the carrier stands as in the first, both baskets full, waiting for the water, and the filler has stood the shovel on its blade.

The face. The clock and the date stand on the high sky, deep violet blue, with the light text pair; mauve, rose and gold come only from row 27 down. Horizon at row 39, people from row 28 to row 47, their doubles below them to the last row. The art version is the same field eight rows higher, with long thin clouds in the sky, the same clouds in the water, and more water in front. Nothing at all moves above row 28 on the face. In the water the pole and the baskets are only a few dim pieces, so that they do not draw a smile.

Facts, each from a page or paper that was read. Sustainability 15, 11947, on salt farming in Ban Laem district, Phetchaburi: farming runs from early November to the middle of May, harvest from January to May; the scraping starts early, for the cool and the weak light of the first hours; tools are the kata for piling the salt up, the wua for lining it up, the shoulder pole and wicker baskets; salt goes to a barn. Journal of Arts and Thai Studies 44, 1, on the history of Phetchaburi's sea salt, from an old provincial record: the brine is let in about one inch deep, the salt is raked together into many heaps in the field so that the water runs off, and is then carried to the salt barn. A paper on salt fields in a journal of Srinakharinwirot University: a wooden board draws the salt into long rows and the rake piles it into many small hills; carrying it on the pole is heavy work. Insight Guides on Phetchaburi: the salt is scraped into piles and shovelled into woven baskets that hang from the carriers' shoulders. Palm-leaf hats in museum and university collections are 43 and 45 cm across. Wikipedia on the carrying pole: 1 to 1.5 m. PLOS ONE 13, e0196208, on bamboo carrying poles: they bounce once a step.
Wikipedia's table of average heights by country gives 170.3 cm for men and 159 cm for women in Thailand.

Sizes. A worker is 19 px with the hat, about 11 px to the metre. The pole is 15 px, 1.4 m. The hat is 13 px across, two heads; to scale it would be 5, the heads are enlarged too and the hat once more, so that its shape can be read. The near heap is 6 to 7 px high and 10 wide, 0.6 m by 0.9: no source with a measured height was found, only that the heaps are small and many. The rake's handle is about 10 px, 0.9 m, and the shovel with its blade 9 to 12 px, about 1 m; for both no measured size was found. The water is one inch deep, a quarter of a pixel, so it covers no boot; it is shown by the line of light at each sole.

Where it departs from them. Salt is mostly drained before it is carried; here one field of glass serves the raking and the carrying at once. The three jobs are often done on different days or hours. The wave of a rake in an inch of water would die out within a few metres. The wooden shovel stands for the baskets and scoops of the sources. The people, the hut and the fields are our own and show no real farm.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'salt-harvest'
FRAMES, SPEED = 48, 200
META = {"title": "Salt Harvest", "category": "nature",
        "description": "Sunrise on the salt fields near Phetchaburi in Thailand, doubled in a sheet of thin water. One worker rakes the new salt into white heaps, one fills the baskets, and a third carries them off on a springing shoulder pole. A small wave from the rake shakes every double out of shape; the carrier waits until the water is glass again, tips a hat to the one below, is greeted in the same way, and walks on. "
                       "#thailand #salt #sunrise #reflection #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'th_raftwood': pk.make_ramp(['#201A26', '#46363A', '#755C50', '#A88C70', '#D8C29A', '#F8ECCC']),
    'th_saltdawn': pk.make_ramp(['#2C3468', '#5C5086', '#A86A94', '#EC9890', '#FFCE92', '#FFF4CC']),
    'th_saltglass': pk.make_ramp(['#26305C', '#524E80', '#966C90', '#DC9894', '#FACC9C', '#FFF2D0']),
    'th_saltwhite': pk.make_ramp(['#565A8A', '#8A86AC', '#BCB0C6', '#E8D4D2', '#FCEEDE', '#FFFFFA']),
    'th_violetdusk': pk.make_ramp(['#1E1C44', '#403668', '#745488', '#B87C8C', '#F0B684', '#FFECB8']),
    'th_skintan': pk.make_ramp(['#301A2A', '#663C34', '#A46A42', '#D29A66', '#F0C898', '#FFEBCE']),
    'th_skinbrown': pk.make_ramp(['#26121F', '#54302C', '#8A5436', '#B87E52', '#E0B082', '#FCE4C2']),
    'th_saltblush': pk.make_ramp(['#7A5E92', '#B07EA0', '#E09CA4', '#F8C0B0', '#FFE4D0', '#FFFAEE']),
    'th_ngob': pk.make_ramp(['#3A2434', '#74503E', '#AC8250', '#DCBC80', '#F8E4B0', '#FFF8DC']),
    'th_shirtblue': pk.make_ramp(['#1E2850', '#38507E', '#5E82AC', '#92B4CC', '#C8DCE0', '#F4F8F0']),
    'th_shirtrose': pk.make_ramp(['#4C1C40', '#883858', '#C45C74', '#E88E94', '#F8C4B8', '#FFF0E4']),
    'th_shirtochre': pk.make_ramp(['#4A2A34', '#8A5230', '#C88A34', '#E8B65C', '#F8DEA0', '#FFF6DC']),
    # ---- carried over through Nebraska's opener from earlier series, colours unchanged
    'th_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'th_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
})
# drawn in quarter steps
FINE = ('th_saltdawn', 'th_saltglass', 'th_violetdusk',)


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


# ---- the plan. Both versions share one picture; the art has it eight rows higher, with open sky above and more water below
HORIZON, LIFT = 39, 8                                                         # the last row of the sky on the face; how much higher the art version has everything


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


# ---- sky and water
SKY = {False: ((0, 12, 24, 28, 32, 35, 39), (0, .2, .8, 2.4, 4.8, 6.6, 8.0)),
       True: ((0, 8, 14, 19, 24, 28, 31), (.2, .9, 2.0, 3.4, 5.2, 6.8, 7.8))}
BANDS = ((9, 1.3, 30, 74, 2.2), (14, 1.1, -14, 26, 1.8), (18, 1.3, 14, 58, 1.7), (23, 1.0, -8, 30, 1.2))   # long thin clouds of the art version: row, half height, from, to, steps lighter


def clouds(rows):
    """How many steps lighter the long clouds make the sky at these rows."""
    s = np.zeros((N, N))
    for y, thick, x0, x1, much in BANDS:
        bend = y + 1.2 * np.sin(XX / 13 + y)
        s = s + much * np.clip(1.5 - np.abs(rows - bend) / thick, 0, 1) * np.clip((XX - x0) / 14, 0, 1) * np.clip((x1 - XX) / 14, 0, 1)
    return s


def sky(T, art):
    s = np.interp(YY, *SKY[art])
    if art:
        s = s + clouds(YY)
    T.put(YY >= 0, 'th_saltdawn', whole(np.clip(s, 0, 8.4), 4))


HUT = ['...R...', '..rRR..', '.rrRRR.', 'rrrRRRR', '.wwwww.', '.wwlww.']


def shore(T, h):
    """The far edge of the fields: low mangrove, and a small salt hut under a pitched palm-leaf roof, paled by the light behind them."""
    top = h - .4 - 1.3 * (vn(XX / 5.0, 0 * XX, 1.0, 31) > .52) - .8 * (vn(XX / 2.6, 0 * XX, 1.0, 32) > .7)
    T.put((YY >= top) & (YY <= h), 'th_violetdusk', 5.0)
    T.sprite(HUT, 13, h, dict(r=('th_violetdusk', 3.2), R=('th_violetdusk', 4.0), w=('th_violetdusk', 2.0), l=('th_violetdusk', 6.6)))


def water(T, h, art):
    """A sheet of thin water: the sky upside down, a step darker, in level planes; a line of light under the far shore."""
    d = YY - h
    s = np.interp(d, (1, 3, 6, 10, 15, 20, 25, 32), (6.6, 6.0, 5.2, 4.3, 3.3, 2.5, 1.9, 1.5))
    plane = vn(XX / 11.0, YY * 1.3, 1.0, 77)
    s = s + .5 * (plane > .66) - .5 * (plane < .3)
    if art:                                                                   # the long clouds lie in the water too, upside down and broken
        s = s + .8 * clouds(2 * h + 1 - YY) * (plane > .36)
    T.put(d >= 1, 'th_saltglass', whole(np.clip(s, 1.0, 7.2), 4))
    T.put(d == 1, 'th_saltglass', 7.8)


def bank(T, y, seed):
    """A low mud bank between two fields: a thin uneven line, broken where water stands over it."""
    top = np.round(y + 1.1 * (vn(XX / 7.0, 0 * XX, 1.0, seed) - .5))
    on = (vn(XX / 4.0, 0 * XX, 1.0, seed + 2) > .22)
    T.put(on & (YY == top), 'th_violetdusk', whole(4.6 + .8 * (vn(XX / 2.0, 0 * XX, 1.0, seed + 1) > .6), 2))


# ---- the heaps of new salt
# l the rim towards the dawn, L lit, s shade, S deep shade, f the wet foot. Each a rounded cone with a broad foot and a blunt tip; the near one has a layer more or less.
CONES = {10: ['...LLs....', '..lLLss...', '..LLLsss..', '.lLLLLsss.', '.LLLLLssS.', 'lLLLLLsssS'],
         11: ['...lLs....', '..lLLss...', '..LLLsss..', '.lLLLsss..', '.lLLLLsss.', '.LLLLLssS.', 'lLLLLLsssS'],
         7: ['..LLs..', '..LLss.', '.lLLss.', 'lLLLssS'],
         5: ['..Ls.', '.LLs.', 'lLLss'],
         4: ['.Ls.', 'LLss'],
         3: ['.L.', 'LLs'],
         2: ['Ls']}
ROW = ((7, 34, 44, .2), (5, 40, 42, .5), (4, 48, 41, .8), (3, 53, 40, 1.1), (2, 57, 40, 1.4))    # the heaps behind the near one, on their way to the horizon: width, first column, foot, haze


def heap(T, kind, x, foot, haze=0.0):
    """One heap of new salt: rose white where the dawn is, pale blue behind, hazier the further off it stands."""
    T.sprite(CONES[kind], x, foot, dict(l=('th_saltblush', 7.0 - haze), L=('th_saltblush', 8.4 - haze), s=('th_saltwhite', 4.6 - .3 * haze), S=('th_saltwhite', 3.4)))


# ---- the three people. T hat, t a band of its weave, u its lower edge, h hair, s skin, q skin in the shade of the brim, e eye, n nose, m mouth, k a cloth at the neck, K the same or hair, w shirt, W lit, v its shade, r trousers, R lit, b boots
def ink(ramp, skin, cloth, tone, legs, dark):
    return dict(s=(ramp, skin), q=(ramp, skin - .6), n=(ramp, skin), m=(ramp, skin - .5), e=('th_hair', 0), h=('th_hair', .8), K=('th_hair', .8), T=('th_ngob', 6.5), t=('th_ngob', 5.7), u=('th_ngob', 4.0),
                w=(cloth, tone), W=(cloth, tone + 1.1), v=(cloth, tone - 1.4), r=(legs, dark), R=(legs, dark + .8), b=('th_raftwood', .8))


WHO = {'raker': ink('th_skintan', 5.0, 'th_shirtblue', 4.6, 'th_raftwood', 2.4), 'filler': ink('th_skinbrown', 4.6, 'th_shirtrose', 4.8, 'th_denim', 1.8), 'carrier': ink('th_skinbrown', 5.2, 'th_shirtochre', 5.0, 'th_shirtblue', 1.4)}
WHO['raker'].update(T=('th_ngob', 7.5), t=('th_ngob', 6.6), u=('th_ngob', 5.0))                 # a new, pale hat
WHO['filler'].update(k=('th_shirtblue', 6.5), K=('th_shirtblue', 5.5))      # a cloth at the neck
BACK = {'carrier': 1}                                                         # a hat worn a little further back
HAT = ['....TTTTT....',
       '...TTTTTTT...',
       '.ttttttttttt.',
       'uuuuuuuuuuuuu']
FACE = ['..hhqqqq..',
        '..hhsses..',
        '..hsssssn.',
        '..Kssmms..',
        '..kkssss..']
TRUNK = ['..vwwW..',
         '.vwwwWW.',
         '.vwwwW..',
         '.vwwwW..',
         '.vwwwW..']
LEGS = {'stand': ['..rrR..', '..rrR..', '..r.R..', '..r.R..', '..bbbb.'],
        'wide': ['..rrR...', '..rrRR..', '..r..R..', '.rr..RR.', '.b....bb'],
        'pass': ['..rrR..', '..rrR..', '..rrR..', '..rR...', '..bbb..'],
        'brace': ['..rrR...', '..rrRR..', '.rr..R..', '.r...R..', '.bb..bb.'],
        'bend': ['.rrrR..', '.rrRR..', '..r.R..', '..r.R..', '..bbbb.']}
BONE = 3.3                                                                    # upper arm and forearm of all three, in pixels


def elbow(a, c, bone, side):
    """The elbow between shoulder a and hand c for two bones of one length; side: 1 to the right of the way from a to c, -1 to the left."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = float(np.hypot(dx, dy))
    if d > 2 * bone + 1e-6:
        raise ValueError(f'the hand at {c} is out of reach: {d:.1f} px for two bones of {bone}')
    h = float(np.sqrt(max(0, bone ** 2 - d * d / 4))) * side
    return (a[0] + c[0]) / 2 - dy / d * h, (a[1] + c[1]) / 2 + dx / d * h


def stroke(a, b):
    """Pixels of a line one pixel wide from a to b."""
    n = int(np.ceil(max(abs(b[0] - a[0]), abs(b[1] - a[1])) * 2)) + 1
    return [(int(np.floor(a[0] + (b[0] - a[0]) * i / n + .5)), int(np.floor(a[1] + (b[1] - a[1]) * i / n + .5))) for i in range(n + 1)]


def arm(T, who, a, c, bone, side, thumb=(0, -1), far=False):
    """A long-sleeved arm from shoulder a to hand c: two bones, the elbow found, a bare hand of two pixels, or of one where it is closed round a handle (thumb None)."""
    C, b = WHO[who], elbow(a, c, bone, side)
    way = stroke(a, b) + stroke(b, c)
    if not far:                                                               # the near arm has a shaded line under it where it lies on the shirt
        for x, y in way:
            T.dot(x, y + 1, *C['v'])
    for x, y in way:
        T.dot(x, y, *C['v' if far else 'W'])
    x, y = int(np.floor(c[0] + .5)), int(np.floor(c[1] + .5))
    T.dot(x, y, *C['q' if far else 's'])
    if thumb:
        T.dot(x + thumb[0], y + thumb[1], *C['q' if far else 's'])


def head(T, who, x, row, flip=False):
    """Hat and face, ten columns from x on, the chin on row `row`; the front of the face is upright, only the nose stands out."""
    T.sprite(FACE, x, row, WHO[who], flip)
    T.sprite(HAT, x - 1 - BACK.get(who, 0) if not flip else x - 2 + BACK.get(who, 0), row - 5, WHO[who])


def person(T, who, x, foot, legs='stand', flip=False, lean=0, dip=0):
    """One worker, 19 rows high: x the left column of the ten-column head, foot the row of the soles. Returns the row of the shoulders."""
    C = WHO[who]
    b = LEGS[legs]
    w = len(b[0])
    T.sprite(b, x + 1 if not flip else x + 9 - w, foot, C, flip)
    n = len(TRUNK) - (dip if abs(lean) > 1 else 0)                            # bent over, the trunk is lower and goes forward row by row
    for j, row in enumerate(TRUNK[:n]):
        T.sprite([row], x + 1 + int(round(lean * (n - 1 - j) / max(1, n - 1))), foot - 5 - n + 1 + j, C, flip)
    head(T, who, x + lean, foot - 10 + dip, flip)
    return foot - 9


# ---- the rake: a long handle held steeply in both hands, a wide board on the ground
PUSH = {0: 0, 7: 1, 8: 2, 9: 3, 10: 4, 11: 5, 12: 4, 13: 3, 15: 2, 17: 1, 18: 0, 22: 1, 23: 2, 25: 3, 26: 4, 27: 3, 30: 2, 31: 1}      # how far the board has been pushed


def raker(T, p):
    foot, push = 46, at_pose(PUSH, p)
    step = (0, 0, 1, 2, 2, 3)[push]
    x = step
    blade = 14 + push
    s = person(T, 'raker', x, foot, 'brace' if push in (2, 3, 4, 5) else 'stand', lean=1)
    top = (x + 8.6, s + 1.2)
    way = lambda t: (blade + (top[0] - blade) * t, foot + (top[1] - foot) * t)
    arm(T, 'raker', (x + 5.6, s + 1.0), way(.67), BONE, 1, far=True, thumb=(0, -1))
    for q, w in stroke(way(0), way(1.1)):
        T.dot(q, w, 'th_raftwood', 3.0)
    T.put(box(blade - 1, foot - 1, blade + 1, foot - 1), 'th_raftwood', 5.4)
    T.put(box(blade - 1, foot, blade + 2, foot), 'th_raftwood', 3.4)
    T.dot(x + 7, s + 2, *WHO['raker']['v'])
    arm(T, 'raker', (x + 4.6, s + 1.0), way(.98), BONE, 1, thumb=(1, 0))


# ---- the filler with a wooden shovel
FILL = {0: 'rest', 13: 'reach', 14: 'dig', 16: 'lift', 22: 'carry', 23: 'tip', 24: 'rest', 26: 'reach', 27: 'dig', 28: 'lift', 29: 'carry', 30: 'tip', 31: 'rest'}
STOOP = ['..Wwwwv....',                                                       # digging, seen from the side: the trunk goes forward from the hip in one line with the head, the knees are bent
         '...Wwwwv...',
         '....Wwwwv..',
         '.....Rrrrr.',
         '.....RRrrr.',
         '....RR..rr.',
         '....R....r.',
         '...bb...bb.']


def shovel(T, grip, neck, f, full=False):
    """A handle that slopes from the grip to the neck, and a paler blade beyond it towards f, four pixels broad and two high, with or without its white heap."""
    for x, y in stroke(grip, neck):
        T.dot(x, y, *WOOD)
    x, y = int(round(neck[0])), int(round(neck[1]))
    for i in range(1, 5):
        T.dot(x + f * i, y, *BLADE)
        if i < 4:
            T.dot(x + f * i, y + 1, BLADE[0], BLADE[1] - 1.2)
        if full:
            T.dot(x + f * i, y - 1, 'th_saltblush' if i < 4 else 'th_saltwhite', 9.0 if i < 4 else 6.4)
            if 1 < i < 4:
                T.dot(x + f * i, y - 2, 'th_saltblush', 9.4)


WOOD, BLADE = ('th_raftwood', 5.0), ('th_raftwood', 7.0)                      # the shovel's handle and its blade


def filler(T, p):
    foot, how, x = 46, at_pose(FILL, p), 26
    if how == 'dig':
        s = foot - 6
        arm(T, 'filler', (x + 3.4, s), (27.4, 42.9), BONE, -1, far=True, thumb=None)
        T.sprite(STOOP, x, foot, WHO['filler'])
        head(T, 'filler', x - 3, s - 2, True)
        shovel(T, (31.0, 39.6), (25.0, 44.6), -1)
        T.dot(27, 43, *WHO['filler']['q'])
        arm(T, 'filler', (x + 4.6, s), (26.0, 44.1), BONE, -1, thumb=None)
    elif how in ('reach', 'lift'):                                            # the grip at the chest, the blade low at the heap
        s = person(T, 'filler', x, foot, 'bend', True, lean=-2, dip=1) + 1
        grip, neck = (x + 2.4, s + .2), (x - 2.0, s + 5.6)
        shovel(T, grip, neck, -1, how == 'lift')
        near = (grip[0] + (neck[0] - grip[0]) * .75, grip[1] + (neck[1] - grip[1]) * .75)
        arm(T, 'filler', (x + 4.4, s + .4), near, BONE, -1, thumb=None)
        T.dot(grip[0], grip[1], *WHO['filler']['q'])
    elif how == 'rest':                                                       # the shovel stands on its blade beside the leg, both hands on the handle
        s = person(T, 'filler', x, foot)
        T.put(box(x + 7, s + 1, x + 7, foot - 3), *WOOD)
        T.sprite(['aaa', 'aaa', 'bbb'], x + 6, foot, dict(a=BLADE, b=(BLADE[0], BLADE[1] - 1.2)))
        arm(T, 'filler', (x + 5.0, s + 1), (x + 7, s + 1), BONE, 1, far=True, thumb=None)
        arm(T, 'filler', (x + 4.0, s + 1), (x + 7, s + 3), BONE, 1, thumb=None)
    elif how == 'carry':                                                      # the grip high at the chest, the blade with its heap low in front
        s = person(T, 'filler', x, foot)
        shovel(T, (x + 6.0, s + .6), (x + 10.4, s + 6.4), 1, True)
        arm(T, 'filler', (x + 4.2, s + .8), (x + 9.1, s + 4.7), BONE, 1, thumb=None)
        T.dot(x + 6, s + 1, *WHO['filler']['q'])
    else:                                                                     # the blade comes up over the near rim and turns down, the hands stay low
        s = person(T, 'filler', x, foot, lean=1)
        x += 1
        far, near = (x + 9.0, s + 3.6), (x + 6.8, s + 5.2)
        arm(T, 'filler', (x + 4.6, s + 1), far, BONE, 1, far=True, thumb=None)
        for i, j in stroke((x + 6.0, s + 5.8), (x + 12.2, s + .8)):
            T.dot(i, j, *WOOD)
        for i, j in ((13, 0), (14, 0), (13, 1), (14, 1), (15, 1), (14, 2), (15, 2), (16, 2), (16, 3)):
            T.dot(x + i, s + j, BLADE[0], BLADE[1] - 1.2 * ((i, j) in ((13, 1), (14, 2), (15, 2), (16, 3))))
        for i, j in ((15, 0), (16, 1), (17, 3), (17, 4)):
            T.dot(x + i, s + j, 'th_saltblush', 9.4)
        T.dot(far[0], far[1], *WHO['filler']['q'])
        arm(T, 'filler', (x + 3.4, s + 1), near, BONE, 1, thumb=None)


# ---- the carrier with two baskets on a springing pole
X0 = 49                                                                       # the head's first column when standing beside the filler


def walk(p):
    """Where the carrier is at pose p: column, direction, how the legs stand, load of the basket at the left and at the right; None when away at the barn."""
    if p < 4:
        return X0, 1, 'stand', 1, 1
    if p < 12:
        return X0 + 3 * (p - 3), 1, ('wide', 'pass')[p % 2], 1, 1
    if p < 14:
        return None
    if p < 22:
        return X0 + 3 * (21 - p), -1, ('wide', 'pass')[p % 2], 0, 0
    if p < 24:
        return X0, -1, 'stand', 0, 0
    if p < 25:
        return X0, 0, 'pass', 0, 1
    return X0, 1, 'stand', int(p == 31), 1


def basket(T, x, y, full, out=0):
    """A wicker basket whose rim is on row y, heaped with salt or empty: five columns wide round x, and one more on the side `out`."""
    a, b = x - 2 - (out < 0), x + 2 + (out > 0)
    for i in range(a, b + 1):
        T.dot(i, y, 'th_ngob', 5.0)
        T.dot(i, y + 1, 'th_ngob', 2.6 + 1.2 * (i % 2))
        if a < i < b:
            T.dot(i, y + 2, 'th_ngob', 2.4)
            if full:
                T.dot(i, y - 1, 'th_saltblush' if i < b - 1 else 'th_saltwhite', 8.4 if i < b - 1 else 5.2)


def tilt(p):
    """Which end of the pole hangs lower: 1 the right one, -1 the left one; they change places at every step."""
    w = walk(p)
    return -1 if w and w[2] == 'wide' else 1


def carrier(T, p, part='all'):
    """The carrier; part: 'body', 'load' (pole and baskets) or 'all'."""
    w = walk(p)
    if w is None:
        return
    x, way, legs, left, right = w
    foot, s, mid = 47, 38, x + 4
    greet = p in (1, 2, 3)
    if not way:                                                               # turning round: the pole points at us, one basket behind the body and one before it
        if part != 'body':
            basket(T, x + 3, foot - 5, 0)
        if part != 'load':
            person(T, 'carrier', x, foot, legs)
        if part != 'body':
            for j in (1, 2, 3, 4):
                T.dot(x + 5, s + j, 'th_raftwood', 3.0)
                T.dot(x + 7, s + j, 'th_raftwood', 3.0)
            T.put(box(x + 5, s, x + 7, s), 'th_raftwood', 2.0)
            basket(T, x + 6, s + 6, 1)
        if part != 'load':
            arm(T, 'carrier', (x + 3.6, s + 1.2), (x + 8.4, s + 1.0), BONE, 1)
        return
    if part != 'load':
        person(T, 'carrier', x, foot, legs, way < 0, dip=int(greet))
    if part != 'body':
        for q in range(-7, 8):                                                # the pole: a shallow bow, one end lower
            T.dot(mid + q, s + .1 + 1.9 * (q / 7) ** 2 + tilt(p) * q / 7, 'th_raftwood', 2.0 if abs(q) < 6 else 3.4)
        for side, load in ((-1, left), (1, right)):
            y, cx = s + 2 + side * tilt(p), mid + 7 * side
            for j in (1, 2):
                T.dot(cx - 1, y + j, 'th_raftwood', 4.0)
                T.dot(cx + 1, y + j, 'th_raftwood', 4.0)
            basket(T, cx, y + 3, load, side)
    if part == 'load':
        return
    m = (lambda c: x + c) if way > 0 else (lambda c: x + 9 - c)
    if greet:
        arm(T, 'carrier', (m(5.0), s + .6), (m(9.6), s - 3.6), BONE, way)
    else:
        arm(T, 'carrier', (m(4.0), s + 1.2), (m(8.4), s + .6), BONE, way)


# ---- the doubles
WAVES = (9, 24)                                                               # the poses in which the board sends off a wave


def wave(p, x):
    """How hard the rake's wave shakes the water at column x in pose p: 0 still, 1 most."""
    out = np.zeros_like(x)
    for start in WAVES:
        front = 17 + 7.5 * (p - start)
        behind = front - x
        if 0 <= p - start < 11:
            out = np.maximum(out, np.where((behind > -2) & (behind < 16), np.clip(1.1 - np.abs(behind - 4) / 13, 0, 1), 0))
    return out


def double(im, T, foot, p, kind='body', up=0):
    """Everything painted in T upside down under its own feet: a step darker and bluer, broken by level gaps, shaken where the wave passes. A heap's is short and dim; of pole and baskets only a few dim pieces are left."""
    pic = np.zeros((N, N, 3))
    T.lay(pic)
    ys, xs = np.mgrid[0:N, 0:N]
    ys = ys + up                                                              # rows of the near field; the art version has it higher and so shows more of the water
    k = ys - (foot + 1)
    src = foot - k
    shake = wave(p, XX) * (k >= 2)
    dx = np.round(1.5 * shake * np.sin(ys * 2.2 + p * 2.1)).astype(int)
    sx = np.clip(xs - dx, 0, N - 1)
    ok = (k >= 0) & (src >= 0)
    sy = np.clip(src, 0, N - 1)
    on = ok & (T.step[sy, sx] >= 0)
    gap = (k == 1) | (np.isin(k, (5, 12)) & (vn(XX / 6.0, k, 1.0, 5 + foot) > .3)) | ((shake > .45) & (np.mod(ys, 3) == 0))
    on &= ~gap
    if kind == 'heap':
        on &= k < 4
    if kind == 'load':
        on &= ~T.isa('th_raftwood')[sy, sx] | (np.mod(xs - foot, 6) < 2) & (k > 6)
    much = {'body': 1.0, 'heap': .5, 'load': .55}[kind]
    deep = np.clip(k / 18, 0, 1)[..., None]
    tint = np.array([70., 62., 122.])
    im[on] = (im * (1 - much) + (pic[sy, sx] * (.54 - .1 * deep) + tint * (.42 + .08 * deep)) * much)[on]
    sole = (k == 1) & shifted(on, 0, 1)
    rim = sole | shifted(sole, 1, 0) | shifted(sole, -1, 0)      # the water's own bright line round whatever stands in it
    im[rim] = im[rim] * .55 + np.array([255., 206., 178.]) * .45


def ripples(im, p, up):
    """The wave itself: two or three thin level strokes of light that run out over the sheet of water."""
    for start in WAVES:
        age = p - start
        if 0 <= age < 9:
            for y, late in ((50, 0), (52, 2.5), (56, 5)):
                x = 15 + 7.5 * age - late
                on = (YY == y - up) & (np.abs(XX - x) < 3.4)
                im[on] = im[on] * .55 + np.array([255., 214., 190.]) * .45


# ---- the scene
GROWN = {0: 0, 11: 1, 15: 0, 26: 1, 28: 0}                                    # layers on the raker's heap: a push adds one, the shovel takes one


def things(p):
    """Every person and heap on a sheet of its own, from back to front: the row it stands on, how its double is drawn, the sheet."""
    out = []
    for kind, x, foot, haze in ROW[::-1] + ((10 + at_pose(GROWN, p), 19, 46, 0),):
        out.append((foot, 'heap', lambda T, a=(kind, x, foot, haze): heap(T, *a)))
    out += [(46, 'body', lambda T: filler(T, p)), (46, 'body', lambda T: raker(T, p)), (47, 'load', lambda T: carrier(T, p, 'load')), (47, 'body', lambda T: carrier(T, p, 'body')), (47, 'all', lambda T: carrier(T, p))]
    done = []
    for foot, kind, draw in out:
        T = Tones()
        draw(T)
        done.append((foot, kind, T))
    return done


def scene(p, art):
    p %= BEATS
    B = Tones()
    im = np.zeros((N, N, 3))
    up = LIFT if art else 0
    sky(B, art)
    shore(B, HORIZON - up)
    water(B, HORIZON - up, art)
    bank(B, HORIZON + 2 - up, 81)
    B.lay(im)
    L = things(p)
    for foot, kind, T in L:
        if kind != 'all':
            double(im, T, foot, p, kind, up)
    ripples(im, p, up)
    pic = np.zeros((N, N, 3))                                                 # the people are drawn on the face's rows, then moved up for the art
    pic[up:] = im[:N - up]
    for foot, kind, T in L:
        if foot != 47 or kind == 'all':
            T.lay(pic)
    im[:N - up] = pic[up:]
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'salt field')


if __name__ == '__main__':
    walls = {'the high sky': [(y, pk.shade('th_saltdawn', s)) for y, s in zip(*SKY[False]) if y <= 25]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=walls)
    pk.finish(problems, code)
