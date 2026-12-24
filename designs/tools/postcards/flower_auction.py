"""flower-auction: two long trains of flower carts pass each other in a cold hall before dawn; a cat sleeps on one of them, a driver about to wave is asked with one finger to be quiet, and everybody goes by slowly; the Netherlands, for 29 April 2029, on a 64x64 LED panel.

The picture. A huge blue-grey hall, lit by rows of cold lamps that run to one vanishing point, with a pale, polished floor. A woman in a grey jacket stands on a small electric tug and pulls three open carts to the right: violet tulips, roses, sunflowers. On the upper deck of the first, between two buckets, lies a ginger cat, asleep. Farther back a man in a blue jacket pulls six more carts to the left. Along both walls stand carts that wait. Only the flowers, the cat and the people have colour.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The trains near each other and the man lifts a hand to wave. The woman lays a finger to her lips. Both trains slow down to a walk. His raised hand stays in the air, quite still, until he is past her; then it goes back to the bar, and he bows his head to look at the cat. The cat turns one ear to him and sleeps on. When he is past, both speed up again, and the cat lays its tail over its nose. The flowers go by.

How the loop closes. In view, by driving. The front train with the gap behind it is 95 pixels long, the second one 106, and in one loop each moves on by exactly its own length. So the cat's cart leaves at the right, first of its train; roses and sunflowers follow, then an empty piece of floor; and at the left the same tug comes in with the same load, the cat on its first cart, its tail back in place, while the man comes in at the right and, meeting them, lifts his hand. The hall is so large that it is driven in rounds. The way back is not in the picture.

The face. The same trains, five rows lower. The clock and the date stand on the plain dark roof with the light text pair; no lamp hangs within 16 columns of the middle, and nothing changes at columns 10-54 above row 28. The art version shows the lamps to their vanishing point, faint beams, a gate that stands open on the night, and more of the reflection.

Facts, each from a page or document that was read. National Geographic on the largest Dutch flower hall: the flowers come in during the night and the sale begins at 6 in the morning on weekdays; electric scooters pull the trolleys. Floral Daily: electric tractors tow trolleys with buckets, up to 22,000 trolleys a day. FreightWaves: drivers of the carts work in the morning from 6. A thesis at TU Delft on the logistics of the hall: carts of one standard kind, with decks that can be set, are linked into trains of 20 at most, with the flowers in buckets. Horti-Innovations, trade page: a Danish trolley is 1350 by 565 mm and 1900 mm high, with loose shelves, two swivel wheels and two fixed ones. A Linde data sheet for a stand-on tow tractor: 1315 mm long, handle at 1170 to 1270 mm. Johnny's Selected Seeds: a flower bucket is 35 cm high. AIPH's FloraCulture: cut tulips are in season from September to May; sunflowers in spring come from Israel, Spain and Italy, and stand 60 to 80 cm tall. Bloomsbythebox: roses are graded with stems of 40, 50 and 60 cm. Wikipedia on the cat: about 46 cm from head to rump, a tail of 30 cm, 12 to 16 hours of sleep a day.

Sizes. In front 13 px make a metre, on the lane behind 8. A front cart: 19 px, 1.46 m over its posts, and 25 px high, 1.92 m. The front tug: 19 px, 1.46 m, its bar at 1.1 m. The woman: 21 px, 1.6 m. A bucket: 4 px, 0.31 m. The cart behind: 12 px, 1.5 m, and 15 px high, 1.9 m; the man: 16 px, 2 m, with the bigger head. The front train goes 1 px a pose while it is slow and 4 px at speed, which is about 0.25 and 1 m a second.

Where it departs from them. Heads are up to twice life, or no face could be read. The cat is 10 px, 0.77 m, more than half as large again as life, for the same reason. Two decks a cart instead of three or more, and three or six carts to a train instead of twenty. The flowers stand low in their buckets: a real stem of 50 cm would be 6 px above the rim. The sale and its clock are left out. No page with the length of a tulip's stem could be opened, so none is given. Whether a cat may sleep in such a hall, no source says.

Set here for the series: `hall`, `cart`, `deck`, `small_cart`, `mirrored`, `veiled`; the light pair on nl_coldhall.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'flower-auction'
FRAMES, SPEED = 48, 200
META = {"title": "Flowers before Dawn", "category": "creative",
        "description": "Before sunrise in a flower hall in the Netherlands: long trains of carts loaded with roses, tulips and sunflowers glide past each other under cold lamps. On one of them, between two buckets of tulips, a cat is asleep. The driver coming the other way starts to wave. A finger goes to the lips, everybody slows down, and all those flowers go by on tiptoe. "
                       "#flowers #cat #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'nl_hardstone': pk.make_ramp(['#222A3E', '#465068', '#727E8E', '#A4AEB0', '#D6D8CC', '#FAF6E6']),
    'nl_nightblue': pk.make_ramp(['#0A1028', '#162650', '#28467E', '#4C76AE', '#96B4D2', '#E6EEF0']),
    'nl_skindeep': pk.make_ramp(['#1C0E22', '#42222E', '#6E3E38', '#A0654E', '#D29C7A', '#F8DABC']),
    'nl_tulipred': pk.make_ramp(['#42081E', '#8E1228', '#D8242C', '#F85A44', '#FFA48C', '#FFE2D4']),
    'nl_tulipyellow': pk.make_ramp(['#4A3A12', '#947214', '#E0B41A', '#FFDC38', '#FFEE92', '#FFFBE0']),
    'nl_tulipleaf': pk.make_ramp(['#0C2632', '#1C4E48', '#3A7E5C', '#7AAE7E', '#BCD8A8', '#F0F6DA']),
    'nl_coldhall': pk.make_ramp(['#0E1626', '#22324A', '#445A72', '#7890A0', '#B8CACC', '#F2F8F2']),
    'nl_rosebloom': pk.make_ramp(['#3A0C2A', '#7C1C44', '#C23E62', '#EC7C8E', '#FCBABA', '#FFEEE6']),
    # ---- carried over through Mississippi's opener from earlier series, colours unchanged
    'nl_jacaranda': pk.make_ramp(['#2A1E5C', '#583C96', '#8C66C8', '#B694E2', '#DAC4F2', '#F8EEFC']),
    'nl_haywood': pk.make_ramp(['#241C2E', '#483A46', '#766260', '#A28C7C', '#CEB89A', '#F6E4C0']),
    'nl_varnish': pk.make_ramp(['#2E1626', '#6A3226', '#AE622C', '#DC9640', '#F6CC7C', '#FFF2CC']),
    'nl_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'nl_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'nl_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'nl_ginger': pk.make_ramp(['#3C1A24', '#7C3626', '#C2642C', '#E8924A', '#F8CA90', '#FFF0D8']),
})
# drawn in quarter steps
FINE = ()


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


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


# ---- the plan of each version: the vanishing point's row, the floor's row under the front train and under the second one
PLAN = {False: dict(h=20, near=62, far=45), True: dict(h=15, near=57, far=40)}
MID = 32                                                                      # the vanishing point's column
NEAR, FAR = 13.0, 8.0                                                         # pixels to the metre on the two lanes
EYE = 3.2                                                                     # metres


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


def along(a, b, r):
    """The pixels within r of the line from a to b."""
    ax, ay = a
    dx, dy = b[0] - ax, b[1] - ay
    t = np.clip(((XX + .5 - ax) * dx + (YY + .5 - ay) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
    return np.hypot(XX + .5 - ax - t * dx, YY + .5 - ay - t * dy) <= r


def elbow(a, b, bone, side=1):
    """The elbow of an arm of two equal bones between shoulder and hand; the build stops when the hand is out of reach."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    far = max(np.hypot(dx, dy), .1)
    assert far <= 2 * bone + .05, ('out of reach', a, b, round(float(far), 1))
    out = side * np.sqrt(max(bone ** 2 - far ** 2 / 4, 0)) / far
    return (a[0] + b[0]) / 2 - dy * out, (a[1] + b[1]) / 2 + dx * out


