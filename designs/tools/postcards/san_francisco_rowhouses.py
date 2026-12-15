"""san-francisco-rowhouses: Painted Row, the third design of the California series.

The picture. Golden hour on a steep San Francisco street. Five tall, narrow wooden houses climb the hill to the left, the nearest
at the right: sky blue, rose, butter, sage and plum, every one upright and level while the pavement runs up past its foot. Each
has a three-sided bay over two floors, a stair to its door and a roof of its own: a bracketed cornice, a gable, a raised
parapet. The sun is low down the hill on the right, so the right face of each bay is gold and its left face violet, and
each bay throws its shadow on the wall beside it. A plain small car stands at the kerb with its front wheels turned, and
there is one small street tree. The houses are our own, drawn from no real ones, with only sky behind them.

Something alive. A dark cat sits in the lamplit bay window nearest us.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The low sun's reflection climbs the row: each
bay's glass warms from evening blue through rose to gold and cools again, one house after the other. Frame 0 has it in the two
nearest houses. A small bird flies in over the road and settles on the road by the kerb; the cat turns its head to it, turns the other
way as the bird leaves, flicks its tail and settles. Someone climbs a few steps of the pavement, stops to look at the light and
comes back down.

The face. The same row, smaller, with its roofs below row 28 beside and under the date; the hill steepens at the left, and the
last house climbs the side column. The clock and the date sit on plain evening sky.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'san-francisco-rowhouses'
FRAMES, SPEED = 48, 200
META = {"title": "Painted Row", "category": "creative",
        "description": "Painted wooden houses climb a steep San Francisco street at golden hour, the low sun flashing from one bay "
                       "window to the next, and a cat watches from the nearest. #sanfrancisco #goldenhour #pixelart"}
TEXT = ('#2C1660', '#581E08')         # the series' day and sunset pair

pk.register_ramps({
    # the series' evening sky, foliage and bark (from yosemite_falls_spring.py)
    'ca_sky': pk.make_ramp(['#4F86C4', '#86AEDC', '#BCC8E4', '#E8D4D4', '#FFDCA6', '#FFF2C8']),
    'ca_pine': pk.make_ramp(['#0C1A3C', '#10324A', '#1A5048', '#3E7446', '#8EA048', '#F0D47C']),
    'ca_bark': pk.make_ramp(['#2A1238', '#5A2438', '#93402E', '#C46C3C', '#EAA468', '#FFE0A8']),
    # house paints: violet shade (0-2), the colour out of the sun (3-5), in the raking light (6-8), full gold sun (9-10)
    'ca_row_blue': pk.make_ramp(['#2A2C66', '#3E5698', '#5688BE', '#7CB2D4', '#B8D4D0', '#FFEAB4']),
    'ca_row_rose': pk.make_ramp(['#4A1E56', '#86366C', '#C05872', '#E27E7C', '#F6AC8C', '#FFDCA4']),
    'ca_row_butter': pk.make_ramp(['#5C3A62', '#9C6462', '#D2965A', '#F0BE5E', '#FCDA7C', '#FFF2B4']),
    'ca_row_sage': pk.make_ramp(['#28385C', '#3C6468', '#5C8C70', '#88B07C', '#BCCC8C', '#FFEEAC']),
    'ca_row_plum': pk.make_ramp(['#2E1A56', '#54307E', '#80509E', '#A878B4', '#D4A6BC', '#FFDCB4']),
    # cream trim and stairs: violet in shade, cream in the light
    'ca_row_trim': pk.make_ramp(['#5A4C84', '#8C7CA8', '#C0A8BC', '#E8D0C0', '#FCEACA', '#FFF8DC']),
    # glass: evening blue (0-3), mauve and rose (4-5), coral and amber (6-7), gold and cream (8-10)
    'ca_row_glass': pk.make_ramp(['#26356C', '#3C5A90', '#8A6A9C', '#E0806C', '#FFC05C', '#FFF6C8']),
    # road and pavement: violet shade (0-3), lilac (4-5), rose to gold in the raking sun (6-10)
    'ca_row_road': pk.make_ramp(['#3A3466', '#544C82', '#75689A', '#A488A4', '#DCAE9C', '#FFDCA8']),
})
FINE = ('ca_sky',)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop
YY, XX = np.mgrid[0:N, 0:N].astype(float)


def ease(t):
    t = np.clip(t, 0, 1)
    return t * t * (3 - 2 * t)


def colours(name, step):
    """The colour of a ramp at an array of steps."""
    t = np.array([rgb(c) for c in pk.paint_kit.RAMPS[name]], float)
    s = np.clip(step, 0, 9.9999)
    i = np.floor(s).astype(int)
    f = (s - i)[..., None]
    return t[i] * (1 - f) + t[i + 1] * f


class Tones:
    """A painting kept as ramp and step for each pixel, so that light can be laid on along each material's own ramp."""

    def __init__(self):
        self.step = np.full((N, N), -1.0)
        self.name = np.full((N, N), -1)
        self.names = []

    def index(self, name):
        if name not in self.names:
            self.names.append(name)
        return self.names.index(name)

    def put(self, on, name, step):
        self.step[on] = np.broadcast_to(np.clip(step, 0, 10), (N, N))[on]
        self.name[on] = self.index(name)

    def box(self, x0, y0, x1, y1, name, step):
        """Paint columns x0 to x1 and rows y0 to y1, all inclusive."""
        self.put((XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1), name, step)

    def lay(self, im, lift=None, only=None):
        for i, name in enumerate(self.names):
            on = self.name == i
            s = self.step
            if lift is not None and (only is None or name in only):
                s = s + lift
            im[on] = colours(name, np.round(s * (4 if name in FINE else 2)) / (4 if name in FINE else 2))[on]


