"""sandhills-mailbox: a sand track winds over grass-covered dunes to one mailbox on a leaning post, where a child on a pony waits for a far plume of dust while the shadows of clouds slide over the hills; one of the Nebraska series, held for 21 March 2029, on a 64x64 LED panel.

The picture. Noon at the end of a mail route in the Nebraska Sandhills. Six long ridges stand behind one another, each with a light and a shaded side, straw and olive near by, a third paler and bluer at the horizon, with two bare hollows of sand where the wind has broken the grass. A pale track comes over them in one soft S, thinner and tighter with distance, sinks behind each crest and comes out again a little shifted, and ends in a turning place in front. There stand a steel mailbox with a rounded top, a door at each end and a rust-red flag, on a post that leans, and a child in a pink jacket and a riding helmet on a dark brown pony with a cream mane. No name, no number and no writing anywhere.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The flag is up. Far off a car and its dust come along a crest, sink behind a dune, come up nearer and sink again; each time the child stands up in the stirrups to see, and the pony dozes on. The car swings round on the turning place and stops beside the box. An arm in a blue sleeve puts a letter in, lays the flag down and is gone. The child leans over the pony's neck, opens the near door and takes the letter out. The pony wants a bite of it; the child lifts it out of reach; the pony's nose comes up under the flag instead and pushes it upright. The child reads who has written and puts the letter with the others into the saddlebag.

How the loop closes. A flag that is up calls the carrier. The dust, by now at the farthest hill, stops, turns and comes back, which is where the loop began: flag up, box shut, dust coming, child waiting, pony asleep. The saddlebag shows the letters of other days in every pose, so the new one is not missed. Each of the three cloud shadows goes its own full way in one loop: what leaves on the right has come in again on the left, and every shadow lies at the end where it lay at the start.

The face. The sky is deep blue and still, in three close steps down to row 24 with the light text pair on them and a lighter band below; the farthest crest begins at row 29, and the dunes are packed closer together than on the art version. Dust, car, child, pony and box all stay below row 28. The art version opens the sky for three small clouds and gives the dunes nine rows more.

The clouds. The shadows belong to clouds overhead, outside the picture. There are three, each wider than twelve columns, soft at the edge and lying over several ridges; a far one crosses the panel more slowly than a near one, as it does for the eye. Ground under a shadow goes down by two steps of its own ramp.

Facts, each from a page that was read. The Encyclopedia of the Great Plains of the University of Nebraska: the large dunes are typically 120 to 300 feet high and one to five miles long. Nebraska Extension: up to 400 feet high, slopes as steep as 25 percent, one of the largest regions of dunes held by grass. The university's Sandhills site names needle-and-thread, prairie sandreed, sand bluestem and little bluestem as the common dune grasses, and Nebraska Extension in Lancaster County says that little bluestem begins to grow in late spring and keeps its dry leaves all winter: so in March the hills are straw with little green. The postal service's page on mailboxes: the floor of the box 41 to 45 inches above the ground, 6 to 8 inches back from the edge. A dealer's page for a large steel box with a front and a rear door: 8.5 inches wide, 10.6 high, 23.7 deep. The Pony of the Americas Club: 46 to 56 inches tall. The CDC growth table: 133 cm is the middle height at nine years. The Jeep Database: the small van long used for mail was 133 inches long, 68.5 wide and 68.7 high.

Sizes, 9 px to the metre for all that stands in front. The box floor is 10 px above the ground for 1.04 to 1.14 m; the pony 12 px at the withers for 1.3 m, within the range of the club.

Where it departs from them. The box is 9 by 6 px for 5 by 2.4, so that door and flag can be seen. The child's head is 8 px high for 2, as in the whole series, on a trunk of about 5, and with it the arm of 8 px. The car beside the box is 12 px wide for 16, a quarter small, so that the track and the box stay clear; the far cars and their dust are several times too large, or they would be less than one pixel. The dunes stand closer and steeper than 25 percent, and the whole drive takes ten seconds. The box has its door for the child at the back; most have one door only. A carrier would hardly turn round for a flag so far behind.

Set here: the ramps `ne_dunemid`, `ne_dunefar` and `ne_noondeep`, a deeper foot for the noon sky behind the date; `land` with DUNES, TRACK (made smooth by `way`), BLOWOUT and TUFTS; `shade` with CLOUDS; `drive` with DRIVE, CAR and `dust`; `mailbox`, `pony` with NECK, `child` with SEAT, and `arm` with `elbow`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'sandhills-mailbox'
FRAMES, SPEED = 48, 200
META = {"title": "The Last Mailbox", "category": "nature",
        "description": "Noon in the Nebraska Sandhills. Cloud shadows slide over dunes that wear grass instead of bare sand, and at the end of a long sand track stand one mailbox on a leaning post and a child on a pony. Far off, a small plume of dust. The mail car comes, leaves one letter, puts the flag down and goes. The pony only wants a bite of the letter, but its nose lifts the flag, and far away the dust turns round. "
                       "#sandhills #nebraska #pixelart"}
# the text pair of the series for dark skies, clock and date
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'ne_tapchrome': pk.make_ramp(['#1A1C2E', '#424C62', '#788498', '#AEB8C2', '#DEE2E2', '#FFFFFA']),
    'ne_dunenoon': pk.make_ramp(['#1C4A8E', '#3A78BC', '#6CA6D6', '#A4CCE2', '#D6E6E4', '#FCFCF0']),
    'ne_noondeep': pk.make_ramp(['#10356C', '#3A78BC', '#6CA6D6', '#A4CCE2', '#D6E6E4', '#FCFCF0']),
    'ne_dunegrass': pk.make_ramp(['#2A3440', '#525A48', '#84845A', '#B8AE76', '#E0D2A0', '#FCF4D4']),
    'ne_blowoutsand': pk.make_ramp(['#523E48', '#8A6A5A', '#BC9672', '#DEBE92', '#F4DEB8', '#FFF8E4']),
    'ne_dunemid': pk.make_ramp(['#2E3C4E', '#57655E', '#878E71', '#B9B58A', '#DFD6AC', '#FBF4D8']),
    'ne_dunefar': pk.make_ramp(['#32455D', '#5D7075', '#8B988A', '#BABDA0', '#DEDAB9', '#F9F5DD']),
    # ---- carried over through Ohio's opener from earlier series, colours unchanged
    'ne_drayhorse': pk.make_ramp(['#1C1020', '#46221E', '#7E4028', '#B46E3C', '#E0AA72', '#FCE8C4']),
    'ne_bigcloud': pk.make_ramp(['#44587E', '#7286A6', '#A4B2C4', '#D2D8DA', '#F2F0E6', '#FFFEF6']),
    'ne_wallpink': pk.make_ramp(['#4E1C4A', '#9A2C66', '#DA4E82', '#F4869A', '#FCC0B4', '#FFEADA']),
    'ne_wallblue': pk.make_ramp(['#1A2060', '#28429C', '#3E74C6', '#74A8DC', '#B4D4E4', '#F0F4E8']),
    'ne_chocolate': pk.make_ramp(['#140A10', '#2C161A', '#4C2822', '#74422E', '#A87450', '#E0B894']),
    'ne_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'ne_paint_red': pk.make_ramp(['#340E2C', '#6E1A32', '#B02E34', '#DE523E', '#F6966E', '#FFDAB8']),
    'ne_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'ne_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'ne_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'ne_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'ne_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'ne_oakbark': pk.make_ramp(['#1C1826', '#38303A', '#5C4E50', '#867668', '#B6A488', '#E8D8B4']),
})
# drawn in quarter steps
FINE = ('ne_dunenoon', 'ne_noondeep', 'ne_dunegrass', 'ne_dunemid', 'ne_dunefar')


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


# ---- the plan of each version
def at_pose(table, p):
    """The entry of a table {first pose: value} that holds at pose p."""
    return table[max(k for k in table if k <= p)]


SKY = {True: ((0, 8, 14, 19, 24), (.2, .8, 1.8, 3.4, 5.0)), False: ((0, 7, 8, 15, 16, 24, 26, 28, 30), (0, 0, .25, .25, .5, .5, 1.2, 2.6, 3.8))}
# the ridges from far to near: crest as (columns, rows), ramp, step, the column where the light side meets the shaded one, how strong the two differ
DUNES = {
    True: (((0, 11, 24, 34, 50, 63), (21.6, 20.2, 21.4, 21.9, 19.6, 20.8), 'ne_dunefar', 6.1, 14, .5),
           ((0, 18, 34, 52, 63), (25.6, 25, 24.6, 22.8, 23.8), 'ne_dunefar', 5.2, 50, .5),
           ((0, 12, 28, 48, 63), (28.6, 27.2, 29.4, 27.6, 26.8), 'ne_dunemid', 5.8, 13, .8),
           ((0, 12, 24, 38, 52, 63), (35.6, 35.4, 33.6, 30.6, 31.4, 33.6), 'ne_dunegrass', 4.7, 37, .8),
           ((0, 8, 18, 30, 44, 63), (40, 40.6, 42.4, 45, 47.6, 46), 'ne_dunegrass', 5.0, 7, .7),
           ((0, 14, 28, 45, 63), (50, 51, 52.6, 54.6, 53.4), 'ne_dunegrass', 5.6, 60, .3)),
    False: (((0, 11, 24, 34, 50, 63), (30.3, 29.2, 30.2, 30.5, 28.7, 29.6), 'ne_dunefar', 6.1, 14, .5),
            ((0, 18, 34, 52, 63), (32.4, 32, 31.8, 30.7, 31.4), 'ne_dunefar', 5.2, 50, .5),
            ((0, 12, 28, 48, 63), (34.8, 33.8, 35, 33.6, 33), 'ne_dunemid', 5.8, 13, .8),
            ((0, 12, 24, 38, 52, 63), (39.4, 39.2, 37.8, 35.4, 35.8, 37.6), 'ne_dunegrass', 4.7, 37, .8),
            ((0, 8, 18, 30, 44, 63), (43, 43.4, 44.8, 46.8, 48.6, 47), 'ne_dunegrass', 5.0, 7, .7),
            ((0, 14, 28, 45, 63), (50.4, 51, 52.6, 54.6, 53.4), 'ne_dunegrass', 5.6, 60, .3))}
# the sand track on each ridge, from its crest down: column, how far down to the next crest (0..1), half width
TRACK = {1: ((38, 0, .5), (32, .3, .5), (26, .62, .5), (22, 1.2, .6)), 2: ((17, 0, .6), (17.4, .35, .7), (20, .72, .8), (25.5, 1.15, .9)), 3: ((28, 0, .9), (29.4, .24, 1.0), (26.4, .55, 1.2), (19.6, 1.1, 1.5)),
         4: ((16.4, 0, 1.7), (13.4, .3, 2.0), (12.4, .62, 2.6), (13.4, 1.1, 3.6))}
YARD = ((0, 13.2, 4.2), (4, 13, 6.0), (8, 12, 8.4), (14, 10, 10.6))
G = 60                                                                        # the row the hooves, the post and the wheels stand on


def crest(d):
    """The first row of a dune in every column: a smooth curve through its points."""
    xs, ys = np.array(d[0], float), np.array(d[1], float)
    i = np.clip(np.searchsorted(xs, np.arange(N), side='right') - 1, 0, len(xs) - 2)
    t = (np.arange(N) - xs[i]) / (xs[i + 1] - xs[i])
    t = t * t * (3 - 2 * t)
    return ys[i] * (1 - t) + ys[i + 1] * t


def along(a, b, r):
    """The pixels within r of the line from a to b."""
    vx, vy = b[0] - a[0], b[1] - a[1]
    t = np.clip(((XX - a[0]) * vx + (YY - a[1]) * vy) / max(1e-6, vx * vx + vy * vy), 0, 1)
    return np.hypot(XX - a[0] - t * vx, YY - a[1] - t * vy) <= r


def way(d, below, points):
    """The track of one ridge as a smooth curve: an array of (column, row, half width) from its crest down."""
    x, f, r = (np.array(v, float) for v in zip(*points))
    c, n = crest(d), crest(below)
    at = np.arange(N)
    y = np.interp(x, at, c) * (1 - f) + np.interp(x, at, n) * f
    q = np.stack([x, y, r], 1)
    q = np.vstack([2 * q[0] - q[1], q, 2 * q[-1] - q[-2]])
    out = []
    for i in range(1, len(q) - 2):
        for t in np.arange(12) / 12:
            a, b, e, h = q[i - 1:i + 3]
            out.append(.5 * (2 * b + (e - a) * t + (2 * a - 5 * b + 4 * e - h) * t ** 2 + (3 * b - a - 3 * e + h) * t ** 3))
    return np.array(out + [q[-2]])


# the shadows of three clouds that stand outside the picture, large enough to lie over several ridges: middle column at pose 0, middle row (art, face), half length, half depth (art, face), the way they go in one loop
DEEP = 2.0                                                                    # how many steps the ground goes down under a cloud
CLOUDS = ((44, (25.5, 32.5), 11, (4.6, 3.0), 64), (4, (36.5, 40), 16, (6.5, 4.6), 88), (60, (55, 55.5), 21, (7.5, 6.5), 120))


def shade(art, p):
    """How deep (0..1) the shadows of the clouds lie at pose p. A far one goes slower, as it does for the eye; each has gone its own full way after one loop."""
    out = np.zeros((N, N))
    for x, y, rx, ry, go in CLOUDS:
        dx = (XX - x - go * p / BEATS + go / 2) % go - go / 2
        dy = YY - y[not art]
        d = np.minimum(np.hypot(dx / rx, dy / ry[not art]), np.hypot((dx - rx * .5) / (rx * .62), (dy + ry[not art] * .45) / (ry[not art] * .8)))
        out = np.maximum(out, np.clip((1.12 - d) / .34, 0, 1))
    return out


def land(T, art, k, p):
    """One ridge with its light and its shaded side, its track and the shadows that slide over it."""
    d = DUNES[art][k]
    c = crest(d)
    low = YY - c[None, :]
    on = YY >= np.round(c)[None, :]
    off = XX - d[4] - low * (1.1 if k % 2 else 1.6) - 1.5 * np.sin(low / 3.1 + k)   # from the line that runs down from the top: light to its left, shade to its right
    side = np.where(off < 0, np.exp(off / 22), -np.exp(-off / 26)) * np.clip(np.abs(off) / 1.6, .25, 1)
    tone = d[3] + d[5] * side - .035 * low + .4 * (np.round(low) < 1)
    s = shade(art, p)
    if k > 2:
        tone = tone + .55 * (vn(XX / 2.6 + 9 * k, YY / .8, 1.0, 51) - .5)
    T.put(on, d[2], tone - DEEP * s)
    sand = 5.3 - 1.3 * s
    for x0, below, rx, ry in BLOWOUT.get(k, ()):                              # a bare hollow: a dark lip of turf above, sand below
        y0 = c[x0] + below
        dip = YY - y0 - .22 * (XX - x0) + 1.2 * ((XX - x0) / rx) ** 2         # it hangs in the slope like a shallow bowl
        e = ((XX - x0) / rx) ** 2 + (dip / ry) ** 2 + .3 * (vn(XX / 1.7, YY / 1.7, 1.0, 77 + k) - .5)
        T.lift(on & (e < 1.7) & (dip < 0), -1.3)
        T.put(on & (e < 1), 'ne_blowoutsand', sand + .9 + .8 * np.clip(dip / ry, -1, 1))
    if k == 5:
        r0 = [r for r, _, _ in YARD]
        mid, half = np.interp(low, r0, [m for _, m, _ in YARD]), np.interp(low, r0, [h for _, _, h in YARD])
        off = np.abs(XX - mid) + .9 * (vn(XX / 2.0, YY / 1.4, 1.0, 83) - .5)
        T.put(on & (off <= half), 'ne_blowoutsand', sand + .3 - .6 * np.clip(1 - np.abs(off - half * .56) / (.16 * half + .5), 0, 1) - .5 * (off > half - 1))
    if k in TRACK:
        pts = way(d, DUNES[art][k + 1], TRACK[k])
        for a, b in zip(pts, pts[1:]):
            T.put(on & along(a, b, a[2]), 'ne_blowoutsand', sand + (.7 if k < 3 else .3))
    for x, y, i in TUFTS.get(k, ()):
        u = d[3] - 1.6 * float(s[y, min(x + 1, N - 1)])
        T.sprite(TUFT[i], x, y, {'v': (d[2], u + 1.1), 'u': (d[2], u + .2), 't': (d[2], u - 1.2)})


BLOWOUT = {3: ((59, 4.4, 4.2, 1.8),), 4: ((3, 3.6, 5.0, 1.6),)}                  # middle column, rows below the crest, half width, half height
TUFT = (['v..v.', '.vuv.', 'uuut.', '.tt..'], ['v.v', 'uut', '.t.'], ['.v.v', 'vuuu', 'uttt'], ['v.', 'ut'])   # last year's grass: pale tips v, stems u, foot t
TUFTS = {5: ((24, 61, 2), (30, 60, 1), (58, 58, 0), (34, 62, 3), (60, 62, 1), (47, 63, 1), (23, 56, 3), (0, 53, 3), (37, 57, 3)), 4: ((25, 50, 3), (29, 49, 1), (9, 49, 3)), 3: ((55, 47, 1), (61, 45, 3))}


# ---- the mail car and its dust, painted between the dunes, so that nearer ones hide them
VAN = {'w': ('ne_bigcloud', 6.0), 'v': ('ne_bigcloud', 3.8), 'V': ('ne_bigcloud', 2.6), 'g': ('ne_steel', 1.6), 'h': ('ne_steel', .4), 'a': ('ne_paint_red', 3.4), 'l': ('ne_bigcloud', 8.0), 'k': ('ne_steel', .4), 'y': ('ne_steel', 3.0)}
CAR = {'tiny': ['ww', 'kk'],
       'small': ['.www.', 'wgggw', 'wwwww', 'k...k'],
       'mid': ['.wwwww.', 'wgggggw', 'wgggggw', 'wwwwwww', 'vvvvvvv', 'kk...kk'],
       'front': ['..wwwwww..', '.wggggggw.', '.wgghgggw.', '.wggggggw.', 'wwwwwwwwww', 'wlwyyyywlw', 'wvwyyyywvw', 'vvvvvvvvvv', 'kk......kk'],
       'side': ['..wwwwwwwwww......', '.wwwwwwwwwwww.....', '.wgggwgggwgggw....', '.wgggwgghwggggw...', '.wwwwwwwwwwwwwwww.', '.wwwwvwwwwwwwwwwwl', '.wwwwvwwwwwwwwwwww', '.vvkkkvvvvvvkkkvvv', '..kkykk....kkykk..', '...kkk......kkk...'],
       'back': ['..wwwwwwww..', '.wwwwwwwwww.', '.wggggggggw.', '.wgggggghgw.', '.wgggggghgw.', 'wwwwwwwwwwww', 'wwwwwvwwwwww', 'awwwwvwwwwwa', 'avvvvvvvvvva', 'VVVVVVVVVVVV', 'kk........kk', 'kk........kk']}
# the drive: at each pose the view, the ridge it is on, how far down the track there (0..1; on the nearest ground column and row); its dust: length to the right (left when negative; 0: straight behind it), height
DRIVE = {0: ('tiny', 1, .34, 10, 4), 1: ('tiny', 1, .46, 10, 4), 2: ('tiny', 1, .58, 10, 4), 3: ('', 1, .78, 9, 4), 4: ('', 2, .12, 6, 2), 5: ('small', 2, .1, 10, 3), 6: ('small', 2, .42, 8, 3), 7: ('', 3, .1, -6, 3),
         8: ('small', 3, .3, 7, 4), 9: ('', 4, .04, 7, 3), 10: ('mid', 4, .22, 9, 4), 11: ('mid', 4, .75, 0, 5), 12: ('front', 5, (13, 54), 0, 5), 13: ('side', 5, (11, 57), -9, 4), 14: ('back', 5, (13, 60), -8, 2), 15: ('back', 5, (13, 60), 0, 0),
         19: ('mid', 5, (13, 52), 0, 3), 20: ('mid', 4, .5, 0, 5), 21: ('small', 4, .08, -7, 4), 22: ('small', 3, .4, -9, 4), 23: ('small', 2, .4, 8, 3), 24: ('', 1, .8, -8, 3), 25: ('tiny', 1, .56, -10, 4), 26: ('tiny', 1, .42, -10, 4),
         27: ('tiny', 1, .3, -8, 3), 28: ('tiny', 1, .24, 0, 2), 29: ('tiny', 1, .22, 4, 2), 30: ('tiny', 1, .24, 6, 3), 31: ('tiny', 1, .28, 8, 4)}


def dust(T, x, foot, long, high, wide, p):
    """A low pale wedge of dust that starts at the wheels and trails off along the way the car came."""
    if not high:
        return
    if long:
        u = (XX - x) / long
        top = high * np.clip(3.4 * u + .25, 0, 1) * np.clip(1.25 - u, 0, 1) ** .7
    else:
        u = np.abs(XX - x) / (wide * .5 + 3)
        top = high * np.clip(1.25 - u, 0, 1) ** .5
        u = u * .7
    top = np.where((u >= 0) & (u <= 1.1), top + 1.1 * (vn(XX / 1.9 + p * 1.7, XX * 0 + p * .6, 1.0, 91) - .5), 0)
    up = foot - YY
    on = (up >= 0) & (up < np.round(top))
    T.put(on, 'ne_blowoutsand', np.where(up >= np.round(top) - 1, 8.4, 7.6) - 1.2 * np.clip(u, 0, 1))


def drive(T, art, k, p):
    """What is on dune k of the car and its dust."""
    look, on, at, long, high = at_pose(DRIVE, p)
    if on != k:
        return
    if k < 5:
        pts = way(DUNES[art][k], DUNES[art][k + 1], TRACK[k])
        at = pts[int(round(at * (len(pts) - 1)))]
    x, foot = int(round(at[0])), int(round(at[1]))
    rows = CAR.get(look, ('..',))
    dust(T, x, foot, long, high, len(rows[0]), p)
    if look:
        if k == 5:
            under(T, x - len(rows[0]) // 2, x + len(rows[0]) // 2 - 1, foot)
        T.sprite(rows, x - len(rows[0]) // 2, foot, VAN)


# ---- the mailbox
BOX = ['.wwwwwww.', 'dLWWWWWWq', 'dDaaaaaaq', 'dDbbbbbbq', 'dDccccccq', 'dDgggggg.']
STEEL = {'w': ('ne_tapchrome', 8.4), 'W': ('ne_tapchrome', 8.8), 'a': ('ne_tapchrome', 7.4), 'L': ('ne_tapchrome', 7.4), 'b': ('ne_tapchrome', 6.4), 'c': ('ne_tapchrome', 5.4), 'g': ('ne_tapchrome', 3.8), 'd': ('ne_tapchrome', 7.0), 'D': ('ne_tapchrome', 3.0), 'q': ('ne_tapchrome', 3.4)}
RUST = ('ne_paint_red', 3.8)
BX = 22                                                                       # the first column of the box; it fills the rows 45 to 50
FLAG = {0: ((25, 48), (26, 48), (27, 48), (28, 47), (28, 48), (29, 47), (29, 48), (30, 47), (30, 48)), 1: ((25, 48), (26, 48), (26, 47), (27, 47), (27, 46), (28, 46), (28, 45), (29, 45), (30, 45), (28, 44), (29, 44), (30, 44), (29, 43), (30, 43)),
        2: ((25, 48), (25, 47), (25, 46), (25, 45), (25, 44), (25, 43), (26, 43), (25, 42), (26, 42), (27, 42), (25, 41), (26, 41), (27, 41))}   # down, half way, up


def mailbox(T, p):
    """The box on its leaning post, its two doors and its flag."""
    for i in range(10):
        x = 28 - .28 * i
        T.dot(x, 51 + i, 'ne_oakbark', 5.4)
        T.dot(x + 1, 51 + i, 'ne_oakbark', 2.6)
    T.sprite(BOX, BX, 50, STEEL)
    if p in (15, 16):
        T.put(box(BX, 46, BX, 49), 'ne_tapchrome', .8)
        T.put(box(BX - 1, 50, BX, 50), *STEEL['d'])
    if p in (21, 22):
        T.put(box(BX + 8, 46, BX + 8, 49), 'ne_tapchrome', .8)
        T.put(box(BX + 8, 50, BX + 9, 50), *STEEL['d'])
    for x, y in FLAG[at_pose({0: 2, 17: 0, 23: 1, 24: 2}, p)]:
        T.dot(x, y, *RUST)


# ---- the pony, facing left, on the spot
PX = 39
COAT = {'h': ('ne_chocolate', 4.2), 'l': ('ne_chocolate', 5.4), 'd': ('ne_chocolate', 3.0), 'k': ('ne_chocolate', .8), 'f': ('ne_chocolate', 2.0), 'm': ('ne_paint_cream', 7.6), 'n': ('ne_paint_cream', 4.8),
        'z': ('ne_chocolate', .2), 'Z': ('ne_chocolate', 2.4), 'v': ('ne_chocolate', 6.4), 'o': ('ne_chocolate', 1.0), 's': ('ne_drayhorse', 5.8)}
TRUNK = ['...llhhhhhlll.....',
         '..lhhhhhhhhhhhhm..',
         '.lhhhhhhhhhhhhhmm.',
         '.hhhhhhhhhhhhhhnmm',
         '.hhhhhhhhhhhhhdnmm',
         '.hhhhdddddd.hhdnmm',
         '.lhd.ff...f.lhdnmm',
         '.lh..f....f..lhnm.',
         '.ll..f....ff.llnm.',
         '.hd..f.....f..hd..',
         '.ld..f.....f..ld..',
         '.kk..k.....k..kk..']
NECK = {'doze': (31, 57, ['.....k.......',
                          '...mmhmmmmm..',
                          '..hmmhhmmmm..',
                          '..hmhhhmmmmmm',
                          '.hhZhhshmmmmh',
                          '.hhhhshhmmhhh',
                          '.hhhshhhhmhhh',
                          'vhhssh.hhhhhh',
                          'vvhhh........',
                          'ovhd.........',
                          '.od..........']),
        'up': (31, 54, ['.....k.k....',
                        '...mmhmm....',
                        '..hmmhhmmm..',
                        '.hhzhhsmmmm.',
                        'vhhhhshhmmmm',
                        'vvhsshhdmmmh',
                        '.odhh..hhmhh',
                        '.......hhhhh',
                        '........hhhh',
                        '........hhhh']),
        'push': (31, 54, ['......k.k...',
                          '....mmhmm...',
                          'vvhmzhhmmm..',
                          'vvhhhshmmmm.',
                          'ovhhhshmmmmm',
                          '..ddssddmmmm',
                          '......ddhmhh',
                          '.......hhhhh',
                          '.......hhhhh',
                          '........hhhh',
                          '........hhhh'])}
NOD = {0: 'doze', 22: 'up', 23: 'push', 26: 'up', 27: 'doze'}


def under(T, x0, x1, y):
    """The small noon shadow under what stands on the ground."""
    T.lift(((XX - (x0 + x1) / 2) / ((x1 - x0) / 2 + .8)) ** 2 + ((YY - y - .4) / 1.6) ** 2 < 1, -1.5)


BIT = {'doze': (34, 54), 'up': (34, 50), 'push': (35, 49)}


FLICK = ((55, 50), (56, 50), (56, 51), (57, 51), (58, 51), (58, 52), (59, 52), (59, 53))   # the tail swishes


def pony(T, p):
    T.sprite(TRUNK, PX, G, COAT)
    if p in (4, 18, 28):
        for x, y in FLICK:
            T.dot(x, y, *COAT['m'])
    x, y, rows = NECK[at_pose(NOD, p)]
    T.sprite(rows, x, y, COAT)
    x, y = at_pose(HOLD, p)
    bx, by = BIT[at_pose(NOD, p)]
    n = int(max(abs(bx - x + 1), abs(by - y - 2)))
    for i in range(n + 1):                                                    # the reins, one dark line from the far hand to the bit
        T.dot(x - 1 + (bx - x + 1) * i / n, y + 2 + (by - y - 2) * i / n, 'ne_chocolate', .2)


# ---- the child on it, facing left
KID = {'t': ('ne_cloth_teal', 5.4), 'T': ('ne_cloth_teal', 6.8), 'q': ('ne_cloth_teal', 3.4), 'r': ('ne_hair', 1.0), 's': ('ne_skin', 6.6), 'S': ('ne_skin', 7.0), 'e': ('ne_hair', .2), 'm': ('ne_skin', 6.5), 'P': ('ne_denim', 4.4), 'p': ('ne_denim', 2.6), 'B': ('ne_drayhorse', 6.2), 'b': ('ne_drayhorse', 4.4), 'y': ('ne_tapchrome', 7.0)}
HEAD = ['..TTTT..',
        '.tTTttt.',
        '.tttttqq',
        '.rrsSSS.',
        '.rrsSeS.',
        '.rrsSSSS',
        '.rrsmmS.',
        '..rsSSS.']
PINK, LIT, FOLD, DIM = ('ne_wallpink', 3.4), ('ne_wallpink', 4.8), ('ne_wallpink', 1.8), ('ne_wallpink', 2.6)
HAND, FAR = ('ne_skin', 6.8), ('ne_skin', 5.8)
LEG = ['...PPPp', '..PPPPp', '.PPPPp.', '.PPp...', '.Bb....', 'BBb....', '.yy....']                               # the near leg from hip to boot, the toe in the stirrup
ARMS = {}                                                                     # the length of every arm drawn, from shoulder to hand


def elbow(a, c, bone, side):
    """The elbow between shoulder a and hand c for two bones of one length; side: 1 to the right of the way from a to c, -1 to the left."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = float(np.hypot(dx, dy))
    if d > 2 * bone:
        raise ValueError(f'the hand at {c} is out of reach: {d:.1f} px for two bones of {bone}')
    h = float(np.sqrt(bone ** 2 - d * d / 4)) * side
    return (a[0] + c[0]) / 2 - dy / d * h, (a[1] + c[1]) / 2 + dx / d * h


