"""raft-house-morning: first mist lifts off Cheow Lan Lake in southern Thailand; someone tries the water with a toe, a great hornbill crosses, and one dive sets a whole row of floating houses rocking; the opener of the Thailand series, for 10 April 2028, on a 64x64 LED panel.

The picture. Three low wooden raft houses float in a row on still jade water, the nearest at the left, the farthest half cut by the right edge. Each lies on two rows of logs under a planked deck, with a palm-leaf roof that hangs over its walls and a dark open door. One window of the nearest is lit. At the end of its deck a lower step lies close to the water, and there stands the diver, brown-skinned, with short black hair and red shorts. On the open deck of the next house stands the neighbour, with a grey bun, a white shirt and an enamel cup. Behind them rise forested limestone towers in three depths, each paler than the one before it, and level sheets of mist that lift by a row or two and thin out.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The diver reaches out one leg, dips a toe, draws it back and wraps both arms round the chest: cold. A hornbill comes over with slow wings and both people look up. Nobody is watching the water any more, so the diver swings both arms back, crouches and goes: a short low arc with the head between the arms, legs, a small splash. Rings run out. The diver's own raft rocks first, then the neighbour's, then the farthest, each a beat after the one before; the neighbour lifts the cup until the deck lies level again, and nothing spills.

How the loop closes. The diver comes up, swims to the step, takes hold of it, climbs out, which sinks the raft a row once more, and turns to face the water. The rings are gone, the cup is back at the chest and the bird has left on the far side; the last frame and the first show the same standing figure.

The face. The clock and the date stand on one broad near tower in deep green shade, with the light text pair; behind the digits its forest has two close tones only. The tower's foot dissolves into mist from row 27 down, so roofs, people, bird and water all lie below row 28 at the same size as on the art version. The hornbill flies there farther off and smaller, in the mist under the date and over the roofs, with the same full wingbeat. The art version opens the sky: white gold between two towers, and the bird crosses it high up.

Facts, each from a page that was read. The Khao Sok guide site khaosok.com: the lake covers 165 square kilometres of the park, with over one hundred limestone karsts standing in emerald water; the ground lies at about 200 metres above the sea, average peaks reach roughly 400 and the tallest 960; in April, the height of the dry season, highs are about 33 degrees and nights rarely fall below 24, the air is still and mist sits low over the water at first light; the wingbeats of hornbills carry across the lake. Thai National Parks: there are dozens of raft resorts on the lake, and hornbills among the wildlife. Wikipedia on the great hornbill: 95 to 130 cm long, 152 cm across the wings, stiff heavy flaps and glides. Animal Diversity Web: 95 to 120 cm, wings 151 to 178 cm, body and wings mainly black, neck and belly white, tail white with a black band near its end. A bamboo raft hotel on another Thai river gives 28 square metres for a room.
Wikipedia's table of average heights by country gives 170.3 cm for men and 159 cm for women in Thailand, from students' own answers in 2005.

Sizes. Both people are 14 px high, about 8.2 px to the metre. The nearest house is 21 px from ridge to deck, 2.6 m, and its wall 14 px wide, 1.7 m: a room of 28 square metres would be some 5 m wide, so the houses have about their true height and a third of their width, or three would not fit. The hornbill is 19 px from bill to tail on the art version and 14 on the face; at the scale of the houses it would be 9, so it is drawn up to twice as large, as if it flew nearer to us. The cup is about three times life size. The near tower shows 40 rows for some 200 metres above the water, which puts it far behind the rafts.

Where it departs from them. One small dive would not rock a loaded raft so clearly; that the rings do it, one house after the other, is the joke of the picture. The water in April is warm; the shiver is the diver's, not the lake's. The white bar in the bird's wing is not in the sources above. House fronts, people and towers are our own and copy no real place on the lake.

Set here for the series: the ramps `th_*` listed below as new, the light text pair on a shaded tower; `tower`, `veil`, `lake`, `mirror`, `rocked` with `heave`, `rings`, the hornbill `NEAR` and `FAR`, and `arm` with `elbow`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'raft-house-morning'
FRAMES, SPEED = 48, 200
META = {"title": "Raft Houses", "category": "nature",
        "description": "First mist on Cheow Lan Lake in Thailand. A short row of wooden raft houses floats on still jade water below tall limestone towers. Someone tries the water with one toe and draws it back, a great hornbill crosses on slow wings, and then comes the dive. The rings run out, the whole row rocks, one house after another, and the neighbour lifts a cup so that nothing spills. "
                       "#thailand #lake #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'th_mistgold': pk.make_ramp(['#4E6A74', '#86A09A', '#BFC4A6', '#EADBA8', '#FBEDC2', '#FFFBEA']),
    'th_karstnear': pk.make_ramp(['#0C2230', '#1A4240', '#34685A', '#6E9682', '#B0C6AC', '#EAEBCB']),
    'th_karstrock': pk.make_ramp(['#1C2C3C', '#3E5460', '#6C8288', '#A2B0AC', '#D4D8C6', '#F8F4DE']),
    'th_karstmid': pk.make_ramp(['#2A4858', '#48707A', '#729A98', '#A2BCAC', '#D2D8B8', '#F6EED0']),
    'th_karstfar': pk.make_ramp(['#5C8290', '#86A6A8', '#AEC2B4', '#D0D6B8', '#EEE6C2', '#FFF8E0']),
    'th_jadewater': pk.make_ramp(['#0A2A36', '#14504E', '#2C7C6C', '#66AE92', '#B0D6B4', '#F2F2D2']),
    'th_raftwood': pk.make_ramp(['#201A26', '#46363A', '#755C50', '#A88C70', '#D8C29A', '#F8ECCC']),
    'th_palmroof': pk.make_ramp(['#241C28', '#4C3A36', '#7E6248', '#B09262', '#DEC68E', '#FAEEC6']),
    'th_lampwindow': pk.make_ramp(['#5A2A1E', '#A85A1E', '#EC9C2E', '#FFC858', '#FFE89E', '#FFFBE6']),
    'th_lampwater': pk.make_ramp(['#14484A', '#345650', '#666A48', '#A07E40', '#D09A46', '#F0BE66']),
    'th_hornblack': pk.make_ramp(['#0C1020', '#262C3C', '#565C68', '#98988E', '#DEDAC2', '#FFFCEC']),
    'th_billgold': pk.make_ramp(['#5A3A1E', '#9C6E24', '#DCA838', '#F6D164', '#FFECA2', '#FFFAE0']),
    'th_skintan': pk.make_ramp(['#301A2A', '#663C34', '#A46A42', '#D29A66', '#F0C898', '#FFEBCE']),
    'th_skinbrown': pk.make_ramp(['#26121F', '#54302C', '#8A5436', '#B87E52', '#E0B082', '#FCE4C2']),
    # ---- carried over through Nebraska's opener from earlier series, colours unchanged
    'th_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'th_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'th_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'th_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'th_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
})
# drawn in quarter steps
FINE = ('th_mistgold', 'th_karstnear', 'th_karstmid', 'th_karstfar',)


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

    def copy(self):
        out = Tones()
        out.step, out.name, out.names = self.step.copy(), self.name.copy(), list(self.names)
        return out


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


# ---- the plan. Lake, rafts and people stand on the same pixels in both versions; behind them the art has open sky over towers, the face one broad tower that carries the clock
SHORE = 44                                                                    # the first row of the lake, at the foot of the towers
DIVE = (32.0, 57.0)                                                           # where the diver goes in


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


def light(im):
    """L* of an image of colours."""
    c = im / 255
    y = np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4) @ [.2126, .7152, .0722]
    return np.where(y > .008856, 116 * np.cbrt(y) - 16, 903.3 * y)


def lay_down(T, R):
    """Everything painted in R over T."""
    for i, n in enumerate(R.names):
        T.put((R.step >= 0) & (R.name == i), n, R.step)


# ---- the towers: skyline points (column, row), ramp, step of the green, haze at the foot, seed; and bare faces as (columns, rows) with a ragged edge
GLOW = ((0, 8, 18, 28, 38, 44), (4.4, 5.2, 6.5, 7.8, 8.6, 9.0))
TOWERS = {
    True: (((0, 24), (3, 22), (6, 23), (9, 20), (13, 19), (15, 22), (19, 25), (21, 31), (24, 32), (26, 27), (28, 24), (31, 22), (34, 23), (36, 21), (40, 24), (64, 24)),
           ((-1, 14), (2, 11), (5, 13), (7, 12), (9, 13), (10, 18), (13, 19), (14, 24), (16, 26), (18, 32), (20, 37), (23, 41), (25, 44), (64, 44)),
           ((-1, 44), (28, 44), (31, 41), (33, 37), (35, 34), (36, 27), (38, 25), (39, 16), (41, 13), (42, 8), (45, 7), (46, 4), (50, 3), (52, 5), (55, 6), (57, 10), (60, 11), (61, 14), (64, 15))),
    False: (((0, 14), (3, 12), (6, 15), (9, 21), (12, 24), (50, 24), (54, 17), (57, 15), (59, 17), (61, 16), (64, 19)),
            (),
            ((-1, 44), (3, 44), (5, 36), (8, 32), (8, 24), (12, 22), (13, 13), (15, 11), (16, 4), (17, 1), (19, 0), (20, 0), (22, 1), (26, 1), (28, 2), (33, 2), (35, 3), (40, 3), (42, 4), (45, 4), (46, 8), (47, 9), (49, 14), (52, 15), (53, 20), (55, 21), (57, 26), (60, 27), (62, 33), (65, 35)))}
FACES = {True: ((), ((4, 7, 17, 25, 5), (0, 2, 21, 30, 9), (11, 13, 25, 33, 3)), ((41, 45, 11, 25, 1), (55, 56, 20, 28, 2), (38, 39, 27, 33, 4), (59, 63, 15, 22, 6), (49, 50, 23, 30, 8))),
         False: ((), (), ((49, 53, 18, 29, 8), (12, 13, 21, 26, 7)))}
KIND = (('th_karstfar', 5.6, .8), ('th_karstmid', 3.6, 1.6), ('th_karstnear', 2.2, 3.4))


def tower(T, line, kind, faces, seed, calm):
    """One tower or range: calm masses of jungle, lit from above, bare pale faces between them, an undercut foot, and haze that thickens downward."""
    if not line:
        return
    ramp, base, haze = kind
    xs, ys = zip(*line)
    top = np.interp(XX, xs, ys) + np.where(calm, .8, 1.1) * (vn(XX / 2.4, 0 * XX, 1.0, seed) - .5)
    on = (YY >= np.round(top)) & (YY < SHORE) & (np.interp(XX, xs, ys) < SHORE - 1)
    mass = vn(XX / 4.2, YY / 3.4, 1.0, seed + 1)
    if calm:                                                                  # behind the digits only wide, faint masses
        mass = np.where(box(16, 0, 47, 27), np.minimum(.5, vn(XX / 8.0, YY / 5.0, 1.0, seed + 5) - .04), mass)
    s = base + .6 * (mass > .6) - .6 * (mass < .36)
    lit = (mass > .6) & ~shifted(mass > .6, 0, 1)
    s = s + .6 * lit
    s = s + 1.0 * (YY < np.round(top) + 1)
    fog = haze * np.clip((YY - (26 if calm else 24)) / 18, 0, 1) ** 1.3 * 1.6
    T.put(on, ramp, np.minimum(whole(s + fog, 2), 8.6))
    for x0, x1, y0, y1, f in faces:
        edge = 1.6 * (vn(XX / 1.4, 0 * YY, 1.0, f + 40) - .5)
        side = 1.4 * (vn(0 * XX, YY / 2.0, 1.0, f + 50) - .5)
        bare = on & (XX >= x0 + side) & (XX <= x1 + side) & (YY >= y0 + 2 * edge) & (YY <= y1 + 3 * edge)
        grain = vn(XX / 1.1, YY / 7.0, 1.0, f + 60)
        rock = (5.0 if ramp == 'th_karstnear' else 6.4) + .6 * (grain > .62) - .8 * (grain < .3)
        T.put(bare, 'th_karstrock', whole(np.minimum(8.4, rock + .7 * fog), 2))
        T.put(shifted(bare, 1, 0) & ~bare & on, ramp, whole(np.maximum(.8, s + fog - .8), 2))


def veil(T, on, y, thick, x0, x1, much, to=8.6):
    """A level sheet of mist: whatever is there goes a part of the way up its own ramp; the ends and edges are soft."""
    a = much * np.clip(1 - np.abs(YY - y) / thick, 0, 1) * np.clip((XX - x0) / 9, 0, 1) * np.clip((x1 - XX) / 9, 0, 1)
    m = on & (T.step >= 0)
    T.step[m] = (T.step + np.maximum(0, to - T.step) * a)[m]


SHEETS = {True: ((41, 2.4, -20, 84, .85), (37, 1.8, 6, 50, .55), (31, 1.5, 12, 46, .4)),
          False: ((41, 2.6, -20, 84, .9), (36.5, 2.4, -14, 80, .75), (32, 2.0, -8, 74, .5))}
RISING = {True: ((36, 1.6, -6, 34, .5, 0), (34, 1.5, 22, 60, .45, 16), (27, 1.4, 2, 40, .35, 8)),
          False: ((38, 1.6, -6, 34, .5, 0), (36, 1.5, 26, 70, .45, 16))}


def backdrop(T, art):
    """White-gold sky and three depths of towers, with the sheets of mist that lie still."""
    T.put(YY >= 0, 'th_mistgold', whole(np.interp(YY, *GLOW), 4))
    for i, (line, kind, faces) in enumerate(zip(TOWERS[art], KIND, FACES[art])):
        tower(T, line, kind, faces, 11 + 7 * i, not art and i == 2)
    for y, thick, x0, x1, much in SHEETS[art]:
        veil(T, YY < SHORE, y, thick, x0, x1, much)


# ---- the lake
def lake(T, L):
    """Still jade water: the towers and the sky upside down in it, darker, broken by a few level gaps."""
    src = np.clip(np.round(SHORE - 1 - (YY - SHORE) * 1.7), 0, N - 1).astype(int)
    mir = L[src, XX.astype(int)]
    s = 1.5 + .052 * (mir - 18) - .035 * (YY - SHORE)
    gap = vn(XX / 9.0, YY * 1.7, 1.0, 77)
    s = s + np.where(gap > .72, .7, 0)
    T.put(YY >= SHORE, 'th_jadewater', whole(np.clip(s, 1.2, 7.0), 2))
    T.put(box(0, SHORE, 63, SHORE), 'th_jadewater', 6.6)


# ---- the raft houses. Each is painted on its own sheet, whole, so that it can rock as one piece
def logs(R, x0, x1, y):
    """The raft: a lit plank edge, planks, and two rows of round logs that lie in the water."""
    R.put(box(x0, y, x1, y), 'th_raftwood', 6.6)
    R.put(box(x0, y + 1, x1, y + 1), 'th_raftwood', 3.6)
    R.put(box(x0 + 1, y + 2, x1 - 1, y + 3), 'th_raftwood', whole(2.6 - 1.2 * (np.mod(XX - x0, 4) == 0) - .8 * (YY - y - 2), 2))


def roof(R, x0, x1, r0, r1, y0, y1, tone, seed):
    """A palm-leaf roof seen from its long side: ridge from r0 to r1 on row y0, eaves from x0 to x1 on row y1, a ragged hem."""
    u = (YY - y0) / (y1 - y0)
    hem = (vn(XX / 1.2, 0 * XX, 1.0, seed) > .55)
    on = (YY >= y0) & (YY <= y1 + hem) & (XX >= r0 + (x0 - r0) * np.minimum(1, u)) & (XX <= r1 + (x1 - r1) * np.minimum(1, u))
    layer = np.mod(YY - y0, 3) == 2
    straw = vn(XX / 1.3, YY / 2.6, 1.0, seed + 1)
    R.put(on, 'th_palmroof', whole(tone + 1.2 - 1.6 * u - .8 * layer + .5 * (straw > .62), 2))
    R.put(on & (YY == y0), 'th_palmroof', tone + 2.2)


def house_one(R):
    """The diver's house, the nearest: palm-leaf walls, the one lit window, a dark door, and the low step at the end of its deck."""
    logs(R, 0, 18, 52)
    logs(R, 18, 25, 54)
    R.put(box(1, 41, 14, 51), 'th_raftwood', whole(3.4 + .8 * (vn(XX / 1.2, YY / 4.0, 1.0, 5) - .5) - 1.4 * (YY < 43), 2))
    R.put(box(9, 42, 12, 51), 'th_raftwood', .8)
    R.put(box(8, 42, 8, 51), 'th_raftwood', 4.8)
    R.put(box(3, 43, 6, 47), 'th_lampwindow', 5.6)
    R.put(box(3, 46, 6, 47), 'th_lampwindow', 6.6)
    R.put(box(15, 41, 16, 51), 'th_raftwood', 2.6)
    R.put(box(15, 41, 15, 51), 'th_raftwood', 4.0)
    roof(R, -1, 18, 3, 13, 31, 41, 3.6, 21)