def figure(im, rows, x, foot, ink):
    """Lay a hand-drawn sprite on an image, its last row on row `foot`."""
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            q = x + i, foot - len(rows) + 1 + j
            if ch in ink and 0 <= q[0] < N and 0 <= q[1] < N:
                im[q[1], q[0]] = rgb(ink[ch])


# ---- the houses

def house(T, H, ground):
    """One narrow wooden front. H: x=(first, last column), top (the first row of its wall), roof ('cornice', 'gable' or
    'parapet'), paint, bay=(first column, widths of its left, middle and right faces), floors=((first, last row of glass), ...),
    door=(column, width, first row, last row), small=(column, width, first, last row) of the window over the door."""
    (x0, x1), top, ink = H['x'], H['top'], H['paint']
    foot = ground(XX)
    body = (XX >= x0) & (XX <= x1)
    T.put(body & (YY >= top) & (YY <= foot), ink, 5.0)
    bx, l, c, r = H['bay']
    b1 = bx + l + c + r - 1
    ys = H['floors']
    b_top, b_foot = ys[0][0] - 2, ys[-1][1] + 2
    T.box(x1, top, x1, N, ink, np.where(YY <= foot, 8.6, -1)) if b1 < x1 else None
    T.put(body & (YY > foot), 'ca_row_road', 5)          # painted over by the street
    # the base under the bay, in shade, and the bay's shadow thrown uphill along the wall
    T.put((XX >= bx - 1) & (XX <= b1) & (YY > b_foot) & (YY <= foot), ink, 2.6)
    T.box(bx - H.get('cast', 1), b_top + 1, bx - 1, b_foot + 1, ink, 3.2)
    T.box(bx, b_top, bx + l - 1, b_foot, ink, 3.0)
    T.box(bx + l, b_top, bx + l + c - 1, b_foot, ink, 6.2)
    T.box(b1 - r + 1, b_top, b1, b_foot, ink, 8.8)
    # roof
    if H['roof'] == 'gable':
        mid, half = (x0 + x1) / 2, (x1 - x0) / 2 + 1
        rise = H['rise']
        d = np.abs(XX - mid) / half
        edge = np.round(top - rise * (1 - d))
        on = (XX >= x0 - 1) & (XX <= x1 + 1) & (YY >= edge) & (YY < top)
        T.put(on, ink, 5.2)
        T.put(on & (YY > top - rise * 0.45), ink, 4.4)
        T.put(on & (YY <= edge + 1), ink, 2.6)
        T.put(on & (YY == edge), 'ca_row_trim', np.where(XX > mid, 9.4, 6.0))
        T.box(int(mid) + 1, top - 3, int(mid) + 2, top - 2, ink, 2.0)
        T.box(x0, top, x1, top, 'ca_row_trim', 7.4)
        T.box(x0, top + 1, x1, top + 1, ink, 3.4)
    else:
        a, b = x0 - (x0 > 0), min(N - 1, x1 + 1)
        T.box(a, top, b, top, 'ca_row_trim', 9.0)
        T.box(a, top + 1, b, top + 1, 'ca_row_trim', 5.4)
        for x in range(x0, x1 + 1):                      # brackets under the eaves
            T.box(x, top + 2, x, top + 2, *(('ca_row_trim', 7.4) if (x - x0) % 3 == H.get('phase', 1) else (ink, 2.4)))
        if H['roof'] == 'parapet':
            p0, p1 = bx, b1
            T.box(p0, top - 2, p1, top - 1, ink, 6.0)
            T.box(p0 - 1, top - 3, p1 + 1, top - 3, 'ca_row_trim', 9.4)
    # trim: a level cream band over and under each floor of the bay
    for n, (y0, y1) in enumerate(ys):
        for x, w, s in ((bx, l, 4.0), (bx + l, c, 7.2), (b1 - r + 1, r, 9.6)):
            T.box(x, y0 - 1, x + w - 1, y0 - 1, 'ca_row_trim', s)
            T.box(x, y1 + 1, x + w - 1, y1 + 1, 'ca_row_trim', s - 0.6)
        T.box(bx + l, y0, bx + l, y1, 'ca_row_trim', 6.4)
        T.box(b1 - r, y0, b1 - r, y1, 'ca_row_trim', 7.8)
    T.box(bx, b_foot, b1, b_foot, ink, 2.4)
    # the window over the door, the door and its stair
    if 'small' in H:
        x, w, y0, y1 = H['small']
        T.box(x, y0 - 1, x + w - 1, y0 - 1, 'ca_row_trim', 8.4)
        T.box(x, y0, x + w - 1, y1, 'ca_row_glass', 2.2)
        T.box(x, y1 + 1, x + w - 1, y1 + 1, 'ca_row_trim', 6.0)
    if 'door' in H:
        x, w, y0, y1 = H['door']
        T.box(x - 1, y0 - 2, x + w - 1, y0 - 2, 'ca_row_trim', 8.6)
        T.box(x, y0 - 1, x + w - 1, y0 - 1, 'ca_row_glass', H.get('fan', 7.4))
        T.box(x, y0, x + w - 1, y1, 'ca_bark', 2.6)
        T.box(x + w - 1, y0, x + w - 1, y1, 'ca_bark', 4.4)
        y = y1 + 1
        while y <= ground(np.array(float(x + w))) + 1:   # steps, one lit row to one in shade
            T.box(x - 1, y, x + w, y, 'ca_row_trim', 8.4 if (y - y1) % 2 else 4.6)
            y += 1


