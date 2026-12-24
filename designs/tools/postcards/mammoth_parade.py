"""mammoth-parade: after closing time in a museum in Lincoln, Nebraska, the skeletons of a mammoth, a small mammoth and an elephant calf stride down a long dim hall, a cleaner steers a floor polisher between the great feet, and a hen in a farm painting looks on; for 20 March 2029, on a 64x64 LED panel.

The picture. A tall blue-green wall at night and a shining floor. Three skeletons of warm bone walk from left to right in one line, each with its feet on the floor: the great one in front with its tusks, a small kind of mammoth behind it, a calf last. A cleaner of today, in a red shirt, dark trousers and a yellow headband, has both hands on the bar of a polisher with one small work lamp. On the wall hangs a painting in a plain wooden frame: evening sky, the corner of a barn, one white hen.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The cleaner pushes the polisher along the line, against the way the skeletons face, and as the lamp goes left the shadows of the legs on the wall go right: the mammoth seems to take a step forward. The cleaner stops and looks round. The bones stand still. The cleaner holds up one flat hand: stay! Then the polisher is drawn back the way it came, and the shadows step back to where they were, as told. The hen has been pecking by her barn; when the shadows start she looks up, turns round and comes to the other side of the painting to watch, and when it is over she goes back to pecking.

What moves, and why. The bones never move; they only grow lighter, by one and a half steps at most, while the lamp is near. The shadow of each foreleg is worked out from the lamp: its foot falls on the line from the lamp past the foot to the wall (`cast`), so it moves against the lamp and stops when the lamp stops. The near leg stands further from the wall than the far one, so its shadow runs faster, passes the other and comes out in front of it, which is what a step looks like. The line is reckoned from a point seven columns behind the bulb, so that the pass falls beside the cleaner and not behind them. Each shadow is drawn as a leg with thigh, knee, shin and foot (`SHADE`), standing where the wall meets the floor and fading into the dusk under the belly; while the two would close into one lump, only the near one is shown. The lamp has a hood that keeps its beam below the bellies: ribs, skulls and tusks throw none. The hen alone does as she likes; she is a painted hen in a story.

How the loop closes. Every shadow and every light depends on the place of the lamp and on nothing else. The polisher goes back over the same places to where it began, so wall, floor and shadows are again what they were, pixel for pixel; the hen is back at her barn a beat before the end.

The face. The clock and the date stand on the plain upper wall with the light text pair. The skeletons stand whole below row 28; the hood of the lamp keeps the light and the moving shadows below that row too, so nothing changes round the clock. On the art version the same line stands five rows higher on a deeper floor, under tall blind arches with a small lamp on each pier.

Facts, each from a page that was read. The University of Nebraska State Museum and its university's news site: the Columbian mammoth in its hall in Lincoln is 14 feet tall, 4.3 m, a composite of four animals; a parade of mammoths and mastodons goes through the hall, and many of the fossils have been there since 1927. The museum review site Extinct Monsters: the mount is 25 feet long, 7.6 m; the line holds ten more skeletons, among them a pygmy mammoth and today's African and Asian elephants; the great one was found because a farmer's chickens were pecking at bone in a hillside, which is why a hen may take an interest. Wikipedia on the Columbian mammoth: some tusks were over 4 m long; high single-domed head; a back that slopes down from the shoulder. The National Park Service: pygmy mammoths stood 4.5 to 7 feet at the shoulder, 1.4 to 2.1 m. SeaWorld: a newborn calf stands about 1 m high. Tennant, for a walk-behind floor machine: 1.24 m high, pad 0.51 m.

Sizes. The skeletons share one scale, 7.3 px to the metre: the great one 31 px for 4.3 m, the small mammoth 14 px with its head for about 1.9 m, the calf 8 px for 1.1 m.

Where it departs from them. The great one is 45 px long, where the mount at this scale would be 55, and its near tusk 19 px along the curve, where 4 m would be 29. The cleaner is 17 px, 1.4 times life beside the bones, and the polisher with them, so that face and hands can be read; they pass on our side of the feet. No calf is named in the sources for this hall, and the three stand closer together than in the real one, which holds many more. The real machine has a cord of 23 m; this one runs on a battery. The shadows keep the height of the legs, where real ones would grow with the distance, and those of the hind legs and of the two small ones are left out, because they would fall behind bones.

New here: the ramp `ne_elephanthall`; `giant` with `LEGS`, `RIBS` and `leg`, a skeleton from points in a column and a height; `cast`, `SHADE` and `light`, the shadows of two legs from one moving lamp; `SKULL`, a skull that ends above its tusks; `painting` with `HEN`; `cleaner`; `mirror` for a polished floor.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'mammoth-parade'
FRAMES, SPEED = 48, 200
META = {"title": "Mammoth Parade", "category": "creative",
        "description": "After closing time in a museum in Lincoln, Nebraska, a mammoth, a small mammoth and an elephant calf stride down a long dim hall, all bones. A cleaner steers a floor polisher between the great feet, and as its lamp passes, the shadows of the legs take a step. One raised hand: stay! And back they go. The hen in the farm painting has seen everything. "
                       "#mammoth #nebraska #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'ne_squallblue': pk.make_ramp(['#34486C', '#5C7698', '#8CA6BE', '#B8CAD6', '#DCE6EA', '#FAFDFC']),
    'ne_railshine': pk.make_ramp(['#141A30', '#303E5C', '#5C6E8E', '#98A8BC', '#D2DADC', '#FFFCEE']),
    'ne_fossilbone': pk.make_ramp(['#2C2032', '#5A4442', '#907258', '#C2A47C', '#E8D4AA', '#FFF8DE']),
    'ne_elephanthall': pk.make_ramp(['#0A1A2C', '#11343F', '#245A5C', '#80846A', '#D6B678', '#FFE8AE']),
    # ---- carried over through Ohio's opener from earlier series, colours unchanged
    'ne_barnred': pk.make_ramp(['#2C0E24', '#641A2C', '#A82A30', '#D84C40', '#F28E74', '#FCD2BC']),
    'ne_lamp': pk.make_ramp(['#44243C', '#8C4838', '#D48436', '#F8BA54', '#FFE092', '#FFF9DE']),
    'ne_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'ne_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'ne_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'ne_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'ne_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'ne_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'ne_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'ne_honeywood': pk.make_ramp(['#3A1C22', '#7C3E22', '#C47A30', '#EBAE50', '#FBD68A', '#FFF0C2']),
})
# drawn in quarter steps
FINE = ('ne_squallblue', 'ne_elephanthall',)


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


FOOT = {True: 55, False: 60}                                                  # the row the near feet of the big one stand on
BONE, WALL = 'ne_fossilbone', 'ne_elephanthall'


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


def line(pts, r):
    """The pixels within r of a line through points."""
    on = np.zeros((N, N), bool)
    for (ax, ay), (bx, by) in zip(pts, pts[1:]):
        dx, dy = bx - ax, by - ay
        t = np.clip(((XX - ax) * dx + (YY - ay) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
        on |= np.hypot(XX - ax - t * dx, YY - ay - t * dy) <= r
    return on


def poly(pts):
    """The pixels inside a closed outline."""
    on = np.zeros((N, N), bool)
    for (xi, yi), (xj, yj) in zip(pts, pts[-1:] + pts[:-1]):
        if yi != yj:
            on ^= ((yi > YY) != (yj > YY)) & (XX < (xj - xi) * (YY - yi) / (yj - yi) + xi)
    return on


# ---- the skeletons. Points are (column, height above the row of the near feet)
LEGS = {'near': (((25, 20), (29, 11), (24, 1)), ((42.4, 17), (44, 9.6), (41, 1))),
        'far': (((27, 20), (32, 11.5), (31, 3)), ((43, 17), (47, 10.4), (48, 3)))}
RIBS = ((30, 25, 17), (33, 26, 15), (37, 27, 14), (40, 28, 14))               # column, height at the spine, height of the lower end
BOW = (1, 0, 0, -1, -1, -1, -1, -1, 0, 0, 1, 1, 2, 2, 3)                      # how a rib curves on its way down: back, then forward under the belly
BARREL = ((27, 25), (33, 26.4), (39, 28), (44, 28), (44, 17), (40, 13.4), (35, 13.4), (30.5, 16), (28, 20))


def up(pts, f):
    return [(x, f - h) for x, h in pts]


def curve(pts, n=6):
    """A smooth curve through points."""
    p = np.array(pts, float)
    out = []
    for i in range(len(p) - 1):
        a, b, c, d = p[max(0, i - 1)], p[i], p[i + 1], p[min(len(p) - 1, i + 2)]
        for t in np.linspace(0, 1, n, endpoint=False):
            out.append(tuple(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3)))
    return out + [tuple(p[-1])]


def leg(T, pts, f, step):
    """Two long bones, a knee, a broad round foot."""
    a, b, c = up(pts, f)
    T.put(line([a, b], 1.2) | line([b, (c[0], c[1] - 1)], 1.05), BONE, step)
    T.put(line([(b[0] - .5, b[1]), (b[0] + .6, b[1])], 1.25), BONE, step + .8)
    x, y = int(round(c[0])), int(round(c[1])) + 1
    T.put(box(x - 1, y - 1, x + 2, y - 1) | box(x - 2, y, x + 2, y), BONE, step + .4)


def giant(T, f):
    """The mammoth: high shoulders, a back that slopes to the tail, a round basket of ribs, a domed skull, and the tusks."""
    for pts in LEGS['far']:
        leg(T, pts, f, 3.0)
    T.put(poly(up(BARREL, f)), BONE, 1.2)                                     # the shade inside the basket of ribs
    T.put(line(up([(19.8, 16), (20, 19), (22.5, 23.6)], f), .6), BONE, 4.0)
    back = up([(22.5, 23.5), (26, 25.4), (33, 27), (39, 28.8), (41, 29.4), (43.4, 29.4), (45.4, 28.6), (48, 26.5)], f)
    for x, h, low in RIBS:                                                    # one pixel in every row, so that a rib is a clean bow and never a row of dots
        for i in range(h - low + 1):
            T.dot(x + BOW[i + (h - low < 10)], f - h + i, BONE, 5.0)
    T.put(line(curve(up([(31.5, 16.4), (35, 13.6), (40, 13.2), (43, 15)], f)), .7), BONE, 4.4)
    T.put(line(back, 1.1), BONE, 5.0)
    for pts in LEGS['near']:
        leg(T, pts, f, 5.0)
    T.put(poly(up([(23, 24.6), (28.6, 24.4), (27.6, 21), (25.5, 18.5), (23.4, 20)], f)), BONE, 5.8)          # hip, and a dark seam to the spine
    T.put(line(up([(24.4, 24), (29, 24)], f), .5), BONE, 1.6)
    T.put(line(up([(46.2, 27), (46.2, 17)], f), .9), BONE, 1.2)                                            # the hollow before the blade
    T.put(poly(up([(40.8, 27), (45.4, 27), (44.6, 21), (43.6, 16.4), (42.2, 16.4), (41.6, 21.6)], f)), BONE, 5.8)          # shoulder blade
    T.put(line(up([(44, 26), (43.4, 19)], f), .5), BONE, 7.0)
    for x, h, n in ((35, 28, 1), (38, 29, 1), (40, 30, 2), (43, 30, 2), (45, 30, 2)):                         # the tall spines of the back over the shoulders
        T.put(box(x, f - h, x, f - h + n - 1), BONE, 2.0)
    T.put(line(curve(up([(57, 14), (58.6, 14.6), (59.8, 16.4), (59.6, 20)], f)), .5), BONE, 6.8)         # the far tusk, inside the bow of the near one
    T.put(line(up([(48.6, 18), (48.8, 14.8), (50, 13)], f), .8), BONE, 4.8)                                  # the jaw, a bone of its own
    T.sprite(SKULL, 46, f - 15, KEY)
    pts = curve(up([(53.4, 14), (54.4, 12.4), (57.4, 11.4), (60.4, 12.6), (62, 16), (62, 20), (61, 23)], f))
    for i in range(len(pts) - 1):
        T.put(line(pts[i:i + 2], 1.0 - .55 * i / len(pts)), BONE, 8.6)


# the great skull, from the dome down to the blunt end with its two sockets; z: the shade at its back and under the cheek, d: the rim of a socket
SKULL = ['..hhhhh.....',
         '.hhhhhhh....',
         'zhhhhhhhh...',
         'zhhhhhhhh...',
         'zhhhhhhhh...',
         'zzhhhhhhh...',
         'zzhhhhhhh...',
         'zzhhhhhhhh..',
         '.zzhhhoohh..',
         '.zzhhhoohh..',
         '..zzhhhhhhh.',
         '...zzzhhhhh.',
         '.....zhhhhhh',
         '......hhhzhh',
         '......hhhzhh',
         '......hhhzhh',
         '......dddzdd']
SMALL = ['..........hhh...',
         '......bbb.hhhhh.',
         '....bbbbSihhhhh.',
         '..bbbibiSihhhhh.',
         '.tPibibiSihhohh.',
         '.tPibibiS.hhhhh.',
         '.t.PbibiS..zhh..T',
         '...PPbbbS.jj.T..T',
         '...P.f..PP..j.TT.',
         '...P.f...P.f.....',
         '....P.f..P.f....',
         '....P.f..P.f....',
         '...PP.f..P.f....',
         '...PPP...PPP....']
CALF = ['.......hh.',
        '.bbbb.hhhh',
        'PibiSihhhh',
        'PibiSihzhh',
        'PbbbS..hhh',
        'P..f.P.jj.',
        'P..f.Pf...',
        'PP...PP...']
KEY = dict(h=(BONE, 5.8), z=(BONE, 4.8), d=(BONE, 2.4), o=(BONE, 3.6), b=(BONE, 5.2), S=(BONE, 6.0), i=(BONE, 1.4), t=(BONE, 4.0), P=(BONE, 7.0), f=(BONE, 5.5), j=(BONE, 4.6), T=(BONE, 8.6))


def ring(T, on, name, step, bare=False):
    """A sprite's own dark edge, so that what stands behind it never sticks to it; bare: where it has none."""
    near = shifted(on, 1, 0) | shifted(on, -1, 0) | shifted(on, 0, -1)
    T.put(near & ~(on | bare) & (T.step >= 0), name, step)