# ---- the hall
LAMPS = (-23, -14, -6, 6, 14, 23)                                             # the rows of lamps, metres from the middle


def hall(T, S, art):
    """A roof in the dark, rows of lamps running to one point, a pale floor with their soft reflections, and carts parked along both sides (into S)."""
    h = PLAN[art]['h']
    T.put(YY >= 0, 'nl_coldhall', 2.0)
    d = np.maximum(YY - h, .1)
    floor = YY > h + 1
    T.put(floor, 'nl_coldhall', whole(np.clip(2.6 + 2.5 * (d / 40) ** .6, 2.6, 5.2), 4))
    for a, b, top, foot, n in PARKED:                                         # carts parked along both walls, each between two posts, on its own wheels
        if a < 14 and not art:                                                # none beside the date
            continue
        for side in (-1, 1):
            u = np.floor(side * (XX + .5 - MID))                              # columns from the middle
            on, inner = (u >= a) & (u < b), (u > a) & (u < b)
            T.put(on & (YY > h + 1) & (YY < h + foot), 'nl_coldhall', 2.2)    # the wall behind it
            for y in range(top, foot):
                row = inner & (YY == h + y)
                if y - top in (2, 4) or y - top == 1 == foot - top - 1:
                    S.put(row, LEAF, 3.4)
                else:
                    S.put(row & ((y > top) | (np.mod(u - a, 3) != 1)), n[0], n[1] - (.4 if y == top else .8))
            S.put(on & (u == a) & (YY >= h + top) & (YY < h + foot), 'nl_coldhall', 5.0)
            T.put(on & (YY == h + foot), 'nl_coldhall', 2.4)                  # its shade on the floor, and in it two wheels
            T.put(((u == a + 1) | (u == b - 1)) & (YY == h + foot), 'nl_coldhall', .8)
    if art:                                                                   # faint beams across the roof, and at the far end a gate that stands open on the night
        for z in (9, 13, 20, 34):
            T.put(box(0, round(h - 300 / z / 4.6), 63, round(h - 300 / z / 4.6)), 'nl_coldhall', 2.5)
        T.put(box(MID - 5, h - 3, MID + 4, h + 1), 'nl_coldhall', 2.8)
        T.put(box(MID - 4, h - 2, MID + 3, h + 1), 'nl_nightblue', 2.6)
    for x in LAMPS:                                                           # a row of long lamps on a rail, drawn from the far end to the near one
        for z in np.arange(100.0, 4.0, -.25):
            s = 58 / z
            u, v = MID + x * s, h - 4.6 * s
            if not art and abs(u + .5 - MID) < 16:                            # none behind the clock and the date
                continue
            if art and np.round(v) > h - 5 and abs(x) < 10:                   # the inner rows end above the gate
                continue
            tone = min(8.6, 4.4 + 1.6 * s)                                    # the farther, the paler in the dark
            T.dot(np.floor(u), np.round(v), 'nl_coldhall', tone if np.mod(z, 4) < 2.4 else 2.0 + .2 * (tone - 2))


