"""dolomites-meadow: a cloud hides the last sun, the dandelions shut, and a young marmot believes that it broke one; Italy, the opener, for 22 May 2028, on a 64x64 LED panel.

The picture. A high meadow in the Dolomites in the last sun of a May evening, seen from low down. Dandelions stand in clumps that shrink with distance, a last thin patch of snow melts at the left edge with pale violet crocuses round it, and an old hay hut of grey-brown boards, with a shingled roof held down by stones, throws its long shadow to the left. Behind a dark band of spruce rises the Sassolungo group as it is seen from the north-west: one high broad tower, a notch, a cluster of thinner towers of unlike height, and a long slab that falls away to the right. The rock is gold at the top and rose further down; what looks away from the sun is sea green. On a stone in front a marmot stands guard, and beside it a young one stretches up to the finest dandelion of all.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The young marmot opens its mouth to bite. Just then a bank of cloud, outside the picture, climbs before the low sun behind us: the shadow runs from our feet over the meadow and up the wall, and every dandelion it reaches shuts, the fine one first. The young one starts back, looks, and taps the flower: it stays shut. The guard turns its head. The young one stands in front of the flower with its back to it and looks up into the air. Only the highest summit still glows.

How the loop closes. The cloud sinks again. The light comes back down the wall and over the meadow toward us, the flowers open one after another, and the last to open is the fine one, behind the young marmot's back. The guard lifts its nose to the sun, the young one turns round, starts, and stretches up again. Nobody has eaten anything, nothing leaves the picture and nothing has to grow back.

Facts and sources, for shape and habit only. Sassolungo, 3,181 m, is the highest of its group, and the towers beside it are named for the fingers of a hand; old coral reef, now pale dolomite and limestone (Wikipedia: Langkofel, Langkofel Group, Dolomites). Crocuses flower on the Alpe di Siusi in the second half of May (South Tyrol tourist board, suedtirol.info; seiseralm.it). An Alpine marmot is 43 to 73 cm long without the tail, one of a family keeps a look-out standing up (Wikipedia: Alpine marmot). Dandelions are 5 to 40 cm tall and close at night and in dull weather (Wikipedia: Taraxacum officinale; The Weather Network). Departures: the flowers shut and open within seconds, not within an hour; the hut's size, 4.5 m by 4 m, and the stones on its roof are from general knowledge.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'dolomites-meadow'
FRAMES, SPEED = 48, 200
META = {"title": "Meadows under the Dolomites", "category": "nature",
        "description": "Sassolungo turns rose in the last sun over a high meadow of dandelions, crocuses and an old hay hut. A marmot stands guard on a stone. A cloud hides the sun, the flowers shut, and a young marmot thinks it broke one. "
                       "#dolomites #marmot #pixelart"}
# the series' text pair for evening, night and lamplight
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

# the ramps this picture uses
pk.register_ramps({
    'it_evensky': pk.make_ramp(['#121C4C', '#243A7A', '#4860A2', '#8286BA', '#CCA6BA', '#F8D4BC']),
    'it_rosepeak': pk.make_ramp(['#44285C', '#8A4870', '#C87684', '#EE9E94', '#FCCAA4', '#FFF0D0']),
    'it_peakshade': pk.make_ramp(['#1A2844', '#2C4860', '#4A6E7E', '#7A9A9E', '#B0C0B8', '#E2E2D0']),
    'it_meadow': pk.make_ramp(['#10323C', '#1C5448', '#3A7A40', '#78A23C', '#BCC64A', '#F0E88C']),
    'it_dandelion': pk.make_ramp(['#44481E', '#8A6C18', '#D09414', '#F6C420', '#FFE250', '#FFF6B0']),
    'it_crocus': pk.make_ramp(['#38286A', '#684E9E', '#9A7CCA', '#C4AAE4', '#E4D6F4', '#FCF6FF']),
    'it_haywood': pk.make_ramp(['#241C2E', '#483A46', '#766260', '#A28C7C', '#CEB89A', '#F6E4C0']),
    'it_shingle': pk.make_ramp(['#1C2032', '#383E50', '#5E6672', '#8C9290', '#BEBCA8', '#F0E6C6']),
    'it_marmot': pk.make_ramp(['#1E1628', '#4A3034', '#80543E', '#B47E50', '#E0B480', '#FAE6BE']),
    'it_whiteice': pk.make_ramp(['#3C4E86', '#6088B4', '#94BAD6', '#C6DCEA', '#E8EEF0', '#FFFBF0']),
    'it_drystone': pk.make_ramp(['#3A3454', '#645C7C', '#968C98', '#C2B4A8', '#E4D4B8', '#FCF2DA']),
    'it_flesh': pk.make_ramp(['#3A1428', '#7A2C3C', '#B85C62', '#DE9490', '#F4C2B4', '#FFE8DC']),
    'it_spruce': pk.make_ramp(['#08121E', '#10262E', '#1E3E42', '#3E6264', '#809CA6', '#DAE4EA']),
})
# drawn in quarter steps
FINE = ('it_evensky', 'it_rosepeak', 'it_peakshade', 'it_meadow', 'it_whiteice')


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


# ---- the plan of each version
# field: the row where the meadow begins; base, top: rows of the wall's foot and of its highest summit; near, flower: column and foot row; hut: columns and foot row, px to the metre
PLAN = {
    True: dict(field=36, base=36, top=3, hut=(23, 43, 1.0), guard=(49, 54), young=62, flower=(23, 62), snow=(-1, 55, 14, 2.7), sky=[(0, 2.2), (8, 3.4), (18, 5.2), (28, 6.8)]),
    False: dict(field=44, base=44, top=15, hut=(23, 49, .78), guard=(49, 55), young=62, flower=(23, 62), snow=(-1, 57, 13, 2.5), sky=[(0, 2.0), (12, 2.6), (25, 3.4), (31, 5.0), (38, 6.6)]),
}
# the skyline of the group from the north-west: the high broad tower, a notch, thin towers of unlike height, and the long slab that falls away to the right
CREST = {
    True: [(-4, 21), (0, 16.5), (2, 14.6), (4, 11.4), (6, 10.2), (8, 6.6), (10, 5.4), (12, 3.2), (14, 3), (16, 3.8), (18, 3.4), (20, 5.2), (22, 6.2), (24, 7.4), (26, 11), (27.5, 15.5), (29, 18.5), (31, 21.4), (32.4, 18), (33.6, 14), (35, 13.6), (36, 17), (37.2, 15.4),
           (38.6, 11.4), (40, 10.8), (41, 14), (42.4, 15.6), (44, 11.6), (46, 9.2), (48, 9), (49.6, 11.4), (51, 16.4), (53, 18.8), (55, 16.4), (57, 15.4), (59, 17.2), (62, 20.6), (68, 27)],
    False: [(-3, 20), (0, 16.6), (2, 15), (4, 15.4), (6, 16), (7.4, 18.6), (8.6, 23), (10, 28), (13, 28.6), (16, 28.2), (19, 29.6), (22, 31), (24, 34), (26, 35.6), (28, 33), (29.5, 30.4), (31, 30), (32, 33), (33.6, 31.4), (35, 29), (36.6, 28.4), (38, 31.6),
            (39.4, 32.6), (41, 29.4), (43, 28), (45, 28.2), (46.6, 30.6), (48, 33.4), (50, 34.4), (52, 32.8), (54, 32), (57, 33.6), (60, 36), (66, 40)],
}
# what looks away from the sun: flanks, couloirs and clefts, drawn by hand as polygons of (column, row), and thin ribs in them that still catch it
SHADE = {
    True: [[(9, 5), (10.6, 4.6), (10.2, 9), (8.4, 13), (8.8, 18), (6.6, 23), (7.4, 28), (3, 31), (-1, 31), (-1, 17), (3, 12)], [(15.4, 2), (17, 3), (16.8, 8), (18.2, 13), (17.2, 18), (19.4, 25), (15.8, 26), (14.8, 19), (15.8, 13), (14.6, 8)],
           [(22.6, 6), (24.6, 7.6), (23.8, 13), (25, 18), (23, 19), (22, 12)], [(27.8, 15), (30, 19), (31, 21), (32.6, 17.4), (33.4, 14), (33.6, 21), (35, 26), (32.4, 32), (28.6, 32), (30, 26), (28.4, 21)],
           [(35.6, 15), (37.2, 15), (38.8, 11), (39.2, 17), (38, 22), (39, 27), (36.4, 29), (36.8, 22)], [(41.2, 14), (42.4, 15), (44.4, 11), (45.8, 9), (45, 15), (46.8, 20), (45, 25), (45.8, 31), (42, 31), (43, 23)],
           [(50.4, 14), (53, 18.6), (55.2, 16), (55, 21), (56.4, 26), (54, 31), (51.4, 30), (52.6, 23)], [(48.4, 14), (49.4, 14), (49.8, 20), (48.8, 24)], [(11.8, 14), (12.8, 14), (12.6, 21), (11.6, 23)]],
    False: [[(3, 15), (5, 15), (4.4, 20), (5.6, 26), (4, 32), (5, 38), (-1, 39), (-1, 17)], [(7.4, 20), (8.4, 20), (9.6, 27), (11, 31), (10, 38), (8.6, 38), (9, 31)], [(15.4, 27), (17.2, 27.6), (16.4, 32), (17.8, 37), (15.6, 38), (15.8, 32)],
            [(23.4, 32.6), (26, 35.4), (28.6, 31), (29, 35), (27.6, 40), (23.6, 40), (24.6, 36)], [(32.4, 32), (34, 30.6), (36, 28), (35.4, 33), (36.6, 38), (33, 39), (33.8, 35)], [(38.6, 32), (39.6, 32), (41.6, 28), (41.6, 33), (42.8, 38), (39.4, 39), (40.2, 35)],
            [(47, 31), (50, 34), (52, 32.4), (51.6, 36), (52.6, 40), (48.6, 40), (49.2, 36)], [(20.4, 31), (21.4, 31), (21.2, 35)]],
}
RIBS = {
    True: [[(4, 12.4), (5.6, 11.4), (5, 17), (5.4, 21), (3.6, 26), (3.8, 19)], [(.4, 17), (1.6, 16), (1.2, 23), (0, 27)], [(30.6, 21.6), (31.4, 21), (31.6, 27), (30.6, 30)], [(43.6, 14), (44.2, 13), (44, 20), (43.4, 23)]],
    False: [[(1.4, 17), (2.6, 16), (2.2, 24), (2.8, 30), (1.2, 34)], [(25.6, 36), (26.4, 36), (26.2, 39)]],
}


def at_pose(table, p):
    return table[max(q for q in table if q <= p)]


def cloud(p):
    """How high the cloud's shadow stands in the picture: 0 nothing, 0.4 the whole meadow, 1 the highest summit. It climbs, stays, and sinks again."""
    up = np.clip((p - 3) / 11.0, 0, 1)
    down = np.clip((p - 17) / 10.0, 0, 1)
    return -.12 + 1.03 * up * (1 - down)