# ---- the farm painting
HEN = {'up': ['......rr.',
              'w....www.',
              'ww...wewy',
              'wwwwwwwr.',
              '.wWWWww..',
              '.wwWWww..',
              '..wwww...',
              '...y.y...'],
       'peck': ['w........',
                'ww.......',
                'wwwwww...',
                '.wWWWww..',
                '.wwWWwww.',
                '..wwww.wr',
                '...y.y.er',
                '...y.y.wy']}
SEEN = {0: ('peck', True, 0), 5: ('up', True, 0), 6: ('up', False, 0), 8: ('up', False, 2), 9: ('up', False, 4), 25: ('up', True, 4), 26: ('up', True, 2), 27: ('up', True, 0), 29: ('peck', True, 0)}
HANG = {True: (1, 19), False: (1, 27)}


def painting(T, p, art):
    """A plain wooden frame, 17 by 13, with a farmyard in it: evening sky, the corner of a barn, grass, and one hen."""
    x, y = HANG[art]
    how, flip, hx = at_pose(SEEN, p)
    T.put(box(x + 1, y, x + 15, y + 12) | box(x, y + 1, x + 16, y + 11), 'ne_honeywood', 2.2)
    T.put(box(x + 1, y, x + 15, y), 'ne_honeywood', 3.4)
    T.put(box(x + 2, y + 2, x + 14, y + 10), 'ne_squallblue', 3.0)
    T.put(box(x + 2, y + 8, x + 14, y + 10), 'ne_cloth_green', 3.4)
    T.put(box(x + 2, y + 5, x + 5, y + 8) | box(x + 2, y + 4, x + 4, y + 4) | box(x + 2, y + 3, x + 3, y + 3), 'ne_barnred', 2.6)
    T.sprite(HEN[how], x + 2 + hx, y + 10, dict(w=('ne_cloth_white', 6.6), W=('ne_cloth_white', 5.4), r=('ne_barnred', 4.2), e=('ne_hair', 0), y=('ne_cloth_yellow', 4.6)), flip)


