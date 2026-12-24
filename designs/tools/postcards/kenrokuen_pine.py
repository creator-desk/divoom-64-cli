"""kenrokuen-pine: gardeners take the winter ropes down from an old pine that leans over a pond in Kanazawa, beside a stone lantern on two legs, while a grey heron watches; Japan, on a 64x64 LED panel.

The picture. A clear cool morning in late March. An old black pine with plated orange-brown bark leans out over a still pond, its long low limbs in flat pads of needles and held up by straight wooden props that
stand in the water. A tall pole stands behind it. On the far side its straw ropes still fan out to the limbs; on the near side they are down and lie on the grass in two flat coils. One gardener, grey-haired under a teal headscarf,
stands on a weathered three-legged garden ladder at the end of a limb, and a second, with short black hair and a yellow jacket, gathers below. A clipped hedge, one early plum, two bare trees in bud and pale hills lie
behind, with old snow in the hedge's shade. It is an invented garden, not the well-known view across the pond there.

Facts, from written sources (the prefecture's notices, nippon.com, japanesegardens.jp, a page on the lantern and dealers' pages on the ladders). The ropes hang from tall poles, are tied straight to the
branches, go up from the first of November and come down from the middle of March, the oldest pine last. None of these sources says how the ropes come off, so the order shown (untied at the branch, let go at the pole,
gathered below) is a guess from how they are put up. The lantern there is 2.67 m high; its long leg stands in the water and its short one on a rock, as here. A garden ladder of 2.4 m has two rails with treads and one leg behind.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The rope is untied and swings down in a slow curve; the gardener below catches its end; the limb springs up a pixel and sheds a little dry
dust. The rope lets go at the pole and falls, is wound into a coil and laid on the others. The heron takes one step, looks at itself in the water and steps back.

How the loop closes. The next rope of the same kind: from the ladder the gardener draws one round from the far side of the limb, where others still hang, and it takes the place of the first and pulls the
limb down again by its pixel. The new coil lies on the larger of the two for a moment, a row higher, then settles to the size that one had before.

The face. The tree is drawn lower, with its top in the right-hand columns past the date. There are two poles, as the great pine there has several: a tall one at the right edge whose ropes stand still, and a low one
whose top is at row 28 and which holds the rope of the story, so nothing moves above row 28 between columns 10 and 54. That rope is one pixel wide
and sags, steep at the pole and nearly level at its end, until the gardener below draws it straight; the ropes that stand are straight.

Scale. About 10 px a metre at the bank: the gardeners 17 rows, the ladder 21 rows, the heron 10 rows. The pine is 44 rows and the pole 51, so this tree is about 4.5 m high where the oldest pine there is about 9 m; the lantern
is 14 rows, about half the height of the real one; the props show 12 to 13 rows above the water.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'kenrokuen-pine'
FRAMES, SPEED = 48, 200
META = {"title": "The Propped Pine", "category": "creative",
        "description": "Early spring in a garden in Kanazawa, Japan: gardeners take the winter ropes down from a great old pine that leans over a pond on wooden props, "
                       "beside a stone lantern on two legs, while a grey heron watches. #japan #garden #pixelart"}
# the series' dark text pair, for pearl, day, dawn, mist and snow skies
TEXT = ('#0B1A46', '#4C0C2C')

pk.register_ramps({
    # ---- skies
    # clear spring blue (1-4), pale at the horizon (7-9)
    'jp_day': pk.make_ramp(['#34669E', '#6098C6', '#90BCD8', '#BCD8DE', '#E2E5D8', '#FBF4E2']),
    # sunrise mist: violet blue in the folds, pearl, rose cream toward the sun
    'jp_mist': pk.make_ramp(['#565F82', '#868CAA', '#B6B0C2', '#DCCACC', '#F3DFD4', '#FFF6EA']),
    # ---- water
    # a garden pond
    'jp_pond': pk.make_ramp(['#12282E', '#22443E', '#44664E', '#7A9274', '#B4C2A4', '#E8E8D4']),
    # ---- blossom
    'jp_bud': pk.make_ramp(['#481E3A', '#7E304E', '#B64E6C', '#DA7E92', '#F2B0B6', '#FEDFDC']),
    'jp_cherrybark': pk.make_ramp(['#1A1626', '#332838', '#55424A', '#7E665F', '#AC9082', '#DAC4B0']),
    # ---- plants
    # black pine: blue green
    'jp_pine': pk.make_ramp(['#0E2230', '#183A40', '#2A5648', '#4E7A54', '#8AA46A', '#CCD49C']),
    # black pine bark in plates: violet joints (0-2), rust (4), orange brown in the sun (6-8)
    'jp_pinebark': pk.make_ramp(['#1E1424', '#46282E', '#7C4632', '#AE6C40', '#D89C66', '#F4D2A0']),
    # its limbs: the same bark, kept apart because the water shows only the trunk
    'jp_limb': pk.make_ramp(['#1E1424', '#46282E', '#7C4632', '#AE6C40', '#D89C66', '#F4D2A0']),
    'jp_cedar': pk.make_ramp(['#122030', '#20383E', '#365242', '#5C7450', '#92A06E', '#CED0A4']),
    'jp_grass': pk.make_ramp(['#1A3438', '#32583E', '#5A8444', '#90AE54', '#C4D080', '#EEF0BE']),
    'jp_moss': pk.make_ramp(['#16302C', '#2C5032', '#507634', '#86A042', '#BCC86C', '#EAECB0']),
    # young leaves: copper (2-4) to fresh green (6-10)
    'jp_youngleaf': pk.make_ramp(['#382A30', '#6E4838', '#A06E46', '#B2A254', '#CED47E', '#F2F6C0']),
    # ---- ground
    # castle and moat walls
    'jp_stone': pk.make_ramp(['#1E2638', '#3A4454', '#606872', '#8C908E', '#BCB8AA', '#E8E0CC']),
    'jp_snow': pk.make_ramp(['#4A5C86', '#7C90B2', '#ACBCD0', '#D2DAE0', '#EEEBE6', '#FFFCF4']),
    # ---- made things
    # dark inn wood
    'jp_timber': pk.make_ramp(['#160F1E', '#2E2028', '#4E3632', '#785442', '#A87E5E', '#DCB88E']),
    # pale counter wood, bamboo
    'jp_wood': pk.make_ramp(['#3A2230', '#704840', '#A87652', '#D4A470', '#F0CC98', '#FFEECA']),
    'jp_rope': pk.make_ramp(['#3A2A34', '#6C5444', '#A0845A', '#CCB07C', '#E8D4A6', '#FAF0D2']),
    # ---- living things
    'jp_heron': pk.make_ramp(['#161C32', '#323E5A', '#5A6C84', '#8A9AA6', '#C4CAC4', '#FAF2DE']),
    # skin: deep brown 1-3, brown 4-5, tan 6-7, fair 8-9
    'jp_skin': pk.make_ramp(['#32162E', '#683630', '#A4603C', '#D89662', '#F8C69A', '#FFEAD2']),
    # hair: black (0-1), dark brown (2-3), brown (4-5), fair (6-8), grey white (9-10)
    'jp_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B2A49C', '#ECE6E0']),
    'jp_denim': pk.make_ramp(['#181E3C', '#2C3C60', '#486088', '#748CA8', '#A8B8C0', '#E2E6DC']),
    'jp_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'jp_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'jp_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'jp_cloth_blue': pk.make_ramp(['#141A46', '#22356E', '#345A9C', '#6088BE', '#9CB8D6', '#E2ECEE']),
})
FINE = ('jp_day', 'jp_mist', 'jp_pond', 'jp_snow')   # quarter steps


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

# sky: (row, step); far: the row of the far shore's waterline; foot: the row where the tree and the props meet ground or water; crest: the far hills; hedge: its top; pole: the ropes' poles (column, top row), the first
# holds the rope of the story; trunk and limbs: the points they run through, root first; pads: (column, row of the underside, half width, height); free: the pad of the limb that is let go; props: (column, row) at the
# limb and at the foot; tip: where the rope is tied to that limb; ropes: (pole, column, row) of those that still stand; back: where the ropes round the far side of the limb disappear behind it; high, low: the two
# gardeners' left column and the row of the ladder's feet or their own; hand: how many rows above their feet the lower one's raised hand is; heron, lamp, coil: left column and lowest row
PLAN = {
    True: dict(sky=[(0, 0.8), (12, 1.3), (24, 2.2), (34, 3.8), (42, 4.8)], far=48, foot=51, crest=35, hedge=45, pole=[(41, 0, 51)], bank=58,
               trunk=[(38, 52), (39, 47), (42, 42), (46, 35), (49, 28), (50, 23), (49, 18)],
               limbs=[[(45, 36), (39, 33), (31, 31), (25, 28)], [(46, 35), (53, 36), (60, 35), (66, 36)], [(49, 28), (55, 27), (61, 27), (66, 26)], [(49, 24), (44, 22), (39, 22)]],
               pads=[(38, 20.6, 6, 4), (61, 25, 8, 4), (50, 16.4, 8, 4.6), (58, 19, 5, 3), (61, 34, 8, 4), (52, 34.6, 5, 3), (37, 29.6, 6, 4)], free=(27, 27, 7, 4),
               props=[(46, 38, 47, 50), (57, 37, 58, 50), (62, 36, 63, 49)], tip=(23, 28),
               ropes=[(0, 47, 13), (0, 57, 17), (0, 73, 20)], back=(32, 25), high=(9, 52, 41), low=(26, 54), hand=14, heron=(52, 59), lamp=(0, 62), coil=(10, 57), plum=(3, 33), bare=[(58, 38), (52, 41)]),
    False: dict(sky=[(0, 2.0), (26, 2.0), (32, 2.2), (40, 3.2), (48, 4.0)], far=49, foot=52, crest=37, hedge=47, pole=[(36, 28, 56), (56, 3, 24)], bank=60,
                trunk=[(39, 54), (40, 49), (43, 45), (48, 39), (53, 32), (55, 26), (55, 21)],
                limbs=[[(46, 42), (39, 38.6), (31, 37.6), (25, 36)], [(48, 40), (55, 41), (60, 40), (66, 41)], [(54, 31), (59, 30), (66, 30)], [(53, 33), (50, 30), (47, 30)]],
                pads=[(56, 19.4, 7, 4), (63, 23, 5, 3), (61, 29, 7, 3.6), (50, 30.4, 5, 2.6), (62, 39, 7, 4), (54, 39.8, 4, 2.4), (38, 36.4, 6, 3)], free=(28, 35, 6, 3.6),
                props=[(47, 43, 48, 51), (60, 41, 61, 51)], tip=(23, 35),
                ropes=[(1, 60, 17), (1, 71, 22), (0, 44, 35)], back=(31, 33), high=(9, 54, 44), low=(26, 58), hand=14, heron=(52, 60), lamp=(0, 63), coil=(10, 59), plum=(3, 36), bare=[(58, 43)]),
}


# ---- what lies behind

def behind(T, art):
    """Sky, pale hills, bare trees in bud, a plum in flower and the clipped hedge on the far side."""
    P = PLAN[art]
    T.put(YY >= 0, 'jp_day', whole(sky_steps(P['sky'], YY), 4))
    c = P['crest']
    far = c + 2.2 * np.cos((XX - 14) / 8.0) + 1.6 * vn(XX / 5.0, 0 * XX, 1.0, 4)
    T.put(YY >= far, 'jp_mist', whole(2.1 + 0.08 * (YY - far), 4))
    near = c + 5 + 1.8 * np.cos((XX - 52) / 9.0) + 1.2 * vn(XX / 4.0, 0 * XX, 1.0, 9)
    T.put(YY >= near, 'jp_mist', whole(1.5 + 0.08 * (YY - near) + 0.5 * (vn(XX / 2, YY, 2.0, 7) - 0.5), 4))
    h = P['hedge']
    for i, (x, r) in enumerate(P['bare']):
        bare(T, x, r, h + 1, 41 + i)
    plum(T, *P['plum'], h + 1)
    top = h + np.round(0.9 * vn(XX / 6.0, 0 * XX, 1.0, 15))
    T.put(YY >= top, 'jp_cedar', whole(3.4 - 0.32 * (YY - top) + 1.2 * (vn(XX, YY, 1.3, 16) - 0.5), 2))
    T.put(YY == top, 'jp_cedar', whole(5.0 + 0.8 * (vn(XX, YY, 1.6, 17) - 0.5), 2))


def bare(T, x, top, foot, seed):
    """A small bare tree in bud: a short trunk that forks low, unlike boughs that rise and a haze of copper buds at their ends."""
    line(T, [(x, foot), (x, top + 5)], 'jp_cherrybark', 3.0)
    for i, (dx, up) in enumerate(((-3, 3), (-1, 0), (2, 1), (4, 4))):
        line(T, [(x, top + 6 - i % 2), (x + dx * 0.6, top + up + 3), (x + dx, top + up)], 'jp_cherrybark', 4.0)
        for k in range(4):
            T.dot(x + dx + 3 * (_hash(i, k, seed) - 0.5), top + up + 3 * (_hash(k, i, seed + 1) - 0.4), 'jp_youngleaf', 5.0)


def plum(T, x, top, foot):
    """One early plum: a crooked dark stem and rose flowers strung along the twigs, sky between them."""
    line(T, [(x + 1, foot), (x, foot - 5), (x + 1, top + 5)], 'jp_cherrybark', 1.8, 2)
    for i, (dx, up) in enumerate(((-4, 4), (-2, 0), (2, 1), (4, 5))):
        line(T, [(x + 1, top + 7), (x + dx * 0.6, top + up + 3), (x + dx, top + up)], 'jp_cherrybark', 4.0)
    for i, (dx, r) in enumerate(((-3, 3), (-4, 4), (-2, 0), (-2, 1), (-1, 3), (0, 1), (2, 1), (2, 2), (1, 4), (4, 4), (4, 6), (3, 5), (-3, 6), (0, 6), (2, 7))):
        T.dot(x + dx, top + r, 'jp_bud', 6.4 + 2 * (i % 3 == 0))
        T.dot(x + dx + 1, top + r, 'jp_bud', 5.0)


def ground(T, art):
    """The near bank: spring grass, a strip of old snow in the hedge's shade, stones along the water."""
    P = PLAN[art]
    b = P['bank']
    edge = b - 7.0 * ease((XX - 44) / 4.0) + 0.9 * (vn(XX / 3.0, 0 * XX, 1.0, 31) - 0.5)
    on = (YY >= P['foot'] - 3) & (YY <= edge) & (XX < 49)
    T.put(on, 'jp_grass', whole(3.4 - 0.10 * (YY - P['foot']) + 1.3 * (vn(XX, YY * 2, 2.4, 32) - 0.5), 2))
    rim = on & ~shifted(on, 0, -1)
    T.put(rim, 'jp_stone', whole(3.4 + 2.0 * vn(XX / 2.6, 0 * XX, 1.0, 33), 2))
    s = P['foot'] - 3
    snow = (YY >= s - 1) & (YY <= s + 1.2 + 0.8 * vn(XX / 3.0, 0 * XX, 1.0, 35)) & (XX < 8 - 1.6 * (YY - s) + 1.5 * vn(XX, YY, 2.0, 36))
    snow &= vn(XX / 2.2, YY * 0.7, 1.0, 38) > 0.34
    snow &= XX < 8
    T.put(snow, 'jp_snow', whole(5.0 - 1.1 * (YY - s), 4))
    return on