def panes(H):
    """The glass of a house's bay: a list of (x0, y0, x1, y1, floor, face), face 0 left, 1 middle, 2 right."""
    bx, l, c, r = H['bay']
    out = []
    for n, (y0, y1) in enumerate(H['floors']):
        out.append((bx + max(0, l - 2), y0, bx + l - 1, y1, n, 0))
        out.append((bx + l + 1, y0, bx + l + c - 2, y1, n, 1))
        out.append((bx + l + c, y0, bx + l + c + max(1, r - 1) - 1, y1, n, 2))
    return out


def glass(im, H, warm):
    """Light the bay's glass. warm: 0 evening sky in it, 1 the low sun's reflection. A lamplit window keeps its own light."""
    for x0, y0, x1, y1, n, face in panes(H):
        lamp = H.get('cat') and n == H['cat'][0] and face == 1
        for y in range(y0, y1 + 1):
            for x in range(x0, min(x1, N - 1) + 1):
                v = (y - y0) / max(1, y1 - y0)
                if lamp:
                    s = 7.9 + 1.0 * v
                else:
                    cool = (1.2, 2.6, 3.6)[face] - 1.2 * v + 0.6 * ((x - x0) > (y - y0))
                    hot = (6.4, 9.3, 9.9)[face] - 0.9 * v
                    s = cool + (hot - cool) * warm
                im[y, x] = colours('ca_row_glass', np.array(round(s * 2) / 2))
        if face == 1 and y1 - y0 > 4 and not lamp:       # one level line splits the sash; no upright bar meets it
            y = y0 + (y1 - y0 + 1) // 2
            im[y, x0:x1 + 1] = colours('ca_row_trim', np.array(5.0 + 2 * warm))


