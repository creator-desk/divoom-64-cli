"""loess-hills-snow: a doe lays her chin on her friend's back at sunset until a white tail goes up under her nose; Iowa, for 13 February 2028, on a 64x64 LED panel.

The picture. We stand high on the Loess Hills of western Iowa and look north along them, a little to the west. The sun is just off the picture at the left. The hills are three narrow grass ridges one behind the other, each a step paler, their crests a sagging line of peaks and saddles. The west sides have the last sun, tawny grass turned to gold; the line of the shade wanders down each spur. Every slope is stepped: small natural terraces, each with a thread of snow on its tread, waving round the folds and breaking off. Between them and us is a hollow already out of the sun, with the same steps and a few tufts in it. At the left, far below, is the wide flat bottom land with a bend of the Missouri that holds the colour of the sky. Two white-tailed does stand on the nearest crest, whose end goes down in three of the same steps.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). Two does look at the sunset. The hind one steps up, lays her chin on the other's back and shuts her eyes. The front one's ear flicks, then her tail goes up, a big white flag, right under the sleeper's nose. She starts back, one hoof finds no crest, and she goes down the steps backwards, ears flat, in a little powder. The front one turns her head: what are you doing down there? The other climbs, slips two steps back, climbs again, and stands where she stood.

How the loop closes. Nobody leaves the picture and nothing is moved by hand: she slides down in view and climbs back in view. She then stands behind a warm back again, which is how it began. The snow on the steps is not worn off; only a few grains fly, and they fall where snow lies. The light does not change: ten seconds of a sunset show no difference, and a light that went to rose would have to jump back to gold.

The face. The horizon is lower and the ridges stay at row 24 or below, under clock and date. Clock and date stand on plain violet sky with the light text pair, and nothing changes at x 10-54 above row 28. The tale is the same in both versions.

Facts. The United States Geological Survey says the hills rise 200 feet above the flat plain, and calls their irregular crests peaks and saddles; a paper of the Iowa Academy of Science gives 60 to 90 m; the state's geological survey calls the crests narrow and crooked and the terrain sharpest within two to ten miles of the valley. The steps are called cat steps: the state's public television explains them by loess that stands when dry and slumps when wet, and an old bulletin of the Geological Survey gives them from a few inches to about ten feet. The state's Department of Natural Resources describes the grey brown winter coat, so warm that snow does not melt on it, and the white underside of the tail that is flashed when a deer is disturbed; bucks drop their antlers from the middle of January to the middle of March. Both animals here are does.

Sizes. The near deer: 11 px to the metre, a shoulder 11 rows high (1 m), 20 px from nose to tail, 19 rows with the ears. The near steps are 3 rows, 0.27 m, on a crest 45 px long. The far steps keep a pitch of 2-3 rows to be seen, which is many times too large for ridges some hundreds of metres off.

Where it departs from them. The hills are drawn steeper than they are. The steps are best seen on slopes that face west; here the deer's three lie on the lee end of the crest. The river lies several kilometres from most of the hills and is drawn nearer and wider.

Set here: the ramps ia_loesslit and ia_doe; `line`, `folded`, `steps`, `ridge` with `RIDGES`, `hollow` with `HOLLOW`, `plain` with `RIVER`, `near`, `ground_row`, `leg`, `deer` with `HEADS`, `TAILS` and `GAITS`, `powder`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'loess-hills-snow'
FRAMES, SPEED = 48, 200
META = {"title": "The Loess Hills", "category": "nature",
        "description": "Sunset on the Loess Hills of Iowa: knife-sharp grassy ridges, stepped by nature like stairs and dusted with snow, above the wide Missouri plain. Two deer share a crest, until one white tail goes up under the other one's nose. "
                       "#deer #iowa #pixelart"}
# the series' text pairs: dark for clear mornings, pale and pink skies; light for dusk, moonrise, night and lamplight
TEXT = ('#0A1844', '#4A0C28')
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'ia_creamsnow': pk.make_ramp(['#3E3A6C', '#6E6496', '#A494B4', '#D6C0BE', '#F4E2C6', '#FFF8E6']),
    'ia_loess': pk.make_ramp(['#382A48', '#6C5054', '#A47E56', '#D0A866', '#ECD098', '#FCF0D0']),
    'ia_sunset': pk.make_ramp(['#2A2C62', '#5E4A86', '#A8628A', '#E68868', '#FABE6E', '#FFEEB8']),
    'ia_doe': pk.make_ramp(['#1C1220', '#46303A', '#7A5A50', '#AC8664', '#DCB88A', '#FAEAD0']),
    'ia_loesslit': pk.make_ramp(['#3A2844', '#744A48', '#B47C48', '#E0AC5C', '#F6D48C', '#FFF0C6']),
    # ---- from Wisconsin (wi_*) and through it from earlier series, unchanged
    'ia_hillside': pk.make_ramp(['#1E2040', '#34355A', '#524E70', '#7A7086', '#AA9C9E', '#E0D2C2']),
})
# drawn in quarter steps
FINE = ('ia_creamsnow', 'ia_sunset', 'ia_loesslit',)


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

# hor: the far edge of the plain; shelf: the row the deer stand on, on top of the nearest crest
PLAN = {
    True: dict(hor=20, shelf=50, sky=[(0, .5), (6, 1.4), (12, 2.9), (17, 5.4), (20, 7.8)]),
    False: dict(hor=31, shelf=54, sky=[(0, .4), (12, 1.2), (25, 2.3), (27, 4.0), (29, 6.2), (31, 8.0)]),
}


def at_pose(table, p):
    return table[max(q for q in table if q <= p)]


def sky(T, art):
    P = PLAN[art]
    st = sky_steps(P['sky'], YY)
    glow = np.clip(1 - np.hypot((XX + 4) / 44.0, (YY - P['hor']) / (17.0 if art else 7.0)), 0, 1)
    T.put(YY < 64, 'ia_sunset', whole(st + 1.7 * glow, 4))
    for x0, x1, y, by in CLOUDS[art]:                                           # level drifts, lit from below by the sun outside the picture at the left
        t = (XX - x0) / (x1 - x0)
        on = (t >= 0) & (t <= 1) & (np.abs(YY - y - .9 * (vn(XX / 5.0, YY * 0 + y, 1.0, 5) - .5)) < 1.15 * np.sin(np.pi * np.clip(t, 0, 1)) ** .6)
        T.lift(on, by)
        T.lift(on & ~shifted(on, 0, -1), .9)


CLOUDS = {True: [(4, 31, 8, 1.2), (-9, 14, 13, 1.1), (24, 43, 14, .8)], False: []}


# ---- the plain and the river
def plain(T, art):
    """Bottom land under thin snow, seen from far above: fields as long level strips, a line of bare cottonwoods along the river, and the bend of the river with the sky in it."""
    H = PLAN[art]['hor']
    d = np.maximum(YY - H + .6, .3) * (1.0 if art else 1.35)
    on = YY >= H
    T.put(on, 'ia_creamsnow', whole(2.6 - .025 * d - .012 * XX, 4))
    far = 60.0 / d                                                              # share of the way off
    u, v = (XX - 26) * far / 14.0, np.log(d) * 3.2
    f = _hash(np.floor(u * .3 + 2.1 * np.floor(v)), np.floor(v), 3)
    T.put(on & (f > .66) & (d < (9 if art else 7)), 'ia_loess', whole(4.4 - .04 * d, 2))                   # stubble showing through
    T.lift(on & (f < .3) & (d < 9), -.5)
    T.lift(on & (d > 11) & (vn(XX / 11.0, YY / 1.4, 1.0, 9) > .70), .5)                # long low drifts nearer to us
    y0, k = RIVER[art]
    yy = YY - y0
    # the far arm comes from the horizon, turns at the right and passes off at the left, wider as it nears
    bank = np.zeros((N, N), bool)
    for part in (-.33, 0, .33):
        for (x, y, w), (x1, y1, w1) in zip(k, k[1:]):
            t = np.clip(((XX - x) * (x1 - x) + 9 * (yy + part - y) * (y1 - y)) / max(1e-6, (x1 - x) ** 2 + 9 * (y1 - y) ** 2), 0, 1)
            bank |= np.hypot((XX - x - t * (x1 - x)) / 2.6, yy + part - y - t * (y1 - y)) <= w + (w1 - w) * t
    bank &= on
    T.put((shifted(bank, 0, -1) | shifted(bank, 1, 0) | shifted(bank, 2, 0)) & on & ~bank & (vn(XX / 1.7, YY, 1.0, 8) > .5), 'ia_hillside', 3.6)
    T.put(bank, 'ia_sunset', whole(np.clip(8.8 - .055 * XX - .10 * yy, 6, 9.6), 4))
    T.lift(bank & shifted(~bank, 0, 1), -1.4)                                    # the far bank's shade in the water


RIVER = {True: (20, [(36, .6, .30), (24, 1.6, .42), (17, 3.0, .6), (22, 5.0, .85), (27, 7.0, 1.1), (22, 9.4, 1.35), (8, 11.2, 1.6), (-8, 11.8, 1.8)]),
         False: (31, [(38, .5, .28), (27, 1.0, .34), (18, 1.8, .42), (22, 2.9, .5), (25, 4.0, .66), (18, 5.2, .8), (6, 5.9, .9), (-8, 6.2, 1.0)])}


# ---- the ridges
# from far to near, each a grass hill whose crest climbs from the plain to the right in peaks and saddles.
# crest: (column, row) corners, rounded by `line`; folds: spurs (S) and gullies (G) in turn from left to right, each (column where it leaves the crest, columns it runs to the left for each row down);
# pitch: rows from one little step to the next; bow: rows a level step seems to hang down round a spur; air: how much rose evening air lies before it
RIDGES = {
    True: [
        dict(crest=[(27, 24), (31, 21), (35, 18), (38, 17), (41, 18), (45, 16), (49, 15), (64, 15)], foot=34, pitch=2, bow=.7, air=.50,
             folds=[('S', 38, .2), ('G', 41, .5), ('S', 60, .2)]),
        dict(crest=[(23, 34), (28, 30), (33, 26), (36, 23), (38, 21), (41, 20), (44, 21), (47, 22), (50, 20), (54, 19), (64, 20)], foot=44, pitch=3, bow=1.4, air=.24,
             folds=[('G', 24, .3), ('S', 42, .5), ('G', 46, .7), ('S', 60, .4)]),
        dict(crest=[(30, 38), (34, 33), (38, 28), (41, 25), (44, 24), (46, 25), (48, 25), (51, 22), (54, 18), (57, 15), (60, 15), (62, 16), (64, 18)], foot=52, pitch=3, bow=3.6, air=0,
             folds=[('G', 24, .2), ('S', 44, .15), ('G', 47, .5), ('S', 65, .5), ('G', 74, .2)]),
    ],
    False: [
        dict(crest=[(29, 34), (33, 31), (37, 29), (40, 28), (43, 29), (47, 28), (64, 28)], foot=40, pitch=2, bow=.7, air=.50,
             folds=[('S', 40, .2), ('G', 43, .5), ('S', 60, .2)]),
        dict(crest=[(25, 40), (30, 37), (35, 34), (39, 31), (42, 30), (45, 30), (49, 32), (54, 31), (64, 30)], foot=48, pitch=3, bow=1.4, air=.24,
             folds=[('G', 26, .3), ('S', 44, .5), ('G', 48, .7), ('S', 60, .4)]),
        dict(crest=[(31, 42), (35, 38), (38, 35), (41, 33), (44, 32), (46, 33), (48, 33), (51, 30), (54, 27), (57, 25), (60, 25), (62, 26), (64, 27)], foot=56, pitch=3, bow=3.6, air=0,
             folds=[('G', 26, .2), ('S', 44, .15), ('G', 47, .5), ('S', 65, .5), ('G', 74, .2)]),
    ],
}
# the shaded hollow between those hills and ours: its upper edge, where the shadow of our crest ends
HOLLOW = {True: [(0, 36), (10, 35), (18, 33), (26, 31), (33, 31), (40, 34), (49, 39), (56, 44), (64, 47)],
          False: [(0, 41), (10, 40), (18, 38), (26, 36), (33, 36), (40, 39), (49, 43), (56, 48), (64, 51)]}


def line(corners):
    """The row of a crest at each column: straight between its corners, then rounded over five columns."""
    x = np.arange(-2, N + 2)
    y = np.interp(x, *zip(*corners))
    return sum(w * y[k:k + N] for k, w in enumerate((.1, .2, .4, .2, .1)))[None, :] + 0 * YY


def folded(c, folds, wild=True):
    """Where each pixel lies between the spurs and gullies of a slope under the crest row c. Returns (sun: on a side turned to the left; t: 0 in a gully to 1 on a spur; edge: columns from the nearest spur)."""
    lines = []
    for i, (kind, x0, run) in enumerate(folds):
        d = YY - c[0, min(N - 1, x0)]
        wave = (.7 * np.sin(d / 2.9 + i * 2.3) + .5 * np.sin(d / 1.3 + i)) * np.clip(d / 4.0, 0, 1) if wild else 1.1 * np.sin(YY / 3.4 + i * 2.3) * np.clip(d / 6.0, 0, 1)
        lines.append((kind, x0 - run * d + wave))
    lines = [('G' if lines[0][0] == 'S' else 'S', lines[0][1] - 9)] + lines + [('G' if lines[-1][0] == 'S' else 'S', lines[-1][1] + 9)]
    sun, t, edge = np.zeros((N, N), bool), np.zeros((N, N)), np.full((N, N), 9.0)
    for (ka, a), (kb, b) in zip(lines, lines[1:]):
        on = (XX >= np.round(a)) & (XX < np.round(b))
        s = np.clip((XX - a) / np.maximum(b - a, .5), 0, 1)
        sun = np.where(on, kb == 'S', sun)
        t = np.where(on, s if kb == 'S' else 1 - s, t)
        edge = np.where(on, (b - XX) if kb == 'S' else (XX - a), edge)
    return sun, t, edge


def steps(T, on, q, pitch, sun, seed, long=5.2, bare=.33, thin=False):
    """The hills' little steps: along every level line a tread with a thread of snow and under it a riser of grass. The threads wave, thin out and break off."""
    k = np.floor(q / pitch)
    f = q - k * pitch
    lie = _hash(k, k * 0 + seed, 7)                                             # each step begins somewhere else
    there = vn(XX / long + 9 * lie, k, 1.0, seed) + .35 * (vn(XX / 1.7, YY, 1.0, seed + 1) - .5)
    tread = on & (f < 1)
    if thin:                                                                    # never two rows of snow on top of each other
        tread &= ~shifted(tread, 0, 1)
    T.put(tread & sun & (there > bare), 'ia_creamsnow', whole(6.3 + 1.8 * (there - bare), 2))
    T.lift(on & sun & (f >= 1) & (f < 2) & (there > bare - .03), -.9)
    T.put(tread & ~sun & (there > bare + .05), 'ia_creamsnow', whole(2.6 + 1.2 * (there - .3), 2))