def arm(T, who, a, c, bone, side, cloth, edge, skin=HAND, grip=False):
    """A sleeve of two bones with a dark line under it, and at its end a hand of two by two pixels with a thumb, or closed round the reins."""
    b = elbow(a, c, bone, side)
    ARMS.setdefault(who, set()).add((round(2 * bone, 2), round(float(np.hypot(c[0] - a[0], c[1] - a[1])), 2)))
    on = along(a, b, .85) | along(b, c, .75)
    T.put(shifted(on, 0, 1), *edge)
    T.put(on, *cloth)
    to = -1 if c[0] < b[0] else 1
    x, y = int(round(c[0])), int(round(c[1]))
    for dx, dy in ((to, 0), (to, 1), (0, 1)) if grip else ((0, 0), (to, 0), (0, 1), (to, 1), (0, -1)):
        T.dot(x + dx, y + dy, *skin)


BONE = 4.1
# how the child sits: hip, shoulder line, first column and last row of the head
SEAT = {'sit': ((47.4, 47.6), (47.0, 45.6), 43, 43), 'stretch': ((47, 45.6), (46.6, 43.6), 42, 41), 'bend': ((46.6, 47.6), (43.6, 45.4), 38, 43), 'low': ((45.6, 47.4), (41, 45.6), 35, 44)}
POSE = {0: 'sit', 1: 'stretch', 4: 'sit', 5: 'stretch', 7: 'sit', 8: 'stretch', 9: 'sit', 20: 'bend', 21: 'low', 22: 'bend', 23: 'sit', 30: 'stretch'}
REACH = {0: (40.4, 45.7), 20: (36.5, 46.5), 21: (33, 46.5), 22: (36, 42.6), 23: (40, 43), 27: (50.5, 48.5), 28: (40.4, 45.7)}
HOLD = {0: (38, 46), 20: (38, 47), 22: (40.6, 47.4), 27: (38, 46)}                # the far hand, which keeps the reins
LETTER = {15: (19, 45), 16: (22, 46), 21: (31, 46), 22: (33, 41), 23: (36, 40), 27: (50, 48), 28: None}
CARRIER = {15: (19.8, 48.6), 16: (21, 48), 17: (24.2, 46.6)}                   # the hand that comes out of the car's window
PAPER = ('ne_paint_cream', 9.4)