# ---- the pine

def pad(T, cx, under, half, high, seed, lift=0):
    """A flat pad of needles: an even underside in deep shade, a loose lumpy top in the sun, tufts that stand up a little."""
    u = (XX - cx) / half
    body = high * np.clip(1 - np.abs(u) ** 2.4, 0, 1) ** 0.85
    top = under - lift - body * (0.72 + 0.5 * vn((XX - cx) / 2.3, 0 * XX, 1.0, seed))
    low = under - lift + 0.55 * (_hash(XX - cx, 0 * XX, seed + 3) > 0.6) - 1.0 * (np.abs(u) > 0.84)
    on = (np.abs(u) < 1) & (YY >= np.round(top)) & (YY <= np.round(low))
    d = (YY - np.round(top)) / np.maximum(np.round(low) - np.round(top), 1)
    T.put(on, 'jp_pine', whole(np.clip(5.9 - 4.3 * d + 0.8 * u + 1.5 * (_hash(XX - cx, YY - under + lift, seed + 5) - 0.5), 1.0, 7.0), 2))


def limb(T, pts, r0, r1, lift=0):
    """A limb of the pine: orange brown above, violet beneath. `lift` raises its outer end."""
    pts = np.array(pts, float)
    n = len(pts)
    pts[:, 1] -= lift * (np.arange(n) / (n - 1.0)) ** 2
    along, off, d = tube(pts, r0, r1)
    on = d <= 1.05
    up = on & ~shifted(on, 0, 1)
    T.put(on, 'jp_limb', whole(3.4 + 1.6 * (_hash(np.round(along / 2.4), np.round(off), 51) - 0.5), 2))
    T.put(up, 'jp_limb', whole(5.6 + 1.2 * (_hash(np.round(along / 3), 0 * XX, 52) - 0.5), 2))