def house_two(R):
    """The neighbour's: smooth planks, a door on the porch side, an open deck before it."""
    logs(R, 39, 56, 51)
    R.put(box(47, 41, 55, 50), 'th_raftwood', whole(4.2 - 1.2 * (np.mod(YY, 3) == 0) - 1.2 * (YY < 42), 2))
    R.put(box(48, 42, 50, 50), 'th_raftwood', .8)
    roof(R, 45, 57, 48, 55, 32, 40, 4.6, 33)


def house_three(R):
    """The farthest of the row, small, half in the mist."""
    logs(R, 58, 66, 47)
    R.put(box(60, 40, 64, 46), 'th_raftwood', whole(4.6 - 1.0 * (YY < 41), 2))
    R.put(box(61, 41, 62, 46), 'th_raftwood', 1.6)
    roof(R, 58, 67, 60, 67, 34, 39, 5.4, 45)


HOUSES = (house_three, house_two, house_one)
# how each raft rocks: rows it lies lower from a pose on, as one whole piece, the next raft a beat later
ROCK = {0: {22: 1, 23: 0, 24: -1, 25: 0}, 1: {20: 1, 21: 0, 22: -1, 23: 0}, 2: {13: 1, 14: 0, 18: 1, 19: 0, 20: -1, 21: 0, 26: 1, 28: 0}}