def sun(p, c):
    """How much of the sun a place at height c (0 near our feet to 1 the summit) still has, in quarters."""
    return np.round(np.clip((c - cloud(p)) / .14 + .5, 0, 1) * 4) / 4


# ---- the wall

def wall(art):
    """The pale massif as maps: where it stands, height above its foot (0-1), brightness, and which rock sees the sun."""
    P = PLAN[art]
    top = np.interp(XX, [a for a, _ in CREST[art]], [b for _, b in CREST[art]])
    on = (YY + .5 >= top) & (YY < P['base'] + 1)
    z = np.clip((P['base'] - YY) / float(P['base'] - P['top']), 0, 1)
    d = YY + .5 - top
    dark = np.zeros((N, N), bool)
    for pts in SHADE[art]:
        dark |= poly(pts)
    for pts in RIBS[art]:
        dark &= ~poly(pts)
    slab = vn(XX / 2.6 + .12 * YY, YY / 6.0, 1.0, 47) - .5                     # broad faces of unlike tone
    band = vn(XX / 5.0, (YY - .18 * XX) / 1.3, 1.0, 53)                         # short broken ledges that dip to one side
    ledge = band > .72
    h = np.where(dark, 2.6 + 1.6 * slab, 5.0 + 2.8 * z + 2.4 * slab)
    h = h + np.where(ledge, .9, 0) - np.where(shifted(ledge, 0, 1) & ~ledge, .8, 0)
    h = np.where(~dark & shifted(dark, 1, 0), h - .9, h)                         # rock turns away toward each cleft
    h = np.where(~dark & shifted(dark, -1, 0), h + .8, h)                        # and its edge on the sun's side is the brightest
    h = np.where((d < 1.1) & ~dark, h + .8, h)
    foot = .17 + .09 * vn(XX / 6.0, 0 * XX, 1.0, 61)
    for x, up in FANS[art]:                                                      # fans of scree, highest under the mouths of the couloirs
        foot = np.maximum(foot, up - np.abs(XX + .5 - x) * .035)
    fan = z < foot
    h = np.where(fan, 5.6 + 1.1 * (vn((XX + 1.2 * YY) / 2.4, YY / 3.0, 1.0, 67) - .5) - 1.4 * z, h)
    old = np.zeros((N, N), bool)                                               # what is left of the winter in the couloirs
    for pts in SNOWS[art]:
        old |= poly(pts)
    return on, z, np.where(old, 7.8 + .8 * slab, np.where(fan, h - .4, h)), ~dark | fan | old, fan & ~old