def stem(T, pts, r0, r1):
    """The old trunk: plates of bark between dark joints, the sun on its right."""
    along, off, d = tube(pts, r0, r1)
    on = d <= 1.0
    row = np.floor(along / 4.2)
    col = np.floor((off * 1.3 + 0.8 * _hash(row, 0 * row, 61)))
    joint = ((np.abs(along / 4.2 - row) < 0.2) & (_hash(row, col, 63) > 0.3)) | (np.abs(off * 1.3 + 0.8 * _hash(row, 0 * row, 61) - col) < 0.16)
    st = 4.6 + 2.2 * off * -1 + 1.1 * (_hash(row, col, 62) - 0.5)
    T.put(on, 'jp_pinebark', whole(np.clip(np.where(joint, st - 1.3, st), 1.2, 7.4), 2))


def tube(pts, r0, r1, per=6):
    """A thick line through (x, row) points, tapering from radius r0 to r1: for each pixel how far along it lies, how far off its middle (-1 to 1) and whether it is inside (below 1)."""
    pts = np.array(pts, float)
    t = np.linspace(0, len(pts) - 1, (len(pts) - 1) * per + 1)
    ext = np.vstack([2 * pts[0] - pts[1], pts, 2 * pts[-1] - pts[-2]])
    i = np.minimum(t.astype(int), len(pts) - 2)
    f = (t - i)[:, None]
    a, b, c, d = ext[i], ext[i + 1], ext[i + 2], ext[i + 3]
    line = 0.5 * (2 * b + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f ** 2 + (3 * b - a - 3 * c + d) * f ** 3)
    run = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(line, axis=0).T))])
    best, along, off = np.full((N, N), 99.0), np.zeros((N, N)), np.zeros((N, N))
    for k in range(len(line) - 1):
        (x0, y0), (x1, y1) = line[k], line[k + 1]
        dx, dy = x1 - x0, y1 - y0
        q = np.clip(((XX - x0) * dx + (YY - y0) * dy) / max(dx * dx + dy * dy, 1e-9), 0, 1)
        ex, ey = XX - x0 - q * dx, YY - y0 - q * dy
        s = (run[k] + q * (run[k + 1] - run[k])) / run[-1]
        d_ = np.hypot(ex, ey) / (r1 + (r0 - r1) * (1 - s) ** 0.8)
        new = d_ < best
        best, along = np.where(new, d_, best), np.where(new, s * run[-1], along)
        off = np.where(new, np.where(ex * dy - ey * dx >= 0, -1, 1) * d_, off)
    return along, off, best


