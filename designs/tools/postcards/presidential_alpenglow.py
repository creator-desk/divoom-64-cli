"""presidential-alpenglow: somebody in a farmyard forgets an armful of firewood while the last sun climbs the snowy Presidential Range; New Hampshire, held for 2028, on a 64x64 LED panel.

The picture. We stand in a farmyard north-west of the range at the end of a December day and look south-east. The valley lies in blue shade: a dark floor of spruce, a small barn, the near end of a red farmhouse whose windows are dark and whose chimney does not smoke. Behind it stand five summits from left to right, Madison, Adams, Jefferson, Washington and the small shoulder
of Monroe behind the roof. The low sun stands to the right and a little behind us, so it lights the right-hand faces, and the gullies stay blue.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). Somebody picks three logs out of the snow and turns towards the cold house without a look at the mountains. One log slips off. They look back for it, bend, look up, and stop: the light has begun to climb the range. The logs slide out of their arms one by one, and the arms go on holding nothing. A lantern
passes the window, the door opens, and a second person leans out with it to call. Then this one looks the same way and lets the lantern sink. Both stand there until the pink has climbed off the last summit. The lantern goes in again and passes the window, and the first one finds three logs at their feet.

How the loop closes. Every log lands in the place it was picked up from, so the armful is loaded and lost in view, and the wood never gets in. The house has one light, the lantern: the window and the door are lit only while it is there. The glow returns because the sun sinks past level strips of cloud on the western horizon behind us, and each gap between them gives one
glow; the loop shows one gap. When the sun comes out under the edge of a cloud, the low slopes see it first, and when it goes behind the next edge or the horizon they lose it first: so the light climbs from the foot as it comes, and the shadow climbs after it. Nothing runs backwards.

The face. The range is lower and lies below row 28; the people and the house are the same, and the roof hides Monroe. The clock and date stand on still blue sky with the light text pair, and nothing changes at x 10-54 above row 28.

Facts, from written sources (Wikipedia on the Presidential Range, Mount Adams, the town of Jefferson, alpenglow and the Belt of Venus; SummitPost and the state's tourism pages on the range). Washington is 1,917 m high, Adams 1,766, Jefferson 1,741; the town of Jefferson lies at 344 m, and it and the main road through Randolph have the whole range in view. From
their coordinates the summits stand in this order from left to right as seen from the town, within about 27 degrees, and Adams, 16 km off, looks a little higher than Washington, 19 km off. The late December sun sets in the south-west, to the right of that view and a little behind it. After sunset the shadow of the Earth rises in the east.

Sizes. The people are 19 and 18 rows tall with hat or hair, about 10 px to the metre; the door is 19 rows, a log 6 px. Adams stands about 1,420 m above the valley and comes to 27 rows in the art and 14 on the face.

Where it departs from them. At this width the range would be about 10 rows high in the art and 8 on the face: it is drawn 2.7 and 1.7 times too high, and more jagged than it is. The real slopes are wooded far higher than the lowest third shown here. Strictly the last direct sun, which this is, comes just before alpenglow proper, the softer light after sunset. The light takes
minutes, not seconds. The farm is invented.

Set here: `mountains` (a range as brightness, lit faces, gullies and rock, so that light can climb it by height), `glow`, `doorlight`, and the people `HEAD_A`, `BODY_A`, `HEAD_B` and `BODY_B`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'presidential-alpenglow'
FRAMES, SPEED = 48, 200
META = {"title": "Alpenglow", "category": "nature",
        "description": "Alpenglow climbs the snowy Presidential Range in New Hampshire, and somebody with an armful of firewood forgets to hold on to it. "
                       "#newhampshire #winter #pixelart"}
# the series' text pair for dusk skies: clock, date
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
    'nh_granite': pk.make_ramp(['#1C2034', '#393D50', '#5E606C', '#888788', '#B8B0A6', '#E6DCCA']),
    'nh_spruce': pk.make_ramp(['#08121E', '#10262E', '#1E3E42', '#3E6264', '#809CA6', '#DAE4EA']),
    'nh_alpen': pk.make_ramp(['#2A386C', '#4C5A94', '#8874AA', '#D28CA2', '#F6B29C', '#FFDEC2']),
    'nh_bluehour': pk.make_ramp(['#0E1C4E', '#1C3678', '#325E9E', '#6490B4', '#AEC0B8', '#F6DCA8']),
    'nh_snowshade': pk.make_ramp(['#26345A', '#42557E', '#6A7BA2', '#979FBE', '#C6BECE', '#F0DCDA']),
    'nh_lampsnow': pk.make_ramp(['#2C2C58', '#5A4A70', '#9A6E6C', '#DA9C66', '#F8CE8A', '#FFF2CC']),
    'nh_hillside': pk.make_ramp(['#1E2040', '#34355A', '#524E70', '#7A7086', '#AA9C9E', '#E0D2C2']),
    'nh_ledge': pk.make_ramp(['#20243C', '#3E4258', '#646674', '#8E8C8C', '#BCB6A6', '#ECE4CC']),
    'nh_brickshade': pk.make_ramp(['#181630', '#342442', '#5A3850', '#865866', '#B48C8C', '#E4CCC0']),
    'nh_shutter_green': pk.make_ramp(['#0A1C26', '#143830', '#245A44', '#4C8464', '#94B490', '#DEE8CC']),
    'nh_shutter_black': pk.make_ramp(['#0A0C1A', '#1A1C2C', '#303442', '#545A66', '#8C9094', '#D0D0C8']),
    'nh_trim': pk.make_ramp(['#444A6E', '#7C82A0', '#B0B2BE', '#D8D4CC', '#F2EAD8', '#FFFAEC']),
    'nh_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'nh_timber': pk.make_ramp(['#1A1426', '#3A2A32', '#66483C', '#967050', '#C8A074', '#F0D6A8']),
    'nh_window': pk.make_ramp(['#3A1C38', '#74383A', '#BE6C36', '#EEA648', '#FFD47E', '#FFF4D2']),
    'nh_lamp': pk.make_ramp(['#44243C', '#8C4838', '#D48436', '#F8BA54', '#FFE092', '#FFF9DE']),
    'nh_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
    'nh_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'nh_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'nh_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'nh_wool': pk.make_ramp(['#2E2A3E', '#5A5058', '#8E7E74', '#BEAC94', '#E4D6BC', '#FCF6E4']),
    'nh_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'nh_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'nh_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'nh_cloth_rust': pk.make_ramp(['#30162E', '#6A2C32', '#A84E32', '#D67C48', '#F4B07C', '#FFE2BE']),
})
FINE = ('nh_alpen', 'nh_bluehour', 'nh_snowshade', 'nh_lampsnow')   # quarter steps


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


def sky_steps(stops, rows):
    """The sky's step at each row, from (row, step) stops."""
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])


