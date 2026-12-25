"""atlas-barley: a mule that says hello to a village by bowing for barley, on a path in the High Atlas; Morocco, held for 11 May 2029, on a 64x64 LED panel.

The picture. A clear forenoon under a deep blue mountain sky. One white peak stands far above a cluster of flat-roofed earth houses in pink and ochre. Below the houses the barley comes down in bent level steps, gold on one and green on the next, each held up by a dark edge of dry stone. On the left the stream runs down a stony bed between walnut trees, and it passes again in front, below the path. On the path goes a dark brown mule with a rolled pink and cream mattress roped along its back and a tin washing-up bowl on top. A woman in a red headscarf with a rose hem beside the cheek, closed under the chin and knotted behind, a white blouse and a blue skirt over trousers walks ahead of it.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). They climb. She stops and looks up at the peak, and behind her back the mule stretches its neck over the wall for a mouthful of barley. The load tips forward with it, and the bowl throws the sun up the valley. Somebody very small on the highest roof takes it for a greeting, lifts a tray two poses early and flashes back. The woman waves to them, turns round and sees the ear of barley hanging from the mule's mouth. So that is how it is done. She picks an ear from the wall herself and holds it out low; the mule bows, the bowl flashes, this time on purpose, and the roof answers again.

How the loop closes. They walk on, and the view goes with them. The wall, its barley, the path and the bank repeat after 42 columns, which is just how far they walk in one loop, so the last step leads into the first. The mule has eaten both ears in the picture; the barley is there for the next stop. The village, the terraces and the peak are too far off to shift.

Time. Walking poses move the ground three columns, and each hoof stays where it was set down until it is lifted. Stones, stalks and path lie within a few steps of each other on their ramps, so the moving ground hardly counts as a change of brightness. The two flashes and the two answers last three frames each and never overlap.

The face. The clock and the date stand on the plain sky with the light text pair. The peak is lower and narrower there and stands to the right of the text, still, with the village under it; the answering flash stays right of column 58. The mule, the load and the woman are the same as on the art version, four rows lower. The art version has a larger peak, one more terrace and more of the stream.

Facts. From pages that were read: Frontiers in Veterinary Science (2023), on working mules in the valleys below Toubkal: mules there carry building material, gas bottles, fodder, crops, beds, sofas and even fridges, and walled terraces hold the soil. University of Kassel, High Atlas study: walnuts are a main crop of the high valleys, and open channels bring water from the mountains along the terraces. ArchDaily: most houses are of adobe brick made on the spot, the site decides how a village lies, and the fields lie between river and village. Only from extracts in a search, the pages themselves not opened: Much Better Adventures and Responsible Travel, that snow can still lie high on Toubkal in May; and a United States Army rule for pack mules, 14.1 to 15 hands, 1.45 to 1.52 m.

Sizes, at 9.5 px to the metre. The mule is 13 px at the withers, 1.37 m, a small one beside the army's. The woman is 16 px, 1.65 m. The mattress roll is 10 by 6 px, about 1.05 by 0.63 m. The wall beside the path is 6 to 9 px, 0.6 to 0.9 m, a low one, and the barley on it 5 to 7 px, 0.5 to 0.7 m. The bowl is 9 px wide, twice a real one of 0.45 m, because it carries the story. An ear of barley is 3 to 4 px, three to four times too long. The person on the roof is 4 px high beside houses of 3 to 5 px, too large, so that hair, face, clothes and an arm with a tray can be told.

Where it departs from them. The wall by the path is a cooler grey than the earth and the terrace edges, so that her hands are told from it; stones and barley lie calm round a hand and before her face. No page read gives a height for the terrace walls or says that every roof is flat; both follow common knowledge. No page read says how white the peak is in the middle of May, or how far the barley has turned at this height: this is a year with late snow, and the barley is between green and gold. A mule would be led by a rope; it is left out, because a thin line between hand and head reads as a stick.

New here: `terraces` with `edge` (bent steps ended by rounded noses), `along_path` (a wall, barley, path and bank that repeat after a given way), `mule` with a four-beat walk, `load` with a bowl that tips and flashes, `woman`, `village`, `ravine`, `walnuts`. No new ramp.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'atlas-barley'
FRAMES, SPEED = 48, 200
META = {"title": "Barley Steps", "category": "nature",
        "description": "A clear May forenoon in the High Atlas. A mule carries a mattress and a washing-up bowl up to the village. It bows for a mouthful of barley, the bowl flashes in the sun, and high on a roof somebody flashes back. The woman walking ahead looks round, works it out, picks an ear and lets the mule bow once more. "
                       "#morocco #mountains #mule #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'ma_damask': pk.make_ramp(['#5A1644', '#9E2E68', '#DE5E92', '#F896B6', '#FFCAD4', '#FFF2EE']),
    'ma_donkeyumber': pk.make_ramp(['#1C141C', '#3E3034', '#685450', '#967E74', '#C8B4A2', '#F4E8D4']),
    'ma_mosswool': pk.make_ramp(['#1C2A20', '#3A4E30', '#607A42', '#92A45E', '#C8CE96', '#F2F0D4']),
    'ma_skinwheat': pk.make_ramp(['#321E28', '#6C4430', '#AC7648', '#D8A470', '#F2CC9C', '#FFEED4']),
    'ma_lateroof': pk.make_ramp(['#46263E', '#8A4A48', '#CA8058', '#F0B47A', '#FEDFAE', '#FFF8E4']),
    'ma_minttea': pk.make_ramp(['#4A260E', '#925014', '#D28C1E', '#F4C24A', '#FEE698', '#FFFCE6']),
    'ma_farsnow': pk.make_ramp(['#34467C', '#566CA0', '#8494BC', '#B4B8D0', '#E2DEE2', '#FFFCF4']),
    'ma_boatblue': pk.make_ramp(['#0A1E5C', '#1440A0', '#2470D8', '#62A6F0', '#B0D6FA', '#F2FAFE']),
    'ma_seawall': pk.make_ramp(['#54443E', '#8E7050', '#C4A070', '#E4C898', '#F8E8C6', '#FFFCEE']),
    'ma_channelwater': pk.make_ramp(['#1C2830', '#365050', '#5C8080', '#96B8B8', '#D2E6DC', '#FCFFF6']),
    'ma_tannerystone': pk.make_ramp(['#443C4A', '#746664', '#A8947E', '#D4C0A0', '#F2E4C8', '#FFFBF0']),
    'ma_clayback': pk.make_ramp(['#4C2A2A', '#85504A', '#BC8068', '#DEAE90', '#F4D8BE', '#FFF6EA']),
    'ma_atlasnoon': pk.make_ramp(['#10347C', '#2058A6', '#4C8ECC', '#90C0E2', '#D0E4EA', '#FAFCF6']),
    'ma_terracegold': pk.make_ramp(['#3A4420', '#6E7A2C', '#A8A43E', '#D8C860', '#F4E4A0', '#FFFBE2']),
    'ma_walnutcrown': pk.make_ramp(['#0E2A20', '#1E4A2E', '#3C6E38', '#729A4A', '#B4CA7C', '#EEF4CC']),
    # ---- carried over through North Carolina's opener from earlier series, colours unchanged
    'ma_greystone': pk.make_ramp(['#282A44', '#504E60', '#7E7878', '#ACA294', '#D6CAB0', '#F8EED2']),
    'ma_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'ma_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'ma_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'ma_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'ma_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'ma_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
})
# drawn in quarter steps
FINE = ('ma_lateroof', 'ma_tannerystone', 'ma_atlasnoon',)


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



def shifted(mask, dx, dy):
    """A mask moved by whole pixels (dx right, dy down), nothing wrapping round."""
    out = np.zeros_like(mask)
    h, w = mask.shape
    ys, xs = slice(max(0, dy), min(h, h + dy)), slice(max(0, dx), min(w, w + dx))
    yo, xo = slice(max(0, -dy), min(h, h - dy)), slice(max(0, -dx), min(w, w - dx))
    out[ys, xs] = mask[yo, xo]
    return out


# ---- the plan, in rows: where the path meets the left edge, and the hill behind it
FOOT = {False: 60.6, True: 56.6}
RISE = 13.0                                                                   # the path climbs one row in so many columns
PERIOD = 42                                                                   # so many columns pass in a loop: wall and barley along the path repeat after them


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


def path(x, art):
    """The row on which feet stand in column x."""
    return np.round(FOOT[art] - np.asarray(x, float) / RISE)


# ---- the high mountains
SKY = {False: ((0, 12, 24, 27, 33), (0, .3, .7, 1.4, 3.4)), True: ((0, 6, 12, 18, 26), (.3, 1.0, 2.0, 3.2, 4.6))}
RIDGE = {False: ((0, 2, 4, 6.5, 9.5, 11, 14, 18, 20, 22.5, 25, 28, 31, 33, 40, 43, 45, 47, 49, 50.5, 52, 53, 55, 57, 59, 61, 64), (26.6, 25, 26.4, 28.6, 25.8, 27, 29.4, 27, 28, 29.4, 26.4, 28, 29.6, 28.4, 27.6, 26.4, 24, 21.4, 18, 14.6, 13, 13.6, 16.4, 17.6, 20.6, 23, 23.4)),
         True: ((0, 3, 4.5, 8, 11.4, 13, 15, 17.4, 20, 24, 27, 30, 33, 35, 37, 39, 42, 45, 49, 53, 58, 64), (14, 11.6, 12.6, 16, 12.8, 14.6, 16.4, 14, 16, 14, 11.6, 9, 5.6, 4, 5, 7.4, 9, 12, 13.4, 13, 15, 14))}
SUMMIT = {False: 52, True: 35}
SNOWLINE = {False: 22.6, True: 13.5}
#          the lower range on the left: where a crest or a gully meets row 13 (art) or 26 (face), and how it leans; light and shade by turns
SPURS = {False: (26, ((2.0, .3), (4.4, .9), (9.6, .2), (11.0, 1.2), (18.4, .3), (20.0, .8), (25.0, .2), (28.0, 1.1), (33.4, .3))), True: (13, ((3.4, .3), (5.2, .9), (11.6, .1), (12.8, .7), (17.4, .2)))}


def mountains(T, art):
    T.put(YY >= 0, 'ma_atlasnoon', whole(np.interp(YY, *SKY[art]), 4))
    top = np.round(np.interp(XX, *RIDGE[art]) + 1.0 * (vn(XX / 2.3, 0 * XX, 1.0, 3) - .5))
    top = np.maximum(top, np.minimum(shifted(top, 1, 0) + 99 * (XX == 0), shifted(top, -1, 0) + 99 * (XX == N - 1)))        # no spire one column wide
    on, d = YY >= top, YY - top
    side = XX - SUMMIT[art] + 1.8 * np.sin(YY / 2.1) + .9 * np.sin(YY / .9)              # the crest wanders down from the summit: sun on its right
    rib = np.sin(XX * 1.15 + d * .5 + 2.0 * vn(XX / 4.0, YY / 5.0, 1.0, 9))
    y0, spurs = SPURS[art]
    turn = sum((XX > x + lean * (YY - y0)).astype(int) for x, lean in spurs) % 2
    low = XX < SUMMIT[art] - 14 + .5 * (YY - y0)
    T.put(on, 'ma_farsnow', whole(np.where(low, 2.2 + 1.0 * turn, 2.6 + .7 * rib + .06 * d), 2))
    line = SNOWLINE[art] + 2.4 * rib + 1.2 * np.sin(XX / 2.7)
    snow = on & (YY < line) & (np.abs(XX - SUMMIT[art]) < 13)
    T.put(snow, 'ma_farsnow', whole(np.where(side > 0, 9.0, 6.0) + .5 * rib, 2))


# ---- the slope they lie on, the ravine on its left with the stream, and the walnut trees along it
SLOPE = {False: ((0, 10, 20, 30, 38, 46, 64), (31, 30, 29.6, 28, 25.6, 24, 25)), True: ((0, 10, 20, 28, 36, 46, 64), (20, 19.4, 19, 18, 16.6, 15, 15.6))}
STREAM = {False: ((30, 33, 36, 39, 42, 45, 48), (15, 11.6, 13, 9, 10.4, 6, 6)), True: ((20, 23, 26, 30, 34, 38, 43), (13, 10, 11.6, 7.4, 9, 4.6, 5))}
#         middle of the crown, its two radii
TREES = {False: ((21, 32.5, 3.4, 2.8), (3.6, 34.5, 4.4, 3.4), (18.6, 38.4, 4.2, 3.4)), True: ((18.4, 22, 3.4, 2.6), (3, 24.4, 4.2, 3.4), (15.4, 30.4, 4.4, 3.6), (1, 36.4, 4.6, 4.0))}


def ravine(T, art, p):
    r0 = STREAM[art][0][0]
    crest = np.round(np.interp(XX, *SLOPE[art]) + .8 * (vn(XX / 2.2, 0 * XX, 1.0, 70) - .5))
    T.put(YY >= crest, 'ma_mosswool', whole(4.6 + 1.5 * (vn(XX / 4.0, YY / 1.5, 1.0, 71) - .5) + .8 * (YY == crest) - .05 * (YY - crest), 2))
    mid = np.interp(YY, *STREAM[art])
    w = .6 + (YY - r0) * .10
    T.put((YY >= r0) & (np.abs(XX + .5 - mid) <= w + 1), 'ma_seawall', whole(1.2 + 1.6 * (vn(XX / 1.2, YY / 1.2, 1.0, 72) - .5), 2))
    T.put((YY >= r0) & (np.abs(XX + .5 - mid) <= w), 'ma_channelwater', whole(7.2 + 1.2 * np.sin(2 * np.pi * (YY / 4.0 + XX / 9.0 - p / 8.0)), 2))


def walnuts(T, art):
    for i, (x, y, a, b) in enumerate(TREES[art]):
        T.put((np.abs(XX + .5 - x) < 1) & (YY > y) & (YY < y + b + 2.6), 'ma_hair', 2.6)
        q = ((XX + .5 - x) / a) ** 2 + ((YY + .5 - y) / b) ** 2 + .55 * (vn(XX / 1.7, YY / 1.7, 1.0, 80 + i) - .5)
        light = 2.2 + 1.2 * (vn(XX / 1.9, YY / 1.5, 1.0, 90 + i) - .5) + 1.1 * ((XX - x) / a - (YY - y) / b)
        T.put(q <= 1, 'ma_walnutcrown', whole(np.clip(light, 1.0, 4.6), 2))


# ---- the terraces: each a level step with a bent edge, ended on the left by a rounded nose
#          row of the barley's far edge, where the step ends on the left, how much its edge bends, phase of the bend, rows of stone under the step above, how ripe
STEPS = {False: ((32.4, 34, .6, .4, 1, 4.8), (36.0, 28, 1.0, 2.2, 1, 3.4), (40.4, 23, 1.2, 1.0, 2, 5.0)),
         True: ((23.6, 33, .6, .4, 1, 4.8), (27.0, 28, 1.0, 2.0, 1, 3.4), (31.2, 23, 1.1, 5.4, 1, 5.0), (36.0, 20, 1.3, 4.6, 2, 3.8))}


def edge(step, x):
    y, left, bend, ph = step[:4]
    nose = np.clip((left + 5 - x) / 5.0, 0, 3) ** 2 * 2.4
    return np.round(y + bend * np.sin(x / 9.0 + ph) - (x - left) * .04 + nose)


def terraces(T, art, p):
    L = STEPS[art]
    for i, s in enumerate(L):
        e = edge(s, XX)
        if i:                                                                 # dry stone holds up the step behind: a lighter stone here, a darker there
            T.put((YY >= e - s[4]) & (YY < e) & (XX >= L[i - 1][1] - 2), 'ma_seawall', whole(.9 + 1.2 * (vn(XX / 1.3, YY / 1.0, 1.0, 40 + i) - .5), 2))
        wave = np.sin(2 * np.pi * (XX / 23.0 + YY / 9.0 - p / BEATS))         # wind goes over the barley, slowly
        T.put(YY >= e, 'ma_terracegold', whole(s[5] + .8 * (vn(XX / 1.6, YY / 1.1, 1.0, 50 + i) - .5) + .4 * (wave > .75) + .9 * (YY == e), 2))


# ---- the village: flat-roofed cubes of earth, one a little above the other
#       left column, columns, row of its foot, rows high, tone, columns in shade on its left, windows
HOUSES = ((42, 5, 27, 3, 4.0, 1, (3,)), (47, 5, 25, 4, 4.8, 1, (2,)), (53, 4, 26, 3, 4.2, 1, ()), (57, 6, 26, 4, 5.0, 2, (4,)),
          (37, 5, 30, 4, 4.8, 1, (3,)), (43, 6, 29, 4, 4.2, 2, (4,)), (49, 6, 30, 5, 5.2, 2, (3,)), (55, 4, 29, 3, 4.4, 1, (2,)), (58, 6, 31, 4, 4.8, 2, (4,)),
          (41, 4, 33, 3, 4.6, 1, ()), (45, 5, 32, 3, 5.4, 1, (3,)), (53, 5, 32, 3, 4.8, 1, (2,)))
VILLAGE = {False: (0, 0), True: (-1, -9)}
ROOF = (59, 22)                                                               # where somebody stands on a roof


def village(T, art):
    dx, dy = VILLAGE[art]
    for i, (x, w, foot, h, t, s, win) in enumerate(HOUSES):
        earth = 'ma_clayback' if i % 3 == 1 else 'ma_lateroof'                # pink earth and ochre earth
        x, foot = x + dx, foot + dy
        on = (XX >= x) & (XX < x + w) & (YY > foot - h) & (YY <= foot)
        T.put(on, earth, t)
        T.put(on & (XX < x + s), earth, t - 1.8)
        T.put(on & (YY == foot - h + 1), earth, whole(t + 1.4 - 1.4 * (XX < x + s), 2))
        for c in win:
            T.dot(x + c, foot - h + 3, earth, .6)


def neighbour(T, art, p):
    """Somebody very small on the highest roof: hair, face, two by two of clothes, and an arm that lifts a tray to the sun."""
    x, y = ROOF[0] + VILLAGE[art][0], ROOF[1] + VILLAGE[art][1]
    for i, j in ((0, 0), (1, 0), (0, -1), (1, -1)):
        T.dot(x + i, y + j, 'ma_cloth_teal', 4.0 + i)
    T.dot(x, y - 2, 'ma_skinwheat', 5.0)
    T.dot(x, y - 3, 'ma_hair', 1.0)
    f = ANSWER.get(p, 0)
    up = 1 if f or p in RAISED else 0
    T.dot(x + 2, y - 1 - up, 'ma_skinwheat', 5.0)
    T.dot(x + 2, y - 3 * up, 'ma_steel', 8.0)
    if up:
        T.dot(x + 3, y - 3, 'ma_steel', 8.0)
    if f:
        for i, j, v in ((2, -4, 10), (3, -4, 10), (2, -3, 10), (3, -3, 10)) + (((4, -5, 9), (2, -6, 9), (1, -7, 8), (4, -2, 8)) if f == 2 else ((4, -5, 8),)):
            T.dot(x + i, y + j, 'ma_minttea', v)


WALL = 'ma_greystone'                                                         # cool and grey, so that a tan hand is told from it


# ---- along the path: a dry stone wall with the next step's barley on it, the trodden path, its bank and the stream
def along_path(T, art, s, p):
    """s: how many columns have gone by."""
    u = np.mod(XX + s, PERIOD)
    lift = path(XX, art)
    seam = np.minimum(u, PERIOD - u)                                          # noise of one period, joined without a break
    def rough(scale, y, seed):
        a, f = vn(u / scale, y, 1.0, seed), np.clip(seam / 3.0, 0, 1)
        b = vn(np.abs(np.where(u > PERIOD / 2, u - PERIOD, u)) / scale, y, 1.0, seed + 1)
        return a * f + b * (1 - f)
    top = lift - 7 - np.round(1.0 * np.sin(2 * np.pi * u / PERIOD) + .6 * np.sin(4 * np.pi * u / PERIOD + 1))
    ears = top - 5 - np.round(1.5 * rough(1.5, 0 * XX, 21))
    f = (YY - ears) / 6.0
    wave = np.sin(2 * np.pi * (XX / 32.0 - p / BEATS))
    T.put((YY >= ears) & (YY < top), 'ma_terracegold', whole(5.6 - 1.9 * f + 1.7 * (rough(1.0, YY / 3.4, 22) - .5) + .5 * (wave > .6), 2))
    # stones of unlike length, laid in courses that wander
    c = np.floor((YY - top + (rough(4.0, 0 * XX, 29) > .5)) / 2.0)           # a stone sits a little higher here, a little lower there
    cut = [np.sort((np.cumsum([3, 5, 4, 3, 6, 4, 5, 3, 5, 4]) + 7 * k) % PERIOD) for k in range(8)]
    n = np.zeros((N, N))
    joint_ = np.zeros((N, N), bool)
    for k, at in enumerate(cut):
        m = c == k
        n[m] = (np.searchsorted(at, u, side='right') % len(at))[m]
        joint_ |= m & np.isin(u, at)
    stone = (YY >= top) & (YY < lift)
    T.put(stone, WALL, whole(4.5 + 1.1 * _hash(n, c, 23) - .9 * joint_ + .3 * (np.mod(YY - top, 2) == 0), 2))
    ground = YY >= lift
    T.put(ground, 'ma_tannerystone', whole(5.2 + 1.0 * (rough(3.0, YY / 1.0, 25) - .5) - 1.0 * (YY == lift), 2))
    bank = lift + 3
    T.put(YY >= bank, 'ma_walnutcrown', whole(3.4 + 1.6 * (rough(1.4, YY / 1.4, 26) - .5), 2))
    w = bank + 1 + np.round(rough(2.4, 0 * XX, 27))
    T.put(YY >= w, 'ma_seawall', 1.4)
    flow = np.sin(2 * np.pi * (3 * u / PERIOD + p / 16.0) + 1.9 * YY) + .6 * np.sin(2 * np.pi * (5 * u / PERIOD + p / 8.0) + 3.1 * YY)
    T.put(YY >= w + 1, 'ma_channelwater', whole(5.6 + .6 * flow + 1.0 * (flow > 1.2), 2))


# ---- the mule, its nose to the right: 13 rows at the withers
COAT = {k: ('ma_donkeyumber', v) for k, v in dict(l=3.6, m=2.5, b=5.0, h=.6, e=1.8, i=6.0, o=0, p=6.4, w=7.4, N=3.0, T=.8, u=6.0).items()}
BODY = ['..llllllll..',
        '.mmmmmmmmmmm',
        'mmmmmmmmmmmm',
        'mmmmmmmmmmmm',
        'mmmmmmmmmmmm',
        '.mmmbbbbbmm.']
TAIL = {0: ['..T', '.TT', '.T.', '.T.', '.TT', '.TT', '..T'], 1: ['..T', '.TT', '.T.', 'TT.', 'TT.', 'T..', 'T..']}
#     rows, column of the first letter from the body's, row of the last one from the back's
HEADS = {'go': (['.....e..e....',
                 '.....ei.ei...',
                 '.....ei.ei...',
                 '.....eimei...',
                 '....hmmmmm...',
                 '...hmmmpomm..',
                 '..hmmmmmmmmw.',
                 '.hmmmmm.mwwNw',
                 'hmmmmm...wwww',
                 'mmmmm........',
                 'mmmm.........'], 8, 2),
         'reach': (['.......e..e....',
                    '.......ei.ei...',
                    '.......eimei...',
                    '.....hhmmmmm...',
                    '...hhmmmmpomm..',
                    '..hmmmmmmmmmww.',
                    '.hmmmmmm..mwwNw',
                    'hmmmmmm....wwww',
                    'mmmmm..........'], 8, 2),
         'bow': (['hh...e..e....',
                  'mmhh.eieei...',
                  'mmmmhhmmei...',
                  'mmmmmmmmmm...',
                  '.mmmmmmpomm..',
                  '..mmmmmmmmm..',
                  '......mmmmww.',
                  '.......mmwwNw',
                  '........mwwww'], 10, 7)}
LEGS = ((1.6, 0, 0), (9.6, 0, 1), (2.6, 1, 2), (10.4, 1, 3))                 # hip or shoulder, 0 near or 1 far, its beat in the walk: near hind, near fore, far hind, far fore


def mule(T, x, art, look, gait, dip, ear, swish):
    """gait: the walking pose (0-3), or None when it stands; dip: the load tips forward."""
    y = int(path(x + 6, art)) - 13
    for hip, far, beat_ in sorted(LEGS, key=lambda q: -q[1]):
        if gait is None:
            foot, up = hip + (-.6 if hip < 5 else -1.6) + (3.2 if hip < 5 else 3.4) * far, 0
        else:
            k = (gait + beat_) % 4
            foot, up = hip + (4.0, 1.0, -2.0, 1.2)[k], (0, 0, 0, 2)[k]
        g_ = path(x + foot, art) - up
        kx, ky = (hip + foot) / 2 + (-.5 if hip < 5 else .6) + (.8 if up else 0), y + 8.6 - .5 * (up > 0)
        t = COAT['m'][1] - (1.3 if far else 0)
        T.put(along((x + hip + .5, y + 5.0), (x + kx + .3, ky), 1.0 if not far else .8) & (YY >= y + 4), 'ma_donkeyumber', t)
        T.put(along((x + kx, ky), (x + foot, g_ - 1), .62), 'ma_donkeyumber', t)
        T.dot(x + foot, g_, 'ma_donkeyumber', .2)
        T.dot(x + foot + 1, g_, 'ma_donkeyumber', .2)
    T.sprite(TAIL[gait is None and swish], x - 3, y + 7, COAT)
    T.sprite(BODY, x, y + 5, COAT)
    rows, u, v = HEADS[look]
    T.sprite(rows, x + u, y + v, COAT)
    if ear:                                                                   # what it has in its mouth
        T.sprite(['..GG', 'gGH.'] if ear == 1 else ['gGG.', '..HG'], x + u + 13, y + v - (2 if ear == 1 else 1), {'g': ('ma_terracegold', 1.8), 'G': ('ma_terracegold', 8.8), 'H': ('ma_terracegold', 7.4)})
    load(T, x, y, dip)


ROLL = ['.wwrwwwrw.',
        'wwwrwwwrwC',
        'aaaraaarac',
        'bbbrbbbrcC',
        'wwwrwwwrwC',
        '.CCrCCCrC.']
BOWL = ['.rrrrrrr.', 'rdddddddr', 'nLLMMMmmn', '.nLMMMmn.', '..nnnnn..']
LIT = ['.rrrwwwr.', 'rddwwwwwr', 'nLLMwwwmn', '.nLMMwmn.', '..nnnnn..']


def load(T, x, y, dip):
    """The rolled mattress, roped, and the bowl tied on top of it. dip: 0 level; 1 and 2 tipped forward, with the sun in it."""
    C = {'a': ('ma_cloth_white', 7.6), 'b': ('ma_cloth_white', 6.4), 'w': ('ma_damask', 4.4), 'r': ('ma_hair', 3.0), 'c': ('ma_cloth_white', 5.6), 'C': ('ma_damask', 3.0)}
    T.sprite(ROLL, x, y, C)
    B = {'r': ('ma_steel', 9.8), 'd': ('ma_steel', 3.6), 'L': ('ma_steel', 9.0), 'M': ('ma_steel', 7.8), 'm': ('ma_steel', 6.4), 'n': ('ma_steel', 4.4), 'w': ('ma_minttea', 10)}
    u, v = x + (dip > 0), y - 5
    T.sprite(LIT if dip else BOWL, u, v, B)
    if dip:                                                                   # the flash: rays of unlike length, up and to the front
        for i, j in ((4, -6), (4, -7), (7, -6), (8, -7), (9, -8), (1, -6), (0, -7)) if dip == 2 else ((5, -6), (9, -6)):
            T.dot(u + i, v + j, 'ma_minttea', 9.4 if j > -8 else 8.6)


# ---- the woman, facing right on a sheet of her own: the middle of her body on column 32, her shoes on row 60, 16 rows high
BONE = 2.7
WHO = {'R': ('ma_cloth_red', 5.0), 'r': ('ma_cloth_red', 3.8), 'q': ('ma_damask', 5.0), 's': ('ma_skinwheat', 4.8), 'm': ('ma_skinwheat', 3.8), 'e': ('ma_hair', 0),
       'c': ('ma_cloth_white', 5.8), 'C': ('ma_cloth_white', 8.4), 'D': ('ma_cloth_white', 4.2), 'k': ('ma_boatblue', 3.0), 'K': ('ma_boatblue', 4.0), 'j': ('ma_denim', 1.0), 'b': ('ma_hair', 2.0)}
#       a headscarf: low over the forehead, a rose hem beside the cheek, closed under the chin, its knot standing off the back
HEAD = {'on': ['..RRRR..', '.RRRRRR.', '.RRqses.', '.RRqssss', '.rRqsmm.', '.rRRsss.', 'RRrRRR..', 'Rr......'],
        'up': ['..RRRRR.', '.RRqses.', '.RRqssss', '.RRqssm.', '.rRRsss.', '.rRRRR..', 'RRrRRR..', 'Rr......']}
TRUNK = ['.ccc.', 'Dcccc', 'Dcccc', 'Dcccc', '.ccc.', '.KKK.', 'kKKKk', 'kKKKKk', '.j.j..', '.bbbb.']


def joint(a, c):
    """The elbow between shoulder a and wrist c for two bones of one length: below or behind the line between them."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = float(np.hypot(dx, dy))
    if d > 2 * BONE + 1e-6:
        raise ValueError(f'the hand at {c} is out of reach of {a}: {d:.2f} px for two bones of {BONE}')
    h = float(np.sqrt(max(0, BONE ** 2 - d * d / 4)))
    return (a[0] + c[0]) / 2 - dy / (d or 1) * h, (a[1] + c[1]) / 2 + dx / (d or 1) * h