def line(T, pts, name, step, wide=1):
    """A thin line through (x, row) points, one pixel a step, `wide` pixels across."""
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = int(max(abs(x1 - x0), abs(y1 - y0), 1))
        for i in range(n + 1):
            for w in range(wide):
                T.dot(x0 + (x1 - x0) * i / n + w, y0 + (y1 - y0) * i / n, name, step - 1.6 * w)


def pine(T, art, lift):
    """The tree with its pole and the ropes that still stand; the limb over the ladder rides `lift` pixels higher when it is free."""
    P = PLAN[art]
    for px, py, end in P['pole']:
        line(T, [(px, py), (px, end)], 'jp_rope', 5.6, 1 if art or py < 20 else 2)
    line(T, [P['pole'][0][:2], P['back']], 'jp_rope', 4.4)
    for x0, r0, x1, r1 in P['props']:
        line(T, [(x0, r0), (x1, r1)], 'jp_wood', 5.4, 2)
    for i, pts in enumerate(P['limbs']):
        limb(T, pts, 1.7, 0.7, lift if i == 0 else 0)
    x, r = P['trunk'][0]
    for dx, dr, thick in ((-7, 3.0, 1.3), (-3, 4.0, 1.4), (2, 3.6, 1.5), (6, 2.0, 1.4)):          # roots that grip the bank
        limb(T, [(x + 0.2 * dx, r - 1), (x + 0.6 * dx, r + 0.6 * dr), (x + dx, r + dr)], 2.2, thick * 0.5)
    stem(T, P['trunk'], 4.2, 1.5)
    for i, (x, r, half, high) in enumerate(P['pads']):
        pad(T, x, r, half, high, 70 + 5 * i)
    x, r, half, high = P['free']
    pad(T, x, r, half, high, 95, lift)
    for i, (k, x, r) in enumerate(P['ropes'][::-1]):
        px, py, _ = P['pole'][k]
        line(T, [(px, py + 1 + 2 * i), (x, r)], 'jp_rope', 6.0)
    for px, py, _ in P['pole']:
        T.dot(px, py, 'jp_rope', 7.6)
        T.dot(px, py + 1, 'jp_rope', 4.4)