def ridge(im, art, i):
    R = RIDGES[art][i]
    T = Tones()
    c = line(R['crest'])
    on = (XX >= R['crest'][0][0]) & (YY >= np.round(c)) & (YY <= R['foot'])
    sun, t, edge = folded(c, R['folds'])
    grain = vn(XX / 2.4 + YY * .3, YY / 1.1, 1.0, 41 + i) - .5
    T.put(on & sun, 'ia_loesslit', whole(3.4 + 1.7 * t + .7 * grain, 2))
    T.put(on & ~sun, 'ia_creamsnow', whole(1.1 + .5 * (1 - t) + .5 * grain, 2))                   # the far sides: blue shade and a few stalks
    T.put(on & ~sun & (vn(XX / 1.8, YY / 1.2, 1.0, 51 + i) > .66), 'ia_loess', 1.8)
    T.put(on & ~sun & (edge < 1.6) & (grain > .05), 'ia_loesslit', 2.4)                          # the light thins out over the spur
    q = np.round(YY - R['bow'] * t + .7 * (vn(XX / 7.0, YY / 9.0, 1.0, 61 + i) - .5)) + 63
    steps(T, on & (YY > np.round(c) + 1), q, R['pitch'], sun, 71 + i, 7.0, .26 if i == 2 else .2, thin=True)
    top = on & (YY < np.round(c) + 1)                                           # the crest
    T.put(top & sun, 'ia_loesslit', whole(5.8 + 1.8 * grain, 2))
    T.put(top & ~sun, 'ia_loess', 3.2)
    new = im.copy()
    T.lay(new)
    m = T.name >= 0
    air = colours('ia_sunset', np.full((N, N), 5.0))
    k = R['air'] * (1 + .6 * np.clip((YY - c) / 10.0, 0, 1))                    # thicker toward the foot, so that the next crest stands off it
    new[m] += ((air - new) * k[..., None])[m]
    im[:] = new