# ---- the two people, drawn looking left, towards the range

# Letters: o bobble; H h hat; v its band; n hair; s skin, l its lit front, t the nose, e eye, m mouth; G g coat in light and shade, d its folds, a A sleeve; w cuff; y mitten; P p trousers; b boots; C c curls; J j jumper, i its sleeve; k hand; T q the lower clothes
HEAD_A = {
    'level': (0, '''
....oo...
....oo...
..HHHHh..
.HHHHHhh.
.vvvvvvv.
.lsssnnn.
.lesssnn.
tlssssnnn
.msssnnn.
..lss.nn.'''),
    'up': (0, '''
.......oo
.......oo
....HHHh.
..vvHHHhh
.lsvvvHhh
.lessvvvn
tlsssssnn
.mssssnnn
.llsssnn.
...sssnn.'''),
    'smile': (0, '''
.......oo
.......oo
....HHHh.
..vvHHHhh
.lsvvvHhh
.lessvvvn
tlsssssnn
.mmsssnnn
.llsssnn.
...sssnn.'''),
    'down': (1, '''
....oo...
....oo...
..HHHHh..
.HHHHHhh.
.vvvvvvv.
.vssssnnn
.lssssnnn
.lessssnn
tlssssnn.
..mssnnn.'''),
}
# bodies, their neck on column 4 of the head above
BODY_A = {
    'cradle': '''
.....GGGGg...
....GGGGGgg..
....GGaaGgg..
yy.aGaaaGgg..
yywaaaaaGgg..
.ywaaaaaGgg..
....ddddGgg..
....GGGGggg..
.....PPpPP...
.....PP.pP...
....bbb.bbb..''',
    # both forearms level in front, as if something lay on them
    'hold': '''
.....GGGGg...
....GGGGGgg..
....GGaaGgg..
....GGaaGgg..
....GaaaGgg..
....aaaaGgg..
yywaaaaadgg..
yywaaaadggg..
.....PPpPP...
.....PP.pP...
....bbb.bbb..''',
    'step': '''
.....GGGGg...
....GGGGGgg..
....GGaaGgg..
....GGaaGgg..
....GaaaGgg..
....aaaaGgg..
yywaaaaadgg..
yywaaaadggg..
....PPPPPpp..
...PPP...pp..
..bbb....bbb.''',
    # down on one knee, one arm to the ground, the other in front of the chest
    'reach': '''
......GGGGg..
.....GGGGGgg.
....aaaGGGgg.
...aaaaGGGgg.
..aaa.dGGGgg.
.www..PPPPPPp
.yyy.PPPPPPPp
.yy..PPPpppPbb''',
    'gather': '''
......GGGGg..
.....GGGGGgg.
.....GaaGGgg.
....aaaaGGgg.
...aaaaaGGgg.
.yywaaadGGgPp
.yyw.PPPPPPPp
....bbb.pppPbb''',
}
HEAD_B = {
    'level': (0, '''
..CCCC...
.cCCCCCc.
.lsssCCCC
.lssssCCc
.lessscCc
tlsssssc.
.mssssc..
..lsss...'''),
    'call': (0, '''
..CCCC...
.cCCCCCc.
.lsssCCCC
.lssssCCc
.lessscCc
tlsssssc.
.mmsssc..
..msss...
..lss....'''),
    'up': (0, '''
....CCCc.
..cCCCCCc
.lssssCCC
.lesssCCc
tlsssscCc
.msssssc.
.lsssss..
...sss...'''),
    'smile': (0, '''
....CCCc.
..cCCCCCc
.lssssCCC
.lesssCCc
tlsssscCc
.mmssssc.
.lsssss..
...sss...'''),
}
BODY_B = {
    # the arm out in front, a hand that beckons
    'call': '''
...JJJJj..
kk.JJJJJj.
kkiiiiJJj.
...iiiJJj.
...JJJJJj.
...JJJJJj.
...JjJJjj.
...TTTTq..
...TTqTT..
...TT.TT..
..bbb.bbb.''',
    'gaze': '''
...JJJJj..
..JJJJJJj.
..JiiJJJj.
..JiiJJJj.
..JiiJJJj.
..iiiJJJj.
..kkjJJjj.
...TTTTq..
...TTqTT..
...TT.TT..
..bbb.bbb.''',
}
# one length of firewood seen a little from the side: E e its pale round end, B b bark
LOG = '''
EEBBBB
Eebbbb'''
LAMP = '''
.x.
xxx
zZz
zZz
xxx'''