# ---- the people

HIGH_HEAD = {'up': ['..cccc.',
                    '.cccccs',
                    '.cCCses',
                    'Chhssssn',
                    '.hhSss.',
                    '...Ss..'],
             'on': ['..cccc.',
                    '.cccccc',
                    '.cCCsss',
                    'Chhsses',
                    '.hhSsssn',
                    '...Sss.']}
HIGH = ['.jjjj..',
        'jjjjjJ.',
        'jjjjjJ.',
        'jjjjjJ.',
        'jjjjJ..',
        '.dddd..',
        '.dddDD.',
        '.dd.DD.',
        '.dd.DD.',
        '.kk.kk.',
        '.kkkkkk']
HINK = dict(c=('jp_cloth_teal', 6.6), C=('jp_cloth_teal', 4.4), h=('jp_hair', 7.6), s=('jp_skin', 7.0), n=('jp_skin', 7.8), S=('jp_skin', 5.6), e=('jp_hair', 0.0), j=('jp_cloth_red', 5.8), J=('jp_cloth_red', 4.2),
            d=('jp_denim', 2.8), D=('jp_denim', 1.8), k=('jp_timber', 2.4))
LOW_HEAD = {'up': ['..hhhhh.',
                   '.sshhhhh',
                   '.seshhhh',
                   'nssssshh',
                   '..sssSh.',
                   '...sSS..'],
            'on': ['..hhhhh.',
                   '.hhhhhhh',
                   '.ssshhhh',
                   '.sesshhh',
                   'nssssSh.',
                   '...sSS..']}
BENT = ['.....yyyy..',
        '...yyyyyyY.',
        '..yyyyyyYY.',
        '..yyyyydddD',
        '......dddDD',
        '......dd.DD',
        '......dd.DD',
        '......bb.bb',
        '.....bbb.bb']
LOW = ['..yyyyY.',
       '.yyyyyYY',
       '.yyyyyYY',
       '.yyyyyY.',
       '.yyyyyY.',
       '..ddddD.',
       '..dddDD.',
       '..dd.DD.',
       '..dd.DD.',
       '..bb.bb.',
       '.bbb.bb.']
LINK = dict(h=('jp_hair', 1.0), s=('jp_skin', 3.4), n=('jp_skin', 4.2), S=('jp_skin', 2.2), e=('jp_hair', 0.0), y=('jp_cloth_yellow', 6.0), Y=('jp_cloth_yellow', 4.4), d=('jp_denim', 3.6), D=('jp_denim', 2.4),
            b=('jp_cloth_blue', 2.4))


BONE = 3.35                                    # half an arm, the same for both gardeners and in every pose


