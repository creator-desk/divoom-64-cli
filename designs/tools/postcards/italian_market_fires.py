"""italian-market-fires: early dusk on a Philadelphia market street in winter, where a shopper takes the one orange that holds up the pile; Pennsylvania, on a 64x64 LED panel.

The picture. A row of brick fronts runs away to the right, each with a sloping tin awning, snow lying on it and bulb light under it. Close by at the left stands a stall: ten oranges in a pyramid, greens in the crate below, a braid of garlic and a string of peppers from the lip, one bare bulb.
A white-haired woman in a cream coat has her mitten on an orange; a young woman in a khaki parka, whose stall it is, stands with her back to her and warms her hands at a steel drum with a small fire. Far down the street two shoppers in scarves stand at another fire.

The story, once a loop (48 frames at 200 ms, on a three-frame beat, 32 poses). The shopper pulls out the right one of the third layer. The top orange, the one with a leaf, loses its hold, rolls down the flank of the pile, drops off the crate and trundles past her boots.
The stallholder never looks round, but her heel is already out before it lands. It stops the runaway, flicks it up, and she catches it behind her back. Only then does she turn and hold it out. The shopper, an orange in each hand, builds the pile again, shuts her eyes with relief, and reaches for the same orange as before.

How the loop closes. There are ten oranges in every pose (`count`, checked at each build): eight that never move, the plain one and the leaf one. Nothing is bought, eaten or hidden; both go back to the very places they came from, in view, and her hand is on the wrong one again when frame 0 comes round.

The camera. Level, 1.6 m up. `upright`, `awning` and `ground` give each pixel its height, its place on the slope and its distance on those three planes, so that fronts, awnings, counters and snow run to one point. The people stand where a metre is 22 pixels in the art and 18.8 in the face.

The face. The street's end lies lower and further right, so that clock and date stand on plain dark brick, the first awning and a corner of dusk, all still, with the light text pair. Nothing changes at x 10-54 above row 28. The art has windows, larger people and paler snow on the tin.

Facts, from written sources (the Encyclopedia of Greater Philadelphia, Wikipedia and Visit Philadelphia on the Ninth Street market, and makers' sheets for drums): metal awnings cover the pavements there and stallholders sell all year; in winter fires burn in barrels in the street by the stands, for sellers and shoppers alike; a 55-gallon drum is 84 to 88 cm high and 57 to 62 cm across; an orange is about 7 cm.

Where it departs from them. The real awnings are of many colours and some are cloth; these are plain tin, so that none is a flag. The oranges are 5 pixels, 23 to 27 cm, some three times life size, so that they are round and can be counted. The drum is 80 cm high and 50 across, heads are about half as large again as life. The fronts, stalls and people are invented and nothing is named.

New here for the series: the ramps pa_tindusk, pa_glowwall, pa_berry, pa_skyscarf and pa_khaki; the helpers `upright`, `awning`, `ground`, `fronts`, `tin`, `hangings`, `pile`, `orange`, `barrel`, `fire`, `head` in two sizes, `sleeve`, `hand`, `tale`, `count`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'italian-market-fires'
FRAMES, SPEED = 48, 200
META = {"title": "The Market in Winter", "category": "creative",
        "description": "Dusk on a Philadelphia market street: a shopper takes the one orange that holds up the pile, and the stallholder, warming her hands, stops the runaway with her heel without looking. "
                       "#market #winter #pixelart"}
# the series' light text pair, for dusk, night and shaded walls
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- from the opener, duquesne_incline_snow.py
    'pa_bluehour': pk.make_ramp(['#0E1C4E', '#1C3678', '#325E9E', '#6490B4', '#AEC0B8', '#F6DCA8']),
    'pa_nightsnow': pk.make_ramp(['#101A3C', '#20305A', '#384E7C', '#5C76A0', '#92A6C2', '#D4DCE4']),
    'pa_brickshade': pk.make_ramp(['#181630', '#342442', '#5A3850', '#865866', '#B48C8C', '#E4CCC0']),
    'pa_shutter_black': pk.make_ramp(['#0A0C1A', '#1A1C2C', '#303442', '#545A66', '#8C9094', '#D0D0C8']),
    'pa_cobble': pk.make_ramp(['#181C32', '#34384E', '#585C6C', '#828490', '#B2B0AE', '#E6E0D0']),
    'pa_slateroof': pk.make_ramp(['#161C34', '#2C3650', '#4A566E', '#707C8E', '#A2A8AE', '#DEDCD2']),
    'pa_iron': pk.make_ramp(['#1C1626', '#3C2A34', '#6A4238', '#9E6444', '#D09468', '#F6D2A2']),
    'pa_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'pa_timber': pk.make_ramp(['#1A1426', '#3A2A32', '#66483C', '#967050', '#C8A074', '#F0D6A8']),
    'pa_window': pk.make_ramp(['#3A1C38', '#74383A', '#BE6C36', '#EEA648', '#FFD47E', '#FFF4D2']),
    'pa_lamp': pk.make_ramp(['#44243C', '#8C4838', '#D48436', '#F8BA54', '#FFE092', '#FFF9DE']),
    'pa_fire': pk.make_ramp(['#38122C', '#8A2428', '#DC4C28', '#FA9032', '#FFD060', '#FFF6C4']),
    'pa_paint_red': pk.make_ramp(['#340E2C', '#6E1A32', '#B02E34', '#DE523E', '#F6966E', '#FFDAB8']),
    'pa_roll': pk.make_ramp(['#4A2428', '#8A4C2C', '#C47E3C', '#E8AE60', '#FAD694', '#FFF2CC']),
    'pa_orange': pk.make_ramp(['#4C1C2C', '#9A3C24', '#E06C20', '#FA9A34', '#FFC672', '#FFECC0']),
    'pa_greens': pk.make_ramp(['#0C2428', '#1A4A30', '#388040', '#74B050', '#BCD880', '#F0F8CC']),
    'pa_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'pa_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'pa_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'pa_wool': pk.make_ramp(['#2E2A3E', '#5A5058', '#8E7E74', '#BEAC94', '#E4D6BC', '#FCF6E4']),
    # ---- new here
    # tin awnings at the blue hour: ribbed, worn, warmer in the light from below
    'pa_tindusk': pk.make_ramp(['#141C38', '#26365A', '#45587C', '#74879E', '#A9B6BE', '#E4E6DE']),
    # shop fronts under the awnings in bulb light: plum shade, clay, amber
    'pa_glowwall': pk.make_ramp(['#1E1836', '#40263E', '#74403E', '#B06A44', '#E0A25E', '#F8DCA4']),
    # the shopper's knitted hat, and her scarf
    'pa_berry': pk.make_ramp(['#34103A', '#6E1C50', '#AE2F6A', '#DE5C8C', '#F69CB4', '#FEDCE0']),
    'pa_skyscarf': pk.make_ramp(['#1C2C5E', '#34588E', '#5A90C0', '#8CC0DC', '#BEE0EA', '#F0F8F4']),
    # the stallholder's parka
    'pa_khaki': pk.make_ramp(['#201E30', '#3E3C38', '#666040', '#968A52', '#C6B87A', '#F0E6B8']),
})
FINE = ('pa_bluehour', 'pa_nightsnow', 'pa_fire', 'pa_glowwall', 'pa_tindusk')          # quarter steps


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


def limb(a, b, ra, rb):
    """The pixels of a limb from a to b, half widths ra and rb."""
    (x0, y0), (x1, y1) = a, b
    dx, dy = x1 - x0, y1 - y0
    t = np.clip(((XX - x0) * dx + (YY - y0) * dy) / max(dx * dx + dy * dy, 1e-6), 0, 1)
    return np.hypot(XX - x0 - t * dx, YY - y0 - t * dy) <= ra + (rb - ra) * t


# ---- the camera: level, 1.6 m up, looking along the street. vx, hz: the column and row the street runs to; ppm: pixels a metre where the people stand; foot: the row of their soles
EYE = 1.6
PLAN = {True: dict(vx=54, hz=25, ppm=22.0, foot=60, lip=2.6, roofs=(7.0, 7.1, 7.4, 7.0, 7.2)),
        False: dict(vx=57, hz=31, ppm=18.8, foot=61, lip=3.0, roofs=(7.6, 7.5, 7.9, 7.4, 7.6))}
DEEP, WIDE = 60.0, 2.2                                     # focal length over ppm gives metres; how far the awnings reach out from the fronts
LOW, HIGH = 2.2, 3.45                                      # an awning's height at its lip and at the wall
# the awnings along the street: from, to (metres along), a little higher or lower
AWNINGS = [(1.0, 6.4, 0.0), (7.3, 10.6, -0.26), (11.8, 17.0, 0.16), (18.5, 27.0, -0.1), (29.0, 60.0, 0.05)]
WINDOWS = {True: ((4.5, 5.2, 4.1, 5.3, 1.2), (8.0, 9.6, 4.0, 5.2, 1.4), (8.0, 9.6, 6.0, 7.0, 1.0), (12.8, 15.4, 4.3, 5.4, 1.0), (19.5, 24.0, 4.2, 5.8, 4.2)),
           False: ()}
FOCAL = {True: 70.0, False: 60.0}


def upright(art, d):
    """The plane d metres left of the middle of the street, upright: height and distance along for every pixel (nan where it is not seen)."""
    P = PLAN[art]
    t = d / np.maximum(P['vx'] - XX - 0.0, 0.4)
    t = np.where(XX < P['vx'], t, np.nan)
    return EYE + t * (P['hz'] - YY), t * FOCAL[art]


def awning(art, dh):
    """The plane of an awning: how far up its slope (0 the lip, 1 the wall) and the distance along."""
    P = PLAN[art]
    a = (HIGH - LOW) / WIDE
    k = a * (P['vx'] - XX) - (P['hz'] - YY)
    t = np.where(k > 0.01, (EYE - LOW - dh + a * P['lip']) / np.maximum(k, 0.01), np.nan)
    return (t * (P['vx'] - XX) - P['lip']) / WIDE, t * FOCAL[art]


def ground(art):
    """Metres right of the middle (negative left) and along, on the ground."""
    P = PLAN[art]
    t = EYE / np.maximum(YY - P['hz'], 0.3)
    return (XX - P['vx']) * t, t * FOCAL[art]


def sky(T, art):
    P = PLAN[art]
    stops = [(0, 0.9), (P['hz'] * 0.45, 2.2), (P['hz'] * 0.8, 3.9), (P['hz'] * 0.93, 6.0), (P['hz'], 8.2)] if not art else [(0, 1.3), (9, 2.8), (17, 4.6), (21, 6.6), (25, 8.4)]
    T.put(np.ones((N, N), bool), 'pa_bluehour', whole(np.interp(YY, [s[0] for s in stops], [s[1] for s in stops]), 4))
    # the end of the street: low blocks in the haze
    h = P['hz']
    for x0, x1, up in ((46, 51, 4), (52, 55, 3), (56, 60, 5), (61, 63, 3)):
        T.put(box(x0, h - up, x1, h), 'pa_bluehour', 3.1 if x0 % 2 else 2.8)
    for x, y in ((58, h - 3), (62, h - 1), (53, h - 1)):
        T.dot(x, y, 'pa_window', 5.0)


def fronts(T, art):
    """The brick fronts over the awnings, each with its own height, a snowy cornice and a dark window or two."""
    P = PLAN[art]
    H, z = upright(art, P['lip'] + WIDE)
    ends = [0, 7.0, 11.2, 17.7, 28.0, 400]
    walls = (('pa_brickshade', 2.4), ('pa_glowwall', 1.5), ('pa_brickshade', 3.3), ('pa_slateroof', 2.6), ('pa_brickshade', 3.0))
    for i, (name, v) in enumerate(walls):
        roof = P['roofs'][i]
        on = (z >= ends[i]) & (z < ends[i + 1]) & (H < roof) & (H > 0)
        T.put(on, name, whole(v + 0.4 * (vn(z * 1.6, H * 3.0, 1.0, 5 + i) - 0.5), 2))
        T.put(on & (H > roof - 0.75), name, v + 0.8)         # the cornice, snow along it
        T.put(on & ~shifted(on, 0, 1) & (YY > 0), 'pa_nightsnow', 4.4)
        T.lift(on & ~shifted(on, -1, 0) & (H < roof - 0.4), -0.9)      # the far corner, a dark seam from roof to awning
    # windows, two storeys of them, dark or with a dim curtain; one lit; none on the face, whose clock stands on plain brick
    for i, (z0, z1, h0, h1, v) in enumerate(WINDOWS[art]):
        on = (z >= z0) & (z < z1) & (H >= h0) & (H < h1)
        if v > 4:
            T.put(on, 'pa_window', v)
        else:                                              # dark glass with the dusk in it; no bar, which on a slant is a letter
            T.put(on, 'pa_bluehour', whole(1.5 + v + 0.9 * (H > (h0 + h1) / 2), 4))
        T.put(shifted(on, 0, 1) & ~on & (H > 3.6) & (z < 10), 'pa_nightsnow', 3.6)


def shops(T, art):
    """What is under the awnings: shop fronts in the light of the bulbs, and the counters with their crates."""
    P = PLAN[art]
    H, z = upright(art, P['lip'] + WIDE)
    under = (H <= HIGH + 0.2) & (H > -0.1)
    # brightest at head height, dim at the foot and up under the tin
    v = 3.5 - 0.9 * np.abs(H - 2.0) ** 1.2 + 0.7 * (vn(z * 1.3, H * 0.6, 1.0, 14) - 0.5)
    v = v + 0.5 * np.exp(-((z - 9) / 2.0) ** 2)
    T.put(under, 'pa_glowwall', whole(np.clip(v, 0.8, 5.0), 4))
    for a in (7.0, 11.2, 16.4):                            # dark gaps between the shops
        T.put(under & (z > a - 0.15) & (z < a + 0.25), 'pa_glowwall', 0.8)
    # the pavement under them, wet and warm
    x, zg = ground(art)
    T.put((YY > P['hz']) & (H <= 0) & (x < -P['lip']), 'pa_cobble', 2.6)


def street(T, art):
    """The snow on the street: trodden grey down the middle, whiter toward the edges."""
    P = PLAN[art]
    x, z = ground(art)
    on = (YY > P['hz']) & ((x > -P['lip'] - WIDE) | (XX >= P['vx']))
    v = 6.4 + 0.9 * (vn(x * 1.4 + 40, z * 0.9, 1.0, 21) - 0.5) + 0.7 * (vn(x * 4 + 40, z * 3.0, 1.0, 22) - 0.5)
    v = v - 1.3 * np.exp(-((x + 0.9) / 0.8) ** 2)                 # the trodden way
    T.put(on, 'pa_nightsnow', whole(v, 4))
    walk = on & (x < -P['lip'] + 0.35)
    T.put(walk, 'pa_cobble', whole(3.4 + 1.2 * (vn(x * 3 + 40, z * 2.0, 1.0, 23) - 0.5), 2))


def counters(T, art):
    """Bare counters along the lip of the first two awnings. Nothing lies on them: every orange near us is one of the ten, and no colour touches a profile."""
    P = PLAN[art]
    H, z = upright(art, P['lip'] + 0.1)
    for i, (a, b, _) in enumerate(AWNINGS[:2]):
        on = (z > a + 0.3) & (z < b - 0.3)
        T.put(on & (H < 0.72) & (H >= 0.0), 'pa_timber', whole(2.4 + 0.5 * (np.floor(H * 5) % 2), 2))


def tin(T, art):
    """The awnings from the far end to the near one: ribbed tin, snow that has slid and lies in lobes, a lit edge under the lip."""
    for i in range(len(AWNINGS) - 1, -1, -1):
        a, b, dh = AWNINGS[i]
        s, z = awning(art, dh)
        on = (s >= 0) & (s <= 1) & (z >= a) & (z <= b)
        rib = np.cos(2 * np.pi * z / 0.8) * np.clip(1.6 - z / 8.0, 0, 1)
        T.put(on, 'pa_tindusk', whole(1.8 + 0.2 * i + 0.55 * rib - 0.4 * (s < 0.25), 2))
        if i > 1:                                          # so far off only the snow on them is left
            T.put(on & (s > 0.15), 'pa_nightsnow', 4.4)
            T.put(on & (s <= 0.15), 'pa_tindusk', 2.0)
            continue
        edge = 0.42 + (i < 2) * (0.5 * (vn(z * 1.7, 0 * z, 1.0, 31 + i) - 0.5) + 0.12 * (vn(z * 5.0, 0 * z, 1.0, 35 + i) - 0.5))
        snow = on & (s > edge)
        T.put(snow, 'pa_nightsnow', whole((6.0 if art else 4.6) + 0.4 * vn(z * 2, s * 3, 1.0, 41) - 0.6 * (s < edge + 0.16) + 0.05 * i, 4))
        lip = shifted(on, 0, 1) & ~on & (s < 0.02) & (z >= a) & (z <= b)
        T.put(lip, 'pa_roll', 3.2 if i else 2.8)


GARLIC = ['.r..', 'ww..', 'wsww', '.wws', 'wws.', 'wsww', '.wws', '.ws.', '..w.']
PEPPERS = ['.g.', 'rrg', 'grr', 'rdr', 'rrd', 'drr', '.rd', '.r.']


def hangings(T, art):
    """A braid of garlic and a string of peppers from the near lip, and the bulb whose light falls on the pile."""
    h = 15 if art else 21
    T.sprite(GARLIC, 1, h + 8, dict(r=('pa_timber', 5.0), w=('pa_wool', 7.4), s=('pa_wool', 4.8)))
    T.sprite(PEPPERS, 7, h + 8, dict(g=('pa_greens', 4.4), r=('pa_paint_red', 5.0), d=('pa_paint_red', 3.2)))
    x, y = 14, (23 if art else 28)
    d = np.hypot(XX - x - 0.5, YY - y - 0.5)
    T.lift((d < 9) & T.isa('pa_glowwall'), np.round(2.2 * np.clip(1 - d / 9.0, 0, 1) * 4) / 4)
    T.put(box(x, y - (5 if art else 4), x, y - 1), 'pa_shutter_black', 1.4)
    T.put(box(x, y, x + 1, y + 1), 'pa_lamp', 8.4)


# ---- the oranges. Ten of them, and never more or fewer in the picture. b: the row the pile stands on, so its middle rows go up from there in fours
BALL = ['.llm.',
        'lhlmm',
        'llmmd',
        'mmmdd',
        '.mdd.']


def pile(art):
    """The places in the pyramid: (column, row) of each middle, four, three, two and one; the last two are the ones the story moves."""
    b = PLAN[art]['foot'] - (13 if art else 11)
    x = 1
    return [(x + 2 + 5 * i, b - 2) for i in range(4)] + [(x + 5 + 5 * i, b - 6) for i in range(3)] + [(x + 7, b - 10), (x + 12, b - 10), (x + 10, b - 14)]


def orange(T, x, y, turn=None, tone=0.0):
    """One orange, its light from the bulb above. turn: the angle of its stem's leaf, for the one that rolls (None: no leaf in sight)."""
    x, y = int(round(x)), int(round(y))
    ink = dict(h=('pa_orange', 8.2 + tone), l=('pa_orange', 6.6 + tone), m=('pa_orange', 5.2 + tone), d=('pa_orange', 3.6 + tone))
    T.sprite(BALL, x - 2, y + 2, ink)
    if turn is not None:
        dx, dy = np.sin(turn), -np.cos(turn)
        T.dot(x + 1.3 * dx, y + 1.3 * dy, 'pa_greens', 3.0)
        T.dot(x + 2.1 * dx, y + 2.1 * dy, 'pa_greens', 6.0)