def heave(i, p):
    """How many rows raft i lies lower in pose p."""
    return at_pose({0: 0, **ROCK[i]}, p)


def rocked(R, i, p):
    """The sheet of raft i as it lies in pose p: house, deck and step a row up or down together."""
    a = heave(i, p)
    out = R.copy()
    if a:
        out.step, out.name = np.roll(R.step, a, 0), np.roll(R.name, a, 0)
        out.step[0 if a > 0 else -1] = -1
    return out


# ---- rings
def rings(T, p, wet):
    """Thin flat ellipses that run out over the water from the dive and fade."""
    for start, x, y, last, top in ((17, DIVE[0], DIVE[1], 9, 2.6), (18.6, DIVE[0], DIVE[1], 7, 2.0), (3, 27, 57, 3, 1.2), (22, 33, 58, 4, 1.0)):
        age = p - start
        if not 0 <= age < last:
            continue
        r = 2.5 + (7.0 if last > 4 else 2.2) * age
        d = np.hypot((XX + .5 - x) / r, (YY + .5 - y) / (r * .3))
        on = wet & (np.abs(d - 1) < .75 / (r * .3 + .6)) & (np.abs(YY + .5 - y) > .2)
        on &= vn(XX / 5.0, YY, 1.0, 90) > .14
        T.step[on] = np.clip(T.step + top * (1 - age / last), 0, 9)[on]