# ---- the plan of each version

# base: the row on which the range meets the woods; high: rows from there to the highest summit; wide: how far the range is spread; field: the row where the snow of the yard begins; feet: the row of the boots; sky: (row, step) on nh_bluehour
PLAN = {
    True: dict(base=41, high=27.0, wide=1.0, field=44, feet=61, house=46, sky=[(0, 0.8), (14, 2.2), (28, 4.0), (40, 5.0)]),
    False: dict(base=43, high=13.6, wide=0.80, field=46, feet=62, house=47, sky=[(0, 1.2), (16, 2.4), (27, 3.4), (40, 4.8)]),
}
A_AT, B_AT = 27, 48

# ---- the story, pose by pose, from the first log picked up
# head and body of the one with the wood, looking left (-1) or right (1), columns towards the house, logs in the arms
WHAT = ([('down', 'reach', -1, 0, 0), ('down', 'gather', -1, 0, 1), ('down', 'reach', -1, 0, 1), ('down', 'gather', -1, 0, 2), ('down', 'reach', -1, 0, 2), ('level', 'gather', -1, 0, 3), ('level', 'hold', -1, 0, 3)]
        + [('level', 'hold', 1, 1, 2), ('level', 'step', 1, 3, 2), ('back', 'hold', 1, 3, 2), ('down', 'hold', -1, 0, 2), ('up', 'reach', -1, 0, 2), ('up', 'gather', -1, 0, 2)]
        + [('up', 'hold', -1, 0, 2)] * 2 + [('up', 'cradle', -1, 0, 1)] * 3 + [('up', 'cradle', -1, 0, 0)] * 3 + [('smile', 'cradle', -1, 0, 0)] * 5
        + [('down', 'cradle', -1, 0, 0)] * 2 + [('level', 'cradle', -1, 0, 0), ('down', 'hold', -1, 0, 0), ('down', 'gather', -1, 0, 0), ('down', 'reach', -1, 0, 0)])