# ---- the car: solids in its own plan (u along it, v up, in pixels), turned to the slope

def car(T, C):
    """A small plain car at the kerb, nose uphill (to the left), on the street's slope. C: x, row (of the ground under its middle), slope, size."""
    k, a = C['size'], math.atan(C['slope'])
    parts = [
        ('ca_row_road', 0.4, [(-9.4, 0.2), (9.2, 0.2), (9.0, 1.4), (-9.2, 1.4)]),
        (C['paint'], 5.4, [(-9.4, 1.4), (9.2, 1.4), (9.4, 4.6), (8.6, 5.4), (-5.4, 5.4), (-9.0, 4.4)]),
        (C['paint'], 3.4, [(-9.4, 1.2), (9.2, 1.2), (9.3, 2.6), (-9.4, 2.6)]),
        (C['paint'], 8.8, [(-9.0, 4.2), (-5.4, 5.2), (8.8, 5.2), (8.6, 6.1), (-5.2, 6.1), (-8.8, 5.0)]),
        (C['paint'], 7.0, [(-4.8, 5.6), (-1.6, 9.2), (5.6, 9.2), (8.0, 5.6)]),
        ('ca_row_glass', 1.8, [(-3.5, 6.0), (-1.1, 8.4), (1.5, 8.4), (1.5, 6.0)]),
        ('ca_row_glass', 4.0, [(2.5, 6.0), (2.5, 8.4), (5.1, 8.4), (6.7, 6.0)]),
        (C['paint'], 9.6, [(-1.6, 8.6), (-1.6, 9.5), (5.6, 9.5), (5.9, 8.6)]),
        ('ca_row_glass', 6.2, [(8.5, 3.6), (8.5, 5.0), (9.6, 5.0), (9.6, 3.6)]),
        ('ca_row_trim', 9.0, [(-9.6, 3.2), (-9.6, 4.6), (-8.4, 4.8), (-8.4, 3.2)]),
    ]
    sub = (np.arange(6) + 0.5) / 6 - 0.5
    votes = np.full((N, N, 36), -1)
    for q, (dy, dx) in enumerate((i, j) for i in sub for j in sub):
        px, py = XX + dx - C['x'], C['row'] - (YY + dy)
        u, v = (px * math.cos(a) - py * math.sin(a)) / k, (px * math.sin(a) + py * math.cos(a)) / k
        for n, (_, _, pts) in enumerate(parts):
            on = np.zeros((N, N), bool)
            j = len(pts) - 1
            for i, (xi, yi) in enumerate(pts):
                xj, yj = pts[j]
                if yi != yj:
                    on ^= ((yi > v) != (yj > v)) & (u < (xj - xi) * (v - yi) / (yj - yi) + xi)
                j = i
            votes[on, q] = n
        for n, (cu, wide) in enumerate(((-5.6, 1.75), (5.6, 2.2))):     # the front wheel is turned in to the kerb, so it is narrower
            d = np.hypot((u - cu) / wide, (v - 1.5) / 2.2)
            votes[d < 1, q] = 100
            votes[d < 0.36, q] = 101
    for y in range(N):
        for x in range(N):
            n, c = np.unique(votes[y, x], return_counts=True)
            if (votes[y, x] >= 0).sum() < 18:
                continue
            best = int(max(zip(c[n >= 0], -n[n >= 0]))[1]) * -1
            ramp, s = ('ca_row_road', 0.0) if best == 100 else ('ca_row_road', 5.0) if best == 101 else parts[best][:2]
            T.box(x, y, x, y, ramp, s)