# ---- the cleaner and the polisher
AT = {0: 50, 3: 48, 4: 46, 5: 44, 6: 42, 7: 40, 8: 38, 9: 36, 10: 34, 11: 32, 21: 34, 22: 36, 23: 38, 24: 40, 25: 42, 26: 44, 27: 46, 28: 48, 29: 50}
LOOK = {0: 'left', 13: 'right', 20: 'left'}
STAY = {0: False, 15: True, 19: False}
STEP = {0: 0, 3: 1, 4: 0, 5: 1, 6: 0, 7: 1, 8: 0, 9: 1, 10: 0, 11: 1, 12: 0, 21: 1, 22: 0, 23: 1, 24: 0, 25: 1, 26: 0, 27: 1, 28: 0, 29: 1, 30: 0}
INK = dict(k=('ne_hair', .4), K=('ne_hair', 1.4), b=('ne_cloth_yellow', 5.6), s=('ne_skin', 6.0), S=('ne_skin', 6.6), n=('ne_skin', 6.8), m=('ne_skin', 5.2), e=('ne_hair', 0),
           r=('ne_cloth_red', 3.8), R=('ne_cloth_red', 5.2), d=('ne_cloth_red', 2.6), q=('ne_denim', 2.8), Q=('ne_denim', 1.8), w=('ne_cloth_white', 6.6), W=('ne_cloth_white', 5.0))