FALLS = {7: (-11, -6), 15: (-9, -3), 18: (-11, -3)}      # the poses in which a log is in the air, and where: columns from the bearer's middle, rows from the boots
FIRST = 20                                             # the pose the loop opens with
assert len(WHAT) == BEATS, len(WHAT)
# the lantern: how light the window is, how far the door stands open (columns), and the one who carries it
WINDOW = {12: 0.4, 13: 0.9, 14: 0.7, 15: 0.35, 28: 0.4, 29: 0.9, 30: 0.6, 31: 0.2}
DOOR = {14: 3, 15: 6, 27: 6, 28: 3}
WHO_B = {16: ('level', 'call'), 17: ('call', 'call'), 18: ('call', 'call'), 19: ('up', 'gaze')} | {s: ('up', 'gaze') for s in range(20, 22)} | {s: ('smile', 'gaze') for s in range(22, 25)} | {25: ('level', 'gaze'), 26: ('level', 'in')}


def glow(s, z):
    """How much of the last sun falls on a face of snow at height z (0 foot, 1 highest summit) in pose s: it climbs from the foot as it comes, and the shadow climbs from the foot after it."""
    come, go = -0.12 + 0.128 * (s - 8), -0.14 + 0.155 * (s - 20)
    if s < 8:
        return 0 * z
    return np.round(ease((come - z) / 0.22 + 0.5) * (1 - ease((go - z) / 0.22 + 0.5)) * 4) / 4


# ---- the range

# the skyline: column, height (1: the highest)
SKYLINE = [(-6, 0.42), (-2, 0.54), (2, 0.68), (4.5, 0.745), (6, 0.74), (8, 0.68), (10, 0.625), (12, 0.68), (14, 0.80), (16, 0.93), (17.5, 1.0), (18.5, 0.99), (20, 0.93), (22, 0.89), (24, 0.79), (25.5, 0.75), (27, 0.80), (29, 0.89), (30.5, 0.925),
           (33, 0.92), (35, 0.90), (37, 0.81), (39, 0.73), (40.5, 0.72), (42, 0.76), (44, 0.83), (46, 0.865), (48, 0.86), (50, 0.80), (52, 0.70), (54, 0.63), (55.5, 0.62), (57, 0.66), (58.5, 0.655), (60, 0.60), (64, 0.52), (70, 0.44), (84, 0.34)]
# the ridges that come down towards us from the summits: column at the crest, column at the foot, the share of the ground up to the next one that faces the sun
SPURS = [(-9, -16, 0.5), (5, 0, 0.62), (17.5, 11, 0.74), (29.5, 31, 0.70), (45.5, 45, 0.66), (57.5, 66, 0.7), (80, 84, 0.5)]
# gullies in the faces that see the sun (blue), and ribs in the shade that still catch it: column and height of the upper end, of the lower end, width there
GULLIES = [(21.8, 0.80, 25.6, 0.20, 6.4), (17.2, 0.46, 15.6, 0.20, 2.4), (35.4, 0.97, 39.0, 0.20, 2.8), (31.0, 0.60, 34.4, 0.20, 3.0), (47.0, 0.60, 50.6, 0.26, 3.0), (6.6, 0.50, 4.0, 0.18, 2.2)]
RIBS = [(14.4, 0.72, 7.4, 0.34, 1.7), (41.8, 0.62, 40.2, 0.30, 1.8), (25.0, 0.56, 24.6, 0.28, 1.5)]