# ---- the two people. h hair, H its light, s skin, S lit, d shade, e eye, n nose, m mouth, r cloth, R lit, D its shade, w shirt, W lit, v its shade, f foot
def ink(ramp, skin, hair, cloth, tone):
    return dict(s=(ramp, skin), S=(ramp, skin + .7), d=(ramp, skin - 1.0), n=(ramp, skin + .4), m=(ramp, skin - .7), e=('th_hair', 0), h=hair, H=(hair[0], hair[1] + 1.0), r=(cloth, tone), R=(cloth, tone + 1.0), D=(cloth, tone - 1.2),
                a=(ramp, skin + .4), w=('th_cloth_white', 7.0), W=('th_cloth_white', 8.4), v=('th_cloth_white', 5.0))


WHO = {'diver': ink('th_skinbrown', 5.0, ('th_hair', .6), 'th_cloth_red', 4.6), 'neighbour': ink('th_skintan', 5.6, ('th_hair', 8.8), 'th_cloth_plum', 2.6)}
HEAD = {'look': ['.hhhh..',
                 'hhhhhh.',
                 'hhhsss.',
                 'hhsses.',
                 '.hssssn',
                 '..smms.'],
        'up': ['.hhhh..',
               'hhhhss.',
               'hhhses.',
               'hhssssn',
               '.hsmms.',
               '..sss..']}