def hollow(im, art):
    """The slope between our crest and the hills, out of the sun: it falls to the left toward the plain, with the same steps, a few tufts and one shallow gully."""
    T = Tones()
    c = line(HOLLOW[art]) + 1.0 * (vn(XX / 3.0, YY * 0, 1.0, 23) - .5)
    on = YY >= np.round(c)
    d = YY - c
    sun, t, edge = folded(c, [('S', 8, .5), ('G', 16, .9), ('S', 31, .9), ('G', 39, 1.1), ('S', 56, .9)], wild=False)
    grain = vn(XX / 2.6, YY / 1.2, 1.0, 24) - .5
    T.put(on, 'ia_creamsnow', whole(np.where(sun, 1.5, .8) + .5 * grain - .02 * d, 2))
    q = np.round(YY + .16 * XX - 1.0 * t + .5 * (vn(XX / 7.0, YY / 9.0, 1.0, 25) - .5)) + 60
    k = np.floor(q / 3)
    there = vn(XX / 5.0 + 9 * _hash(k, k * 0, 26), k, 1.0, 27)
    T.put(on & (d > 2) & (q % 3 == 0) & (there > .45 + .012 * np.clip(XX - 40, 0, 24)), 'ia_creamsnow', whole(2.4 + .8 * (there - .45), 2))
    T.put(on & (d < 1), 'ia_creamsnow', whole(3.0 + .6 * grain, 2))              # a thread of snow on its edge, paler than a deer's coat
    for x, up in ((30, 9), (24, 14), (46, 10), (53, 3), (59, 6)):       # tufts: a tall stalk and a short one
        y = int(c[0, x]) + up + 2
        for i, j in ((0, 0), (0, 1), (1, 2), (-1, 1)):
            T.dot(x + i, y - j, 'ia_loess', 2.0 + .3 * j)
    T.lay(im)