# ---- heads, drawn looking right: five rows of skin (brow, eye, nose, mouth, chin); forehead, mouth and chin end on one column, the nose one ahead
# h hat, g its ribs, b band, o bobble; r R hair; s l S skin, lit, shaded; k eye; x a shut or lowered lid; n nose; m mouth
SIDE = {True: ['.rrssll..',
               '.rrsskl..',
               '..rsslln.',
               '..rsslm..',
               '...Ssll..',
               '...SSs...'],
        False: ['.rsslll.',
                '.rrsskl.',
                '..rsllln',
                '..Rsslm.',
                '...Ssll.']}
FRONT = {True: ['.rslllsr.',
                '.SkslskS.',
                '.rslnlsr.',
                '.RslmmsR.',
                '..SsssS..',
                '...SSS...'],
         False: ['.rslllr.',
                 '.SkllkS.',
                 '.rslnsr.',
                 '.RslmsR.',
                 '..SssS..']}
# their hats, no wider than the head: from the side and from the front
CROWN = {True: {1: ['..ghgh...', '.hghghH..', '.bbbbbB..'], 0: ['..ghghg..', '.hghghgH.', '.bbbbbbB.']}, False: {1: ['..ghgh..', '.hghghH.', '.bbbbbB.'], 0: ['..ghgh..', '.hghghH.', '.bbbbbB.']}}
BOBBLE = {True: ['...oo....'], False: ['...oo...']}
WHO = {'gran': dict(skin=7.6, hair=('pa_hair', 9.2), dark=('pa_hair', 8.4), hat=('pa_berry', 4.6), band=('pa_berry', 6.0), coat=('pa_wool', 6.6), scarf=('pa_skyscarf', 5.6)),
       'keeper': dict(skin=3.9, hair=('pa_hair', 3.4), dark=('pa_hair', 2.6), hat=('pa_steel', 6.6), band=('pa_steel', 7.8), coat=('pa_khaki', 4.6), scarf=('pa_wool', 8.0))}