SNOWS = {True: [[(16.6, 24), (18, 23), (19.4, 27), (17.6, 29.6)], [(23.4, 13), (24.6, 13), (25, 18), (24, 19)], [(30.4, 24), (31.6, 23), (32.4, 29), (30.8, 31)], [(44.2, 25), (45.2, 25), (45.4, 29), (43.8, 30)], [(6.4, 25), (7.4, 25), (6.4, 30), (4.8, 30)]],
         False: [[(9.4, 31), (10.4, 31), (10.4, 35), (9.4, 36)], [(16, 33), (16.8, 33), (17, 36), (16, 36)]]}
FANS = {True: [(17.6, .33), (31, .27), (44, .29), (5, .24), (57, .22)], False: [(10, .30), (26, .24), (41, .27), (51, .22), (17, .22)]}


_WALL = {}


def peaks(im, art, p):
    if art not in _WALL:
        _WALL[art] = wall(art)
    on, z, h, lit, fan = _WALL[art]
    c = .42 + .58 * z
    g = sun(p, c)[..., None]
    warm = np.clip((c - cloud(p)) / .5, 0, 1)                                  # just above the shadow the light is reddest
    s = np.where(lit, .92 * h - .9 + 1.0 * warm, .80 * h + .3)
    rose = colours('it_rosepeak', whole(s, 4))
    shade = colours('it_peakshade', whole(np.where(lit, 1.2 + .60 * h, .7 + .74 * h), 4))
    gully = colours('it_peakshade', whole(.9 + .80 * h, 4))                    # sea green stays in the gullies, a little warmed
    sunny = np.where(lit[..., None], rose, .86 * gully + .14 * rose)
    sunny = np.where(fan[..., None], .72 * sunny + .28 * shade, sunny)           # scree is duller than the wall
    out = shade * (1 - g) + sunny * g
    im[on] = out[on]