def mountains(art):
    """The range as three maps: where it stands, height above the foot, and brightness (0 a gully's blue to 10 a crest that faces the sun), with the pixels that face the sun and the bare rock."""
    P = PLAN[art]
    x = (XX + 0.5) / P['wide']
    top = np.interp(x, [a for a, _ in SKYLINE], [b for _, b in SKYLINE])
    top = P['base'] - P['high'] * (top + (0.045 if art else 0.02) * (vn(XX / 1.6, 0 * XX, 1.0, 3) - 0.5))
    on = (YY + 0.5 >= top) & (YY < P['base'] + 2)
    z = (P['base'] - YY - 0.5) / P['high']
    d = (YY + 0.5 - top) / P['high']
    left, right, share = np.full((N, N), -99.0), np.full((N, N), 199.0), np.zeros((N, N))
    for i, (a, b, part) in enumerate(SPURS):
        c = a + (b - a) * np.clip(1 - z, 0, 1) + 2.6 * (vn(z * 5.5, 0 * XX, 1.0, 20 + i) - 0.5) * np.clip(d * 5, 0, 1)
        new = (c <= x) & (c > left)
        left, share = np.where(new, c, left), np.where(new, part, share)
        right = np.where((c > x) & (c < right), c, right)
    f = (x - left) / np.maximum(right - left, 0.1)
    lit = f < share + 0.10 * (vn(x / 3.0, z * 7.0, 1.0, 31) - 0.5)
    near_ = np.where(lit, f / 0.7, 0)
    for turn, cuts in ((False, GULLIES), (True, RIBS)):
        for i, (xa, za, xb, zb, w) in enumerate(cuts):
            t = np.clip((za - z) / (za - zb), 0, 1.6)
            c = xa + (xb - xa) * t + 1.8 * (vn(z * 6.0, 0 * XX, 1.0, 80 + i) - 0.5) * np.clip(2 * t, 0, 1)
            m = (z < za) & (np.abs(x - c) < 0.35 + 0.5 * w * np.clip(t, 0, 1))
            near_ = np.where(m, 0.3, near_)
            lit = np.where(m, turn, lit)
    h = np.where(lit, 8.8 - 1.6 * near_ - 4.2 * d, 2.8 - 2.0 * np.clip((0.95 - f) / 0.3, 0, 1) + 0.4 * d)
    fall = vn((x - (f - 0.3) * 5 * d) / 1.3, z * 5.0, 1.0, 47)                                      # streaks that run down the fall line
    h = h + np.where(lit, 1.5 * (fall - 0.5), 1.2 * (fall - 0.5))
    rock = ~lit & (right - x < 2.0) & (d > 0.05) & (z > 0.32) & (vn(z * 9.0, 0 * XX + np.round(right / 9), 1.0, 48) + 0.8 * (vn(XX / 1.2, YY / 1.7, 1.0, 49) - 0.5) > 0.56)      # bare rock where the wind keeps a crest clear, on its shaded side
    return on, z, h, lit, rock


_RANGE = {}


def range_(im, art, s):
    if art not in _RANGE:
        _RANGE[art] = mountains(art)
    on, z, h, lit, rock = _RANGE[art]
    g = glow(s, z)[..., None]
    woods = np.clip((0.30 - z + 0.10 * (vn(XX / 2.0, YY / 1.5, 1.0, 9) - 0.5)) / 0.12, 0, 1)
    dusk = colours('nh_snowshade', whole(np.where(lit, 0.9 + 0.36 * h, 0.5 + 0.40 * h), 4))
    rose = colours('nh_alpen', whole(np.where(lit, 1.2 + 0.92 * h, 0.6 + 0.55 * h), 4))
    dark = colours('nh_granite', np.where(lit, 2.0, 0.8)), colours('nh_granite', np.where(lit, 3.0, 1.2)) * [1.12, 0.92, 1.02]
    a, b = np.where(rock[..., None], dark[0], dusk), np.where(rock[..., None], dark[1], rose)
    out = a * (1 - g) + b * g
    t = 0.72 * np.round(woods * 3)[..., None] / 3
    out = out * (1 - t) + t * (colours('nh_hillside', whole(1.4 + 0.16 * h, 2)) * (1 - 0.25 * g) + 0.25 * g * colours('nh_alpen', np.full((N, N), 4.6)))
    im[on] = out[on]


# ---- the valley, the yard, the buildings

def valley(T, art):
    """The dark floor of the valley: two rows of far spruces with unlike tops."""
    P = PLAN[art]
    b = P['field']
    for i, (tone, high) in enumerate(((2.6, 6.0 if art else 4.4), (1.4, 3.6 if art else 2.6))):
        tops = high * (0.55 + 0.45 * vn(XX / 7.0, 0 * XX, 1.0, 60 + i)) + 2.2 * (vn(XX / 1.25, 0 * XX, 1.0, 70 + i) - 0.4)
        T.put((YY >= np.round(b - tops)) & (YY <= b + 1), 'nh_spruce', tone)