# ---- flowers. Light and shade within a deck stay close together, for all of it glides
ROSE, PINK, SUN, RED, VIOLET = ('nl_rosebloom', 4.0), ('nl_rosebloom', 5.0), ('nl_tulipyellow', 3.1), ('nl_tulipred', 4.8), ('nl_jacaranda', 4.0)
LEAF = 'nl_tulipleaf'
# the parked carts of one side: from and to which column from the middle, the rows of the top and the foot below the vanishing point, the flowers
PARKED = ((27, 33, 4, 9, SUN), (22, 27, 3, 8, RED), (18, 22, 3, 6, VIOLET), (14, 18, 2, 5, ROSE), (11, 14, 2, 4, SUN), (8, 11, 2, 4, RED))
ROSES = ['.Rr..Rr..Rr..Rr..',
         'RdrRRdrRRdrRRdrRR',
         'rrRrrrRrrrRrrrRrr',
         '.RdrgRdrgRdrgRdrg',
         'grrrgrrrgrrrgrrrg',
         'gGgggGgggGgggGggg']
TULIPS = ['T.t.....T.t.....T',
          'Ttt.T.t.Ttt.T.t.T',
          'ttt.Ttt.ttt.Ttt.t',
          '.G..ttt..G..ttt..',
          'gGgg.Ggg.Ggg.Gggg',
          'gGgggGgggGgggGggg']
SUNS = ['.YyY....g.....YyY',
        'YkkkygG.YyY.gYkkk',
        'yKkkYGgYkkkygyKkk',
        'YkkkygGyKkkYgYkkk',
        '.yYygGgYkkkygGyYy',
        'gGgggGgg.yYyggGgg']