# ---- woods, meadow, flowers

def swell_row(art):
    """The far edge of the meadow, a soft rise and fall."""
    f = PLAN[art]['field']
    return f + .9 * np.sin(XX / 9.0 + 1.0) + .7 * np.sin(XX / 4.7)


def woods(T, art, p):
    b = swell_row(art)
    g = sun(p, .40)
    for i, (tone, high) in enumerate(((3.0, 5.0 if art else 3.6), (1.8, 3.2 if art else 2.4))):
        tops = high * (.45 + .55 * vn(XX / 6.0, 0 * XX, 1.0, 60 + i)) + 2.0 * (vn(XX / 1.2, 0 * XX, 1.0, 70 + i) - .4)
        m = (YY >= np.round(b - tops)) & (YY <= b + 1)
        T.put(m, 'it_spruce', tone + (.9 * g if i == 0 else .4 * g))


def depth(art):
    """0 at the far edge of the meadow, 1 at the bottom of the panel."""
    b = swell_row(art)
    return np.clip((YY - b) / (63.0 - b), 0, 1)


def ground_light(art, p):
    return sun(p, .40 * (1 - depth(art)))


def meadow(T, art, dark, p):
    """Grass: yellow green far off, deeper near by, with tufts; `dark` is the mask of the long shadows."""
    d = depth(art)
    on = YY >= np.round(swell_row(art))
    tuft = vn(XX / (1.2 + 1.4 * d), YY / (.8 + 1.0 * d), 1.0, 5) - .5
    roll = vn(XX / 15.0, YY / (3.0 + 5 * d), 1.0, 9) - .5
    st = 6.3 - 1.5 * d + 1.5 * tuft * (.5 + d) + 1.6 * roll
    g = ground_light(art, p) * np.where(dark, 0, 1)
    T.put(on, 'it_meadow', whole(st - np.where(dark, 2.1, 1.8) * (1 - g) + .9 * gust(art, p), 4))