def letter(T, x, y, wide=4):
    T.put(box(x, y, x + wide - 1, y + 2), *PAPER)
    if wide > 3:
        T.put(box(x + 1, y + 1, x + 2, y + 1), 'ne_paint_cream', 5.6)


def child(T, p):
    hip, neck, hx, hy = SEAT[at_pose(POSE, p)]
    hand = at_pose(REACH, p)
    T.put(box(51, 49, 53, 52), 'ne_drayhorse', 5.6)                           # the saddlebag with the letters of other days
    T.put(box(51, 52, 53, 52), 'ne_drayhorse', 3.4)
    T.put(box(51, 48, 52, 48), *PAPER)
    T.put(box(43, 49, 50, 49), 'ne_drayhorse', 5.0)                           # saddle and girth
    T.put(box(47, 50, 47, 54), 'ne_drayhorse', 3.4)
    T.put(box(45, 55, 46, 55), 'ne_drayhorse', 3.2)                           # the far foot, under the belly
    up = int(round(47.6 - hip[1]))
    far = at_pose(HOLD, p)
    arm(T, 'child far', (neck[0] - 1, neck[1] - .3), far, BONE, -1, DIM, FOLD, FAR, True)
    T.put(along(hip, neck, 2.2) & (YY < 49 - up), *PINK)
    T.put(along(hip, neck, 2.2) & (YY < 49 - up) & ~shifted(along(hip, neck, 2.2), -1, 0), *DIM)
    T.sprite(LEG[:1] * up + LEG, 41, 54, KID)
    T.sprite(HEAD, hx, hy, KID, flip=True)
    at = at_pose(LETTER, p) if p >= 21 else None
    if at:
        letter(T, *at, 3 if p == 21 else 4)
    a = (neck[0], neck[1] - .3)
    arm(T, 'child', a, hand, BONE, -1 if hand[0] < a[0] else 1, LIT, FOLD, grip=p < 20 or p > 27)
    grass = T.name == T.index('ne_dunegrass')
    T.put(box(38, 42, 48, 50) & grass & ~(shifted(grass, 0, 1) | shifted(grass, 0, -1) | shifted(grass, 1, 0) | shifted(grass, -1, 0)), *FOLD)   # no lone pixel of hill between the arms