BODY = {'stand': ['.dssS..', '.dssS..', '.dssS..', '.rrrR..', '.rrrR..', '.DrrR..', '..d.s..', '..d.ss.'],
        'toe': ['.dssS...', '.dssS...', '.dssS...', '.rrrR...', '.rrrRR..', '.Drr.ss.', '..d...ss', '..dd...s', '.......s'],
        'crouch': ['....dssS', '...dssS.', '..dssS..', '.rrrR...', '.rrrRss.', '...dss..', '..dss...', '..dsss..'],
        'knee': ['..dssS..', '.dssS...', '.dss.....', 'rrrRR...', 'rrrRss..', '...dss..', '..dss...', '..dsss..']}
ARMS = {}


def elbow(a, c, bone, side):
    """The elbow between shoulder a and hand c for two bones of one length; side: 1 to the right of the way from a to c, -1 to the left."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = float(np.hypot(dx, dy))
    if d > 2 * bone + 1e-6:
        raise ValueError(f'the hand at {c} is out of reach: {d:.1f} px for two bones of {bone}')
    h = float(np.sqrt(max(0, bone ** 2 - d * d / 4))) * side
    return (a[0] + c[0]) / 2 - dy / d * h, (a[1] + c[1]) / 2 + dx / d * h


BONE = 2.6                                                                    # upper arm and forearm of both people, in pixels


def stroke(a, b):
    """Pixels of a line one pixel wide from a to b."""
    n = int(np.ceil(max(abs(b[0] - a[0]), abs(b[1] - a[1])) * 2)) + 1
    return [(int(np.floor(a[0] + (b[0] - a[0]) * i / n + .5)), int(np.floor(a[1] + (b[1] - a[1]) * i / n + .5))) for i in range(n + 1)]


def arm(T, who, a, c, bone, side, sleeve=None, thumb=(0, -1), over=False):
    """An arm from shoulder a to hand c: two bones, the elbow found, a hand of two pixels."""
    C, b = WHO[who], elbow(a, c, bone, side)
    ARMS.setdefault(who, set()).add((round(2 * bone, 2), round(float(np.hypot(c[0] - a[0], c[1] - a[1])), 2)))
    for x, y in stroke(a, b) + stroke(b, c) if over else ():                  # an arm that lies on the body has a shaded line under it
        T.dot(x, y + 1, *C['d'])
    for x, y in stroke(b, c):
        T.dot(x, y, *C['S' if over else 'a'])
    for x, y in stroke(a, b):
        T.dot(x, y, *(sleeve or C['a']))
    x, y = int(np.floor(c[0] + .5)), int(np.floor(c[1] + .5))
    T.dot(x, y, *C['S'])
    T.dot(x + thumb[0], y + thumb[1], *C['S'])


FLYING = {'launch': (['.....hhhh..',
                      '....hhhhhh.',
                      '....hhhsss.',
                      '....hhsses.',
                      '.....hssssn',
                      '....dssmms.',
                      '....dssS...',
                      '...dssS....',
                      '...rrrR....',
                      '..rrrR.....',
                      '..rrR......',
                      '.dss.......',
                      '.ds........',
                      'dss........'], (6, 6), (9.4, 9.6)),
          'arc': (['...rrr.....',
                   '..srrrR....',
                   '.sssrrsshh.',
                   'dss..dsshhh',
                   'ds....sshhh',
                   '......ssshh',
                   '.....nesh..',
                   '.......ss..'], (6, 2.8), (9.6, 6.5)),
          'steep': (['ds........',
                     'dss.......',
                     '.dsrr.....',
                     '..rrrR....',
                     '..rrrRs...',
                     '...rrsss..',
                     '....dsss..',
                     '....dsshhh',
                     '....ssshhh',
                     '....nssshh',
                     '.....seshh',
                     '......ss..'], (6, 6.4), (8.2, 11.1)),
          'entry': (['ds...',
                     'ds...',
                     '.ds..',
                     '.dss.',
                     '..rrr',
                     '..rrR'], None, None)}
# what the diver does, by pose
DO = {0: 'stand', 2: 'toe', 4: 'back', 6: 'stand', 7: 'up', 12: 'stand', 13: 'crouch', 14: 'launch', 15: 'arc', 16: 'steep', 17: 'entry', 18: 'gone', 22: 'swim', 26: 'hold', 27: 'half', 28: 'knee', 29: 'turned', 30: 'stand'}
STEP = 53                                                                     # the row the diver's feet stand on


def person(T, who, x, foot, head, body, flip=False):
    """Head and body from their sheets: x the head's first column, foot the row of the lowest pixel."""
    C, b = WHO[who], BODY[body]
    T.sprite(b, x, foot, C, flip)
    T.sprite(HEAD[head], x, foot - len(b), C, flip)