FACE = ['..kkkk..',
        '.kkkkkk.',
        '.bbbbbbk',
        '.sSsskkk',
        '.sesskkk',
        'nssssskk',
        '.smmssk.',
        '..sssss.']
LEG = (['.qqqQQ.',
        '.qq.QQ.',
        '.qq.QQ.',
        'www.WW.'],
       ['.qqqQQ.',
        '.qq..QQ',
        'qq...QQ',
        'ww...WW'])
HAND = ['..SSS',
        'S.SSS',
        '.SSSS']
UPPER = 3.3                                                                   # each of the two bones of an arm, in pixels


def elbow(a, c, bone, side):
    """The elbow between shoulder a and hand c for two bones of one length; side: 1 to the right of the way from a to c, -1 to the left."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = float(np.hypot(dx, dy))
    if d > 2 * bone:
        raise ValueError(f'the hand at {c} is out of reach: {d:.1f} px for two bones of {bone}')
    h = float(np.sqrt(bone ** 2 - d * d / 4)) * side
    return (a[0] + c[0]) / 2 - dy / d * h, (a[1] + c[1]) / 2 + dx / d * h


def arm(T, who, a, c, bone, side):
    """A long sleeve down to the wrist, two pixels wide all the way; who: 'near' or 'far'."""
    on = line([a, elbow(a, c, bone, side), c], .85)
    T.put((shifted(on, 0, 1) | shifted(on, 1, 0)) & T.isa('ne_cloth_red'), *INK['d'])
    T.put(on, *INK['R' if who == 'near' else 'd'])


def cleaner(T, p, f):
    """She walks beside the feet, a row nearer to us, and pushes the polisher ahead; on the way back she draws it after her."""
    c, g, look, stay = at_pose(AT, p), f + 1, at_pose(LOOK, p), at_pose(STAY, p)
    S = Tones()
    grip = (c - 6, g - 7)
    m = c - 11
    S.put(line([(m + 1, g - 3), grip], .5), 'ne_railshine', 6.0)              # the handle
    S.put(box(m - 3, g, m + 3, g), 'ne_railshine', 2.4)                       # the round disc at the floor, seen from its edge
    S.put(box(m - 2, g - 1, m + 2, g - 1), 'ne_railshine', 5.0)
    S.put(box(m - 1, g - 3, m + 2, g - 2) | box(m, g - 4, m + 1, g - 4), 'ne_cloth_yellow', 4.6)           # the motor
    S.put(box(m, g - 4, m + 1, g - 4), 'ne_cloth_yellow', 5.8)
    S.put(box(m - 3, g - 4, m - 2, g - 3), 'ne_lamp', 9.4)                    # the lamp under its hood
    S.put(box(m - 3, g - 5, m - 2, g - 5), 'ne_railshine', 2.4)
    b = c - 2 * stay                                                          # to say stop they lean back, two columns away from the bones, so that the hand stands on the lit wall
    arm(S, 'far', (b - 1, g - 7), (c - 6, g - 8), UPPER, -1)
    S.sprite(LEG[at_pose(STEP, p)], b - 3, g, INK)
    S.put(box(b - 2, g - 8, b + 2, g - 4), *INK['r'])
    S.sprite(FACE, b - 4, g - 9, INK, flip=look == 'right')
    bare = box(b - 5, g - 12, b - 3, g - 10) if look == 'left' else box(b + 2, g - 12, b + 4, g - 10)      # no dark edge at the nose, nor round the raised hand
    if stay:
        arm(S, 'near', (b + 2.4, g - 6.4), (b + 7.6, g - 8.2), UPPER, 1)
        S.sprite(HAND, b + 6, g - 9, INK)
        bare |= box(b + 5, g - 12, b + 11, g - 8)
    else:
        arm(S, 'near', (c + 1, g - 7), (c - 5, g - 7), UPPER, -1)
        S.put(box(c - 6, g - 7, c - 5, g - 6), *INK['S'])
    S.put(box(c - 7, g - 8, c - 6, g - 8), 'ne_skin', 5.4)
    on = S.step >= 0
    ring(T, on, WALL, 1.6, bare)
    for i, n in enumerate(S.names):
        T.put(on & (S.name == i), n, S.step)


# ---- the lamp's light and what it does
FLOOR = 4                                                                     # rows from the near feet up to the foot of the wall


def cast(x, lx, k):
    """The column where the shadow of a foot falls on the wall: away from the lamp, k times as far from it as the foot itself."""
    return int(round(lx + (x - lx) * k))


# the shadow of a leg on the wall, its foot on the line where wall meets floor; 1 to 3: the thigh fades into the dusk under the belly
SHADE = {'near': ['1111.', '2222.', '3333.', '####.', '####.', '.###.', '.###.', '..###', '..###', '..##.', '..##.', '.##..', '.##..', '.##..', '.####', '.####'],
         'far': ['.111.', '.222.', '.333.', '.###.', '.###.', '..##.', '..##.', '..###', '..###', '..##.', '..##.', '.##..', '.##..', '.##..', '.###.', '.###.']}
NEAR, FAR = 2.2, 1.21


def light(T, p, f):
    """The hood keeps the beam below the bellies, so only legs throw shadows. Returns how strongly the lamp lights what stands near it."""
    lx = at_pose(AT, p) - 13.5
    a, b = cast(LEGS['near'][1][2][0], lx + 7, NEAR), cast(LEGS['far'][1][2][0], lx + 7, FAR)
    glow = np.clip(1.9 * (1 - np.hypot((XX - lx) / 90, (YY - f + 5) / 25)), 0, 1)
    pool = np.clip(1.5 * (1 - np.hypot((XX - lx) / 27, (YY - f - 1) / 9)), 0, 1)
    wall, shade = YY < f - FLOOR, np.zeros((N, N))
    for x, who in ((a, 'near'), (b, 'far')):
        if who == 'far' and abs(a - b) < 3:                                   # the two would close into one lump: only the near one
            continue
        for j, row in enumerate(SHADE[who]):
            for i, ch in enumerate(row):
                if ch != '.' and 0 <= x - 1 + i < N:
                    shade[f - FLOOR - len(SHADE[who]) + j, x - 1 + i] = 1 if ch == '#' else int(ch) / 4
    T.put(wall, WALL, T.step + 2.4 * glow * (1 - .9 * shade))
    T.put(~wall, WALL, T.step + 4.2 * pool)
    return np.clip(1.15 - np.hypot((XX - lx) / 20, (YY - f + 4) / 14), 0, 1)


def mirror(T, on, foot):
    """The shining floor gives back what stands on it, straight below and only a little darker than the floor itself."""
    for y in range(foot + 1, N):
        m = on[2 * foot + 1 - y]
        T.step[y, m] = np.maximum(0, T.step[y, m] - .8)


def hall(T):
    """The upper wall of the long hall: tall blind arches, and on the pier between two of them a dim lamp, one after another."""
    for c in (9.5, 41.5, 73.5):
        d = np.where(YY < 17, np.hypot((XX - c) / 13.5, (YY - 17) / 14), np.abs(XX - c) / 13.5)
        fade = np.clip((32 - YY) / 10, 0, 1)                                  # the piers sink into the dark further down: there the shadows are the only upright shapes
        T.put(d < 1, WALL, T.step - .5 * fade)
        T.put((d >= 1) & (d < 1.1), WALL, T.step + .75 * fade)
    for x in (25, 57):
        g = np.clip(1 - np.hypot((XX - x - .5) / 7, (YY - 12) / 8), 0, 1)
        T.put(YY >= 0, WALL, T.step + 1.6 * g)
        T.put(box(x, 11, x + 1, 12), 'ne_lamp', 8.0)
        T.put(box(x, 13, x + 1, 13), 'ne_honeywood', 3.0)


def still(art):
    if art not in _STILL:
        T, f = Tones(), FOOT[art]
        T.put(YY >= 0, WALL, whole(np.interp(YY, (0, 12, 25, 34, 50), (2.0, 2.4, 2.8, 3.0, 3.0)), 4))
        if art:
            hall(T)
        T.put(YY >= f - FLOOR, WALL, 2.0)
        T.put(YY == f - FLOOR - 1, WALL, 1.4)
        S = Tones()
        S.sprite(SMALL, 8, f - 1, KEY)
        on = Tones().sprite(CALF, 1, f + 1, KEY)
        ring(S, on, WALL, 1.4)
        S.sprite(CALF, 1, f + 1, KEY)
        giant(S, f)
        G = Tones()
        giant(G, f)
        _STILL[art] = T, S, G.step >= 0
    return _STILL[art]


_STILL = {}


def scene(p, art):
    p %= BEATS
    B, S, L = still(art)
    T, f = B.copy(), FOOT[art]
    near = light(T, p, f)
    mirror(T, L, f)
    painting(T, p, art)
    for i, n in enumerate(S.names):
        T.put((S.step >= 0) & (S.name == i), n, S.step + (1.5 * near if n == BONE else 0))
    cleaner(T, p, f)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the shadows step')


if __name__ == '__main__':
    walls = {'hall wall': [(y, pk.shade(WALL, s)) for y, s in ((0, 1.6), (12, 2.0), (25, 2.6))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=walls)
    pk.finish(problems, code)