def ink(who):
    W = WHO[who]
    s, (a, v), (c, u) = W['skin'], W['hat'], W['band']
    return dict(s=('pa_skin', s), l=('pa_skin', s + 0.7), S=('pa_skin', s - 0.8), n=('pa_skin', s + 1.2), m=('pa_skin', s - 1.6), x=('pa_skin', s - 2.4), k=('pa_hair', 0.0), r=W['hair'], R=W['dark'],
                h=(a, v), g=(a, v + 0.8), H=(a, v - 1.2), b=(c, u), B=(c, u - 1.2), o=(c, u + 0.8))


def head(T, art, who, x, top, turn, mood='flat', eyes='open'):
    """x: the head's middle column; top: the hat's first row; turn -1, 0, 1."""
    rows = [list(r) for r in (SIDE if turn else FRONT)[art]]
    if eyes == 'shut':
        rows = [['x' if c == 'k' else c for c in r] for r in rows]
    if eyes == 'low':
        for i, c in enumerate(rows[1]):
            if c == 'k':
                rows[1][i] = 'x'
    if mood == 'glad' and turn:                            # a closed line in the skin's own shade
        rows[3][rows[3].index('m') - 1] = 'm'
    if mood == 'oh' and turn:
        rows[3][rows[3].index('m')] = 'x'
    rows = (BOBBLE[art] if who == 'keeper' else []) + CROWN[art][abs(turn)] + [''.join(r) for r in rows]
    w = len(rows[0])
    T.sprite(rows, x - w // 2 + (1 if turn < 0 else 0), top + len(rows) - 1, ink(who), flip=turn < 0)


def shaded(T, on, name, v, lit=0.9, dark=0.9):
    T.put(on, name, v)
    T.lift(on & ~shifted(on, 0, 1), lit)
    T.lift(on & ~shifted(on, 0, -1), -dark)


def sleeve(T, art, who, a, b, c, thin=0.0):
    """An arm from the shoulder a over the elbow b to the wrist c."""
    r = (1.75 if art else 1.45) - thin
    on = limb(a, b, r + 0.2, r) | limb(b, c, r, r - 0.25)
    name, v = WHO[who]['coat']
    T.lift(shifted(on, 0, 1) & ~on & T.isa(name), -1.3)
    shaded(T, on, name, v + 0.4, 0.6, 1.2)


def hand(T, art, who, x, y, kind='fist'):
    """A hand: gran's in a mitten of her scarf's wool, the keeper's bare from the knuckles."""
    x, y = int(round(x)), int(round(y))
    if who == 'gran':
        n, v = WHO[who]['hat']
        a, b, c = (n, v + 1.6), (n, v + 0.4), (n, v - 1.0)
    else:
        s = WHO[who]['skin']
        a, b, c = ('pa_skin', s + 1.2), ('pa_skin', s + 0.4), ('pa_skin', s - 0.6)
    rows = {'fist': ['ab.', 'bbc', '.cc'], 'palm': ['aab', '.bc'], 'up': ['a..', 'ab.', '.bc'], 'warm': ['.aa', 'bbb', 'cc.']}[kind]
    T.sprite(rows, x - 1, y + len(rows) // 2, dict(a=a, b=b, c=c))


# the people's middles and hat tops
WHERE = {True: dict(gran=27, keeper=42, gtop=25, ktop=21), False: dict(gran=27, keeper=42, gtop=32, ktop=28)}
def barrel(T, art, p):
    """An old steel drum: two rolled hoops, rust, air holes low down in uneven rows, and a small fire that stays inside the rim."""
    f = PLAN[art]['foot']
    x0, x1 = 53, 63
    top = f - (18 if art else 15)
    u = (XX - 58) / 5.6
    bow = np.round(1.3 * np.sqrt(np.clip(1 - u * u, 0, 1)))
    on = (XX >= x0) & (XX <= x1) & (YY >= top) & (YY <= f - 1 + bow)
    v = 3.4 - 2.6 * np.abs(u + 0.2) ** 1.8
    T.put(on, 'pa_steel', whole(v, 2))
    rust = on & (vn(XX, YY * 0.7, 2.6, 61) > 0.62)
    T.put(rust, 'pa_iron', whole(v + 0.6, 2))
    for r in ((5, 11) if art else (4, 9)):
        T.lift(on & (YY == top + r + bow - 1), 1.2)
        T.lift(on & (YY == top + r + bow), -1.0)
    # the rim, and the dark inside it
    rim = np.hypot(u, (YY - top) / 1.6)
    T.put(rim <= 1.05, 'pa_iron', 3.6)
    T.put(rim <= 0.8, 'pa_fire', 1.4)
    for x, y in ((55, 4), (58, 5), (61, 4), (56, 2), (60, 1)):
        T.dot(x, f - y, 'pa_fire', 5.4 if y > 2 else 4.6)


# the fire's four shapes: small tongues, each a slow lean from the last
FLAME = [['....l....', '...lyl.o.', '.o.yhyoy.', 'oyoyhhyyo'],
         ['.........', '...ol..l.', '.lyyhy.yo', 'oyyhhhyyo'],
         ['.........', '..l...o..', '.oyo.lyl.', 'oyhyyhhyo'],
         ['...o.....', '..lyo....', '.oyhy.lo.', 'oyyhhyyyo']]


def fire(T, art, p):
    f = PLAN[art]['foot']
    top = f - (18 if art else 15)
    T.sprite(FLAME[(p // 4) % 4], 54, top, dict(o=('pa_fire', 4.2), l=('pa_fire', 5.2), y=('pa_fire', 6.4), h=('pa_fire', 7.6)))


def stand(T, art):
    """The near stall: a shallow crate that carries the pyramid, and a crate of winter greens below."""
    f = PLAN[art]['foot']
    b = f - (13 if art else 11)
    T.put(box(0, b + 1, 21, f), 'pa_timber', 1.2)
    T.put(box(0, b + 1, 21, b + 2), 'pa_timber', 5.4)
    T.put(box(0, b + 2, 21, b + 2), 'pa_timber', 4.0)
    T.put(box(0, b + 1, 21, b + 1), 'pa_timber', 6.2)
    r = b + (8 if art else 7)
    T.put(box(0, r, 20, f), 'pa_timber', whole(3.6 - 0.8 * ((YY - r) % 3 == 2), 2))
    T.put(box(0, r - 4, 20, r - 1), 'pa_greens', 2.0)
    for i, x in enumerate((1, 5, 10, 14, 18)):             # heads of greens, leaves turned out
        for dx in range(-2, 4):
            for dy in range(0, 4):
                if (dx + dy * 1.0 > -2.2) and abs(dx - 0.5) + dy < 5 and x + dx <= 20:
                    s = 3.4 + 1.4 * (dy == 1 - (abs(dx) > 1)) + 1.6 * vn(np.array(x + dx * 1.0), np.array(dy * 1.0), 1.3, 70 + i) - 0.5 * dy
                    if r - 1 - 3 + dy < r:
                        T.dot(x + dx, r - 4 + dy, 'pa_greens', float(s))


def far_folk(T, art):
    """Down the street, two shoppers at another fire."""
    y = PLAN[art]['hz'] + 9
    for x, coat, hat, scarf in ((54, ('pa_paint_red', 3.4), ('pa_wool', 6.4), ('pa_skyscarf', 6.0)), (61, ('pa_denim', 2.6), ('pa_berry', 5.0), ('pa_wool', 7.4))):
        up = y - 9
        T.put(box(x, up, x + 1, up), *hat)
        T.put(box(x, up + 1, x + 1, up + 1), 'pa_skin', 5.6 if x < 58 else 3.6)
        T.put(box(x, up + 2, x + 1, up + 2), *scarf)
        T.put(box(x, up + 3, x + 1, up + 6), *coat)
        T.put(box(x, up + 7, x + 1, up + 8), 'pa_shutter_black', 2.4)
    T.put(box(57, y - 3, 59, y - 1), 'pa_iron', 2.4)
    T.put(box(57, y - 4, 59, y - 4), 'pa_fire', 5.0)
    T.dot(58, y - 5, 'pa_fire', 6.4)


STILL = {}


def still(art):
    if art not in STILL:
        T = Tones()
        sky(T, art)
        fronts(T, art)
        shops(T, art)
        street(T, art)
        counters(T, art)
        tin(T, art)
        far_folk(T, art)
        hangings(T, art)
        stand(T, art)
        barrel(T, art, 0)
        STILL[art] = T
    return STILL[art]


# ---- the story, pose by pose
def tale(art, p):
    """Where everything is at pose p: the leaf orange (x, y, turn), the plain one (x, y), and what the two people do."""
    W, f = WHERE[art], PLAN[art]['foot']
    spots = pile(art)
    slot, top = spots[8], spots[9]
    g = W['gran']
    n = W['gtop'] + (10 if art else 9)                     # her neck's row
    chest = n + (6 if art else 5)
    G, L = slot, (*top, 0.0)
    gran = dict(turn=-1, near=(slot[0] + 3, slot[1]), mood='flat', eyes='open')
    rest = (g - 5, chest + 3)
    roll = f - 1
    b = f - (13 if art else 11)
    path = {3: (top[0] + 2, top[1] + 1, .5), 4: (17, b - 9, 1.2), 5: (21, b - 4, 2.2), 6: (23, b + 5, 3.0), 7: (24, roll, 3.6), 8: (25, roll - 4, 4.2), 9: (27, roll - 1, 5.0), 10: (29, roll, 5.9), 11: (31, roll, 6.8), 12: (33, roll, 7.7)}
    if p >= 2:
        G = (slot[0] + 3, slot[1] - 1)
        gran.update(near=(slot[0] + 6, slot[1]))
    if p in path:
        L = path[p]
    kx = 36
    if 3 <= p <= 7:
        G = (g, chest + 2)
        gran.update(near=(g, chest + 5), mood='glad' if p == 3 else 'oh')
    if 8 <= p <= 22:
        G = (g + 2, chest + 2)
        gran.update(near=(g + 2, chest + 5), turn=1, mood='oh' if p < 16 else 'glad' if p > 18 else 'flat')
        if p == 8:
            gran.update(turn=0, near=(g - 1, chest + 6), far=(g + 2, chest + 6))
            G = (g, chest + 3)
    if 13 <= p:
        L = (33, roll, 7.7)
    air = {14: (34, f - 10, 9.2), 15: (35, f - 18, 10.6), 16: (kx, f - 16, 11.6), 17: (kx, f - 16, 11.6), 18: (kx + 1, f - 16, 12.0)}
    offer = (kx, chest + 1, 12.566)
    if p in air:
        L = air[p]
    if p in (19, 20):
        L = offer
    if p in (21, 22):
        L = (g + 7, chest, 12.566)
        gran.update(far=(g + 7, chest + 3))
    if p == 23:
        gran.update(turn=0, near=(g - 3, chest + 6), far=(g + 3, chest + 6))
        G, L = (g - 3, chest + 3), (g + 3, chest + 3, 12.566)
    if p >= 24:
        G = slot
        L = (g - 1, chest + 2, 12.566)
        gran.update(turn=-1, near=(slot[0] + 3, slot[1]), eyes='open')
    if p == 25:
        gran.update(near=(g - 2, chest + 5))
        L = (g - 2, chest + 2, 12.566)
    if p >= 26:
        L = (*top, 0.0)
        gran.update(near=(top[0] + 4, top[1] + 2), lean=-1 if p == 26 else 0)
    if p >= 27:
        gran.update(near=rest, mood='glad', eyes='shut' if p == 28 else 'open')
    if p == 30:
        gran.update(near=(slot[0] + 7, slot[1] + 2), mood='flat')
    if p == 31:
        gran.update(near=(slot[0] + 3, slot[1]), mood='flat')
    keeper = dict(turn=1, warm=True, heel=0, back=None, mood='flat', eyes='open')
    if 5 <= p <= 13:
        keeper.update(heel=1)
    if p == 14:
        keeper.update(heel=2, back=(kx + 1, f - 14))
    if 15 <= p <= 17:
        keeper.update(back=(kx + 1, f - 14))
    if p == 18:
        keeper.update(turn=0, warm=False, back=(kx + 2, f - 14), mood='glad')
    if 19 <= p <= 21:
        keeper.update(turn=-1, warm=False, back=(kx + 2, chest + 3), mood='glad')
    if p == 22:
        keeper.update(turn=0, warm=False, back=None, mood='glad')
    if p in (23, 24):
        keeper.update(mood='glad')
    return dict(L=L, G=G, gran=gran, keeper=keeper)


def count(art, p):
    """How many oranges there are at a pose, each in a place of its own: always ten."""
    t = tale(art, p)
    return len({tuple(q) for q in pile(art)[:8]} | {tuple(t['G'][:2]), tuple(t['L'][:2])})


def shopper(T, art, a):
    W, f = WHERE[art], PLAN[art]['foot']
    x, t = W['gran'], W['gtop']
    n = t + (9 if art else 8)
    s = a['turn']
    # stockings and boots
    for dx in (-3, 1):
        T.put(box(x + dx, f - 7, x + dx + 1, f - 3), 'pa_denim', 1.6)
        T.put(box(x + dx - (s < 0), f - 2, x + dx + 1 + (s > 0), f), 'pa_paint_red', 2.0 if dx < 0 else 1.6)
    h = 5 if art else 4.4
    x0, x = x, x + a.get('lean', 0)                         # from the hem up
    coat = poly([(x - 2.6, n), (x + 3.6, n), (x + h + 0.4, n + 3), (x0 + h + 1.8, f - 6), (x0 - h - 0.8, f - 6), (x - h + 0.6, n + 3)])
    T.put(coat, 'pa_wool', whole(6.4 - 0.10 * np.clip(YY - n - 6, 0, 30) - 0.9 * (XX > x + 2) + 0.2 * (XX < x - 2), 2))
    T.lift(coat & ~shifted(coat, 0, -1), -1.2)
    T.lift(coat & (XX == x - 1) & (YY > n + 4), -0.8)       # its front edge
    nm, v = WHO['gran']['scarf']
    sc = box(x - 3, n - 1, x + 3, n + 1)
    T.put(sc, nm, v)
    T.lift(sc & (YY == n + 1), -1.4)
    tail = box(x + 2 if s <= 0 else x - 3, n + 2, x + 3 if s <= 0 else x - 2, n + (9 if art else 7))
    T.put(tail, nm, v - 0.5)
    T.lift(tail & (YY % 3 == 0), 1.6)
    head(T, art, 'gran', x, t, s, a['mood'], a['eyes'])


def elbow(a, b, bone, side):
    """The elbow of an arm of two equal bones between shoulder a and hand b, below and behind the line between them (side -1 for someone facing left, 1 for right); the build stops when the hand is out of reach."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    far = np.hypot(dx, dy)
    assert far <= 2 * bone, ('out of reach', a, b, round(float(far), 1))
    out = side * np.sqrt(bone ** 2 - far ** 2 / 4) / far
    return (a[0] + b[0]) / 2 - dy * out, (a[1] + b[1]) / 2 + dx * out


def reach(T, art, a):
    """Her near arm, from the front both: 10.2 px from shoulder over elbow to mitten in every pose."""
    W = WHERE[art]
    x, n = W['gran'] + a.get('lean', 0), W['gtop'] + (9 if art else 8)
    s = a['turn']
    for (hx, hy), at, side in ([(a['near'], -2.0, 1), (a['far'], 2.0, -1)] if s == 0 else [(a['near'], s * 2.0, s)]):
        sh = (x + at, n + (4.2 if art else 3.6) - (hy < n))   # the shoulder rises with a high hand
        el = elbow(sh, (hx, hy), 5.1, side)
        sleeve(T, art, 'gran', sh, el, (hx + (el[0] - hx) * 0.22, hy + (el[1] - hy) * 0.22))


def keeper(T, art, a, p):
    W, f = WHERE[art], PLAN[art]['foot']
    x, t = W['keeper'], W['ktop']
    n = t + (10 if art else 9)
    s = a['turn']
    hip = f - (15 if art else 13)
    r = 1.7 if art else 1.5
    # the far leg, or the heel that goes back
    heel = a['heel']
    foot_ = {0: (x - 2, f - 2), 1: (x - 4, f - 2), 2: (x - 5, f - 7)}[heel]
    knee = {0: (x - 2, f - 7), 1: (x - 2, f - 7), 2: (x - 1, f - 7)}[heel]
    leg = limb((x - 1.2, hip), knee, r + .2, r) | limb(knee, foot_, r, r - 0.4)
    T.put(leg, 'pa_denim', 2.2)
    fx, fy = foot_
    d = 1 if s >= 0 else -1
    if heel == 2:
        T.sprite(['bb', 'bb', 'bb', 'cc'][:3], fx - 2, fy + 1, dict(b=('pa_iron', 5.0), c=('pa_iron', 3.4)))
    else:
        T.put(box(min(fx - 1, fx + d * 2), f - 2, max(fx + 1, fx + d * 2), f - 1), 'pa_iron', 4.6)
        T.put(box(min(fx - 1, fx + d * 3), f, max(fx + 1, fx + d * 3), f), 'pa_iron', 3.0)
    near = limb((x + 1.4, hip), (x + 2, f - 2), r + .2, r - 0.3)
    T.put(near, 'pa_denim', 3.0)
    T.put(box(min(x + 1, x + 2 + d * 2), f - 2, max(x + 3, x + 2 + d * 2), f - 1), 'pa_iron', 5.4)
    T.put(box(min(x + 1, x + 2 + d * 3), f, max(x + 3, x + 2 + d * 3), f), 'pa_iron', 3.4)
    h = 5.2 if art else 4.6
    body = poly([(x - 2.4, n), (x + 3.4, n), (x + h + 0.6, n + 3), (x + h + 0.6, hip + 2), (x - h + 0.4, hip + 2), (x - h + 0.4, n + 3)])
    T.put(body, 'pa_khaki', whole(4.4 + 0.8 * (XX > x + 2) - 0.7 * (XX < x - 2), 2))
    T.lift(body & (YY == hip + 1), -1.0)
    T.lift(body & (YY == n + (8 if art else 7)), -0.8)
    if a['warm']:                                          # both hands held out beside the fire, well above the rim
        wx, wy = 51, n + (7 if art else 6)
        sleeve(T, art, 'keeper', (x + 1.5, n + 3.4), (x + 3.5, n + 7.4), (wx - 1.6, wy + 0.8))
        hand(T, art, 'keeper', wx, wy, 'warm')
    if a['back']:
        hx, hy = a['back']
        sh = (x - 2.5, n + 3.6)
        sleeve(T, art, 'keeper', sh, ((sh[0] + hx) / 2 - 0.6, (sh[1] + hy) / 2 + 1.2), (hx + 1.0, hy))
        hand(T, art, 'keeper', hx, hy, 'palm')
    elif not a['warm']:
        sleeve(T, art, 'keeper', (x - 3, n + 3.6), (x - 4, n + 8), (x - 3, n + 11))
        hand(T, art, 'keeper', x - 3, n + 12)
    nm, v = WHO['keeper']['scarf']
    sc = box(x - 3, n - 1, x + 3, n + 1)
    T.put(sc, nm, v)
    T.lift(sc & (YY == n + 1), -1.6)
    T.put(box(x - 3, n + 2, x - 2, n + 5), nm, v - 0.9)
    head(T, art, 'keeper', x, t, s, a['mood'], a['eyes'])


def glow(im, art, p, solid):
    """Warm light mixed in after painting, by each pixel's own brightness: the fire's on the snow and on whoever faces it, the bulb's on the pile and the pavement."""
    P = PLAN[art]
    f = P['foot']
    top = f - (18 if art else 15)
    breath = 1 + 0.07 * np.sin(2 * np.pi * p / 16)
    d = np.hypot((XX - 58) / 21.0, (YY - f - 1) / 9.0)
    a = 0.62 * np.clip(1 - d, 0, 1) ** 0.8 * (YY > P['hz'] + 4) * ~solid
    r = np.hypot((XX - 58) / 15.0, (YY - top + 1) / 15.0)
    a = np.maximum(a, 0.5 * np.clip(1 - r, 0, 1) * (YY > P['hz'] - 1) * np.where(solid & (XX > 52), 0.35, 1.0))
    b = np.hypot((XX - 12) / 26.0, (YY - f + 3) / 8.0)
    a = np.maximum(a, 0.4 * np.clip(1 - b, 0, 1) * ~solid * (YY > P['hz'] + 6))
    a = np.round(a * breath * 14) / 14
    lum = im @ [0.299, 0.587, 0.114]
    im += (np.array([255.0, 168.0, 84.0]) * np.clip(0.26 + 0.66 * lum[..., None] / 115.0, 0, 1) - im) * a[..., None]


def drum_of(T):
    return T.isa('pa_steel', 'pa_iron', 'pa_fire') & (XX > 52) & (YY > 38)


def flakes(p, art):
    """Snow in the air: (column, row, near). Near flakes sink two rows a pose, far ones one, so after 32 poses each is back; on the face none in the clock's space."""
    out = []
    for i in range(20):
        close = i % 5 == 0
        x, y = 64 * float(_hash(i, 1, 93)), 64 * float(_hash(i, 2, 93))
        r = (y + 2 * p) % 64 if close else (y + p) % 32 + 32 * (i % 2)
        c = (x + 1.3 * np.sin(2 * np.pi * (p / 32.0 + x))) % 64
        if art or r >= 29 or not 9 <= int(c) <= 55:
            out.append((int(c), int(r), close))
    return out


def lightness(im):
    c = im / 255.0
    v = np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4) @ [0.2126, 0.7152, 0.0722]
    return 116 * np.cbrt(np.maximum(v, 0.0089)) - 16


def snowfall(im, art, p, clear):
    """A far flake lies at most 19 L* over what is behind it; none before the people, the pile, the fire or under the near awning."""
    L = lightness(im)
    steps = np.arange(3.0, 9.1, 0.5)
    lit = lightness(np.array([rgb(pk.shade('pa_nightsnow', s)) for s in steps], float))
    for x, y, close in flakes(p, art):
        if clear[y, x] or L[y, x] > 62:
            continue
        k = np.nonzero(lit <= L[y, x] + (30 if close else 18.5))[0]
        im[y, x] = rgb(pk.shade('pa_nightsnow', float(steps[k.max() if len(k) else 0])))


def scene(p, art):
    T = still(art).copy()
    t = tale(art, p)
    im = np.zeros((N, N, 3))
    F = Tones()
    keeper(F, art, t['keeper'], p)
    shopper(F, art, t['gran'])
    for x, y in pile(art)[:8]:
        orange(F, x, y, tone=0.3 * np.sin(x * 2.1 + y))
    L, G = t['L'], t['G']
    holds = G != pile(art)[8]
    if not holds:
        orange(F, *G)
    reach(F, art, t['gran'])
    if holds:
        orange(F, *G)
    if p in (23, 24, 25):                                  # the leaf one in the crook of her arm
        orange(F, *L)
    hand(F, art, 'gran', *t['gran']['near'])
    if p not in (23, 24, 25):
        orange(F, *L)
    if t['gran'].get('far'):
        hand(F, art, 'gran', *t['gran']['far'])
    T.lay(im)
    glow(im, art, p, (YY > 0) & (F.step >= 99) | drum_of(T))
    im2 = im.copy()
    F.lay(im2)
    glow(im2, art, p, F.step >= 0)
    on = F.step >= 0
    im[on] = im2[on]
    snowfall(im, art, p, on | drum_of(T) | box(52, 38, 63, 63) | T.isa('pa_glowwall', 'pa_timber', 'pa_lamp', 'pa_wool', 'pa_paint_red', 'pa_greens') & (YY > 8))
    G2 = Tones()
    fire(G2, art, p)
    G2.lay(im)
    return im


# The 240 colours the picture was first fitted to, three numbers each: red, green and blue, two digits each and two more for the part below one, which settles near ties. Held here, so that a change in one place cannot shift a shade anywhere else.
HELD = np.array([int(v, 16) for v in '12AB 0EEC 20D6 1580 2980 6380 1780 2C80 6880 1880 3080 6E80 1A80 3380 7380 1A89 2184 3629 1C80 3680 7880 1D80 2980 4980 1F80 3B80 7D80 2280 4080 8280 2457 2B01 3CD4 2480 4580 8680 24E1 3216 54E1 2654 3080 48FD 2680 3680 5A80 2780 4A80 8B80 2980 6580 3880 2A80 4F80 9080 2A88 3A88 5E88 2BBC 1DB8 39AD 2C80 2E80 3B80 2C80 5480 9480 2D25 2115 2C87 2EDF 3484 43D2 2F80 5980 9980 3060 2AA2 301B 3280 5E80 9E80 3458 3AE9 4C42 3463 3E8E 5863 3480 4F80 3080 35E9 49E9 735C 3880 6480 A180 38B2 29D3 2CD2 39BE 2348 3CEC 3AB4 46E1 614B 3B0C 4251 54DD 3C5B 5351 805B 3D80 5180 3080 3D80 6880 3880 3DF9 5C72 3480 3E80 2980 4680 3E80 3C80 3880 3E80 6A80 A480 4066 2680 3E66 4080 2C80 2B80 4180 4580 5180 4180 5880 8580 42DB 4F8F 67A9 4591 326F 3486 459B 756B 3D6B 4675 4B17 5D73 4680 2980 3E80 4680 5D80 8A80 4780 2E80 4980 4780 5E80 3580 4780 6980 3980 4880 4580 3A80 4A80 3280 2D80 4A80 6280 8E80 4B80 7780 A980 4CCE 8258 4158 4D80 2C80 3E80 4D80 5C80 7080 4E80 6780 9280 4F80 6080 8480 4FFA 5407 643E 5080 3380 4C80 5080 7680 3D80 50C3 8D57 4557 50E5 3858 36FE 5180 6A80 3980 5280 4E80 3C80 5380 6580 8980 5380 6C80 9780 5480 3080 3E80 57C3 5D9B 6C80 581C 62D3 7E93 5880 3AFF 3580 5880 6A80 8D80 5880 7180 9C80 5880 8480 AE80 5980 8280 4180 5A80 3380 3E80 5A80 3880 5080 5A80 9080 C080 5B80 7780 3D80 5C80 5780 3E80 5C80 7680 A080 5D80 6780 8380 5D80 6F80 9180 5DE6 3DA4 368A 5E80 8E80 4580 5F18 60E7 6980 5F80 5980 5F80 5F80 6980 7480 6080 1780 3080 6080 3680 3E80 6180 6580 7A80 6180 9980 4980 618E 4371 3684 6280 6C80 8880 6280 7480 9680 6380 7C80 A480 6480 9080 B480 65E6 5E78 3FBF 6680 6A80 7E80 6680 7980 9A80 6780 3A80 3E80 6780 7180 8C80 6799 4717 370C 6880 6280 6680 6980 8E80 4680 6A65 6849 7482 6A80 8280 A880 6B80 703E 81C1 6C80 7680 9080 6C9B 4B04 3896 6D80 6380 4080 6D80 7F80 9E80 6E80 1A80 3280 6F8B 3E05 3E80 6FA5 99B1 49B1 7080 6D80 7980 7080 7480 8680 7080 7B80 9480 7080 8880 AD80 7280 4E80 395A 7280 6A80 4480 7380 A880 CE80 73A6 6713 65DD 7480 B080 5080 7573 72B2 7D4D 7580 3E80 3380 7580 6580 4080 75F4 86B6 A378 7680 7980 8A80 7769 8FB9 B1D9 77BF 4A3B 3BB2 7828 8376 975D 7903 52A5 398C 790C 700C 7423 7A22 A560 4D80 7A80 2980 2A80 7A80 7780 8180 7B80 7E80 8E80 7C88 6850 4194 7E80 7580 4980 7F80 7480 7780 8080 7C80 8480 8080 B480 D580 8180 7280 6D80 8280 8480 9280 8480 4980 3680 8480 7980 7B80 8480 9A80 BA80 8580 8080 8880 8599 8D99 A094 8616 5234 3EF9 8680 7880 4980 8680 A580 4E80 8880 7780 7280 8980 8A80 9680 8A80 7E80 7F80 8A80 8080 4E80 8C80 8680 8C80 8D80 7A80 4A80 8E80 7CC3 755E 8F80 2480 3380 8F80 8380 8280 8F80 8F80 9A80 9225 5B6D 4159 9280 7A80 6C80 9280 9E80 A480 9280 A680 C280 9380 8C80 9080 93B3 8080 4CE6 93CB 54BC 398F 9480 8180 7980 9680 8980 8680 986E C86C E06C 9880 7F80 7080 9980 9180 9380 99BB 71E2 5080 9A2E 893A 7CD1 9CEF 861B 4E80 9E80 2A80 6480 9E80 8380 7380 A012 90C1 8B71 A180 8C80 8080 A180 9619 94B3 A280 8180 6A80 A280 B480 CA80 A29B 5F1A 3CAE A2C2 34D1 3544 A430 8904 77C2 A6A4 9549 8480 A780 6580 3480 A8CA 86CA 6DBB AC80 B480 B680 AF67 6C66 4674 B280 8980 6880 B280 A080 8C80 B380 C180 D380 BA80 3A80 7280 BA80 C080 BE80 BC80 7980 4F80 BE80 6C80 3680 BE80 AC80 9480 C186 7984 4901 C680 4680 7B80 C780 4080 3980 C780 CA80 C680 C864 B65B 9E9B C9A8 869E 5880 CD07 8504 5080 CE80 6080 2180 D180 C180 A880 D280 5180 8480 D280 C380 B680 D680 8980 3F80 D680 9480 6280 DA83 CC7C B278 DE80 5C80 8C80 E080 6C80 2080 E08C 549C 2983 E480 D680 BC80 E680 AC80 7E80 ED84 837D 2A85 EE80 B880 8C80 EF7D 768B 2EA1 F480 8E80 2F80 F880 CD80 A880 FA80 D680 B680 FB80 A080 3E81 FB80 A580 4480 FC80 B080 5380 FE80 C080 5480 FF80 C680 7280 FF80 D080 8680 FF80 E680 A580'.split()]).reshape(-1, 3)


def hold(im):
    """Every pixel in the nearest of the held colours."""
    near = ((im[..., None, :] - HELD // 256 - (HELD % 256 - 127.5) / 256) ** 2).sum(-1).argmin(-1)
    return HELD[near] // 256


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: hold(np.clip(scene(p, art), 0, 255).round()) for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'market')


if __name__ == '__main__':
    assert all(count(art, p) == 10 for art in (True, False) for p in range(BEATS))
    skies = {'dusk': [(0, pk.shade('pa_bluehour', 0.9)), (14, pk.shade('pa_bluehour', 2.2)), (25, pk.shade('pa_bluehour', 3.9))], 'tin': [(4, pk.shade('pa_tindusk', 3.0)), (25, pk.shade('pa_nightsnow', 4.6))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