def tree(T, x, foot, tall):
    """One small street tree: a thin stem and a ragged crown of unlike tufts, gold toward the sun."""
    T.box(x, foot - tall, x, foot, 'ca_bark', 2.0)
    T.box(x + 1, foot - 4, x + 1, foot - 1, 'ca_bark', 5.0)
    top = foot - tall
    for dx, dy, r, s in ((-2.2, 0.6, 2.4, 2.6), (1.6, 1.2, 2.5, 4.4), (-0.6, -2.6, 2.6, 4.0), (2.2, -1.8, 1.9, 6.6), (-2.4, -1.4, 1.5, 3.4), (0.6, -5.0, 1.7, 6.2)):
        on = np.hypot(XX - x - dx, (YY - top - dy) * 1.1) <= r
        T.put(on, 'ca_pine', s + 0.8 + 1.6 * (XX - x - dx > 0.4) - 1.2 * (YY - top - dy > 0.8))


# ---- what is alive, drawn by hand

# the cat on its sill: k its dark coat, m the lamp's light on its back, e its eyes
CAT = dict(front=['.k...k..', '.kkkkk..', '.kekek..', '.kkkkk..', '..kkk...', '..kkkm..', '.kkkkm..', '.kkkkkk.'],
           left=['.k..k...', 'kkkkk...', 'kekkk...', 'kkkkk...', '..kkk...', '..kkkm..', '.kkkkm..', '.kkkkkk.'],
           right=['..k..k..', '..kkkkk.', '..kkkek.', '..kkkkk.', '..kkk...', '..kkkm..', '.kkkkm..', '.kkkkkk.'])
# its tail, behind it on the sill: rows up from the sill, one column right of the body
TAILS = {'down': 2, 'half': 3, 'up': 4}
CAT_INK = dict(k='#33204A', m='#7A4E62', e='#BCD07C')
CAT_TALE = [(0, 'front'), (7, 'left'), (19, 'front'), (20, 'right'), (25, 'front')]
TAIL_TALE = [(0, 'down'), (26, 'half'), (27, 'up'), (29, 'half'), (30, 'down')]   # only while it looks ahead

# someone on the pavement, from the side: h hair, s skin, c coat, d its shade, t near leg, q far leg
WALK = [['.hh', '.sh', '.cc', '.cd', '.cd', '.tq', 't.q'], ['.hh', '.sh', '.cc', '.cd', '.cd', '.tq', '.tq']]
WALK_INK = dict(h='#4A2436', s='#E8A880', c='#34B0A4', d='#1E6C86', t='#2E2C5C', q='#4A4478')
# a small bird flying to the right, its wing up and down, and sitting
BIRD = dict(up=['.w..', '.wwb', 'bb..'], down=['..bb', 'bbw.', '.w..'], sit=['..bo', 'wbb.', '.b..'])
BIRD_INK = dict(b='#FFF0D4', w='#B8A4D8', o='#F09048')