_FLOWERS = {}


def flowers(art):
    """Every dandelion of the meadow: column, row, size (-1 a far fleck to 3 a near one), brightness. In clumps, closer together and smaller with distance."""
    if art in _FLOWERS:
        return _FLOWERS[art]
    P = PLAN[art]
    r = np.random.RandomState(12)
    d, b = depth(art), swell_row(art)
    out = []
    x0, foot, k = P['hut']
    gx, gy = P['guard']
    keep = box(x0 - 3, foot - 14 * k, x0 + 21 * k + 1, foot) | box(gx - 3, gy - 14, gx + 9, gy) | box(gx - 6, gy, gx + 12, 63) | box(P['flower'][0] - 5, P['young'] - 11, P['flower'][0] + 14, 63)
    sx, sy, a, c = P['snow']
    keep |= poly([(x0, foot - 5 * k), (x0, foot + 1), (x0 - 20 * k, foot - 1), (x0 - 15 * k, foot - 4 * k)])           # the hut's shadow
    keep |= np.hypot((XX - sx) / (a + 2.0), (YY - sy) / (c + 3.0)) < 1
    for cx, cy, big in CROCUS[art]:
        keep |= box(cx - 4, cy - 4, cx + 4, cy + 3)
    clump = vn(XX / (3.0 + 6.0 * d), YY / (1.6 + 4.5 * d), 1.0, 25)            # where they stand together
    for _ in range(9000):
        xi, t = r.randint(0, 64), r.uniform(0, 1) ** 1.3
        yi = int(round(b[0, xi] + 1 + t * (62.5 - b[0, xi])))
        if keep[yi, xi] or clump[yi, xi] < (.34 if art else .28) + .08 * t:
            continue
        size = -r.randint(0, 2) if t < .24 else 1 if t < .46 else 2 if t < .68 else 3
        w, v = (3, 3, 4, 5)[max(size, 0)], (2, 3, 4, 5)[max(size, 0)]
        if any(abs(xi - q[0]) < w and abs(yi - q[1]) < v for q in out):
            continue
        out.append((xi, yi, size, r.randint(0, 3)))
    out.sort(key=lambda q: (q[1], q[0]))
    _FLOWERS[art] = out
    return out


SHAPES = {                                                                     # open, half shut, shut; y lit petals, o deep gold, g green
    -1: (['y'], ['o'], ['g']),
    0: (['yo'], ['og'], ['gg']),
    1: (['yY', 'oy'], ['oy', 'gG'], ['.o', 'gG']),
    11: (['.y', 'oY'], ['.o', 'gy'], ['.g', 'gG']),
    21: (['Yy', 'go'], ['yo', 'gg'], ['o.', 'Gg']),
    2: (['yYy', 'oyo', '.g.'], ['.y.', 'oyo', '.g.'], ['.o.', '.G.', '.g.']),
    3: (['yYYy', 'oyyo', '.oo.', '.g..', '.g..'], ['.yy.', 'oyyo', '.GG.', '.g..', '.g..'], ['.oo.', '.GG.', '.Gg.', '.g..', '.g..']),
}


def gust(art, p):
    """The breath of wind that comes with the cloud: one soft hump that crosses the meadow from the left."""
    d = depth(art)
    q = np.abs(XX - (-14 + 8.0 * (p - 12) + 9 * d)) / 11.0
    return np.where((q < 1) & (p >= 12), np.cos(np.pi / 2 * np.minimum(q, 1)) ** 2, 0)