def diver(T, p):
    how, x = at_pose(DO, p), 20
    foot = STEP + heave(2, p)
    top = foot - 7
    if how in ('stand', 'up', 'turned'):                                      # a hand on the hip, the elbow behind the back
        person(T, 'diver', x, foot, 'up' if how == 'up' else 'look', 'stand', how == 'turned')
        m = (lambda c: 2 * x + 6 - c) if how == 'turned' else (lambda c: c)
        arm(T, 'diver', (m(x + 1.6), top), (m(x + 2), top + 2.6), BONE, 1 if how != 'turned' else -1, thumb=(1 if how != 'turned' else -1, 0))
    elif how == 'toe':                                                        # one leg out over the edge, the arm back for balance
        person(T, 'diver', x - 1, foot + 2, 'look', 'toe')
        arm(T, 'diver', (x + .6, top), (x - 2.6, top + 3.2), BONE, 1, thumb=(0, 1))
    elif how == 'back':                                                       # foot drawn back, arms wrapped round the chest
        person(T, 'diver', x - 1, foot, 'look', 'stand')
        arm(T, 'diver', (x + .6, top + .4), (x + 4.4, top + .2), BONE, 1, thumb=(0, -1), over=True)
    elif how in ('crouch', 'knee'):
        f = how == 'knee'
        if f:                                                                 # one hand on the deck
            person(T, 'diver', x, foot, 'look', 'knee', True)
            arm(T, 'diver', (x + 2, top + 1), (x - 1, top + 5), BONE, -1, thumb=(-1, 0))
        else:                                                                 # both arms swung back
            T.sprite(BODY['crouch'], x, foot, WHO['diver'])
            T.sprite(HEAD['look'], x + 3, foot - 8, WHO['diver'])
            arm(T, 'diver', (x + 4, top + .2), (x - 1, top + 1.6), BONE, -1, thumb=(0, 1))
    elif how in FLYING:
        rows, a, c = FLYING[how]
        X, Y = {'launch': (21, 52), 'arc': (21, 50), 'steep': (22, 56), 'entry': (28, 57)}[how]
        T.sprite(rows, X, Y, WHO['diver'])
        if a:                                                                 # the near arm lies beside the ear, over the head
            t = Y - len(rows) + 1
            arm(T, 'diver', (X + a[0], t + a[1]), (X + c[0], t + c[1]), BONE, 1, thumb=(0, 1), over=how != 'launch')
    elif how in ('swim', 'hold', 'half'):
        X, Y = {22: (31, 57), 23: (30, 57), 24: (29, 57), 25: (28, 57), 26: (27, 55), 27: (26, 52)}[p]
        T.sprite(HEAD['look'], X, Y, WHO['diver'], True)
        if how == 'half':
            T.sprite(['..Ssd..', '..Ssd..', '..Ssd..', '..Rrr..', '..Rrr..'], X, Y + 5, WHO['diver'])
        else:
            T.sprite(['.sssss.', '.dssssd'], X, Y + 2, WHO['diver'])
        T.put(box(X - 1, 60 if how == 'swim' else 58, X + 7, 60 if how == 'swim' else 58), 'th_jadewater', 7.4)
        c = (X - 2.8, Y + 2.0) if how == 'swim' and p % 2 else (X - .4, Y + 4) if how == 'swim' else (25, STEP + 1 + .5 * (how == 'hold'))
        if how != 'swim' or p % 2:
            arm(T, 'diver', (X + 2, Y + 1.6), c, BONE, -1, thumb=(1, 0) if how == 'half' else (0, -1))