# ---- the nearest crest, with real steps in its outline
def ground_row(art, x):
    """The row on which something at column x of the nearest crest stands."""
    F = PLAN[art]['shelf']
    for upto, down in ((3, 2), (7, 1), (19, 0), (25, 1), (41, 0), (48, 3), (55, 6), (99, 9)):
        if x < upto:
            return F + down


def near(T, art):
    F = PLAN[art]['shelf']
    g = np.array([ground_row(art, x) for x in range(N)], float)[None, :] + 1 + 0 * YY
    on = YY >= g
    folds = [('S', 12, .5), ('G', 17, 1.1), ('S', 36, .9), ('G', 44, 1.3), ('S', 55, .7), ('G', 62, 1.0)]
    sun, t, edge = folded(0 * YY + F + 1, folds, wild=False)
    grain = vn(XX / 2.6 + YY * .3, YY / 1.2, 1.0, 91) - .5
    T.put(on & sun, 'ia_loesslit', whole(2.9 + 1.2 * t + 1.0 * grain, 2))
    T.put(on & ~sun, 'ia_creamsnow', whole(1.0 + .5 * grain, 2))
    T.put(on & ~sun & (vn(XX / 1.6, YY / 1.5, 1.0, 92) > .8), 'ia_loess', 1.4)
    q = YY - F - 1 - 2.6 * t + 1.1 * (vn(XX / 5.0, YY / 9.0, 1.0, 93) - .5) + 30
    steps(T, on & (YY > g), q, 3.0, sun, 95)
    for x in (41, 48, 55):                                                      # the risers of the three steps the deer uses
        y = ground_row(art, x)
        T.put(box(x - 1, y - 1, x - 1, y) & on, 'ia_loess', 1.6)
        T.put(box(x - 2, y - 1, x - 2, y) & on, 'ia_loess', 2.8)
    top = on & (YY < g + 1)
    T.put(top, 'ia_creamsnow', whole(np.where(XX < 41, 7.0, 6.2) + 1.2 * (vn(XX / 3.0, YY, 1.0, 96) - .5), 2))
    T.put(top & (vn(XX / 1.7, YY * 0, 1.0, 97) > .66), 'ia_loess', np.where(XX < 41, 5.6, 3.0))
    for x, tall in GRASS:                                                       # bluestem that sticks out of the snow, bent away from the plain's wind
        y = ground_row(art, x)
        for j in range(tall):
            T.dot(x + (j + 1) // 3, y - j, 'ia_loess', (5.8 if x < 41 else 4.0) - .5 * (tall - j) * .5)


GRASS = [(0, 2), (1, 5), (42, 3), (62, 5), (60, 3), (63, 7), (56, 2)]


# ---- the deer, drawn by hand looking left, in pieces: body, head and neck, tail; the legs find the ground by themselves
COAT = dict(h=('ia_doe', 7.0), B=('ia_doe', 5.6), b=('ia_doe', 4.2), d=('ia_doe', 2.6), k=('ia_doe', .2), w=('ia_doe', 9.6), v=('ia_doe', 7.8), e=('ia_doe', 0), s=('ia_doe', 1.8))
BODY = ['.hBBBBBBBBBB..',
        'hBBbbbbbbbbbb.',
        'hBbbbbbbbbbbbb',
        'hbbbbbbbbbbbbd',
        '.bbdddddddbbbd',
        '..dvvvvvvd.bb.']
# heads: (columns left of the chest, rows above the back's row, picture)
HEADS = {
    'alert': (4, 7, ['...s...s.',
                     '...hs.hs.',
                     '....hBBb.',
                     '..hBeBb..',
                     'khBBBbb..',
                     '.wwwBBb..',
                     '...vwBbb.',
                     '...hwBBBb']),
    'flick': (4, 7, ['...s.....',
                     '...hs.bss',
                     '....hBBb.',
                     '..hBeBb..',
                     'khBBBbb..',
                     '.wwwBBb..',
                     '...vwBbb.',
                     '...hwBBBb']),
    'oops': (4, 7, ['.........',
                    '.......ss',
                    '....hBbs.',
                    '..hBeBb..',
                    'khBBBbb..',
                    '.wwwBBb..',
                    '...vwBbb.',
                    '...hwBBBb']),
    'reach': (6, 5, ['.....s...s.',
                     '....hBsBs..',
                     '..hBeBBbb..',
                     'khBBBBbbbb.',
                     '.wwwvBBBbbb',
                     '.....vwBBBB']),
    'rest': (7, 5, ['.....s...s..',
                    '....hBsBs...',
                    '..hBddBbbb..',
                    'khBBBBBbbbbb',
                    '.wwwwvBBBbbb',
                    '......vwBBBB']),
    'back': (0, 7, ['.s...s...',
                    '.sb.bh...',
                    '.bBBh....',
                    '..bBeBh..',
                    '..bbBBBhk',
                    '..hBBwww.',
                    '.hBBwv...',
                    '.hBBbv...']),
}
TAILS = {'down': (13, 1, ['bb.', 'wbb', 'wbw', '.ww', '..w']), 'flag': (12, -5, ['...ww', '..www', '.wwww', '.wwv.', '.wwv.', '.wv..', '.b...'])}


def leg(T, x0, y0, x1, y1, bend, far, thick, dim):
    """A slim leg from the body to its hoof; bend: columns the joint stands off the straight line."""
    x0, y0, x1, y1 = (int(round(a)) for a in (x0, y0, x1, y1))
    n = max(1, y1 - y0)
    for y in range(y0, y1 + 1):
        s = (y - y0) / n
        x = round(x0 + (x1 - x0) * s + bend * (1 - abs(2 * s - 1)))
        step = (1.7 if far else 4.8) - dim
        T.dot(x, y, 'ia_doe', .3 if y == y1 else step + (.6 if not far and s > .5 else 0))
        if thick and s < .34:
            T.dot(x + 1, y, 'ia_doe', step)


GAITS = {'stand': ((0, 0), (0, 0)), 'a': ((-2, 2), (2, -2)), 'b': ((1, -1), (-1, 1)), 'brace': ((-2, -1), (0, 1)), 'climb': ((-2, 0), (1, 2))}      # columns the hooves are set off: near and far fore, near and far hind


def deer(T, art, x, gait, head, tail, drop=0, up=0):
    """x: the chest's column. drop: rows the hindquarters sink (sitting on them); up: rows the whole body is lifted (a hop)."""
    (nf, ff), (nh, fh) = GAITS[gait]
    G = lambda c: ground_row(art, min(63, max(0, c)))
    a, b = min(G(x + 2 + nf), G(x + 4 + ff)), G(x + 12 + nh) + 0
    dim = float(np.interp(x - PLACE[1], [2, 7, 14], [0, .5, .8]))     # out of the sun, on the steps
    ink = {k: (r, max(0, s - dim)) for k, (r, s) in COAT.items()}
    lean = min(3, max(-3, b - a))                                              # the body leans less than the slope: fore legs bend, hind legs stretch
    top = lambda i: int(round(a - 11 - up + (b - a - lean) * .5 + (lean + drop) * min(1, max(0, (i - 2) / 10.0))))   # the back's row at column i
    # far legs, body, near legs
    leg(T, x + 4, top(4) + 5, x + 4 + ff, G(x + 4 + ff) - up, 0, True, False, dim)
    leg(T, x + 10, top(10) + 5, x + 10 + fh, G(x + 10 + fh) - up, 1, True, False, dim)
    dx, dy, rows = TAILS[tail]
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in ink and tail == 'down':
                T.dot(x + dx + i, top(13) + dy + j, *ink[ch])
    for j, row in enumerate(BODY):
        for i, ch in enumerate(row):
            if ch in ink:
                T.dot(x + i, top(i) + j, *ink[ch])
    leg(T, x + 2, top(2) + 5, x + 2 + nf, G(x + 2 + nf) - up, 0, False, False, dim)
    leg(T, x + 11, top(11) + 5, x + 12 + nh, G(x + 12 + nh) - up, 1 + (drop > 1), False, True, dim)
    left, above, rows = HEADS[head]
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in ink:
                T.dot(x - left + i, top(0) - above + j, *ink[ch])
    if tail == 'flag':
        for j, row in enumerate(TAILS['flag'][2]):
            for i, ch in enumerate(row):
                if ch in ink:
                    T.dot(x + dx + i, top(13) + dy + j, *ink[ch])


# the tale, by pose. FRONT: head, tail. HIND: columns from its place on the crest, gait, head, rows its rump sinks
FRONT = {0: ('alert', 'down'), 6: ('flick', 'down'), 7: ('alert', 'down'), 9: ('alert', 'flag'), 13: ('alert', 'down'), 16: ('back', 'down'), 28: ('alert', 'down')}
HIND = {0: (0, 'stand', 'alert', 0), 2: (-1, 'a', 'alert', 0), 3: (-2, 'stand', 'reach', 0), 4: (-2, 'stand', 'rest', 0), 9: (-2, 'stand', 'reach', 0), 10: (0, 'b', 'oops', 0), 11: (3, 'brace', 'oops', 0), 12: (7, 'brace', 'oops', 1),
        13: (11, 'brace', 'oops', 2), 14: (15, 'brace', 'oops', 2), 15: (18, 'brace', 'oops', 2), 17: (18, 'stand', 'alert', 0), 20: (14, 'climb', 'alert', 0), 21: (10, 'climb', 'alert', 0), 22: (13, 'brace', 'oops', 1),
        23: (17, 'brace', 'oops', 2), 24: (17, 'stand', 'alert', 0), 25: (13, 'climb', 'alert', 0), 26: (9, 'climb', 'alert', 0), 27: (5, 'climb', 'alert', 0), 28: (2, 'a', 'alert', 0), 29: (0, 'stand', 'alert', 0)}
PLACE = (5, 26)                                                                # the columns of the two chests


# the powder her hooves throw up: pose: (columns from her chest, rows over the ground there, how white)
POWDER = {11: [(15, 0, 6)], 12: [(16, 1, 8), (18, 0, 7), (-1, 0, 7)], 13: [(17, 2, 8), (18, 0, 8), (0, 0, 7)], 14: [(16, 3, 7), (17, 1, 8), (0, 1, 7)], 15: [(15, 2, 6), (17, 0, 7), (-1, 0, 7)], 22: [(16, 0, 7), (17, 1, 7)], 23: [(16, 2, 6), (16, 0, 7), (-1, 0, 7)]}


def powder(T, art, p):
    x = PLACE[1] + at_pose(HIND, p)[0]
    for i, j, step in POWDER.get(p, []):
        if x + i < N:
            T.dot(x + i, ground_row(art, x + i) - j, 'ia_creamsnow', step)


def still(art):
    """Everything that never moves, painted once, in colour."""
    if art not in _STILL:
        im = np.zeros((N, N, 3))
        T = Tones()
        sky(T, art)
        plain(T, art)
        T.lay(im)
        for i in range(len(RIDGES[art])):
            ridge(im, art, i)
        hollow(im, art)
        T = Tones()
        near(T, art)
        T.lay(im)
        _STILL[art] = im
    return _STILL[art].copy()


_STILL = {}


def scene(p, art):
    p %= BEATS
    im = still(art)
    T = Tones()
    dx, gait, head, drop = at_pose(HIND, p)
    look, tail = at_pose(FRONT, p)
    if tail == 'flag':
        deer(T, art, PLACE[1] + dx, gait, head, 'down', drop)
        deer(T, art, PLACE[0], 'stand', look, tail)
    else:
        deer(T, art, PLACE[0], 'stand', look, tail)
        deer(T, art, PLACE[1] + dx, gait, head, 'down', drop)
    powder(T, art, p)
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the deer')


if __name__ == '__main__':
    skies = {'sunset': [(y, pk.shade('ia_sunset', s)) for y, s in PLAN[False]['sky'] if y < 26]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