def bloom(T, art, p):
    g, near, wind = ground_light(art, p), depth(art), gust(art, p)
    for x, y, size, tone in flowers(art):
        v = g[y, x]
        state = 0 if v > .7 else 1 if v > .3 else 2
        up = .5 * v + .25 * tone - 1.2 * (1 - near[y, x]) * (size < 1)
        ink = dict(y=('it_dandelion', 6.6 + up), Y=('it_dandelion', 7.6 + up), o=('it_dandelion', 4.4 + up), g=('it_meadow', 2.4 + 1.4 * v), G=('it_meadow', 4.0 + 1.6 * v))
        if size < 1:
            ink['g'] = ('it_meadow', 5.2 + v)
            ink['o'] = ('it_dandelion', 4.8 + v)
        rows = SHAPES[size + 10 * tone if size == 1 else size][state]
        nod = int(size > 1 and wind[y, x] > .55)                               # the head bends, the stalk stays
        T.sprite(rows[:2], x - len(rows[0]) // 2 + nod, y - len(rows) + min(2, len(rows)), ink)
        T.sprite(rows[2:], x - len(rows[0]) // 2, y, ink)


def snow(T, art, p):
    """The last patch of old snow, thin at its edge, with crocuses round it."""
    x, y, a, b = PLAN[art]['snow']
    g = ground_light(art, p)
    m = np.zeros((64, 64), bool)
    for row, end in zip(range(y - 2, y + 3), (.22, .56, .93, .8, .4)):             # each row ends somewhere else: a melting edge, not a slab
        m |= (YY == row) & (XX <= round(x + end * a))
    T.put(shifted(m, 0, 1) & ~m, 'it_meadow', 1.6 + g)
    T.put(m, 'it_whiteice', whole(np.where(shifted(m, 0, -1), 4.2, 2.6) + 1.5 * g + .9 * ~shifted(m, 0, 1) + .5 * (vn(XX / 3.0, YY / 1.6, 1.0, 89) - .5), 4))
    for cx, cy, big in CROCUS[art]:
        v = g[min(63, cy), max(0, min(63, cx))]
        ink = dict(c=('it_crocus', 5.0 + v), C=('it_crocus', 6.8 + v), k=('it_crocus', 3.0 + v), g=('it_meadow', 2.6 + v), o=('it_dandelion', 6.0))
        T.sprite(['C.c', 'cCk', '.k.', '.g.'] if big else ['Cc', 'ck', 'g.'], cx - 1, cy, ink)


CROCUS = {True: [(4, 50, 0), (9, 51, 0), (15, 57, 1), (12, 60, 1), (7, 62, 1), (17, 61, 1), (2, 61, 1)], False: [(4, 53, 0), (9, 54, 0), (14, 59, 1), (11, 62, 1), (6, 63, 1), (16, 63, 1)]}


# ---- the hut, the stone, the shadows

def hut(T, art, p):
    """An old hay hut: boards gone grey, wide eaves, a roof of long shingles held down by a few stones, a plain plank door."""
    x, f, k = PLAN[art]['hut']
    g = float(sun(p, .40 * (1 - depth(art)[int(f), int(x)])))
    w, high, rise, deep = 14 * k, 6 * k, 6 * k, 5 * k
    end = poly([(x + w, f + 1), (x + w + deep, f), (x + w + deep, f - high), (x + w + deep / 2, f - high - rise), (x + w, f - high + 1)])
    front = box(x, f - round(high), x + round(w) - 1, f)
    T.put(front, 'it_haywood', whole(3.4 + 1.5 * g - .9 * ((YY - f) % 2 == 0) + .8 * (vn(XX / 3.0, YY, 1.0, 14) - .5), 2))
    T.put(end, 'it_haywood', whole(3.8 + 2.7 * g - .8 * (XX % 2 == 0) + .6 * (vn(XX, YY / 3.0, 1.0, 15) - .5), 2))
    T.put(front & (YY <= f - round(high) + 1), 'it_haywood', 1.4 + .6 * g)         # under the eaves
    dx = x + round(2 * k)
    T.put(box(dx, f - round(4 * k), dx + round(3 * k), f), 'it_haywood', whole(1.4 + .5 * (XX % 2 == 0) + .5 * g, 2))
    roof = poly([(x - 2, f - high + 1), (x + w + .6, f - high + 1), (x + w + deep / 2 + 1, f - high - rise - 1), (x + 2, f - high - rise - 1)])
    T.put(roof, 'it_shingle', whole(3.4 + 1.8 * g - .8 * ((YY - f) % 2 == 0) + 1.1 * (vn(XX / 1.3, YY, 1.0, 16) - .5), 2))
    T.lift(roof & ~shifted(roof, 0, 1), 1.2)
    n = 6
    for i in range(2 * n - (1 if art else 3)):                                                  # the lit edge of the gable
        t = i / (2 * n)
        T.dot(x + w + deep / 2 + t * (deep / 2 + .4), f - high - rise - 1 + t * (rise + 1), 'it_shingle', 4.6 + 1.6 * g)
    if art:
        for sx, sy in ((x + 3, f - 10), (x + 9, f - 9), (x + 13, f - 11)):
            T.put(box(sx, sy, sx + 1, sy), 'it_drystone', 4.6 + 1.2 * g)


def shadows(art, sprites):
    """The mask of the long shadows: the sun is low behind us at the right, so they run to the left and a little away."""
    x, f, k = PLAN[art]['hut']
    m = poly([(x + 5 * k, f - 2), (x + 15 * k, f + 1), (x - 1, f + 1), (x - 24 * k, f - 1.5), (x - 18 * k, f - 4.4 * k), (x, f - 4)])
    for on, foot in sprites:
        ys, xs = np.nonzero(on)
        for y, q in zip(ys, xs):
            h = foot - y
            u, v = int(round(q - 1.5 * h)), int(round(foot - .20 * h))
            if 0 <= u < N and 0 <= v < N:
                m[v, max(0, u - 1):u + 1] = True
    return m


STONE = ['...ttttttttt...',
         '.tTTTTTTlTTTtt.',
         'tsTTsTTTTTlTTTT',
         'ssssTTsTTTTTTTT',
         'ddsssssTTsTTlTT',
         'ddsdsssssTTTsTT',
         '.dddsddsssssTT.',
         '..dddddddsss...']


def stone(T, art, p):
    x, f = PLAN[art]['guard']
    g = float(sun(p, .06))
    ink = dict(t=('it_drystone', 5.0 + 1.8 * g), T=('it_drystone', 4.2 + 1.5 * g), s=('it_drystone', 3.0 + .8 * g), d=('it_drystone', 1.8 + .4 * g), l=('it_dandelion', 3.6 + g))
    return T.sprite(STONE, x - 4, f + 8, ink)


# ---- the marmots: E ear, D dark crown, b back, B lit fur, c chest, C lit chest, w muzzle, n nose, e eye, a paw, f foot, t tail
HEADS = {'ahead': ['.EDD..',
                   'DDDDD.',
                   'bDDeDn',
                   'bbDwww',
                   '.bbww.'],
         'up': ['.EDDn.',
                'DDeDww',
                'bDDww.',
                'bbbw..',
                '.bbb..']}
BODY = ['.bbbBc.',
        'bbbbBcC',
        'bbbBcaa',
        'bbbBcca',
        'bbbbBcC',
        'bbbbBcC',
        'bbbbBcC',
        '.bbbBff',
        'tt.fff.']
YOUNG = {
    'reach': ['...ED..', '.nDeDb.', 'wwwDbb.', '.wwDbb.', '..acbb.', 'aaacbbb', '..ccbbb', '..ccbbb', '..ccbbb', '..ffbtt'],
    'bite': ['...ED..', 'nwDeDb.', 'wwwDbb.', 'mm.Dbb.', '.wacbb.', 'aaacbbb', '..ccbbb', '..ccbbb', '..ccbbb', '..ffbtt'],
    'start': ['...DE..', '..DDDb.', '.DeDDb.', 'nwwDbb.', '.wwbbbb', 'aaccbbb', '..ccbbb', '..ccbbb', '..ff.tt'],
    'stare': ['..DE...', '.DDDb..', 'DeDDbb.', 'nwwDbb.', '.wwbbbb', '.accbbb', '..ccbbb', '..ccbbb', '..ffbtt'],
    'away': ['.n.DE..', 'wweDDb.', '.wwDDb.', '..wDbb.', '..cbbbb', '.accbbb', '..ccbbb', '..ccbbb', '..ffbtt'],
    'tap': ['..DE...', '.DDDb..', 'DeDDbb.', 'nwwDbb.', 'aaabbbb', '..ccbbb', '..ccbbb', '..ccbbb', '..ffbtt'],
}


def fur(g, dim=0.0):
    d = 1.0 * g - dim
    return dict(E=('it_marmot', 6.0 + d), D=('it_marmot', 2.3 + d), b=('it_marmot', 3.6 + d), B=('it_marmot', 5.0 + 1.2 * d), c=('it_marmot', 6.2 + d), C=('it_marmot', 7.4 + d), w=('it_marmot', 7.4 + d), n=('it_marmot', .2), e=('it_marmot', 0),
                m=('it_flesh', 4.0), a=('it_marmot', 2.0 + .6 * d), f=('it_marmot', 2.4 + .6 * d), t=('it_marmot', 2.4 + d))


def guard(T, art, p):
    x, f = PLAN[art]['guard']
    ink = fur(float(sun(p, .10)))
    kind = at_pose(GUARD, p)
    body = T.sprite(BODY, x, f, ink)
    if kind == 'young':                                                        # looks down to the left
        return body | T.sprite(HEADS['ahead'], x - 1, f - 8, ink, True)
    return body | T.sprite(HEADS['up' if kind == 'sun' else 'ahead'], x + 1, f - 9 + (kind == 'nod'), ink)


def young(T, art, p):
    x, f = PLAN[art]['flower'][0], PLAN[art]['young']
    ink = fur(float(sun(p, .02)), -.5)
    kind, dx = at_pose(CHILD, p)
    if kind in ('hide', 'whistle'):                                            # its back to the flower
        return T.sprite(YOUNG['stare' if kind == 'hide' else 'away'], x + dx, f, ink, True)
    return T.sprite(YOUNG[kind], x + dx, f - (kind == 'start' and p > 20), ink)


BIG = {'open': ['.yYYYy.', 'yYYYYYy', 'oyYoYyo', '.oyyoo.', '..GG...'],
       'half': ['.y.Y.y.', '.yYYYy.', '..oyo..', '..GGg..', '...G...'],
       'shut': ['...y...', '..oyG..', '..GGg..', '..GGg..', '...G...']}


def big_flower(T, art, p):
    """The finest dandelion of them all, as tall as the young marmot, with its toothed leaves."""
    x, f = PLAN[art]['flower']
    g = float(sun(p, .02))
    ink = dict(y=('it_dandelion', 7.0 + .6 * g), Y=('it_dandelion', 8.2 + .6 * g), o=('it_dandelion', 4.8 + .6 * g), G=('it_meadow', 5.0 + g), g=('it_meadow', 3.0 + g))
    lean = at_pose(LEAN, p)
    for i in range(1, 7):
        T.dot(x + round(lean * i / 7.0), f - i + 1, 'it_meadow', 5.4 + g if i > 1 else 3.0)
    for pts in ([(-1, 0), (-2, -1), (-3, -1), (-4, -2), (-5, -1)], [(1, 0), (2, -1), (3, -1), (4, 0)], [(-1, -1), (-2, -2), (-3, -3)]):
        for i, j in pts:
            T.dot(x + i, f + j, 'it_meadow', 3.0 + .8 * g)
    T.sprite(BIG[at_pose(FLOWER, p)], x - 3 + lean, f - 6, ink)


# ---- the tale, by pose: frame 0 is the last full sun, the young one about to bite
FLOWER = {0: 'open', 4: 'half', 5: 'shut', 27: 'half', 28: 'open'}
LEAN = {0: 0, 11: -1, 12: 0}
CHILD = {0: ('reach', 3), 3: ('bite', 3), 6: ('start', 6), 9: ('stare', 5), 11: ('tap', 4), 12: ('stare', 5), 14: ('hide', 1), 18: ('whistle', 1), 23: ('hide', 1), 29: ('start', 6), 30: ('stare', 5), 31: ('reach', 3)}
GUARD = {0: 'ahead', 13: 'young', 24: 'sun', 28: 'ahead'}


def scene(p, art):
    p %= BEATS
    im = np.zeros((N, N, 3))
    P = PLAN[art]
    im[:] = colours('it_evensky', whole(sky_steps(P['sky'], YY), 4))
    peaks(im, art, p)
    T = Tones()
    S = Tones()
    casts = [(guard(S, art, p), P['guard'][1] + 7), (stone(S, art, p), P['guard'][1] + 7), (young(S, art, p), P['young'])]
    woods(T, art, p)
    meadow(T, art, shadows(art, casts), p)
    snow(T, art, p)
    bloom(T, art, p)
    hut(T, art, p)
    stone(T, art, p)
    guard(T, art, p)
    big_flower(T, art, p)
    young(T, art, p)
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'meadow under the peaks')


if __name__ == '__main__':
    skies = {'evening': [(y, pk.shade('it_evensky', s)) for y, s in PLAN[False]['sky'] if y < 26]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