def neighbour(T, p):
    x = 41
    foot = 50 + heave(1, p)
    up = 7 <= p < 12
    body = ['..vwW..', '.vwwWW.', '.vwwW..', '.vwwW..', '.rrrR..', '.rrrR..', '.Dr.r..', '..d.dd.']
    C = WHO['neighbour']
    T.sprite(body, x - 1, foot, C, True)
    T.sprite(HEAD['up' if up else 'look'], x - 1, foot - 8, C, True)
    T.sprite(['bb', 'bb'], x + 5, foot - 11, dict(b=('th_hair', 7.5)))
    lift = {20: 1, 21: 2, 22: 2, 23: 1}.get(p, 0)
    a, c = (x + 1, foot - 6), (x - 2.6, foot - 5 - 1.4 * lift)
    arm(T, 'neighbour', a, c, BONE, -1, C['v'], thumb=(1, 0))
    X, Y = int(np.floor(c[0] + .5)), int(np.floor(c[1] + .5))
    T.put(box(X - 1, Y - 3, X, Y - 1), 'th_cloth_teal', 4.6)
    T.put(box(X - 1, Y - 3, X, Y - 3), 'th_cloth_teal', 7.6)


# ---- the hornbill, flying left. k black, K black in the light, g wing's shaded white, w white, W lit, y bill, Y lit bill, c casque, e eye
BIRD = dict(k=('th_hornblack', 1.2), K=('th_hornblack', 3.6), g=('th_hornblack', 2.6), w=('th_hornblack', 7.4), W=('th_hornblack', 9.0), y=('th_billgold', 5.0), Y=('th_billgold', 7.0), c=('th_billgold', 6.0), n=('th_hornblack', 7.6), m=('th_hornblack', 5.8), e=('th_cloth_red', 5.4), i=('th_hornblack', 6.4))
NEAR = (['..............kk.k.',                                                # the wing high, level from a little below, low, and halfway up
         '............kkkk.kk',
         '...........Kkkkkkk.',
         '...........KkWWWkk.',
         '..........KkkkWWWw.',
         '..........Kkkkkkw..',
         '..cckk...Kkkkkkw...',
         '.YYkekk..Kkkkkw....',
         'YYYkkkknnkkkkkk....',
         'y...kknmmkkkkkkww..',
         '.......mkkkkkwwwwkw',
         '..........kkk...wkw'],
        ['............kk.....',
         '..cckk.....gggk....',
         '.YYkekk...gggg.....',
         'YYYkkkknnkkkkkk....',
         'y...kknmmkkkkkkww..',
         '.......mKkkkkkwwwkw',
         '.........KkWWkkkwkw',
         '..........KkkWWkkw.',
         '...........Kkkkkkk.',
         '............kk.kk.k'],
        ['..cckk.............',
         '.YYkekk............',
         'YYYkkkknnkkkkk.....',
         'y...kknmmkkkkkkww..',
         '.......mKkkkkwwwwkw',
         '........Kkkkkkw.wkw',
         '........KkWWkkw....',
         '.........KkkWWkw...',
         '..........Kkkkkkk..',
         '...........Kkkkkk.k',
         '.............kk.kk.'],
        ['..............kk.k.',
         '............Kkkkkkk',
         '..........KkkWWWkk.',
         '..cckk...KkkkkWWWw.',
         '.YYkekk..Kkkkkkkw..',
         'YYYkkkknnkkkkkkw...',
         'y...kknmmkkkkkkww..',
         '.......mkkkkkwwwwkw',
         '..........kkk...wkw'])
