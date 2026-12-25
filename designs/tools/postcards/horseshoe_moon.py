"""horseshoe-moon: the night after the full moon two people stand in Delaware Bay's last small waves with a dim red lamp while horseshoe crabs walk round their boots; one of the Delaware series, held for 28 May 2029, on a 64x64 LED panel.

The picture. A dark bay under the moon, a broad path of moonlight that comes toward the beach in short level strokes, long thin clouds with silver on them. The whole edge of the water is a dark, humped, creeping belt of round shells, each with a glint on the side of the moon, lying over each other like tiles at the beach and with water between them farther out; near us are seven horseshoe crabs seen obliquely from above, with a round shell, a hinge, a narrower hind part and a thin tail, dark brown under a rim of moonlight, some level, two aslant and one coming toward us. Among them, like posts, a tall woman with long dark hair and an ochre jacket, and a shorter young man with black curls and a pale jacket, both in rubber boots. She holds a small lantern low at her side; its dull red light reaches the sand, the boots and the nearest shell.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The wave has just run out and has left the crabs on the wet sand. They walk, each in its own pose of three, to and fro, up from the water and round the four boots. One comes through the red light straight at the young man's boot, stops with its forehead against it, pushes twice, and stays. The two lift their heads and look at each other. He would like to take a step and raises one heel; behind it sits the next crab; he sets it down again. Then the next wave comes up the beach and round their boots, and the shells are only arcs in it.

How the loop closes. The wave that fetches them is the wave that brings them: under the water every crab drifts back to where it began, and as it runs out they come up again, in the same order.

The face. The light text pair stands on the plain night sky; the moon keeps to columns 55 to 63 and its path to the right edge. The horizon lies six rows lower than in the art version, where the moon stands between the two people. People, crabs, wave and light are the same in both, whole and below row 28, and nothing at columns 10 to 54 above row 28 ever changes.

Facts, each from a page that was read or a table that was asked. United States Naval Observatory: the moon is full on 27 May 2029 at 18:37 universal time; on the 28th it is lit to 99 per cent and rises over the bay at 21:41 local time. NOAA tide predictions for Brandywine Shoal: high water that night at 22:18, 1.95 m, the higher of the day's two. Delaware Department of Natural Resources and Environmental Control: they spawn in May and June with the daily high tides, most around the new and the full moon and often most on the tide at night; they put it off in rough surf; males often greatly outnumber females; visitors are asked to come at night, in boots, with lights pointed down and low voices. United States Geological Survey: spawning was heaviest within three days of the new and full moons and fell with the share of beaches that had waves of 0.3 m or more; in one study there were eight crabs, give or take one, to the square metre at the wash of the waves. United States Fish and Wildlife Service: a large female is 30 cm across the shield and 60 cm long with her tail, males a quarter or more smaller; a male holds on to the female and others gather round the two. South Carolina Department of Natural Resources: a crab with a tag is reported to the Fish and Wildlife Service. A newspaper of that coast on a night count there: lamps are set to red to spare the animals' eyes.

Sizes. The woman stands 17 rows high, about 10 px to the metre, the young man 15. A crab of 60 cm would be 6 px long; the near ones are 12 long with the tail and 7 high, twice life size, the middle ones 10 by 5, the shells of the belt 5 by 3 at the beach and 3 by 2 far out, because the picture is about them.

Where it departs from them. At high water the moon would stand low, some 6 degrees up, and be yellower; here it stands where it is an hour or two later. No crab walks as fast; no source that was read gives a speed. No pairs are drawn, though most females have a male behind them. That one should not step between them was found on no page that was read; the two simply have no room.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'horseshoe-moon'
FRAMES, SPEED = 48, 200
META = {"title": "High Tide, Full Moon", "category": "nature",
        "description": "The moon stands over Delaware Bay at high tide, and the whole edge of the water is moving. A small wave runs out and leaves horseshoe crabs behind, dark round shells with a rim of moonlight. They walk up the sand and part round four rubber boots. Two people with a dim red lamp stand quite still. One crab stops with its forehead against a boot and stays there. Then the next wave comes and fetches them all. "
                       "#delaware #horseshoecrab #fullmoon #beach #pixelart"}
# the series' text pair for deep skies and night
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'dl_moonbay': pk.make_ramp(['#080C18', '#162236', '#34485E', '#6E8698', '#BAC8CA', '#F6F4E2']),
    'dl_darkshell': pk.make_ramp(['#14110F', '#342A20', '#5C4A34', '#8C7654', '#C2B08C', '#F0EAD6']),
    'dl_shadybrick': pk.make_ramp(['#2A1C26', '#54303A', '#865048', '#B47A66', '#E2B08E', '#FFE8CA']),
    # ---- carried over through Indiana's opener from earlier series, colours unchanged
    'dl_mustard': pk.make_ramp(['#38281C', '#6E4A18', '#B07E1E', '#DCAE42', '#F2D88E', '#FFF6DC']),
    'dl_skinolive': pk.make_ramp(['#3A2430', '#80543E', '#C48E64', '#EABE8E', '#FBDDB6', '#FFF4E0']),
    'dl_skinchestnut': pk.make_ramp(['#241620', '#503226', '#855836', '#B4855A', '#DCB488', '#FAE2C2']),
    'dl_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'dl_greystone': pk.make_ramp(['#282A44', '#504E60', '#7E7878', '#ACA294', '#D6CAB0', '#F8EED2']),
    'dl_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'dl_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'dl_cloth_rust': pk.make_ramp(['#30162E', '#6A2C32', '#A84E32', '#D67C48', '#F4B07C', '#FFE2BE']),
})
# drawn in quarter steps
FINE = ('dl_moonbay', 'dl_shadybrick',)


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


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


# ---- the horseshoe crab of Right Side Up, smaller and seen as there, obliquely from above: a round shell, a hinge, a narrower hind part, a thin tail; the moon behind it lights its far rim
SHELL, MOON = 'dl_darkshell', 'dl_moonbay'
CRAB = {'s': (SHELL, 3.2), 'h': (SHELL, 5.6), 'a': (SHELL, 2.9), 'k': (SHELL, 1.6), 'd': (SHELL, 2.0), 'e': (SHELL, .4), 't': (SHELL, 3.0), 'w': (MOON, 8.0), 'r': (MOON, 6.2)}
LEVEL = ['.......www..', '.....rwsssw.', '...akssshhsr', 'tttaksssssss', '...akssssssd', '.....dssssd.', '......dddd..']
VIEW = {'big': LEVEL,
        'bent': LEVEL[:3] + ['.ttaksssssss', 't..akssssssd'] + LEVEL[5:],
        'slant': ['.....rwww..', '....wsshhsr', '...ksssssss', '...ksssssss', '..aakssssd.', '..aakdddd..', '.t.........', 't..........'],
        'front': ['..rwwwr..', '.rsshhsr.', 'rsssssssr', 'sessssses', '.dsssssd.', '..ddddd..'],
        'mid': ['.....www..', '...akshhsr', 'tttaksssss', '...akssssd', '.....ddd..'],
        'midbent': ['.....www..', '...akshhsr', '.ttaksssss', 't..akssssd', '.....ddd..'],
        'midslant': ['...rww.', '..sshhr', '.ksssss', '.akssd.', '.aa....', 't......']}


def crab(T, view, flip, x, foot, wet=0.0):
    """One crab: its middle column at x, its lowest row at foot. wet: rows of it that are under water."""
    rows = VIEW[view]
    n = len(rows) - int(round(min(wet, len(rows) - (3 if len(rows) > 5 else 2))))
    if wet >= 2.5:                                                     # the tail lies flat behind it under the water
        rows = [r.replace('t', '.') for r in rows]
    C = Tones()
    C.sprite(rows[:n], x - len(rows[0]) // 2, foot - len(rows) + n, CRAB, flip)
    on = C.step >= 0
    for i, name in enumerate(C.names):
        T.put(on & (C.name == i), name, C.step)
    if wet >= 1:
        cols = np.nonzero(on[min(foot - len(rows) + n, N - 1)])[0]
        T.put((YY == foot - len(rows) + n + 1) & (XX >= cols.min() - 1) & (XX <= cols.max() + 1), MOON, 5.6)


# ---- the two people. Both are drawn looking right; the young man is turned round
WHO = {'she': dict(k=('dl_hair', 2.0), K=('dl_hair', 4.6), s=('dl_skinolive', 3.7), e=('dl_hair', 0), J=('dl_mustard', 3.8), j=('dl_mustard', 2.8), R=('dl_mustard', 6.2), p=(MOON, 1.6), q=(MOON, .8), b=('dl_shadybrick', 2.4), B=('dl_shadybrick', 4.6)),
       'he': dict(k=('dl_hair', .4), K=('dl_hair', 2.6), s=('dl_skinchestnut', 4.4), e=('dl_hair', 0), J=('dl_greystone', 5.4), j=('dl_greystone', 4.2), R=('dl_greystone', 8.0), p=('dl_denim', 1.6), q=('dl_denim', .8), b=('dl_shadybrick', 1.8), B=('dl_shadybrick', 4.2))}
#        heads of six rows: skin before and behind the eye, the nose one pixel on the row below it, a chin as far forward as the forehead
HEAD = {'she': ['.kkkk..',
                'kkkkkk.',
                'kkksss.',
                'kkkses.',
                'kkkssss',
                'kkksss.'],
        'he': ['.kkkk..',
               'kkkkkk.',
               'kkksss.',
               'kkkses.',
               '.kkssss',
               '...sss.']}
NECK = {'she': 'kkkss..', 'he': '...ss..'}
TRUNK = {'she': ['kjJJR..', 'kjJJJJ.', 'kjJJJJ.', '.jJJJJ.', '.jjJJJ.'], 'he': ['.jJJJ..', '.jJJJR.', '.jJJJR.', '.jjJJJ.']}
LEGS = {'she': {'stand': ['.qqppp.', '.qq.pp.', '.bb.BB.', '.bb.BB.', '.bb.BBB']},
        'he': {'stand': ['.qqppp.', '.qq.pp.', '.bb.BB.', '.bb.BBB'],
               'heel': ['.qqppp.', 'qqq.pp.', 'bbb.BB.', '..b.BBB']}}
BONE = {'she': 2.6, 'he': 2.1}                                         # an arm that hangs ends half way down the thigh


def limb(T, C, bone, s, h, bare=True):
    """An arm of two bones of one length from shoulder s to hand h, the elbow below or behind."""
    (sx, sy), (hx, hy) = s, h
    d = np.hypot(hx - sx, hy - sy)
    if d > 2 * bone + .01:
        raise ValueError(f'hand out of reach: {d:.2f}')
    k = np.sqrt(max(0, bone ** 2 - d * d / 4)) / max(d, .01)
    e = ((sx + hx) / 2 - (hy - sy) * k, (sy + hy) / 2 + (hx - sx) * k)
    for a, b, n in ((s, e, 7), (e, h, 6)):
        for t in np.linspace(0, 1, n):
            T.dot(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, C['J'][0], C['j'][1] - (.6 if bare else .9))
    if bare:
        for i, j in ((0, 0), (1, 0), (0, 1), (1, 1)):
            T.dot(round(hx) + i, round(hy) + j, C['s'][0], C['s'][1] + .3)
    return e


def person(T, who, x, foot, down=False, legs='stand', hand=(8, -6), bare=True):
    """Column 0 of the drawing at x (its right edge for the young man, who looks left); foot: the row of the soles. down: the head one row lower and one column forward."""
    P, C = Tones(), WHO[who]
    leg, trunk = LEGS[who][legs], TRUNK[who]
    collar = 40 - len(leg) - len(trunk) + 1
    P.sprite(leg, 20, 40, C)
    P.sprite(trunk, 20, 40 - len(leg), C)
    P.sprite([NECK[who]], 20, collar - 1, C)
    P.sprite(HEAD[who], 20 + down, collar - 2 + down, C)
    limb(P, C, BONE[who], (23.4, collar + .92) if bare else (23.0, collar + .4), (20 + hand[0], 40 + hand[1]), bare)
    ys, xs = np.nonzero(P.step >= 0)
    for y, c in zip(ys, xs):
        T.dot(x + c - 20 if who == 'she' else x - (c - 20), foot + y - 40, P.names[P.name[y, c]], P.step[y, c])


# ---- the light
def glow(im, water):
    """The red light: it falls on what is there, sand, water, shells and boots alike, and keeps their brightness. Three soft steps, weaker on water."""
    d = ((XX - 25) / 13) ** 2 + ((YY - 52) / 6.5) ** 2 + .25 * (vn(XX / 3.0, YY, 1.0, 21) - .5)
    a = np.where(YY < 46, 0, np.select([d < .22, d < .55, d < 1], [.72, .46, .22], 0) * np.where(water, .55, 1))[..., None]
    grey = im @ [.299, .587, .114]
    warm = np.minimum(grey, 150)
    return im * (1 - a) + a * np.stack([warm * 1.30 + 10, warm * .82 + 2, warm * .70], -1)


def lamp(T, x, y):
    """A small lantern of dull red glass, open below only: handle in the fist, cap, glass, foot."""
    for i, row in enumerate(('.h.', 'cCk', 'gGg', 'gGg')):
        for j, ch in enumerate(row):
            if ch != '.':
                T.dot(x - 1 + j, y + i, *{'h': ('dl_steel', 5.0), 'c': ('dl_steel', 3.4), 'C': ('dl_steel', 5.4), 'k': ('dl_steel', 1.4), 'g': ('dl_cloth_rust', 2.8), 'G': ('dl_cloth_rust', 4.8)}[ch])


# ---- sky, moon and bay
HORIZON = {False: 30, True: 24}
MOONAT = {False: (59, 13, 3.6), True: (33, 11, 4.4)}
SKY = {False: ((0, 1.8), (12, 3.2), (24, 4.0), (26, 5.2), (29, 6.6)), True: ((0, 1.8), (10, 3.0), (18, 4.4), (23, 6.4))}
#        long thin clouds with the moon on them: row, first and last column, step
CLOUDS = {False: ((25, 0, 9, 5.2), (26, 0, 21, 5.8), (27, 0, 13, 6.4), (27, 30, 52, 5.8), (28, 24, 44, 6.6)),
          True: ((3, 40, 61, 3.6), (4, 36, 63, 4.6), (5, 44, 58, 3.8), (7, 0, 16, 5.0), (8, 0, 22, 5.6), (13, 41, 63, 5.4), (14, 38, 63, 6.2), (15, 46, 59, 5.4), (17, 0, 27, 6.2), (18, 6, 20, 5.6), (20, 30, 57, 6.2))}


def heavens(T, art):
    h = HORIZON[art]
    T.put(YY < h, MOON, whole(np.interp(YY, *zip(*SKY[art])), 4))
    mx, my, r = MOONAT[art]
    for y, x0, x1, step in CLOUDS[art]:
        T.put((YY == y) & (XX >= x0) & (XX <= x1), MOON, step)
    d = np.hypot(XX - mx, YY - my)
    T.lift((d <= r + 2.2) & (YY < h), .8)
    T.put(d <= r, MOON, 9.8)
    for x, y in ((-1, -1), (0, -1), (1, 1), (-2, 1), (1, 0)):
        T.dot(mx + x, my + y, MOON, 8.8)


#        how far the wave has run up the sand: the row its film ends on (beyond the lower edge while it covers everything)
RUN = {0: 78, 2: 76, 3: 72, 4: 68, 5: 64, 6: 60, 7: 56, 8: 52, 9: 49, 10: 47, 12: 46, 15: 47, 18: 46, 21: 47, 22: 49, 23: 52, 24: 56, 25: 60, 26: 64, 27: 69, 28: 74, 29: 77, 30: 78}


def edge(p):
    """The row on which the water ends in every column."""
    return at_pose(RUN, p) + 1.3 * np.sin(XX[0] / 9.0 + 1.0) + .8 * np.sin(XX[0] / 4.3)


def deep(p, x, foot):
    """How many rows of something that stands at column x on row foot are under water."""
    return float(np.clip((edge(p)[int(np.clip(x, 0, 63))] - foot) * .34, 0, 9))


def bay(T, p, art):
    h = HORIZON[art]
    mx = MOONAT[art][0]
    e = edge(p)[None, :]
    T.put(YY >= h, 'dl_greystone', whole(3.9 + .5 * (vn(XX / 6.0, YY, 1.0, 5) > .66) - .4 * (vn(XX / 5.0, YY, 1.0, 8) < .26) - np.clip((YY - 47) / 6, 0, 2.8), 2))
    T.lift((YY > e) & (YY <= e + 5) & (YY >= h), -.8)                  # still wet
    sea = (YY >= h) & (YY <= e)
    T.put(sea, MOON, whole(np.interp(YY, (h, h + 6, 40, 46, 52, 63), (3.0, 2.4, 3.0, 4.4, 5.1, 4.7) if not art else (3.3, 2.7, 3.3, 4.4, 5.1, 4.7)), 4))
    T.lift(sea & (YY > e - 5) & (YY > 43), whole(.8 * np.clip((YY - e + 5) / 4, 0, 1), 4))      # so thin at its edge that the sand shows
    # swell: short level strokes in three sets of rows; each set changes three times in a loop and never while the wave moves fast
    q = np.select([YY % 3 == k for k in range(3)], [sum(p >= t for t in ts) % 3 for ts in ((1, 12, 20), (3, 14, 21), (9, 17, 30))])
    T.put(sea & (vn(XX / 5.0 + q * 7, YY, 1.0, 30) > (.7 if art else .58)) & (YY % 2 == 0) & (YY < 44), MOON, np.interp(YY, (h, 42), (4.2, 4.9) if art else (4.7, 5.6)))
    # the moon's way over it: level strokes with dark water between, broad from the first
    wide = np.interp(YY, (h, h + 3, 44, 63), (10.0, 11.0, 14.0, 17.0) if art else (5.0, 7.0, 10.0, 12.0)) * (.6 + .55 * _hash(3, YY, 12))
    lean = 5.0 * (_hash(5, YY, 13) - .5)
    glint = vn(XX / 4.5 + q * 5, YY * 3.7, 1.0, 40)
    on = sea & (np.abs(XX - mx - lean) < wide) & (glint > np.interp(np.abs(XX - mx - lean) / wide, (0, 1), (.22, .52)) + .2 * (YY % 2) + np.clip((YY - 46) / 20, 0, .4) + (0 if art else .16 * (YY > 36)))
    T.put(on, MOON, whole(np.interp(np.abs(XX - mx - lean) / wide, (0, .4, 1), (8.4, 7.2, 5.8)) - np.clip((YY - h - 5) / 6, 0, 1) * (.8 if art else 1.8) - np.clip((YY - 46) / 8, 0, 1) * .8, 2))
    # foam: long flat arcs, the last one on the edge
    for back, step, cut in ((0, 6.4, .4), (4, 6.2, .5), (9, 6.0, .62)):
        T.put((YY == np.floor(e - back)) & (vn(XX / 7.0, XX * 0 + back, 1.0, 50 + back) > cut) & (YY > h + 9), MOON, step)


#        the crabs that walk: which drawing, turned to the left or not, then (pose, column, row)
WALK = [('big', 0, ((0, 8, 57), (6, 8, 57), (22, 13, 62), (27, 13, 62), (32, 8, 57))),
        ('bent', 0, ((0, 33, 55), (5, 33, 55), (12, 36, 52), (26, 36, 52), (32, 33, 55))),
        ('slant', 1, ((0, 35, 63), (6, 35, 63), (22, 30, 62), (26, 30, 62), (32, 35, 63))),
        ('front', 0, ((0, 48, 60), (7, 48, 60), (21, 48, 62), (25, 48, 62), (32, 48, 60))),
        ('midbent', 1, ((0, 58, 50), (6, 58, 50), (13, 55, 51), (26, 55, 51), (32, 58, 50))),
        ('mid', 0, ((0, 4, 48), (8, 4, 48), (20, 9, 50), (25, 9, 50), (32, 4, 48))),
        ('midslant', 1, ((0, 59, 58), (6, 59, 58), (18, 58, 62), (26, 58, 62), (32, 59, 58)))]
PUSH = {14: -1, 15: 0, 17: -1, 18: 0}                                  # the one at the boot


def where(i, p):
    """View, turn, column and row of crab i; each takes its steps in its own pose of three."""
    view, flip, way = WALK[i]
    q = p if p in (0, 31) else (p + i) // 3 * 3 - i
    q = max(q, 0)
    k = max(j for j, w in enumerate(way) if w[0] <= q)
    a, b = way[k], way[min(k + 1, len(way) - 1)]
    t = (q - a[0]) / max(1, b[0] - a[0])
    x, y = a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t
    return view, flip, int(round(x)) + (at_pose({0: 0, **PUSH}, p) if i == 1 else 0), int(round(y))


#        the belt at the water's edge, far to near: (middle column, lowest row, tail: -1 left, 1 right, 0 under water); water between the far ones, at the beach they lie over each other like tiles
BELT = ((38, 34, 0), (8, 35, 1), (53, 34, 0), (27, 36, -1), (60, 36, 0), (2, 37, 1),
        (12, 38, 0), (37, 38, 1), (51, 38, -1), (6, 40, 0), (26, 40, 1), (57, 39, 0), (63, 40, 0),
        (52, 41, 0), (1, 42, 0), (60, 42, 1), (38, 43, -1), (10, 43, 0), (56, 43, 0), (28, 44, 0),
        (5, 44, 0), (63, 44, 0), (51, 45, 0), (24, 45, 0), (14, 45, 0), (55, 46, 1))


def belt(T, p, mx):
    """Dark round humps, each with a glint on the side of the moon."""
    for i, (x, foot, tail) in enumerate(BELT):
        w = 3 if foot < 38 else 4 if foot < 42 else 5
        x0 = x + (0, 1, 1, 0)[(p + i * 5) % 32 // 8] - w // 2
        side = 1 if x < mx else -1
        rows = {3: ((1, 1), (0, 2)), 4: ((1, 2), (0, 3)), 5: ((1, 3), (0, 4), (0, 4))}[w]
        for k, (a, b) in enumerate(rows):
            T.put((YY == foot - len(rows) + 1 + k) & (XX >= x0 + a) & (XX <= x0 + b), SHELL, (3.2, 2.3, 1.4)[k] if w > 4 else (2.6, 1.7)[k])
        if tail:
            T.put((YY == foot) & ((XX - x0 - w) // 2 == 0 if tail > 0 else (XX - x0 + 2) // 2 == 0), SHELL, 2.6)
        a, top = x0 + (rows[0][1] + 1 if side > 0 else rows[0][0] - 1), foot - len(rows) + 1
        T.dot(a, top, MOON, 6.0 if w < 5 else 6.8)
        if w > 4:
            T.dot(a, top + 1, MOON, 5.4)


START = 9                                                              # the loop begins when the wave has just run out


def scene(p, art):
    p = (p + START) % BEATS
    T = Tones()
    heavens(T, art)
    bay(T, p, art)
    belt(T, p, MOONAT[art][0])
    things = []
    for i in range(len(WALK)):
        view, flip, x, y = where(i, p)
        things.append((y, 1, lambda v=view, f=flip, x=x, y=y: crab(T, v, f, x, y, deep(p, x, y))))
    down = not 20 <= p < 25
    things.append((51, 0, lambda: person(T, 'she', 15, 51, down)))
    things.append((51, 0, lambda: person(T, 'he', 48, 51, down, 'heel' if 21 <= p < 24 else 'stand', (4, -3.6), False)))
    for _, _, draw in sorted(things, key=lambda t: t[:2]):
        draw()
    im = np.zeros((N, N, 3))
    T.lay(im)
    im = glow(im, T.name == T.index(MOON))
    L = Tones()
    lamp(L, 24, 47)
    L.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'high tide, full moon')


if __name__ == '__main__':
    skies = {'black sky over the bay': [(y, pk.shade(MOON, s)) for y, s in SKY[False]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