PLAN = {
    True: dict(
        sky=[(0, 0.6), (10, 1.7), (17, 4.0), (21, 6.0), (24, 7.4)], warm=(60, 22, 18, 1.4),
        ground=[(0, 30), (12, 37), (28, 45), (43, 52), (63, 61)], walk=[(0, 2.6), (63, 5)],
        houses=[
            dict(x=(0, 6), top=1, roof='cornice', paint='ca_row_plum', bay=(0, 1, 4, 1), floors=((6, 11), (17, 22))),
            dict(x=(7, 17), top=9, rise=6, roof='gable', paint='ca_row_sage', bay=(11, 1, 4, 1), floors=((13, 17), (22, 28)), small=(8, 1, 14, 18), door=(8, 2, 26, 31)),
            dict(x=(18, 29), top=13, roof='parapet', paint='ca_row_butter', bay=(22, 1, 5, 1), floors=((18, 23), (28, 34)), small=(19, 1, 20, 24), door=(19, 2, 32, 36)),
            dict(x=(30, 43), top=20, rise=8, roof='gable', paint='ca_row_rose', bay=(35, 2, 5, 1), floors=((24, 29), (35, 41)), door=(31, 3, 37, 43), cast=1),
            dict(x=(44, 63), top=22, roof='cornice', paint='ca_row_blue', bay=(49, 2, 10, 2), floors=((27, 33), (39, 48)), small=(45, 2, 29, 34), door=(45, 2, 43, 49), cast=1, cat=(1, 8, 52)),
        ],
        car=dict(x=14, row=49.6, slope=0.50, size=1.05, paint='ca_row_trim'),
        tree=(30, 50, 12), walker=(40, 7), bird=[(5, -4, 61), (12, 38, 60), (19, 38, 60), (22, 47, 63), (24, 55, 68)], band=(8.5, 12.5)),
}
PLAN[False] = dict(
    sky=[(0, 1.4), (18, 1.4), (27, 2.4), (33, 4.4), (41, 7.6)], warm=None,
    ground=[(0, 35), (9, 41), (20, 47.5), (32, 54), (44, 59.5), (63, 68)], walk=[(0, 2.2), (63, 4.4)],
    houses=[
        dict(x=(0, 9), top=15, rise=6, roof='gable', paint='ca_row_plum', bay=(3, 1, 4, 1), floors=((19, 23), (28, 34)), small=(1, 1, 20, 24), door=(1, 1, 31, 35)),
        dict(x=(10, 19), top=28, phase=0, roof='cornice', paint='ca_row_sage', bay=(13, 1, 4, 1), floors=((32, 35), (40, 44)), door=(11, 1, 39, 43)),
        dict(x=(20, 31), top=34, roof='parapet', paint='ca_row_butter', bay=(24, 1, 5, 1), floors=((38, 41), (46, 50)), small=(21, 1, 38, 41), door=(21, 2, 45, 49)),
        dict(x=(32, 43), top=39, rise=6, roof='gable', paint='ca_row_rose', bay=(36, 1, 5, 1), floors=((43, 46), (51, 56)), door=(33, 2, 50, 55)),
        dict(x=(44, 63), top=41, phase=0, roof='cornice', paint='ca_row_blue', bay=(49, 2, 10, 2), floors=((45, 48), (53, 60)), small=(45, 2, 45, 48), door=(45, 2, 54, 59), cast=1, cat=(1, 7, 52)),
    ],
    car=dict(x=12, row=55.6, slope=0.50, size=1.05, paint='ca_row_trim'),
    tree=(30, 56, 11), walker=(40, 6), bird=[(5, -4, 64), (12, 30, 62), (19, 30, 62), (22, 38, 65), (24, 46, 70)], band=(8.5, 12.5))
PEAKS = [18, 12, 6, 1, 29]            # the pose at which the sun's reflection is in each house's glass, from the top of the hill


_STILL = {}