def yard(T, art):
    """Snow in shade: a broad smooth field with two long soft swells and the trodden path from the heap to the door."""
    P = PLAN[art]
    b, f = P['field'], P['feet']
    edge = b + 1.2 * np.sin(XX / 11.0 + 0.6)
    u = (YY - edge) / (64 - b)
    h = 4.9 - 1.1 * u + 0.7 * (vn(XX / 17.0, YY / 7.0, 1.0, 17) - 0.5)
    for x0, y0, x1, fall, wide in ((-8, 4.0, 40, 0.07, 3.0), (10, 9.0, 70, -0.05, 3.0)):
        k = (YY - b - y0 - fall * (XX - x0) - 0.8 * np.sin(XX / 9.0 + y0)) / wide
        ends = ease((XX - x0) / 12.0) * ease((x1 - XX) / 14.0)
        h = h + ends * np.where((k >= 0) & (k < 1), -0.9 * (1 - k), 0)
    T.put(YY >= edge, 'nh_snowshade', whole(h, 4))
    path = (YY >= f - 1) & (YY <= f + 1) & (XX > A_AT - 4) & (XX < P['house'] + 2)
    T.lift(path & (vn(XX / 2.0, YY / 1.0, 1.0, 19) > 0.4), -0.8)


def barn(T, art):
    """A small grey barn across the field: a long snowy roof, boards, one dark door off its middle."""
    b = PLAN[art]['field'] + 3
    T.put(box(3, b - 5, 13, b), 'nh_timber', 2.6)
    for x in (5, 8, 11):
        T.put(box(x, b - 5, x, b), 'nh_timber', 2.0)
    T.put(box(6, b - 3, 8, b), 'nh_timber', 0.6)
    for q in range(4):
        T.put(box(2 + (q + 1) // 2, b - 6 - q, 14 - (q + 1) // 2, b - 6 - q), 'nh_snowshade', 4.0 + 0.4 * q)
    T.put(box(3, b - 5, 13, b - 5), 'nh_timber', 1.0)


def house(T, art, s):
    """The near end of the farmhouse: red clapboard, a deep snowy roof, a chimney without smoke, a door and one low window of unlike size."""
    P = PLAN[art]
    x0, f = P['house'], P['feet'] - 1
    eave = f - 22
    T.put(box(x0, eave, 63, f), 'nh_brickshade', 3.6)
    for y in range(eave + 1, f, 3):
        T.put(box(x0, y, 63, y), 'nh_brickshade', 3.0)
    T.put(box(x0, eave, x0, f), 'nh_trim', 1.6)
    T.put(box(x0 - 1, f, 63, f + 1), 'nh_ledge', 2.6)
    deep = 9
    for q in range(deep):
        T.put(box(x0 - 2 + q // 2, eave - q, 63, eave - q), 'nh_snowshade', whole(4.4 + 0.10 * q - 0.7 * (q == 0), 4))
    T.put(box(x0 - 2, eave + 1, 63, eave + 1), 'nh_timber', 1.0)
    T.put(box(57, eave - deep - 4, 60, eave - deep + 1), 'nh_brickshade', 3.4)
    T.put(box(57, eave - deep - 5, 60, eave - deep - 5), 'nh_snowshade', 4.8)
    # the door
    d0, d1, top = x0 + 2, x0 + 10, f - 18
    T.put(box(d0 - 1, top - 1, d1 + 1, f), 'nh_trim', 1.4)
    T.put(box(d0, top, d1, f), 'nh_shutter_green', 2.6)
    T.put(box(d0 + 1, top + 2, d1 - 1, top + 7), 'nh_shutter_green', 1.6)
    T.dot(d0 + 1, f - 8, 'nh_steel', 5.0)
    gap = DOOR.get(s, 9 if s in WHO_B else 0)
    if gap:
        T.put(box(d0, top, d0 + gap - 1, f), 'nh_window', whole((5.4 if s in WHO_B else 4.4) - 1.6 * ((XX - d0 - 3) / 8.0) ** 2 - 0.05 * (YY - top), 2))
    # the window
    w = WINDOW.get(s, 0.12 if s in WHO_B else 0.0)
    T.put(box(60, f - 14, 63, f - 6), 'nh_trim', 1.6)
    T.put(box(61, f - 13, 63, f - 7), 'nh_window', whole(0.3 + 5.4 * w, 2))
    T.put(box(61, f - 10, 63, f - 10), 'nh_trim', 1.0 + 1.0 * w)


def near(T, art):
    """The old spruce beside us at the left edge, half of it in the picture: heavy boughs that droop, each with a cushion of snow on its back and dark needles under it."""
    f = PLAN[art]['feet']
    top = f - (43 if art else 27)
    rnd = np.random.RandomState(5)
    x = -1
    T.put((YY >= top) & (YY <= f + 1) & (XX <= x + 1 + 0.07 * (YY - top)), 'nh_spruce', 1.2)
    y = top + 1.0
    while y < f - 1:
        reach = 1.6 + (0.20 if art else 0.27) * (y - top) * rnd.uniform(0.85, 1.12)
        deep = 1.8 + 0.05 * (y - top)
        d = XX - x
        back = y + 0.30 * d + 0.03 * d ** 2
        on = (d >= 0) & (d <= reach)
        hang = back + deep * (1.2 - 0.6 * d / reach) + 0.8 * (_hash(XX, 0 * YY + round(y), 7) - 0.3)
        T.put(on & (YY >= np.round(back)) & (YY <= hang), 'nh_spruce', whole(2.8 - 0.3 * (YY - back), 2))
        if reach > 3:
            T.put(on & (d >= 0.3 * reach) & (d <= reach - 1) & (YY >= np.round(back) - 1) & (YY <= np.round(back)), 'nh_snowshade', whole(4.2 - 1.2 * (YY >= np.round(back)), 2))
        y += deep + 1.5


_STILL = {}


def still(art):
    if art not in _STILL:
        T = Tones()
        valley(T, art)
        yard(T, art)
        barn(T, art)
        _STILL[art] = T
    return _STILL[art]


# ---- the people

INK = {
    'A': dict(o=('nh_wool', 8.0), H=('nh_cloth_rust', 6.4), h=('nh_cloth_rust', 5.0), v=('nh_wool', 7.0), n=('nh_hair', 3.4), s=('nh_skin', 7.2), l=('nh_skin', 8.0), t=('nh_skin', 8.4), e=('nh_hair', 0.0), m=('nh_skin', 4.6),
              G=('nh_cloth_green', 5.0), g=('nh_cloth_green', 3.6), d=('nh_cloth_green', 2.4), a=('nh_cloth_green', 5.8), w=('nh_wool', 7.0), y=('nh_paint_yellow', 5.4), P=('nh_denim', 2.8), p=('nh_denim', 1.8), b=('nh_shutter_black', 1.4)),
    'B': dict(C=('nh_steel', 8.2), c=('nh_steel', 7.0), s=('nh_skin', 3.4), l=('nh_skin', 4.0), t=('nh_skin', 3.6), e=('nh_hair', 0.0), m=('nh_skin', 1.6), J=('nh_cloth_teal', 4.4), j=('nh_cloth_teal', 3.0), i=('nh_cloth_teal', 5.2), k=('nh_skin', 4.0),
              T=('nh_cloth_plum', 2.6), q=('nh_cloth_plum', 1.6), b=('nh_shutter_black', 1.4)),
    'log': dict(E=('nh_wool', 7.4), e=('nh_wool', 5.6), B=('nh_timber', 5.4), b=('nh_timber', 3.6)),
    'lamp': dict(x=('nh_shutter_black', 2.0), z=('nh_lamp', 7.0), Z=('nh_lamp', 9.6)),
}
HEAP = ((-14, 1), (-7, 0), (-11, -1))                    # where each log lies: columns from the bearer's middle, rows from the boots' row


def put(T, text, x, foot, ink, flip=False):
    return T.sprite(text.strip('\n').split('\n'), x, foot, ink, flip)


def bearer(T, s, foot):
    head, body, way, dx, logs = WHAT[s]
    x, flip = A_AT + dx, way > 0
    low = body in ('reach', 'gather')
    rows = BODY_A[body].strip('\n').split('\n')
    wide = max(map(len, rows))
    rows = [r.ljust(wide, '.') for r in rows]
    mid = 5 if low else 6                                           # the column of the body's middle
    x0 = x - mid - 2 * low if not flip else x + mid - wide + 1
    T.sprite(rows, x0, foot, INK['A'], flip)
    neck = foot - len(rows)
    drop, text = HEAD_A['level' if head == 'back' else head]
    hrows = [r.ljust(9, '.') for r in text.strip('\n').split('\n')]
    turn = flip and head != 'back'
    hx = x0 + 2 if not flip else x + 5 - (1 + 9) + 1
    if head == 'back':
        hx = x - 4
    T.sprite(hrows, hx + (-1 if head == 'down' and not flip else 0), neck + drop + (1 if low else 0), INK['A'], turn)
    base = foot - (2 if low else 7 if body == 'cradle' else 5)
    for i in range(logs):
        lx = x0 + (0, 1, 0)[i] + (1 if low else 0) if not flip else x + mid - (0, 1, 0)[i] - 5
        put(T, LOG, lx, base - 2 * i, INK['log'], flip)


def heap(T, s, foot):
    """The logs that lie in the snow, and the one in the air."""
    inside = WHAT[s][4]
    air = FALLS.get(s)
    lying = 3 - inside - (1 if air else 0)
    for i in range(lying):
        dx, dy = HEAP[i]
        T.put(box(A_AT + dx, foot + dy + 1, A_AT + dx + 5, foot + dy + 1), 'nh_snowshade', 2.8)
        put(T, LOG, A_AT + dx, foot + dy, INK['log'])
    if air:
        put(T, LOG, A_AT + air[0], foot + air[1], INK['log'])


def caller(T, s, foot):
    if s not in WHO_B:
        return
    head, body = WHO_B[s]
    _, text = HEAD_B[head]
    if body == 'in':                                            # turned round, on the way in with the lantern
        put(T, BODY_B['gaze'], B_AT - 1, foot - 1, INK['B'], True)
        put(T, text, B_AT, foot - 12, INK['B'], True)
        put(T, LAMP, B_AT + 5, foot - 3, INK['lamp'])
        return
    put(T, BODY_B[body], B_AT, foot - 1, INK['B'])
    put(T, text, B_AT + 1, foot - 12, INK['B'])
    put(T, LAMP, B_AT + 1 if body == 'gaze' else B_AT - 1, foot - (3 if body == 'gaze' else 5), INK['lamp'])


def scene(p, art):
    s = (p + FIRST) % BEATS
    P = PLAN[art]
    foot = P['feet']
    im = np.zeros((N, N, 3))
    im[:] = colours('nh_bluehour', whole(sky_steps(P['sky'], YY), 4))
    range_(im, art, s)
    still(art).lay(im)
    g = float(glow(s, np.array(0.7)))                          # the range lights the yard and the faces a little
    yard_ = still(art).isa('nh_snowshade') & (YY > P['field'] - 1)
    im[yard_] = (im * (1 - 0.10 * g) + colours('nh_alpen', np.full((N, N), 6.4)) * 0.10 * g)[yard_]
    doorlight(im, art, s)
    T = Tones()
    house(T, art, s)
    near(T, art)
    caller(T, s, foot)
    heap(T, s, foot)
    bearer(T, s, foot)
    T.lift(T.isa('nh_skin') & (XX < P['house']), 0.5 * g)
    T.lay(im)
    return im


def doorlight(im, art, s):
    """Lamp light that falls out of the open door: a fan on the snow, its edge soft and ragged, at most 40% strong."""
    k = {14: 0.3, 15: 0.65, 27: 0.65, 28: 0.3}.get(s, 1.0 if s in WHO_B else 0.0)
    if not k:
        return
    x0, f = PLAN[art]['house'] + 2, PLAN[art]['feet']
    u = (x0 + 4 - XX) / 20.0
    v = np.abs(YY - f - 0.5 + 1.2 * u) / (1.6 + 3.4 * np.clip(u, 0, 1))
    a = np.clip(1.15 - u, 0, 1) * np.clip(1.5 - v, 0, 1) * (YY > f - 5) * (u > -0.35) + 0.12 * (vn(XX / 2.0, YY / 1.3, 1.0, 77) - 0.5)
    a = (np.round(np.clip(a, 0, 1) * 5) / 5 * 0.42 * k)[..., None]
    im[:] = im * (1 - a) + colours('nh_lampsnow', np.full((N, N), 5.6)) * a


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'alpenglow')


if __name__ == '__main__':
    skies = {'blue hour': [(y, pk.shade('nh_bluehour', s)) for y, s in PLAN[False]['sky'] if y < 28]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