def elbow(a, b, side):
    """The elbow between shoulder a and hand b for somebody who faces `side` (1 right, -1 left): below a hand held out, behind one held low; the build stops when the hand is out of reach."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    far = np.hypot(dx, dy)
    assert far <= 2 * BONE + 0.05, ('out of reach', a, b, round(float(far), 1))
    out = side * np.sqrt(max(BONE ** 2 - far ** 2 / 4, 0)) / far
    return (a[0] + b[0]) / 2 - dy * out, (a[1] + b[1]) / 2 + dx * out


def reach(T, a, b, side, ink, hand):
    """An arm from the shoulder a over its elbow to the hand b: two pixels thick, one at the wrist, and a hand two pixels wide."""
    path = []
    pts = [a, elbow(a, b, side), b]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = int(np.ceil(max(abs(x1 - x0), abs(y1 - y0), 1)))
        path += [(round(x0 + (x1 - x0) * i / n), round(y0 + (y1 - y0) * i / n), abs(y1 - y0) > abs(x1 - x0)) for i in range(n + 1)]
    steep = path[-1][2]
    path = [q for q in path if q[:2] != (round(b[0]), round(b[1]))]
    for u, v, up in path[:-1]:                 # the second pixel lies in front of a steep part and under a level one
        T.dot(u + up * side, v + (not up), ink[0], ink[1] - 1.4)
    for u, v, _ in path:
        T.dot(u, v, *ink)
    bx, by = round(b[0]), round(b[1])
    if len(path) > 1 and path[-2][0] != u and path[-2][1] != v:    # nothing hangs on by a corner only: not the wrist on the sleeve
        T.dot(path[-2][0], v, ink[0], ink[1] - 0.6)
    if not (abs(u - bx) + abs(v - by) == 1 or (u, v) in ((bx + steep + 1, by), (bx - 1, by - (not steep)), (bx + 1, by - (not steep)))):    # nor the hand on the wrist
        T.dot(bx, v, ink[0], ink[1] - 0.6)
    T.dot(*b, *hand)
    T.dot(b[0] + steep, b[1] - (not steep), hand[0], hand[1] - 0.6)


def ladder(T, x, foot, top):
    """A three-legged garden ladder of weathered wood: two rails, each with a lit and a dark edge, that widen toward the ground, a tread every three rows between them, and one leg behind, well clear of them.
    Its feet stand on the grass on row `foot` (left rail), one row above (right rail) and three above (the leg)."""
    left = [(x + 5, top), (x + 3, foot)]
    right = [(x + 8, top), (x + 10, foot - 1)]
    line(T, [(x + 9, top), (x + 15, foot - 3)], 'jp_wood', 2.4)
    for r in range(top + 1, foot - 1, 3):
        q = (r - top) / (foot - top)
        line(T, [(x + 5 - round(2 * q), r), (x + 9 + round(2 * q), r)], 'jp_wood', 5.4)
    line(T, left, 'jp_wood', 3.8, 2)
    line(T, right, 'jp_wood', 3.8, 2)


RINK = dict(r=('jp_rope', 7.0), R=('jp_rope', 4.6), o=('jp_rope', 1.8))
COIL = {2: ['.rr.',
            'r..R',
            'r..R',
            '.RR.'],
        3: ['.rrr.',
            'rr..R',
            'r...R',
            'rR.RR',
            '.RRR.']}
# coils lying flat on the grass, seen from a little above: turns of rope round a long hole; the large one lies over the edge of the small one
FLAT = ['...rrrrr...',
        '.rrRgggRrr.',
        'rRRgggggRRr',
        '.RrRgggRrR.',
        '...RRRRR...']
SMALL = ['..rrrr..',
         'rrRgggrR',
         'rRrgggRR',
         '..RRRR..']


def flat(T, rows, x, foot):
    """A coil on the grass, with the shade it throws along its lower edge and round its sides, which also parts it from the one beneath."""
    ink = {c: ('jp_grass', 2.6) for c in 'rR'}
    for dx, dy in ((-1, 0), (1, 0), (0, -1)):
        T.sprite(rows, x + dx, foot + dy, ink)
    T.sprite(rows, x, foot, dict(RINK, g=('jp_grass', 2.6)))


HERON = {'watch': ['...wwk.....',
                   'bbbewkk....',
                   '....ww.....',
                   '.....w.....',
                   '....ww.....',
                   '....wggg...',
                   '....gggGGg.',
                   '.....GGGGGk',
                   '......l.l..',
                   '......l.l..'],
         'step': ['..wwk......',
                  'bbewkk.....',
                  '...ww......',
                  '....w......',
                  '....ww.....',
                  '....wggg...',
                  '....gggGGg.',
                  '.....GGGGGk',
                  '.....l..l..',
                  '....l...l..'],
         'look': ['...........',
                  '...........',
                  '...........',
                  '..wwk......',
                  '..ewww.....',
                  '..b..wwgg..',
                  '..b.wgggGGg',
                  '..b..GGGGGk',
                  '......l.l..',
                  '......l.l..']}
BINK = dict(k=('jp_heron', 0.8), e=('jp_heron', 0.0), b=('jp_rope', 5.6), w=('jp_heron', 9.0), g=('jp_heron', 7.0), G=('jp_heron', 5.0), l=('jp_rope', 4.6))


# ---- the story, pose by pose (32 poses)

def rope(art, p):
    """The rope of the story at pose p: its upper end, its lower end and how far it sags to the left and down; None while there is none."""
    P = PLAN[art]
    (ax, ay), (ex, ey) = (P['pole'][0][0], P['pole'][0][1] + 1), P['tip']
    hx, hy = P['low'][0] - 2, P['low'][1] - P['hand'] - 1                      # just over his raised hand
    if p >= 22 or p <= 4:
        t = {0: 0.34, 1: 0.52, 2: 0.7, 3: 0.87, 4: 1.0}.get(p, 0.0) ** (1.0 if art else 0.6)
        sag = {0: 4, 1: 6, 2: 7 if art else 3.2, 3: 7 if art else 2, 4: 6 if art else 1.4, 31: 2.4, 30: 1.2, 22: 3, 23: 1.4}.get(p, 0.0)
        return (ax, ay), (ex + (hx - ex) * t - 1.6 * np.sin(np.pi * t), ey + (hy - ey) * t), sag * 1.2
    if p <= 7:
        return (ax, ay), (hx, hy), {5: 5, 6: 3.4, 7: 2}[p] if art else 1.4
    if p == 10:
        return (hx + 4, hy - 3), (hx, hy), 0.6
    if p <= 9:                                     # its upper end has slipped off the pole and comes down after it
        t = {8: 0.28, 9: 0.58}[p]
        return (ax + (hx - ax) * t ** 0.8, ay + (hy - ay) * t), (hx, hy), 3 + 3.0 * np.sin(np.pi * t) if art else 1.4
    if p <= 12:                                     # and hangs from his hand
        return (hx - 2, hy + 1), (hx - 3 + (p == 12), P['low'][1] - 2), 0.0
    if p <= 15:                                     # the last of it runs into the coil
        return (hx - 3, P['low'][1] - 6), (hx - 3, P['low'][1] - {13: 1, 14: 3, 15: 5}[p]), 0.0
    if 18 <= p <= 21:                               # the next one, drawn round from the far side of the limb
        t = {18: 0.25, 19: 0.55, 20: 0.82, 21: 0.89}[p]
        bx, by = P['back']
        return (ax, ay), (bx + (ex - bx) * t, by + (ey - by) * t), 1.0 + 0.5 * (p - 18)
    return None


def cord(T, pts, art):
    """The near rope, one pixel wide; in the art its corners are filled a step darker, so that it stays one piece over the long drop."""
    last = None
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = int(max(abs(x1 - x0), abs(y1 - y0)) * 2) + 1
        for i in range(n + 1):
            q = int(round(x0 + (x1 - x0) * i / n)), int(round(y0 + (y1 - y0) * i / n))
            if art and last and q[0] != last[0] and q[1] != last[1]:
                T.dot(last[0], q[1], 'jp_rope', 5.0)
            T.dot(*q, 'jp_rope', 8.0)
            last = q


def hang(a, b, sag, art):
    """The points of a slack rope between a and b. On the face, where it is short, the more it sags the nearer it runs to the corner below its upper end: steep at the pole, nearly level at its end."""
    t = np.linspace(0, 1, 13)
    if not art:
        k = min(1.0, sag / 6.0)
        cx, cy = (a[0] + b[0]) / 2 * (1 - k) + (a[0] + 0.12 * (b[0] - a[0])) * k, (a[1] + b[1]) / 2 * (1 - k) + (b[1] + 0.6) * k
        return [((1 - u) ** 2 * a[0] + 2 * u * (1 - u) * cx + u * u * b[0], (1 - u) ** 2 * a[1] + 2 * u * (1 - u) * cy + u * u * b[1]) for u in t]
    return [(a[0] + (b[0] - a[0]) * u + 0.55 * sag * 4 * u ** 0.8 * (1 - u) * 0.5, a[1] + (b[1] - a[1]) * u + sag * 4 * u * (1 - u) * 0.5) for u in t]


def gardeners(T, art, p):
    P = PLAN[art]
    tx, ty = P['tip']
    # on the ladder
    x, foot = P['high'][0], P['high'][2]
    ladder(T, x, P['high'][1], foot - 9)
    red, hand = ('jp_cloth_red', 6.6), ('jp_skin', 7.4)
    n = 0 if 4 <= p <= 17 else 2 if 19 <= p <= 21 else 1      # columns he leans over the ladder, one for the knot and two for the rope behind the limb
    T.sprite(HIGH[5:], x + 1, foot, HINK)
    T.sprite(HIGH[3:5], x + 1 + n // 2, foot - 6, HINK)
    T.sprite(HIGH[:3], x + 1 + n, foot - 8, HINK)
    T.sprite(HIGH_HEAD['on' if 5 <= p <= 16 else 'up'], x + 2 + n, foot - 11, HINK)
    if 4 <= p <= 16:
        to = (x + 9, foot - 5)                      # on the ladder's rail
    else:
        to = (tx - 2 + n, ty + 1 + (p in (1, 2, 23, 25, 27, 29)))
    reach(T, (x + 6 + n, foot - 9), to, 1, red, hand)
    # on the grass
    cx, cy = P['coil']
    flat(T, SMALL, cx, cy)
    flat(T, FLAT, cx + 5, cy)
    line(T, [(cx + 15, cy - 1), (cx + 16, cy), (cx + 19, cy)], 'jp_rope', 6.0)
    line(T, [(cx, cy - 1), (cx - 1, cy), (cx - 3, cy)], 'jp_rope', 6.0)
    x, foot = P['low']
    gold, palm = ('jp_cloth_yellow', 6.8), ('jp_skin', 3.8)
    if 16 <= p <= 19:
        T.sprite(BENT, x - 1, foot, LINK)
        T.sprite(LOW_HEAD['on'], x - 4, foot - 7, LINK)
        if p <= 18:
            flat(T, FLAT, cx + 5, cy - 1 + (p == 18))
        reach(T, (x + 1, foot - 6), (cx + 14, cy - 4 + (p >= 18)), -1, gold, palm)
        return
    T.sprite(LOW, x, foot, LINK)
    up = p <= 9 or p >= 27
    T.sprite(LOW_HEAD['up' if up else 'on'], x, foot - 11, LINK)
    if p <= 12 or p >= 29:                           # a hand held out for the rope's end
        reach(T, (x + 1, foot - 9), (x - 3, foot - P['hand']), -1, gold, palm)
    elif p <= 15:                                   # winding it in
        T.sprite(COIL[2 if p < 14 else 3], x - 5 - (p >= 14), foot - 5, RINK)
        reach(T, (x + 1, foot - 9), (x - 2, foot - 6 - p % 2), -1, gold, palm)
    else:
        reach(T, (x + 1, foot - 9), (x, foot - 3), -1, gold, palm)


def heron(T, art, p):
    """It watches the rope, takes one step, looks at itself in the water and steps back."""
    x, r = PLAN[art]['heron']
    pose = 'step' if p in (10, 20) else 'look' if 13 <= p <= 17 else 'watch'
    x -= 2 * (11 <= p <= 19) + (p in (10, 20))
    T.sprite(HERON[pose], x, r, BINK)


def dust(T, art, p):
    """A little dry needle dust shaken from the limb when it springs up."""
    x, r, half, _ = PLAN[art]['free']
    for i, (dx, go) in enumerate(((-3, 1), (1, 2), (4, 1), (-1, 3))):
        t = p - go
        if 0 <= t <= 3 + i % 2:
            T.dot(x + dx, r + 2 + 2 * t, 'jp_wood', 4.0)


# ---- the scene

def scene(p, art):
    P = PLAN[art]
    B, G, R, F = Tones(), Tones(), Tones(), Tones()
    behind(B, art)
    ground(G, art)
    pine(R, art, 1 if 1 <= p <= 21 else 0)
    im = np.zeros((N, N, 3))
    B.lay(im)
    wet = YY >= P['far']
    im[wet] = pond(art, p, B, R)[wet]
    G.lay(im)
    R.lay(im)
    T = F
    dust(T, art, p)
    gardeners(T, art, p)
    q = rope(art, p)
    if q:
        cord(T, hang(*q, art), art)
    heron(T, art, p)
    x, r = P['heron']                               # its own pale double, broken into two strokes
    x -= 2 * (11 <= p <= 19)
    for r_, a, b in ((r + 2, 4, 9), (r + 3, 3, 7)):
        m = box(x + a, r_, x + b, r_)
        im[m] = im[m] * 0.5 + np.array(rgb(pk.shade('jp_heron', 7)), float) * 0.5
    T.sprite(LAMP, *P['lamp'], dict(a=('jp_stone', 7.6), b=('jp_stone', 6.0), c=('jp_stone', 4.4), d=('jp_stone', 2.8), o=('jp_stone', 0.6), m=('jp_moss', 5.0), r=('jp_stone', 5.0), R=('jp_stone', 2.6)))
    T.lay(im)
    return im


LAMP = ['.....aa....',
        '.....bb....',
        '...aabbc...',
        '.aabbbbccc.',
        'mabbbbbcccc',
        '.dddddddddd',
        '...boobc...',
        '...boobc...',
        '..abbbbcc..',
        '..ddddddd..',
        '..bb...bc..',
        '.rrrr...bc.',
        'rrRRRr..bc.',
        'RRrRRR..bc.',
        '........dc.']


def pond(art, p, B, R):
    """Still water: the hedge and then the sky lie in it from the far shore's line, and the tree and its props from their own feet, shortened, a step darker and broken into level strokes."""
    P = PLAN[art]
    far, foot = P['far'], P['foot']
    t = np.clip((YY - far) / (N - 1.0 - far), 0, 1)
    wob = np.round(1.5 * 2 * (vn(XX / 9.0, YY * 1.0, 1.0, 26) - 0.5) * np.clip((YY - foot) / 6.0, 0, 1)).astype(int)
    xs = np.clip(XX + wob, 0, N - 1).astype(int)
    im = colours('jp_day', whole(3.4 - 2.6 * t + 0.9 * (vn(XX / 10.0, YY * 1.0, 1.0, 27) - 0.5), 4)) * 0.62 + colours('jp_pond', whole(4.2 - 1.0 * t, 2)) * 0.38
    hedge = YY < far + 3 + np.round(1.4 * vn(XX / 7.0, YY * 1.0, 1.0, 28))
    im[hedge] = colours('jp_cedar', whole(1.9 + 0.35 * (YY - far) + 0.8 * (vn(XX / 4.0, YY * 1.0, 1.0, 29) - 0.5), 2))[hedge]
    rows = np.clip(np.round(foot - 1 - (YY - foot) * 1.75), 0, N - 1).astype(int)
    st, nm = R.step[rows, xs], R.name[rows, xs]
    calm = vn(XX / 7.0, YY * 1.0, 1.0, 34) > 0.24
    for i, name in enumerate(R.names):
        on = (nm == i) & (st >= 0) & (YY >= foot) & (calm | (name != 'jp_pine')) & ((name != 'jp_pine') | (XX > 42))
        if name in ('jp_pine', 'jp_pinebark', 'jp_wood'):
            im[on] = (colours(name, whole(np.clip(st - 0.2, 1.4, 5.6), 1)) * 0.8 + colours('jp_day', 1.0) * 0.2)[on]
    im[YY == far] = colours('jp_stone', whole(3.2 + 2.4 * vn(XX / 2.4, 0 * XX, 1.0, 30), 2))[YY == far]
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'morning')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('jp_day', i / 10))) for t in TEXT for i in range(18, 101)) >= 4.55
    skies = {'day': [(y, pk.shade('jp_day', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