def still(art):
    if art in _STILL:
        return _STILL[art]
    P = PLAN[art]
    T = Tones()
    s = np.interp(YY, *zip(*P['sky']))
    if P['warm']:
        x, y, r, up = P['warm']
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (0.55 * r)) ** 2)
    T.put(YY < N, 'ca_sky', np.clip(s, 0, 9.8))

    def ground(x):
        return np.round(np.interp(x, *zip(*P['ground'])))
    for H in P['houses']:
        house(T, H, ground)
    g, w = ground(XX), np.round(np.interp(XX, *zip(*P['walk'])))
    T.put(YY > g, 'ca_row_road', 6.6)
    T.put(YY == g + 1, 'ca_row_road', 5.0)               # the houses' foot
    T.put(YY == g + w, 'ca_row_road', 8.8)               # the kerb's lit edge
    T.put(YY == g + w + 1, 'ca_row_road', 1.4)           # and its face
    d = YY - g - w - 2
    T.put(d >= 0, 'ca_row_road', np.clip(1.5 - 0.05 * d, 0, 6))
    a, b = P['band']                                     # one long bar of sun up the road, past the houses
    line = np.interp(XX, *zip(*P['ground'])) + np.interp(XX, *zip(*P['walk']))
    u = YY - line + 0.16 * (XX - 20)
    T.put((d >= 0) & (u >= a - 1) & (u <= b + 1), 'ca_row_road', 4.4)
    T.put((d >= 0) & (u >= a) & (u <= b), 'ca_row_road', 6.6)
    C = P['car']                                         # the car's long shadow lies uphill
    T.put((d >= 0) & (d < 5) & (XX < C['x']) & (XX > C['x'] - 19), 'ca_row_road', 1.2)
    F = Tones()                                          # what stands in front of the houses
    car(F, C)
    tree(F, *P['tree'])
    _STILL[art] = T, F, d >= 0, line
    return _STILL[art]


def frame_at(p, art):
    P = PLAN[art]
    im = np.zeros((N, N, 3))
    T, F, road, line = still(art)
    warm = []
    lift = np.zeros((N, N))
    for H, at in zip(P['houses'], PEAKS):
        d = abs((p - at + BEATS / 2) % BEATS - BEATS / 2)
        warm.append(float(ease(1 - d / 7.5)))
        x0 = H['bay'][0] - 4                             # the glass throws a patch of its light on the road, a little uphill
        u, w = YY - line - 2, sum(H['bay'][1:])
        lift = np.maximum(lift, 2.6 * warm[-1] * ((u > 0) & (u < 5) & (XX + 0.8 * u >= x0) & (XX + 0.8 * u < x0 + w)))
    T.lay(im, np.where(road, lift, 0), only=('ca_row_road',))
    for H, w in zip(P['houses'], warm):
        glass(im, H, w)
        if 'cat' in H:
            n, size, x = H['cat']
            pose = [q for q in CAT_TALE if q[0] <= p][-1][1]
            rows, sill = CAT[pose], H['floors'][n][1]
            figure(im, rows if size == 8 else rows[:5] + rows[6:], x, sill, CAT_INK)
            for up in range(TAILS[[q for q in TAIL_TALE if q[0] <= p][-1][1]]):
                im[sill - up, x + 7] = rgb(CAT_INK['k'])
    F.lay(im)
    ground = lambda x: int(np.round(np.interp(x, *zip(*P['ground']))))
    x, climb = P['walker']
    on = [(0, 0), (3, 0), (3 + climb, climb), (19, climb), (19 + climb, 0), (32, 0)]
    dx = int(round(float(np.interp(p, *zip(*on)))))
    walking = 3 <= p < 3 + climb or 19 <= p < 19 + climb
    rows = WALK[(dx % 2 == 0) if walking else 1]
    back = 12 < p < 19 + climb                           # turned round to the light, then walking down again
    figure(im, [q[::-1] for q in rows] if back else rows, x - dx, ground(x - dx + 1) + 2, WALK_INK)
    way = P['bird']
    if way[0][0] <= p < way[-1][0]:
        bx, by = (int(round(float(np.interp(p, [q[0] for q in way], [q[i] for q in way])))) for i in (1, 2))
        sits = way[1][0] <= p <= way[2][0]
        figure(im, BIRD['sit' if sits else 'up' if p % 2 else 'down'], bx, by, BIRD_INK)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'row')


if __name__ == '__main__':
    skies = {'evening': [(y, pk.shade('ca_sky', s)) for y, s in PLAN[False]['sky'][:4]]}
    keep = {c for ink in (CAT_INK, WALK_INK, BIRD_INK) for c in ink.values()}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