def along(a, b, r):
    """The pixels within r of the line from a to b."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = np.clip(((XX - a[0]) * dx + (YY - a[1]) * dy) / (dx * dx + dy * dy or 1), 0, 1)
    return np.hypot(XX - a[0] - t * dx, YY - a[1] - t * dy) <= r


ARMS = []                                                                     # every arm drawn: shoulder, elbow, wrist


def arm(S, a, c, palm=False):
    """The near arm, a long sleeve from shoulder a to wrist c, and the hand beyond it. The far one hangs behind the body."""
    b = joint(a, c)
    ARMS.append((a, b, c))
    S.put(along(a, b, .6) | along(b, c, .6), *WHO['C'])
    x, y = int(np.floor(c[0] + .5)), int(np.floor(c[1] + .5))
    for i, j in ((0, 0), (1, 0), (0, -1), (1, -1)) if palm else ((0, 0), (1, 0)):
        S.dot(x + i, y + j, *WHO['s'])


def woman(T, x, art, near, head='on', turn=False, step=0, ear=0, palm=False):
    S = Tones()
    S.sprite(TRUNK, 30, 60, WHO)
    if step:
        S.step[59:61], S.name[59:61] = -1, -1
        S.sprite([('j...j.', '..jj..')[step - 1], ('bb..bb', '..bbb.')[step - 1]], 30, 60, WHO)
    S.sprite(HEAD[head], 28, 52, WHO)
    arm(S, (32.4, 51.8), (32.4 + near[0], 51.8 + near[1]), palm)
    if ear:                                                                   # an ear of barley held out by its stalk: whole, then half eaten
        S.sprite(['..AA', 'gGG.'] if ear == 2 else ['....', 'gA..'], int(np.floor(32.9 + near[0])) + 2, int(np.floor(52.3 + near[1])), {'g': ('ma_terracegold', 1.8), 'G': ('ma_terracegold', 7.0), 'A': ('ma_terracegold', 8.6)})
    foot = int(path(x, art))
    ys, xs = np.nonzero(S.step >= 0)
    put = [(x + (32 - u if turn else u - 32), foot + y - 60, S.names[S.name[y, u]], S.step[y, u]) for y, u in zip(ys, xs)]
    bare = [(a, b) for a, b, name, _ in put if name in ('ma_skinwheat', 'ma_terracegold')]
    for i, j in ((i, j) for i in (-2, -1, 0, 1, 2) for j in (-1, 0, 1)):      # wall and barley lie calm round a hand and two columns before the face
        for a, b in bare:
            if T.names[T.name[b + j, a + i]] == WALL:
                T.dot(a + i, b + j, WALL, 5.0)
            elif T.names[T.name[b + j, a + i]] == 'ma_terracegold':
                T.dot(a + i, b + j, 'ma_terracegold', 4.5)
    for q in put:
        T.dot(*q)


# ---- what happens, pose by pose
WALK = tuple(range(0, 6)) + tuple(range(24, 32))                             # the poses in which they walk, three columns each
MULE_AT = {0: 'go', 6: 'reach', 9: 'go', 18: 'bow', 22: 'go'}
FLASH = {7: 2, 8: 1, 19: 2, 20: 1}
ANSWER = {10: 2, 11: 1, 21: 2, 22: 1}
RAISED = (8, 9, 12, 20, 23)
HANG = (-2.4, 4.6)
HOLD = (3.9, 3.3)
HER_AT = {0: (HANG, dict()), 6: (HANG, dict(head='up')), 11: ((4.4, -2.4), dict(head='up', palm=True)), 12: ((3.7, -1.2), dict(head='up', palm=True)), 13: ((4.4, -2.4), dict(head='up', palm=True)), 14: (HANG, dict(turn=True)),
          15: ((4.4, .2), dict()), 17: (HOLD, dict(turn=True, ear=2)), 20: (HOLD, dict(turn=True, ear=1)), 21: (HOLD, dict(turn=True)), 23: (HANG, dict())}


def scene(p, art):
    p %= BEATS
    T = Tones()
    s = 3 * sum(q in WALK for q in range(p))
    mountains(T, art)
    ravine(T, art, p)
    terraces(T, art, p)
    village(T, art)
    neighbour(T, art, p)
    walnuts(T, art)
    along_path(T, art, s, p)
    going = p in WALK
    mule(T, 13, art, at_pose(MULE_AT, p), p % 4 if going else None, FLASH.get(p, 0), (9 <= p < 15) * (1 + (p // 2) % 2), p in (12, 13, 16, 17))
    near, how = at_pose(HER_AT, p)
    woman(T, 44, art, near, step=(1 + p % 2) if going else 0, **how)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'barley steps')


if __name__ == '__main__':
    skies = {'the mountain sky': [(y, pk.shade('ma_atlasnoon', s)) for y, s in ((0, 0), (12, .3), (24, .7))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