FAR = (['..........k.k.',
        '........kkkkkk',
        '.......KkWWkk.',
        '.ckk..KkkkWw..',
        'YYkiknkkkkk...',
        'y.kk.mkkkkkkw.',
        '.......kk.wwkw'],
       ['.ckk.....ggk..',
        'YYkiknkkkkk...',
        'y.kk.mkkkkkww.',
        '......KkkkkWkw',
        '.......KkWWkkk',
        '.........Kkkkk',
        '............kk'],
       ['.ckk..........',
        'YYkiknkkkk....',
        'y.kk.mkkkkkww.',
        '......Kkkkwwkw',
        '......KkWWkw..',
        '.......KkkkWk.',
        '........Kkkkkk',
        '..........kk.k'],
       ['..........kk.k',
        '........kkkkk.',
        '.ckk...KkWWkk.',
        'YYkiknKkkkWw..',
        'y.kk.mkkkkkkw.',
        '.......kk.wwkw'])
FACING = (8, 3, 2, 5), (4, 1, 1, 3)                                           # the row of the beak's line in each view, near and far bird
BEAT = (0, 1, 2, 3)                                                           # one slow wingbeat


def hornbill(T, p, art):
    """It crosses from right to left: near us on the art version, farther off and smaller under the date."""
    if not 1 <= p <= 13:
        return
    view = BEAT[(p - 1) % 4]
    rows = (NEAR if art else FAR)[view]
    if art:
        x, y = 64 - 7 * (p - 1), 16 + (1, 0, -1, 0)[view]
    else:
        x, y = 62 - 6 * (p - 1), (32, 29, 29, 31)[view]
    T.sprite(rows, x, y - FACING[not art][view] + len(rows) - 1, BIRD)


# ---- the scene
_STILL = {}


def still(art):
    """What never changes: sky, towers, lake, and the raft houses on sheets of their own."""
    if art not in _STILL:
        T, im = Tones(), np.zeros((N, N, 3))
        backdrop(T, art)
        T.lay(im)
        lake(T, light(im))
        sheets = []
        for draw in HOUSES:
            R = Tones()
            draw(R)
            sheets.append(R)
        mirror(T, sheets)
        _STILL[art] = T, sheets
    return _STILL[art]


def mirror(T, sheets):
    """Each raft house upside down under itself, close to the water's own tone, with level gaps."""
    for R, foot in zip(sheets, (51, 55, 56)):
        for y in range(foot, min(N, foot + 13)):
            src = int(foot - 1 - (y - foot) * 1.5)
            for x in range(N):
                if R.step[src, x] < 0 or _hash(x // 5, y, 6) < .16 or (y - foot) % 4 == 3:
                    continue
                if R.step[src, max(0, x - 1)] < 0 > R.step[src, min(N - 1, x + 1)]:
                    continue
                T.step[y, x] = max(.8, 1.2 + .28 * min(5, R.step[src, x]))
                T.name[y, x] = T.index('th_jadewater')
    for y in range(55, N):                                                    # the lit window: one soft column straight below it, dimmer row by row, with one ripple across
        T.put(box(3, y, 6 + (y == 58), y), 'th_lampwater', 7.5 - .8 * (y - 55) - 1.5 * (y == 58))


SPLASH = {17: ['.w.......w.', '..w.....w..', 'wWW.....WWw'],
          18: ['...w...w...', '.w..W......', '.....w.W.w.', '..Ww..wW...', '.wWWwwWWWw.', '..wWWWWWw..'],
          19: ['.w.......w.', '....w..w...', '..w....w...', '.wwW.wWww..']}


def splash(T, p):
    if p in SPLASH:
        T.sprite(SPLASH[p], int(DIVE[0]) - 5, int(DIVE[1]) + (p > 17), dict(w=('th_jadewater', 8.4), W=('th_jadewater', 10)))


def scene(p, art):
    p %= BEATS
    B, sheets = still(art)
    T = B.copy()
    for y, thick, x0, x1, much, start in RISING[art]:
        u = ((p - start) % BEATS) / BEATS
        veil(T, YY < SHORE, y - 3 * u, thick, x0, x1, much * np.sin(np.pi * u))
    rings(T, p, (YY >= SHORE) & (T.name != T.index('th_lampwater')))
    for i, R in enumerate(sheets):
        lay_down(T, rocked(R, i, p))
        if i == 1:
            neighbour(T, p)
    diver(T, p)
    splash(T, p)
    hornbill(T, p, art)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'raft houses')


if __name__ == '__main__':
    walls = {'the tower': [(y, pk.shade('th_karstnear', 2.2)) for y in (0, 27)]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=walls)
    pk.finish(problems, code)