PUFFS = ((4, 15, ['...vv....', '.vvvvuv..', 'uuuuuuuuu', '.tttttt..']), (25, 17, ['..vv..', 'vvuuu.', '.ttttt']), (45, 13, ['....vvv....', '.vvvvvvuv..', 'vvuuuuuuuuu', '..tttttttt.']))   # the few clouds near the hills on the art version: first column, last row


def scene(p, art):
    p %= BEATS
    T = Tones()
    T.put(YY >= 0, 'ne_dunenoon' if art else 'ne_noondeep', whole(np.interp(YY, *SKY[art]), 4))
    if art:
        for x0, y, rows in PUFFS:
            T.sprite(rows, x0, y, {'v': ('ne_dunenoon', 9.4), 'u': ('ne_dunenoon', 7.6), 't': ('ne_dunenoon', 5.8)})
    for k in range(6):
        land(T, art, k, p)
        if k == 5:
            under(T, 39, 55, G)
            under(T, 25, 28, G)
            mailbox(T, p)
            if p in CARRIER:
                arm(T, 'carrier', (17.2, 50.0), CARRIER[p], BONE, 1, ('ne_wallblue', 3.4), ('ne_wallblue', 1.4))
                if p < 17:
                    letter(T, *LETTER[p], 4 if p == 15 else 2)
        drive(T, art, k, p)
    pony(T, p)
    child(T, p)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the last mailbox')


if __name__ == '__main__':
    skies = {'noon sky': [(y, pk.shade('ne_noondeep', float(np.interp(y, *SKY[False])))) for y in (0, 8, 16, 24)]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
