"""sap-sled: two draught horses, a bay and a grey, stand before a sled with a steaming wooden tank in a bare maple wood while the farmer tips in a full bucket, and the bay helps itself from the next one; Sap Run, for the Ohio series, 8 March 2028, on a 64x64 LED panel.

The picture. Early morning in a wood of tall bare maples in the second week of March. A mild low sun stands behind the trees and hazes the far wood to straw and rose brown; the floor is wet brown leaves with the last snow in patches. From the left: the farmer, a dark-skinned woman in a raspberry knitted hat, green vest and pale sleeves; a low sled on wooden runners with an oval tub of staves, two iron bands and a square hatch, a thin wisp rising from it; a grey horse and, half a body ahead and nearer to us, a bay with a white blaze and long white hair over its hooves. Padded collars, one trace along the flank to the sled. Small metal buckets with lids hang on the left of the trunks. A pileated woodpecker knocks high on the right-hand tree. No sugar house, no fire, nobody in period dress.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The farmer has unhooked a full bucket and tips it into the hatch. The next tree stands right at the bay's nose. While the farmer is busy pouring, the bay stretches its neck, nudges the lid up and drinks. The farmer hangs the empty bucket back, puts a hand on a hip and looks: the bay stands straight and looks ahead as if nothing had happened, with a drop at its lip, which falls. Then both horses lean into their collars and walk on.

How the loop closes. The team walks thirteen steps while the wood goes by, 48 columns in all, exactly from one tree with a bucket to the next, and the far wood 32, which is its own repeat. The tree the bay drank from is now the one beside the farmer, who unhooks its bucket: that is frame 0 again. A mouthful out of a bucket of twelve litres is not missed. The woodpecker flies on ahead when the wood starts to move and is knocking on the next tree when that comes into view.

The walk. One foot of each horse is in the air at a time, in the order hind, fore, hind, fore; each foot stays on the pixel where it was put down until it lifts again (`foot_at`), and it is down before the next one lifts.

The face. The clock and the date stand on the plain sky in the dark text pair. The sun is behind them: its glare (`haze`) burns out every trunk in the box of the text and lets go of it over seven pixels round it, so that the wood can walk by and nothing changes at columns 10-54 above row 28. The art version lifts the ground by five rows and shows the trees to the top.

Facts, each from a page that was read. Ohio State University Extension, Hobby Maple Syrup Production: sap flows when nights below freezing are followed by days that warm quickly, ideally to about 40 degrees Fahrenheit; in Ohio it can be collected until just before the buds open in late March or early April; buckets get a cover against rain; sap is kept cold, with snow packed round the tank. Geauga County Maple Leaf, 2025: at Swine Creek Reservation in Middlefield, Ohio, Percheron draft horses haul a sap sled into the wood, and people check the buckets, collect the sap and dump it into the sled, on Sundays to 9 March. Lake Metroparks, Ohio: Clydesdales are bay, brown or black with long silky hair on their legs and stand about 16.2 hands, Percherons are mostly black or grey and average about 17 hands. University of Minnesota Extension: a well-made horse is as long from shoulder to buttock as it is high at the withers; the tap goes 2 to 4 feet above the ground. Maple Syrup History: gathering tanks were built of vertical staves, wider at the base, with a large opening on top for pouring, held by hoops, and pulled through the wood on sleds by horses. The Ingenium collection, Canada: a gathering tank for 100 gallons is 120 cm long, 85 wide and 87 high. The Vermont Historical Society: a sap bucket 11 inches high and 9 3/4 across. Wikipedia: pileated woodpeckers are 40 to 49 cm long, black with a red crest, and stay all year in the forests of the eastern United States.

Sizes, at about 9.7 px to the metre. Horses: 1.68 to 1.73 m at the withers come to 16.3 to 16.8 px, drawn 17. The tub, 1.2 m long and .87 high, comes to 11.6 and 8.4 px, drawn 13 and 9. A bucket of .28 by .25 m comes to 2.7 by 2.4 px, drawn 4 by 4. The bucket's rim hangs 9 px up, .93 m. The farmer is 18 px with the hat. The woodpecker, 3.9 to 4.8 px, is drawn 6 high.

Where it departs from them. Sap in a gathering tank is as cold as the wood and does not steam: only hot sap in the sugar house does. The plan asks for a steaming tank, so a thin breath rises from the hatch as it does from warm water on a frosty morning. Most sap in Ohio runs through tubing today, and a wooden tank is an old one still in use. A team walks side by side; here one is half a body ahead, so that both heads and all eight legs can be seen. The knocks are two short bursts at 1.7 a second at most, where the bird drums far faster.

New here: the ramp `oh_sunwood`; `horse` with `TRUNK`, `HEADS`, `leg` and `foot_at`; `sled`, `bucket`, `haze`, `tree`, `shafts`, and `limb`, an arm of two bones of 3.6 px.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'sap-sled'
FRAMES, SPEED = 48, 200
META = {"title": "Sap Run", "category": "creative",
        "description": "A mild March morning in a maple wood in Ohio, the last snow in patches. Two big draught horses wait with a sled while the farmer tips a full bucket of sap into the wooden tank. Nobody is watching the bay, and the next bucket hangs right there. #ohio #maple #pixelart"}
# the series' text pairs: dark for pale mist, haze, noon and thaw skies; light for shaded rock, night, dusk, halls and workshops
TEXT = ("#0A1844", "#4A0C28")

pk.register_ramps({
    # ---- new in this series
    'oh_meltice': pk.make_ramp(['#1A3A5E', '#34648E', '#6096B8', '#98C2D6', '#CCE4EA', '#F8FEFC']),
    'oh_springsun': pk.make_ramp(['#566A90', '#8494AC', '#B4B8B8', '#DCD4BA', '#F8E8BC', '#FFFAE4']),
    'oh_maplebark': pk.make_ramp(['#1E1A2A', '#443C44', '#70665F', '#A0948A', '#CEC2AC', '#F4ECD6']),
    'oh_lastsnow': pk.make_ramp(['#44507C', '#7884A8', '#AAB2C6', '#D4D4D4', '#F4EEDE', '#FFFDF4']),
    'oh_leaflitter': pk.make_ramp(['#20162A', '#46323A', '#745448', '#A48060', '#D2B48C', '#F4E6C8']),
    'oh_drayhorse': pk.make_ramp(['#1C1020', '#46221E', '#7E4028', '#B46E3C', '#E0AA72', '#FCE8C4']),
    'oh_sunwood': pk.make_ramp(['#43384E', '#6E6268', '#988478', '#BEA98F', '#E4D3B2', '#FFF4D8']),
    # ---- carried over through the Netherlands's opener from earlier series, colours unchanged
    'oh_elmbark': pk.make_ramp(['#1A1826', '#38323E', '#625A58', '#94897A', '#C8BCA0', '#F0E8CC']),
    'oh_skindeep': pk.make_ramp(['#1C0E22', '#42222E', '#6E3E38', '#A0654E', '#D29C7A', '#F8DABC']),
    'oh_tulippink': pk.make_ramp(['#34104A', '#7A2470', '#C44494', '#F07EB4', '#FCB8D2', '#FFECEE']),
    'oh_blackiron': pk.make_ramp(['#0C0A14', '#221C24', '#40363A', '#6E5E58', '#AE9884', '#F0DEC2']),
    'oh_varnish': pk.make_ramp(['#2E1626', '#6A3226', '#AE622C', '#DC9640', '#F6CC7C', '#FFF2CC']),
    'oh_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'oh_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'oh_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'oh_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'oh_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'oh_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
})
# drawn in quarter steps
FINE = ()


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


def _hash(ix, iy, seed):
    v = np.sin(np.asarray(ix, float) * 127.1 + np.asarray(iy, float) * 311.7 + seed * 74.7) * 43758.5453
    return v - np.floor(v)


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


# ---- the plan of each version
# foot: the row the near horse stands on; floor: the row where the far floor of the wood begins; root: the row the trees with buckets stand on
PLAN = {True: dict(foot=55, floor=41, root=49), False: dict(foot=60, floor=46, root=54)}
SKY = {True: [(0, 1.8), (9, 2.4), (17, 4.2), (24, 6.0)], False: [(0, 1.8), (12, 2.0), (22, 2.8), (28, 4.2), (34, 5.6)]}
ROUND, FAR = 48, 32                                                           # columns from one tree with a bucket to the next, and after which the far wood repeats
# how far the wood has gone by, in columns, by pose: thirteen steps, the first and the last of them short
GONE = {0: 0, 16: 2, 17: 6, 18: 10, 19: 14, 20: 18, 21: 22, 22: 26, 23: 30, 24: 34, 25: 38, 26: 42, 27: 46, 28: 48}
START = 15                                                                    # the last pose before the team moves


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


def along(a, b, r):
    """The pixels within r of the line from a to b."""
    ax, ay = a
    dx, dy = b[0] - ax, b[1] - ay
    t = np.clip(((XX + .5 - ax) * dx + (YY + .5 - ay) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
    return np.hypot(XX + .5 - ax - t * dx, YY + .5 - ay - t * dy) <= r


# ---- the wood
def sky(T, art):
    T.put(YY >= 0, 'oh_springsun', whole(sky_steps(SKY[art], YY), 4))


# far trunks: column, width, tone, lean in columns from foot to top; near trees: column of the left edge, width, lean, limbs (row above the root, side, reach, rise)
FARS = ((1, 1, 4.4, 1), (6, 2, 4.0, -1), (13, 1, 4.6, 2), (19, 2, 4.2, 1), (24, 1, 4.6, -1), (26, 2, 3.8, 0))
TREES = ((12, 4, 0, ((22, -1, 8, 8), (30, 1, 10, 9), (42, -1, 7, 8))), (28, 3, 1, ((27, 1, 8, 9), (36, -1, 8, 9))))


def far_wood(T, art, gone):
    P = PLAN[art]
    f = P['floor']
    x = (XX + gone) % FAR
    top = f - (20 if art else 15) + np.round(1.6 * np.sin(x * 2 * np.pi / 32) + 1.2 * np.sin(x * 2 * np.pi / 10.667 + 2) + 1.6 * _hash(x, 0 * x, 2))
    T.put(YY >= top, 'oh_sunwood', whole(np.interp(YY - top, (0, 3, 9, 18), (5.8, 4.7, 3.8, 3.4)) + .5 * (_hash(x, np.floor(YY / 5), 4) > .6), 2))
    for x0, wide, tone, lean in FARS:
        for x in range(x0 - gone % FAR - FAR, N + FAR, FAR):
            foot = f + 1 + x0 % 3
            T.put((np.abs(XX + .5 - x - wide / 2 - lean * (foot - YY) / 40) <= wide / 2) & (YY <= foot), 'oh_sunwood', tone + .8)


def tree(T, x, root, wide, lean, limbs, top=0):
    """A bare maple: grey bark, lit on its left edge, wider at the root, limbs that rise at unlike heights."""
    mid = x + wide / 2 + lean * (root - YY) / 45
    half = wide / 2 + 1.1 * np.clip((YY - root + 3) / 3, 0, 1)
    on = (np.abs(XX + .5 - np.round(mid * 2) / 2) <= half) & (YY <= root)
    for up, side, reach, rise in limbs:
        a = (x + wide / 2 + lean * up / 45, root - up)
        b = (a[0] + side * reach * .55, a[1] - rise * .45)
        c = (a[0] + side * reach, a[1] - rise)
        limb = along(a, b, .8) | along(b, c, .55) | along(b, (b[0] + side * 1.5, b[1] - rise * .7), .5)
        T.put(limb & ~on, 'oh_maplebark', 6.0)
    d = (XX + .5 - mid) / half
    furrow = _hash(np.floor(XX - x), np.floor(YY / 3.0 + (XX - x) % 3), 5 + wide) > .62
    T.put(on, 'oh_maplebark', whole(7.0 - .8 * d - .6 * furrow, 2))


def near_wood(T, art, gone):
    P = PLAN[art]
    for x0, wide, lean, limbs in TREES:
        for x in range(x0 - gone % ROUND, N + 12, ROUND):
            tree(T, x, P['root'] - (2 if wide < 4 else 0), wide, lean, limbs)


def haze(im, art):
    """On the face the low sun behind the clock burns out what stands before it: full glare in the box of the text, none from six pixels outside it."""
    if art:
        return im
    clear = np.zeros((N, N, 3))
    S = Tones()
    sky(S, art)
    S.lay(clear)
    d = np.hypot(np.maximum(0, np.maximum(10 - XX, XX - 54)), np.maximum(0, YY - 27))
    a = whole(np.clip(d / 7, 0, 1), 6)[..., None]
    return clear * (1 - a) + im * a


# patches of old snow, written as rows: column and row (below the far floor) of the left end of each, then its length; the last rows lie in shade
SNOW = ((((9, 7, 4), (7, 8, 8)), ((29, 4, 7), (27, 5, 12))),
        (((14, 1, 6), (8, 2, 14), (9, 3, 11)),))
FRONT = {True: 16, False: 14}                                                 # the row of the patch nearest to us


def ground(T, art, gone):
    P = PLAN[art]
    f = P['floor']
    x = (XX + gone) % ROUND
    edge = f + np.round(.8 * np.sin(x * 2 * np.pi / 24) + .6 * np.sin(x * 2 * np.pi / 16 + 1))
    on = YY >= edge
    s = np.interp(YY, (f, f + 4, f + 10, 63), (5.4, 4.6, 4.0, 3.2 if art else 3.4))
    leaf = _hash(np.floor((x + (YY % 2)) / 2) % 24, YY, 3)
    T.put(on, 'oh_leaflitter', whole(s + .9 * (leaf > .8) - .9 * (leaf < .2), 2))
    for patches, down in zip(SNOW, (0, FRONT[art])):
        for rows in patches:
            for k, (sx, sy, long) in enumerate(rows):
                last = k == len(rows) - 1 and k
                T.put(on & (((XX + gone - sx) % ROUND) < long) & (YY == f + down + sy), 'oh_lastsnow', 4.4 if last else 6.8)


# ---- the horses, facing right: m dark points and mane, o coat, h its lit back, u the shade under it, w white, n nose, k eye
TRUNK = ['...hhhh......hhhh.',
         '.hhoooohhhhhhooooo',
         'hooooooooooooooooo',
         'oooooooooooooooooo',
         'oooooooooooooooooo',
         'uoooooooooooooooou',
         'oooooooooooooooou.',
         '.oooouuuuuuuooou..']
# neck and head: rows from the top; the first number is the column of the sprite, the second its last row, both from the rump's column and the row of the withers
HEADS = {'rest': (9, 6, ['..........m......',
                         '.........mh......',
                         '.......mmhoo.....',
                         '......mmoooow....',
                         '.....mmoookow....',
                         '.....mmoooooow...',
                         '....mmooooooow...',
                         '....mmooou.ooon..',
                         '...mmoooou..onn..',
                         '...mmooooo...n...',
                         '..mmooooooo......',
                         '..moooooooo......',
                         '..oooooooooo.....',
                         '...ooooooooo.....',
                         '....ooooooo......']),
         'reach': (9, 6, ['...........m.........',
                          '.........mmh.........',
                          '........mmhooo.......',
                          '......mmmoookow......',
                          '.....mmoooooooow.....',
                          '....mmoooooooooow....',
                          '...mmoooooou.oooon...',
                          '..mmoooooou...oonn...',
                          '..moooooooo....nn....',
                          '..oooooooooo.........',
                          '...ooooooooo.........',
                          '....ooooooo..........']),
         'drink': (10, 6, ['............m........',
                          '.........mmmh........',
                          '......mmmmhooo.......',
                          '....mmmoooookow......',
                          '...mmoooooooooow.....',
                          '..mmooooooouoooow....',
                          '..mooooooou..oooow...',
                          '..oooooooou...ooon...',
                          '..ooooooooo....nnn...',
                          '..oooooooooo....n....',
                          '...ooooooooo.........',
                          '....ooooooo..........'])}
COATS = {'bay': dict(m=('oh_drayhorse', .6), o=('oh_drayhorse', 4.0), h=('oh_drayhorse', 5.6), u=('oh_drayhorse', 2.8), w=('oh_lastsnow', 8.0), n=('oh_drayhorse', 1.4), k=('oh_drayhorse', 0), s=('oh_drayhorse', 1.6), f=('oh_lastsnow', 7.4)),
         'grey': dict(m=('oh_steel', 3.6), o=('oh_steel', 8.2), h=('oh_steel', 9.4), u=('oh_steel', 6.8), w=('oh_steel', 9.0), n=('oh_steel', 4.6), k=('oh_steel', 0), s=('oh_steel', 6.6), f=('oh_steel', 8.0))}
# the feet: for each leg where it stands when the team rests, counted from its joint, and the step of the walk at which it first lifts; one foot is in the air at a time
FEET = {'bay': dict(near_hind=(-3, 1), near_fore=(0, 2), far_hind=(1, 3), far_fore=(4, 4)), 'grey': dict(far_hind=(-1, 1), far_fore=(0, 2), near_hind=(3, 3), near_fore=(5, 4))}


def foot_at(rest, first, p):
    """Columns from the joint and rows off the ground of a foot at pose p: it stands where it was put down while the wood goes by, then swings one step ahead in one pose."""
    n = p - START
    if n <= 0 or p >= 28 + (first == 1):
        return rest, 0
    if (n - first) % 4 == 0 and n >= first:
        return 0, 2
    k = (n - first) // 4 if n > first else -1                                 # steps taken so far
    if k < 0:
        return rest - at_pose(GONE, p), 0
    land = START + first + 4 * k + 1
    put = rest + ROUND if land + 3 > START + 13 else at_pose(GONE, land) + 4
    return put - at_pose(GONE, p), 0


def leg(T, x, top, foot, dx, up, hind, who, far):
    """One leg from its joint inside the body to the hoof, drawn row by row: a broad thigh, a thin shank, long hair over the hoof."""
    C = COATS[who]
    n, m = C['o']
    low = foot - up
    shade = (2.4 if who == 'grey' else 1.2) if far else 0
    for y in range(top, low + 1):
        u = (y - top) / (low - top)
        bend = np.sin(np.pi * u) * ((1.7 if not hind else 1.2) if up else (.2 if not hind else -.7))
        c = x + dx * u + bend
        k = low - y                                                           # rows above the ground
        if k == 0:
            a, b, s = -1, 1, C['m']
        elif k <= 2:
            a, b, s = -1, (1 if k == 1 and who == 'bay' else 0), (C['f'][0], C['f'][1] - shade)
        elif k <= 5:
            a, b, s = -1, 0, (C['s'][0], C['s'][1] - .3 * shade)
        else:
            w = 1 + (k - 5) * .5
            a, b, s = -w, w - 1, (n, m - shade)
        for i in range(int(round(a)), int(round(b)) + 1):
            T.dot(np.floor(c + .5) + i, y, *s)


def horse(T, who, x, foot, p, head, dip=0):
    """One draught horse, its rump at column x."""
    C = COATS[who]
    withers = foot - 17
    F = FEET[who]
    for side in ('far', 'near'):
        for end, j in (('hind', 3 + (who == 'grey')), ('fore', 14 + (who == 'grey'))):
            dx, up = foot_at(*F[f'{side}_{end}'], p)
            leg(T, x + j + (1 if side == 'far' and who == 'bay' else 0), withers + 6, foot - (1 if side == 'far' else 0), dx, up, end == 'hind', who, side == 'far')
        if side == 'far':
            T.sprite(TRUNK, x, withers + 7, C)
    for i, j in ((-1, 1), (-1, 2), (0, 2), (-1, 3), (0, 3), (-1, 4), (0, 4), (-1, 5)):       # the tied tail
        T.dot(x + i, withers + j, *C['m'])
    T.sprite(TRUNK, x, withers + 7, C)
    a, b, rows = HEADS[head]
    dip += 15 <= p < 29                                                       # they lean into their collars
    T.sprite(rows, x + a, withers + b + dip, C)
    for i, j in enumerate((11, 12, 13, 14, 14, 15, 15, 16)):                  # the padded collar: black leather with a tan rim
        T.dot(x + j, withers + i, 'oh_leaflitter', 1.0)
        T.dot(x + j + 1, withers + i, 'oh_varnish', 6.0 if i < 6 else 4.6)


def trace(T, a, b, tone):
    n = int(max(abs(b[0] - a[0]), abs(b[1] - a[1])))
    for i in range(n + 1):
        T.dot(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n, 'oh_leaflitter', tone)


# ---- sled, tank, buckets
def sled(T, x, foot):
    """A low sled on wooden runners with an upright oval tub of staves on it, two iron bands, a square hatch at its rear end."""
    T.put(box(x - 1, foot, x + 13, foot), 'oh_varnish', 1.4)
    T.put(box(x, foot - 1, x + 13, foot - 1), 'oh_varnish', 3.2)
    for i in (1, 6, 11):
        T.put(box(x + i, foot - 2, x + i + 1, foot - 2), 'oh_varnish', 1.4)
    T.put(box(x - 1, foot - 3, x + 13, foot - 3), 'oh_varnish', 4.0)
    for j in range(8):
        y = foot - 11 + j
        a, b = x + (1 if j < 4 else 0), x + (11 if j < 4 else 12)
        k = (XX - x) // 2                                                     # staves two pixels wide, so that none makes a cross with a band
        T.put(box(a, y, b, y), 'oh_varnish', 5.6 - .4 * k + .6 * (k % 2))
        if j in (2, 6):
            T.put(box(a, y, b, y), 'oh_steel', 2.8)
    T.put(box(x + 1, foot - 12, x + 11, foot - 12), 'oh_varnish', 7.0)
    T.put(box(x + 1, foot - 13, x + 5, foot - 13), 'oh_varnish', 5.0)
    T.put(box(x + 2, foot - 13, x + 4, foot - 13), 'oh_varnish', 1.0)


def bucket(T, x, y, lid, first=0):
    """A small metal bucket, its rim on row y, hung from a spout on the left of the trunk."""
    for j, (a, b) in enumerate(((0, 3), (0, 3), (0, 3), (0, 2))):
        if j < first:
            continue
        for i in range(a, b + 1):
            T.dot(x + i, y + j, 'oh_steel', 7.6 - 1.2 * i - (.6 if j == 3 else 0))
    if lid == 'on':
        T.put(box(x, y - 1, x + 3, y - 1), 'oh_steel', 4.4)
    elif lid == 'up':                                                         # nudged up by the bay's nose
        for i in range(4):
            T.dot(x + 3 - (i > 1), y - 1 - i, 'oh_steel', 4.4)


TIP = ['.mmR', 'mmmR', 'mmmR', '.mmr']                                      # the bucket on its side, its mouth to the right
IRON = dict(m=('oh_steel', 6.6), R=('oh_steel', 8.6), r=('oh_steel', 4.6))

# ---- the farmer, 17 rows: y knitted hat, h hair, s skin, k eye, v vest, V its shade, t trousers, T the far leg, b boots
BODY = ['.yyy...',
        'yyyyy..',
        'zzzzz..',
        'hhsks..',
        'hhssss.',
        '.hsss..',
        '.vvvv..',
        'vvvvvv.',
        'vvvvvv.',
        'vvvvvV.',
        'vvvvvV.',
        '.vvvvV.',
        '.tttt..']
FARMER = dict(y=('oh_tulippink', 4.6), z=('oh_tulippink', 6.6), h=('oh_hair', .6), s=('oh_skindeep', 5.2), k=('oh_skindeep', 1.0), v=('oh_cloth_green', 3.6), V=('oh_cloth_green', 2.6))
BONE = 3.6                                                                    # shoulder to elbow, and elbow to hand
# both hands by pose, counted from the farmer's left column and foot row; None: that hand rests on the hip or hangs
REST = dict(near=(3.8, -6.2), far=(6.6, -5.6))
HANDS = {0: dict(near=(9.4, -14.4), far=(6.6, -14.6)), 6: dict(near=(8.6, -11.4), far=(7.4, -13.6)), 7: dict(near=(8.2, -11.0), far=(8.0, -14.0)), 8: REST,
         16: None, 28: REST, 29: dict(near=(8.2, -11.0), far=(8.0, -14.0)), 30: dict(near=(8.6, -11.4), far=(7.4, -13.6)), 31: dict(near=(9.4, -13.6), far=(6.6, -14.0))}
STEPS = dict(near=(-1, 1), far=(1, 3))


def limb(T, a, c, out, tones):
    """An arm of two bones of one length; the elbow goes to the side `out`. The build stops when a hand is out of reach."""
    d = float(np.hypot(c[0] - a[0], c[1] - a[1]))
    assert d <= 2 * BONE + .02, ('out of reach', a, c, d)
    h = np.sqrt(max(0, BONE ** 2 - d * d / 4))
    e = ((a[0] + c[0]) / 2 - out * h * (c[1] - a[1]) / d, (a[1] + c[1]) / 2 + out * h * (c[0] - a[0]) / d)
    T.put(along(a, e, .62) | along(e, c, .62), *tones['sleeve'])
    T.dot(np.floor(c[0]), np.floor(c[1]), *tones['hand'])
    T.dot(np.floor(c[0]) + 1, np.floor(c[1]), *tones['hand'])
    return e


def farmer(T, x, foot, p, near):
    """One of the two halves of the farmer: the far arm and far leg, or everything before them."""
    H = at_pose(HANDS, p)
    walk = H is None
    fx = {w: foot_at(*STEPS[w], p) for w in STEPS}
    if walk:
        H = {w: ((4.4 if w == 'near' else 5.0) - .8 * np.clip(fx[w][0], -3, 3), -5.4 - .2 * abs(np.clip(fx[w][0], -3, 3))) for w in STEPS}
    w = 'near' if near else 'far'
    dx, up = fx[w]
    for y in range(foot - 6, foot + 1 - up):                                  # the leg: jeans, then a rubber boot
        u = (y - foot + 6) / 6
        c = int(np.floor(x + 2.2 + dx * .9 * u + (1 if up and .3 < u < .8 else 0) + .5))
        k = foot - up - y
        s = ('oh_elmbark', 5.2 if near else 3.6) if k <= 1 else ('oh_denim', 3.4 if near else 2.4)
        for i in range(0, 3 if k == 0 else 2):
            T.dot(c + i, y, *s)
    a = (x + (3.2 if near else 4.6), foot - 10.9)
    tones = dict(sleeve=('oh_paint_cream', 7.4 if near else 5.2), hand=('oh_skindeep', 5.6 if near else 4.6))
    if near:
        T.sprite(BODY[:-1], x, foot - 6, FARMER)
        c = (x + H['near'][0], foot + H['near'][1])
    else:
        c = (x + H['far'][0], foot + H['far'][1])
    limb(T, a, c, 1, tones)


# ---- small things
BIRD = {'on': ['.rr.', 'rkwb', '.wk.', '.kk.', '.kk.', '..k.'], 'back': ['.rr..', 'rkwb.', '..wk.', '..kk.', '..kk.', '...k.'],
        'fly': ['kk....', '.kwkrr', '..kkwb', '..kk..']}
PLUME = dict(r=('oh_cloth_red', 5.0), k=('oh_blackiron', 1.0), w=('oh_lastsnow', 8.4), b=('oh_blackiron', 3.4))
KNOCKS = (2, 4, 6, 11, 13)


def bird(T, p, art, gone):
    """A pileated woodpecker on the left of the trunk: two short bursts of knocks; when the wood starts to move it flies on ahead and comes back into view on the next tree."""
    y = 17 if art else 21
    if p < START or p >= 27:
        x = 57 + (0 if p < START else 48 - at_pose(GONE, p))
        k = 'on' if p in KNOCKS else 'back'
        T.sprite(BIRD[k], x - (k == 'back'), y, PLUME)
    elif p < START + 2:
        i = p - START
        T.sprite(BIRD['fly'], 56 + 4 * i, y - 3 - 3 * i, PLUME)


def veil(im, spots):
    """Steam and breath: spots of (column, row, share of pale mist)."""
    white = np.array(rgb(pk.shade('oh_lastsnow', 9.0)), float)
    for x, y, a in spots:
        x, y = int(np.floor(x)), int(np.floor(y))
        if 0 <= x < N and 0 <= y < N:
            im[y, x] = im[y, x] * (1 - a) + white * a


def steam(p, foot):
    """A thin wisp from the hatch: one bending thread that thins out on its way up and ends before it reaches the date."""
    out = []
    for h in range(18):
        y = foot - 14 - h
        x = 13.5 + (.4 + .09 * h) * np.sin(.55 * h - p * np.pi / 4)
        a = .75 * (1 - h / 18) * (.75 + .25 * np.sin(.9 * h - p * np.pi / 4))
        out += [(x, y, a), (x + 1, y, .55 * a)]
    return [s for s in out if s[1] >= 29]


BREATH = {0: ((0, 0, .6), (1, 0, .4)), 1: ((1, 0, .6), (2, 0, .5), (2, -1, .5)), 2: ((2, -1, .5), (3, -1, .4), (3, -2, .3)), 3: ((3, -2, .3), (4, -2, .2))}


def shafts(art):
    """Long soft light that comes down between the trunks from the left, wider toward us."""
    f = PLAN[art]['floor']
    out = np.zeros((N, N))
    for x, w, by in ((2, 4, .6), (20, 6, .9), (40, 4, .7), (52, 6, .8)):
        m = x + (YY - f + 16) * .55
        out += by * (np.abs(XX - m) < w / 2 + (YY - f + 16) * .06) * (YY > f - 13)
    return out


def scene(p, art):
    p %= BEATS
    P = PLAN[art]
    gone = at_pose(GONE, p)
    im = np.zeros((N, N, 3))
    T, B = Tones(), Tones()
    sky(T, art)
    far_wood(T, art, int(round(gone * FAR / ROUND)))
    T.lift(T.isa('oh_sunwood'), shafts(art))
    near_wood(T, art, gone)
    T.lay(im)
    im = haze(im, art)
    f, root = P['foot'], P['root']
    T = Tones()
    ground(T, art, gone)
    near_wood(B, art, gone)
    T.put((B.step >= 0) & (YY >= P['floor'] - 2), 'oh_maplebark', B.step - np.clip((YY - P['floor']) / 3, 0, 1) * 1.6)
    held = p < 7 or p >= 30
    lid = 'up' if 2 <= p < 8 else 'on'
    if gone < 48:
        for x in (8 - gone, 56 - gone):
            if not (held and x == 8):
                bucket(T, x, root - 9, 'on' if x != 56 else lid)
            else:
                T.put(box(x, root - 10, x + 3, root - 10), 'oh_steel', 5.0)
    for x in (104 - gone,) if gone > 40 else ():
        bucket(T, x, root - 9, 'on')
    if gone == 48:
        for x in (8, 56):
            if x == 56 or not held:
                bucket(T, x, root - 9, 'on')
            else:
                T.put(box(x, root - 10, x + 3, root - 10), 'oh_steel', 5.0)
    floor = T.isa('oh_leaflitter')
    T.lift(floor, .8 * shafts(art))
    for x, y, a, b in ((37, f - 1, 17, 2.2), (15, f, 8, 1.4), (4, f, 4, 1.2)):                      # the shade under horses, sled and farmer
        T.lift(((((XX + .5 - x) / a) ** 2 + ((YY - y) / b) ** 2) < 1) & floor, -1.2)
    bird(T, p, art, gone)
    farmer(T, 1, f, p, False)
    head = 'drink' if 2 <= p < 8 else 'reach' if p in (1, 8) else 'rest'
    horse(T, 'grey', 20, f - 2, p, 'rest')
    horse(T, 'bay', 30, f, p, head, (0 if p in (4, 5) else -1) if head == 'drink' else 0)
    if head == 'drink':                                                       # the near wall of the bucket stands before the muzzle
        bucket(T, 56, root - 9, None, 1)
    sled(T, 9, f)
    trace(T, (44, f - 13), (31, f - 11), .8)
    trace(T, (31, f - 11), (22, f - 3), .8)
    if held:
        if p >= 30 or p == 6:
            bucket(T, 8, f - 16 if p == 31 else f - 15, None)
        else:
            T.sprite(TIP, 8, f - 15, IRON)
    if p < 5:                                                                 # the sap: a thin clear stream into the hatch
        for y in range(f - 15, f - 12):
            T.dot(12, y, 'oh_meltice', 8.6 if (y + p) % 3 else 7.0)
        if p < 3:
            T.dot(12, f - 16, 'oh_meltice', 8.0)
    farmer(T, 1, f, p, True)
    if 9 <= p < 15:                                                           # a drop at the lip, and its fall
        T.dot(52, f - 15 + (0 if p < 12 else 3 * (p - 11)), 'oh_meltice', 9.4)
    T.lay(im)
    mist = steam(p, f)
    if not 1 <= p <= 9:
        mist += [(56 + u, f - 17 + v, a) for u, v, a in BREATH.get(p % 8, ())]
    veil(im, mist)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'sap run')


if __name__ == '__main__':
    skies = {'low sun': [(y, pk.shade('oh_springsun', float(sky_steps(SKY[False], y)))) for y in (0, 27)]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