def deck(T, x0, y, kind):
    """Three buckets on one deck and what stands in them; y: the deck's own row. Ten rows high, 17 columns wide."""
    rows, tones = LOAD[kind]
    leaf = 3.0                                                                # its step
    ink = {'g': (LEAF, leaf), 'G': (LEAF, leaf + .8), 'k': ('nl_varnish', 2.3), 'K': ('nl_varnish', 2.0)}
    T.put(box(x0, y - 10, x0 + 16, y - 5), LEAF, leaf)
    for i in range(17):
        n, s = tones[i // 6]
        T.sprite([r[i] for r in rows], x0 + i, y - 5, dict(ink, R=(n, s + .5), r=(n, s), d=(n, s - 1.0), T=(n, s + .5), t=(n, s - .2), Y=(n, s + .2), y=(n, s - .3)))
    T.put(box(x0, y - 4, x0 + 16, y - 1), 'nl_coldhall', 4.0)
    T.put(box(x0, y - 4, x0 + 16, y - 4), 'nl_coldhall', 4.6)
    for i in (5, 11):
        T.put(box(x0 + i, y - 4, x0 + i, y - 1), 'nl_coldhall', 3.5)


LOAD = dict(rose=(ROSES, (ROSE, PINK, ROSE)), violet=(TULIPS, (VIOLET, VIOLET, VIOLET)), sun=(SUNS, (SUN, SUN, SUN)), red=(TULIPS, (RED, RED, RED)))


# ---- the cat: a ball with its chin on its paws, the tail round it. f fur, F lit fur, s stripe, e ear, c a shut eye, w white, n nose, t and d tail
CAT = ['...e.....e',
       '.FFhe...eh',
       'FfshhHHHhh',
       'fsfhhhhhhh',
       'ffshcchcch',
       'fsfhhwnwhh',
       '.tTthwwwh.']
FUR = dict(f=('nl_ginger', 5.0), F=('nl_ginger', 5.8), s=('nl_ginger', 4.0), e=('nl_ginger', 5.0), h=('nl_ginger', 5.8), H=('nl_ginger', 6.6), c=('nl_ginger', 3.0),
           w=('nl_ginger', 8.2), n=('nl_ginger', 4.6), d=('nl_ginger', 4.3), t=('nl_ginger', 3.7), T=('nl_ginger', 5.4))


def cat(T, x0, foot, p):
    how = at_pose(SLEEP, p)
    rows = list(CAT)
    if how == 'ear':                                                          # one ear turns to the sound
        rows[0], rows[1] = '.........e', '.FFeh...eh'
    if how == 'tail':                                                         # the tail goes over the nose
        rows[5], rows[6] = 'fsfhddddww', '.ddddhhhh.'
    T.sprite(rows, x0, foot, FUR)
    if (p // 4) % 2:                                                          # it breathes: the back rises by one row
        T.put(box(x0 + 1, foot - 6, x0 + 2, foot - 6), *FUR['F'])


def side_bucket(T, x0, y, wide=4):
    """A narrow bucket of tulips beside the cat."""
    T.sprite(['T.t.', 'Ttt.', '.Ttt', '.ttt', 'gGtG', 'gGgG'] if wide == 4 else ['T.t', 'Ttt', 'ttt', '.G.', 'gGg', 'gGg'], x0, y - 5, dict(T=(VIOLET[0], VIOLET[1] + .7), t=VIOLET, g=(LEAF, 2.8), G=(LEAF, 3.8)))
    T.put(box(x0, y - 4, x0 + wide - 1, y - 1), 'nl_coldhall', 4.0)
    T.put(box(x0, y - 4, x0 + wide - 1, y - 4), 'nl_coldhall', 4.4)


def cart(T, x0, f, kind, p, sleeper=False):
    """A cart of the front train: two decks between thin posts, on four small wheels. x0: the left post, f: the row it stands on."""
    if x0 > 64 or x0 < -21:
        return
    for y in (f - 2, f - 13):
        if sleeper and y == f - 13:
            side_bucket(T, x0 + 1, y)
            side_bucket(T, x0 + 15, y, 3)
            cat(T, x0 + 5, y - 1, p)
        else:
            deck(T, x0 + 1, y, kind)
        T.put(box(x0, y, x0 + 18, y), 'nl_coldhall', 5.5)
    for x in (x0, x0 + 18):
        T.put(box(x, f - 24, x, f - 2), 'nl_coldhall', 5.5)
    for x in (x0 + 2, x0 + 15):
        T.put(box(x, f - 1, x + 1, f), 'nl_coldhall', 3.0)
    T.put(box(x0 + 19, f - 2, x0 + 20, f - 2), 'nl_coldhall', 4.4)            # the coupling


# the same flowers from farther away; they repeat every four columns, as far as the train moves at speed, so nothing in them flickers
AFAR = dict(rose=['rr..', 'Rrrr', 'rrdr', 'gGgg'], red=['r.r.', 'rRrg', 'rrrg', 'gGgg'], violet=['r.r.', 'rRrg', 'rrrg', 'gGgg'], sun=['.rr.', 'rkrr', 'rrrG', 'gGgg'])


def small_cart(T, x0, f, kind):
    """A cart of the train behind: two decks of flowers between two posts, on wheels."""
    (n, s), *_ = LOAD[kind][1]
    if x0 > 64 or x0 < -13:
        return
    tones = dict(R=(n, s + .5), r=(n, s), d=(n, s - .7), k=('nl_varnish', 2.6), g=(LEAF, 3.0), G=(LEAF, 3.8))
    for y in (f - 1, f - 8):
        T.sprite([(r * 3)[:10] for r in AFAR[kind]], x0 + 1, y - 3, tones)
        T.put(box(x0 + 1, y - 2, x0 + 10, y - 1), 'nl_coldhall', 3.8)
        T.put(box(x0, y, x0 + 11, y), 'nl_coldhall', 5.4)
    for x in (x0, x0 + 11):
        T.put(box(x, f - 14, x, f - 1), 'nl_coldhall', 5.4)
    T.put(box(x0 + 1, f, x0 + 2, f) | box(x0 + 9, f, x0 + 10, f) | box(x0 + 12, f - 1, x0 + 12, f - 1), 'nl_coldhall', 2.0)


# ---- the two drivers. Letters: h hair, H lit hair, s skin, n nose, m mouth, e eye
def ink(skin, hair, locks='nl_hair'):
    r, s = skin
    return dict(h=(locks, hair), H=(locks, hair + 1.3), s=(r, s), n=(r, s + .7), m=(r, s - .9), e=('nl_hair', 0))


HERS = ['...hhhh..',
        'hh.hhHHh.',
        'hhhhhhss.',
        'hhhhsses.',
        '...hssssn',
        '....smms.',
        '....ssss.']
HIS = ['..hhh.',
       '.hHHhh',
       '.hhsss',
       '.hsses',
       '.sssssn',
       '..smm.']
HIS_DOWN = ['..hhh..',
            '.hHHhh.',
            '.hhhsss',
            '.hhsses',
            '..ssssn',
            '...smm.']
SKIN = dict(she=('nl_skindeep', 5.0), he=('nl_skin', 5.2))
CLOTH = dict(she=('nl_hardstone', 4.8), he=('nl_denim', 4.0))
BONE = dict(she=4.3, he=3.1)
ARMS = {}                                                                     # the length of every arm drawn, from shoulder to hand


def arm(T, who, a, c, side, dim=0.0):
    """An arm of two bones of one length: a sleeve to the wrist and a hand of its own shape, wider than the wrist."""
    cloth, skin = CLOTH[who], SKIN[who]
    e = elbow(a, c, BONE[who], side)
    ARMS.setdefault(who, set()).add(round(float(np.hypot(e[0] - a[0], e[1] - a[1]) + np.hypot(c[0] - e[0], c[1] - e[1])), 1))
    near = max(np.hypot(c[0] - e[0], c[1] - e[1]), .1)
    w = .95 if who == 'she' else .7
    wrist = (c[0] - .8 * (c[0] - e[0]) / near, c[1] - .8 * (c[1] - e[1]) / near)
    on = along(a, e, w) | along(e, wrist, w - .1)
    edge = (shifted(on, 0, 1) | shifted(on, 1, 0) | shifted(on, -1, 0)) & ~on & T.isa(cloth[0]) & (dim == 0)
    T.lift(edge, -1.4)                                                        # the shade round a sleeve parts it from the body
    T.put(on, cloth[0], cloth[1] + .5 - dim)
    x, y = int(np.floor(c[0] - .5)), int(np.floor(c[1] - .5))
    T.put(box(x, y, x + 1, y + 1), skin[0], skin[1] + .4 - dim)
    return e


def she(T, X, f, p):
    """The driver of the front train, standing on her tug and going right; X: the tug's nose."""
    x, y = X - 14, f - 18                                                     # the body's middle column, the shoulders' row
    hand = at_pose(HUSH, p)
    # the tug: a low platform behind, the motor under a round hood in front, a bar on a post
    T.put(box(X - 18, f - 3, X, f - 1), 'nl_coldhall', 3.5)
    T.put(box(X - 18, f - 3, X - 9, f - 3), 'nl_coldhall', 4.0)
    T.put(box(X - 7, f - 9, X - 1, f - 2) | box(X - 8, f - 8, X, f - 2), 'nl_coldhall', 3.6)
    T.put(box(X - 7, f - 9, X - 1, f - 9), 'nl_coldhall', 5.6)
    T.put(box(X, f - 6, X, f - 5), 'nl_coldhall', 8.4)                        # its lamp
    for u in (X - 16, X - 5):
        T.put(box(u, f - 2, u + 2, f), 'nl_coldhall', 3.0)
    T.put(box(X - 20, f - 2, X - 19, f - 2), 'nl_coldhall', 4.4)
    # legs, far one first
    for u, dim in ((x, 1.0), (x - 2, 0)):
        T.put(box(u, y + 8, u + 1, f - 5), 'nl_denim', 3.4 - .6 * dim)
        T.put(box(u, f - 4, u + 2, f - 4), 'nl_haywood', 2.8 - .6 * dim)
    T.put(along((X - 6.5, f - 9), (X - 8.5, y + 5.5), .6), 'nl_coldhall', 1.6)
    bar = (X - 8.5, y + 4.8)
    arm(T, 'she', (x + 1.4, y + 1.8), (bar[0] + .6, bar[1]), 1, 1.6)
    on = box(x - 3, y, x + 2, y + 8) & ~(box(x - 3, y, x - 3, y) | box(x + 2, y, x + 2, y))
    T.put(on, *CLOTH['she'])
    T.lift(on & (YY == y), .4)
    T.lift(on & (XX == x - 3), -.8)
    T.sprite(HERS, x - 5, y - 1, ink(SKIN['she'], .6))
    if hand == 'hush':
        arm(T, 'she', (x - .4, y + 1.8), (x + 3.9, y + 1.4), 1)
        T.put(box(x + 3, y - 2, x + 3, y - 1), SKIN['she'][0], SKIN['she'][1] + 1.8)
    elif hand == 'half':
        arm(T, 'she', (x - .4, y + 1.8), (x + 5.4, y + 2.6), 1)
    else:
        arm(T, 'she', (x - .4, y + 1.8), bar, 1)


def he(T, X, f, p):
    """The driver of the second train, going left; X: the tug's nose."""
    lean = at_pose(LOOK, p)
    x, y = X + 7, f - 11
    hand = at_pose(WAVE, p)
    dx = -lean
    if hand != 'bar':                                                         # while one hand waves, the other holds on low, behind the hood
        arm(T, 'he', (x - .6 + dx, y + 1.4), (X + 3.4, f - 4.4), -1, 1.0)
    T.put(box(X, f - 2, X + 11, f - 1), 'nl_coldhall', 3.2)
    T.put(box(X, f - 5, X + 4, f - 2) | box(X + 1, f - 6, X + 4, f - 6), 'nl_coldhall', 3.4)
    T.put(box(X + 1, f - 6, X + 4, f - 6), 'nl_coldhall', 6.2)
    T.put(box(X, f - 3, X, f - 3), 'nl_coldhall', 6.6)
    T.put(box(X + 1, f - 1, X + 2, f) | box(X + 9, f - 1, X + 10, f) | box(X + 12, f - 1, X + 12, f - 1), 'nl_coldhall', 2.6)
    for u, dim in ((x - 1, .6), (x + 1, 0)):                                  # trousers and shoes
        T.put(box(u, y + 4, u + 1, f - 4), 'nl_coldhall', 2.3 - 2 * dim)
        T.put(box(u - 1 + (u > x), f - 3, u + 1, f - 3), 'nl_coldhall', .8)
    T.put(along((X + 4.5, f - 6), (X + 3.5, y + 4.6), .5), 'nl_coldhall', 1.4)
    bar = (X + 3.4, y + 4.4)
    if hand == 'bar':
        arm(T, 'he', (x - .6 + dx, y + 1.4), bar, -1, 1.0)
    T.put(box(x - 1, y, x + 2, y + 4), *CLOTH['he'])
    if lean:
        T.put(box(x - 2, y, x + 1, y + 2), *CLOTH['he'])
    T.lift(box(x - 2, y, x + 2, y) & T.isa('nl_denim'), 1.0)
    face = HIS_DOWN if lean else HIS
    T.sprite([r.ljust(7, '.') for r in face], x - 4 + 1 + dx, y - 1, ink(SKIN['he'], 5.6), True)
    if hand in ('up', 'out'):
        arm(T, 'he', (x - .4 + dx, y + 1.4), (x - 5.9, y - .8) if hand == 'out' else (x - 5.3, y - 1.8), -1)
    else:
        arm(T, 'he', (x + .6 + dx, y + 1.4), bar, -1)


# ---- how far each train has come, pose by pose. One loop is one whole train and the gap behind it, so what follows is what was there before
ROUND, BACK = 95, 106
STEP_A = [1] * 11 + [4] * 21
STEP_B = [2] * 11 + [4] * 21
assert sum(STEP_A) == ROUND and sum(STEP_B) == BACK

# the tale, by pose
WAVE = {0: 'up', 1: 'out', 2: 'up', 8: 'bar', 30: 'up', 31: 'out'}
HUSH = {0: 'bar', 1: 'half', 2: 'hush', 7: 'half', 8: 'bar'}
LOOK = {0: 0, 8: 1, 14: 0}
SLEEP = {0: 'curled', 8: 'ear', 11: 'curled', 13: 'tail', 25: 'curled'}


def spots(first, step, period, p):
    """Every column at which a thing of the pattern stands at pose p."""
    x = first + int(sum(step[:p]))
    return [x + k * period for k in (-2, -1, 0, 1, 2)]


def veiled(im, T, haze, step):
    """Lay a painting over im with a share of the hall's own grey over it, for what is far away."""
    out = im.copy()
    T.lay(out)
    on = T.step >= 0
    im[on] = out[on] * (1 - haze) + colours('nl_coldhall', np.full((N, N), step))[on] * haze


def mirrored(im, on, f, strength):
    """The polished floor gives back what stands on row f, softly, and less with every row."""
    for y in range(f + 1, N):
        up = 2 * f + 1 - y
        a = strength * (1 - (y - f - 1) / 9)
        if a <= 0:
            break
        im[y] = np.where(on[up][:, None], im[y] * (1 - a) + im[up] * a, im[y])


def scene(p, art):
    p %= BEATS
    P = PLAN[art]
    im = np.zeros((N, N, 3))
    T, S, B, D, A = (Tones() for _ in range(5))
    hall(T, S, art)
    T.lay(im)
    veiled(im, S, .4, 3.0)
    f = P['far']
    for X in spots(43, [-s for s in STEP_B], BACK, p):
        for i, k in enumerate(('red', 'sun', 'rose', 'violet', 'sun', 'red')):
            small_cart(B, X + 13 + 13 * i, f, k)
        if -14 < X < 66:
            he(D, X, f, p)
    veiled(im, B, .28, 4.6)
    D.lay(im)
    mirrored(im, (B.step >= 0) | (D.step >= 0), f, .3)
    for X in spots(44, STEP_A, ROUND, p):
        f = P['near']
        for i, k in enumerate(('violet', 'rose', 'sun')):
            cart(A, X - 39 - 21 * i, f, k, p, i == 0)
        if -1 < X < 86:
            she(A, X, f, p)
    A.lay(im)
    mirrored(im, A.step >= 0, f, .34)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'flowers before dawn')


if __name__ == '__main__':
    walls = {'roof': [(0, pk.shade('nl_coldhall', 2.2)), (28, pk.shade('nl_coldhall', 2.2))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=walls)
    pk.finish(problems, code)
