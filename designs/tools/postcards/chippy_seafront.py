"""chippy-seafront: a steamed-up chip-shop window glows on a windy seafront at dusk, a wave bursts over the sea wall and a herring gull eyes a paper parcel of fish and chips; United Kingdom, on a 64x64 LED panel.

The picture. A wet promenade seen from a standing person's height. On the left a small shop front with no lettering: blank fascia, striped awning, a wide steamed window over a tiled panel. Behind the glass
stand the steel frying range with its lit cabinet, two battered fish keeping warm in it, and the fryer in an apron and a paper hat with a basket of chips. The door is open and its light lies on the flagstones. On
the right a stone sea wall with a rail runs off beside cold blue-green water, a few lights on the headland beyond. On a bench near us: the gull, an open sheet of plain white paper with a battered fish
across thick chips, and someone in a buttoned plum coat, facing us with the head turned to the sea.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat: 32 poses). Frame 0 is the burst at its height, the gull's bill almost in the parcel. The person shuts their eyes and hunches (poses 1-3), the
gull starts back with a wing half up (2-4), the person looks round and an arm goes out over the parcel (4-11). The gull backs off three columns and looks the other way (7-14). The arm comes back with a chip,
which is eaten (12-17); the head turns to the sea again. The gull sidles in, tilting its head (18-27), a swell crosses to the wall and breaks (25-31).

How the loop closes. The gull never takes anything and walks back the three columns it gave up. The parcel is one still drawing: the one chip the person eats is drawn out from under the covering hand, at the
back of the heap behind the fish, where no gap can be seen. Steam, awning, scarf, sea and the runs of water on the glass go whole turns in a loop.

The face. Clock and date on plain dusk sky (uk_dusk steps 0.9-3.2). The shop's awning starts on row 28; only the stone gable of the house next door rises above it, in columns 0-9. The burst stays below row 28.

Wind. From the sea, right to left: the burst leans and drifts that way, drops blow across the promenade and turn gold near the lantern, the scarf and the parcel's steam stream left, and the gull faces into it.

Scale. Eye 1.5 m up; horizon on row 28 (art), 38 (face). Art: the shop about 8 px a metre (its door 2.4 m on 20 rows, the 5 m front cut by the panel's edge); the bench 22 px a metre: the person's head
1.3 m up on row 32, the gull 0.6 m long on 15 px with its bill, the sheet of paper drawn at about 0.8 m instead of the parcel's 0.3-0.5 so that the chips read. Face: shop 7 and bench 18 px a metre.

From the series: the uk_* ramps and the light text pair of cotswold_frost.py; beat, vn, ease, whole, colours, Tones, box, shifted as in whitby_harbour.py; the burst from giants_causeway.py. Its own: five
ramps, `far`, `seawall`, `window`, `cook`, `mist_on_glass`, `shop`, `paving`, `lamps`, `spray`, `bench`, the parcel, the standing gull, `limb`, `elbow`, `arms_at`, `draw_arm`, `person`, `steam`, and the fixed colours with `inked`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'chippy-seafront'
FRAMES, SPEED = 48, 200
META = {"title": "Fish and Chips", "category": "creative",
        "description": "A windy British seafront at dusk: a steamy chip-shop window, a wave thumping over the wall, and a gull eyeing a hot paper parcel of fish and chips. "
                       "#fishandchips #seaside #pixelart"}
# the series' light text pair, for dusk, sunset and lamplight
TEXT_LIGHT = ('#FFF6EA', '#FFD482')

pk.register_ramps({
    'uk_dusk': pk.make_ramp(['#141C38', '#243256', '#405078', '#746C90', '#BC8494', '#F2B49C']),
    'uk_foam': pk.make_ramp(['#33486A', '#647E9C', '#98AEC0', '#C8D4D6', '#ECEAE0', '#FFFAEC']),
    'uk_stonetile': pk.make_ramp(['#1C2744', '#384868', '#5E6E8C', '#8E7064', '#C4905C', '#F0CE90']),
    'uk_granite': pk.make_ramp(['#22242E', '#444854', '#70727A', '#A09C98', '#CEC4B4', '#F4EAD6']),
    'uk_iron': pk.make_ramp(['#0A0C18', '#1A1E2E', '#303646', '#50545E', '#848078', '#C8B898']),
    'uk_white': pk.make_ramp(['#34405E', '#66769A', '#98A6BE', '#CACED2', '#EEE6D6', '#FFFAEA']),
    'uk_wood': pk.make_ramp(['#181420', '#342A34', '#584640', '#84684E', '#B69468', '#E8CE9C']),
    'uk_lamp': pk.make_ramp(['#3A2230', '#824630', '#CE7E30', '#FCB848', '#FFDE90', '#FFF8E0']),
    'uk_steam': pk.make_ramp(['#38466A', '#647698', '#96A6BE', '#CCCACC', '#F8DCAC', '#FFF6E0']),
    'uk_gull': pk.make_ramp(['#1E2436', '#4A566C', '#7E8CA0', '#B4BEC6', '#E4E2D8', '#FFFAEE']),
    'uk_bill': pk.make_ramp(['#3A2A2A', '#7A5628', '#B88A2C', '#E0B840', '#F4DA7C', '#FFF2C0']),
    'uk_jackdaw': pk.make_ramp(['#06080E', '#141824', '#282E3C', '#484E5E', '#7C828E', '#BEBEBC']),
    'uk_skin': pk.make_ramp(['#30142A', '#683230', '#A25C3C', '#DA9464', '#F8C49C', '#FFEAD6']),
    'uk_hair': pk.make_ramp(['#120C14', '#2C1C20', '#583426', '#8A5A36', '#C2905A', '#EED6A8']),
    'uk_cloth_red': pk.make_ramp(['#34102E', '#701632', '#AE2632', '#DC4C3C', '#F88E6C', '#FFD8BE']),
    'uk_cloth_navy': pk.make_ramp(['#0C1230', '#1A2650', '#304476', '#5C74A2', '#9CB0CC', '#E4EAEE']),
    'uk_cloth_teal': pk.make_ramp(['#0E2A4E', '#145A78', '#208E94', '#58BEB0', '#A6E0CC', '#ECF8EA']),
    'uk_cloth_plum': pk.make_ramp(['#201240', '#46286A', '#744492', '#A67CBC', '#D6B6DC', '#F6ECF2']),
    # cold blue-green sea under a dusk sky
    'uk_chippy_sea': pk.make_ramp(['#0C1C30', '#16384A', '#2A5A68', '#4E8488', '#8CB4B0', '#D8E8DC']),
    # the shop's paint and glazed tiles: deep blue-green to pale sea green
    'uk_chippy_tile': pk.make_ramp(['#0C2230', '#164450', '#286C70', '#5A9E98', '#A6CEC0', '#EAF4E4']),
    # chips: brown edge, gold, pale cut face
    'uk_chippy_chip': pk.make_ramp(['#4A2420', '#8E4E1C', '#D08A22', '#F6BC3C', '#FFDE7C', '#FFF4C4']),
    # batter, deeper and redder than the chips
    'uk_chippy_batter': pk.make_ramp(['#3A1A1C', '#74341C', '#AE581E', '#D8862C', '#F2B658', '#FFE2A0']),
    # the gull's pink legs
    'uk_chippy_leg': pk.make_ramp(['#4A2438', '#8A4658', '#C87480', '#EC9EA0', '#FFC8C0', '#FFE8E0']),
})
FINE = ('uk_dusk', 'uk_chippy_sea', 'uk_foam')   # quarter steps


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


# ---- the plan of each version, in pixels

PLAN = {
    True: dict(
        horizon=28, sky=[(0, 0.9), (7, 1.9), (14, 3.4), (21, 5.4), (28, 7.6)],
        right=30, roof=(3, 8), fascia=(8, 13), awning=(14, 20), window=(2, 19, 21, 33), door=(23, 28, 22, 41), foot=42, flue=(13, 0),
        wall=((31, 34.4), (63, 37.4)), base=((31, 37.4), (63, 43.6)), rail=((31, 31.4), (63, 32.6)), posts=(34, 41, 49, 59),
        lamp=(32, 14), strike=(53, 37), fan=0.84, seat=51, gull=(3, 50), parcel=(16, 51), person=(34, 32)),
    False: dict(
        horizon=38, sky=[(0, 0.9), (12, 1.8), (25, 3.2), (28, 4.0), (34, 6.4), (38, 8.2)],
        right=25, roof=None, fascia=None, awning=(28, 32), window=(1, 14, 33, 42), door=(18, 23, 33, 48), foot=49, flue=None,
        wall=((26, 43.4), (63, 45.6)), base=((26, 46.4), (63, 50.6)), rail=((26, 40.6), (63, 41.6)), posts=(30, 38, 48, 59),
        lamp=None, strike=(50, 45), fan=0.62, seat=57, gull=(2, 56), parcel=(13, 57), person=(28, 42)),
}


def along(line, x=XX):
    """The row of a slanting straight edge at each column."""
    (x0, y0), (x1, y1) = line
    return np.round(y0 + (y1 - y0) * (x - x0) / (x1 - x0))


# ---- sea and sky

def far(im, P, p):
    """Dusk sky, a low headland with a few lights, and the cold sea with a swell that comes in to the wall."""
    h = P['horizon']
    im[:] = colours('uk_dusk', whole(np.interp(YY, *zip(*P['sky'])), 4))
    streak = vn(XX / 9.0 + 0.8 * YY, YY / 1.3, 1.0, 41)                     # torn cloud low in the west, blown along
    on = (streak > 0.62) & (YY > h - 11) & (YY < h - 1) & (YY >= (0 if P['fascia'] else 28))
    im[on] = colours('uk_dusk', whole(np.interp(YY, *zip(*P['sky'])) - 1.5, 4))[on]
    T = Tones()
    land = h - np.round(np.interp(XX, [P['right'], P['right'] + 8, P['right'] + 16, P['right'] + 24], [3.4, 2.6, 1.6, 0]))
    T.put((YY >= land) & (YY < h), 'uk_stonetile', 1.6)
    q = np.clip(YY - h, 0, None)
    come = (p - 11) / 15.0                                                  # the swell that will break, from the horizon to the wall
    roll = np.sin(2 * np.pi * (2.6 * np.log(q / 2.0 + 1) + 1.3 * (vn(XX / 8.0, YY / 1.6, 1.0, 3) - 0.5) - p / BEATS))
    s = 5.0 - 0.32 * q + 0.9 * np.where(roll > 0.35, 1, np.where(roll < -0.5, -0.8, 0))
    T.put(YY >= h, 'uk_chippy_sea', s)
    if 0 < come < 1:
        r = h + 1 + come ** 1.6 * (P['wall'][1][1] - h - 2)
        c = np.round(r + 0.10 * (XX - P['strike'][0]) * come)
        thick = 1 + np.round(3 * come * np.exp(-((XX - P['strike'][0]) / 15.0) ** 2))
        on = (YY >= c) & (YY < c + thick) & (YY >= h) & (np.abs(XX - P['strike'][0]) < 18)
        T.put(on, 'uk_chippy_sea', 3.0 + 2.4 * come - 0.8 * (YY - c))
        T.put(on & (YY == c) & (vn(XX, 0 * XX, 2.6, 9) > 0.75 - 0.6 * come), 'uk_foam', 5.0 + 2.0 * come)
    T.lay(im)
    for x, y in (((33, 2), (36, 1), (40, 1)) if P['fascia'] else ((29, 2), (33, 1), (37, 1))):
        im[h - y, x] = colours('uk_lamp', np.array(6.0))


# the burst at its height, by hand: (degrees from upright, minus is to the left; reach in rows), tall and short jets in no order
REACH = [(-88, 9), (-76, 13), (-66, 11), (-56, 18), (-49, 15), (-40, 22), (-33, 18), (-24, 27), (-17, 22), (-8, 31), (-1, 26), (6, 28), (13, 21), (22, 26), (29, 19), (40, 22), (52, 14), (64, 16), (76, 10), (88, 8)]
GROWN = [0.18, 0.36, 0.52, 0.66, 0.79, 0.90, 0.97, 1.0, 0.99, 0.95, 0.89, 0.81, 0.71, 0.59, 0.45, 0.30]
WORN = [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.05, 0.14, 0.22, 0.30, 0.38, 0.47, 0.57, 0.69, 0.84]
STRUCK = 7                                                 # poses from the thump to frame 0
SPRAY = [(-36, 29, 1), (-20, 32, 0), (-5, 34, 0), (12, 30, 0), (27, 28, 1), (-52, 24, 1), (-66, 20, 0), (46, 24, 0)]


def burst(im, P, p):
    """The wave thumping the wall (the fan of spray of giants_causeway.py): jets of unlike reach from a broad foot, leaning with the wind as they climb, that wear thin from within and drift off."""
    q = (p + STRUCK) % BEATS
    if q >= len(GROWN):
        return
    (cx, cy), k = P['strike'], P['fan']
    grown, worn = GROWN[q], WORN[q]
    h = np.clip((cy + 4 * k - YY) / k, 0.01, 99)
    lean = 0.010 * h ** 2 * (0.35 + 0.09 * q)                                # the wind carries the top to the left
    dx = (XX - cx) / k + lean
    ang, r = np.degrees(np.arctan2(dx, h)), np.hypot(dx, h) - 3
    xs, ys = zip(*REACH)
    fray = vn(ang / 2.6, r / 7.0, 1.0, 5) - 0.5
    reach = np.interp(ang, xs, ys) * grown * (1 + 0.16 * fray) + fray
    on = (r < reach) & (YY <= cy + 6) & (YY >= (0 if P['fascia'] else 28))
    share = np.clip(r / np.maximum(reach, 1), 0, 1)
    xx, yy = 46 + dx, 50 + (YY - cy) / k
    lump, holes = vn(xx - 0.4 * yy, yy, 3.4, 21), vn(xx, yy * 0.7, 1.9, 11)
    all_ = on.copy()
    on &= (share < 0.82) | (holes > 0.36) | ((ang > 44) & (q <= 8))          # low on the right a gap showed the pink sky as a small plus
    if worn > 0:
        on &= 0.6 * vn(xx - 0.3 * yy, yy * 0.35, 2.8, 13) + 0.4 * (1 - share) > 0.86 * worn - 0.02
    jet = vn(ang / 7.0, r / 16.0, 1.0, 17)
    s = 6.8 - 1.6 * (jet < 0.42) * (share > 0.25) - 1.2 * (lump < 0.5) - 1.3 * (lump < 0.36) - 0.8 * (share > 0.9) - 0.09 * np.clip(dx, -14, 18) - 1.8 * worn
    mist = np.where(all_ & ~on, 0.45 * (1 - worn) ** 0.8, 0)[..., None]
    im[:] = im * (1 - mist) + colours('uk_foam', np.full((N, N), 4.4)) * mist
    im[on] = colours('uk_foam', whole(np.clip(s, 3.0, 9.4), 2))[on]
    if 4 <= q <= 14:
        for a, out, two in SPRAY:
            z = out * (grown + 0.04) + 1.0
            x = cx + k * (z * 1.2 * np.sin(np.radians(a)) - 0.010 * z * z * (0.35 + 0.09 * q))
            y = cy + 1 - k * z * np.cos(np.radians(a)) + 0.35 * max(0, q - 7) ** 1.6
            x, y = int(round(x)), int(round(y))
            for d in range(1 + two):
                if 0 <= x < N and (0 if P['fascia'] else 28) <= y + d < N:
                    im[y + d, x] = 0.35 * im[y + d, x] + 0.65 * colours('uk_foam', np.array(7.6 - 0.25 * q))


def seawall(T, P, p):
    """The stone sea wall running off to the left, its coping, a rail on posts, and the water that comes over it."""
    top, foot = along(P['wall']), along(P['base'])
    x = XX > P['right']
    on = x & (YY >= top) & (YY <= foot)
    T.put(on, 'uk_granite', 3.3 + 0.9 * (vn(XX, YY * 2, 2.4, 13) - 0.5))
    T.put(on & (YY == top), 'uk_granite', 5.4)
    T.put(on & (YY == foot), 'uk_granite', 1.2)
    course = np.round((top + foot) / 2)
    T.put(on & (YY == course), 'uk_granite', 1.6)
    q = (p + STRUCK) % BEATS
    much = float(np.interp(q, [2, 6, 9, 13], [0, 0.50, 0.42, 0]))
    run = vn(XX, 0 * XX, 2.0, 23) + 0.26 * np.exp(-((XX - P['strike'][0]) / 9.0) ** 2)
    T.put(on & (run > 1.24 - much) & (YY - top <= (0.3 + 0.5 * _hash(XX, 0 * XX, 6)) * q), 'uk_foam', np.where(YY == top, 5.6, 4.0) - 0.08 * q - 0.45 * (YY - top) - 1.2 * (vn(XX, YY, 1.4, 8) > 0.6))
    lip = on & (YY == top) & (vn(XX, 0 * XX, 2.4, 29) > 0.2 + 0.05 * q) & (3 <= q <= 18) & (np.abs(XX - P['strike'][0]) < 15)       # foam left on the coping, going a piece at a time
    T.put(lip, 'uk_foam', 5.6 - 0.1 * q)
    rail = along(P['rail'])
    T.put(x & (YY == rail), 'uk_iron', 5.0)
    for c in P['posts']:
        T.put((XX == c) & (YY > rail) & (YY < top), 'uk_iron', 3.4)


# ---- the shop

# the fryer behind the glass, turned to the range: h paper hat, f face, e eye, k hair, s shirt, a apron, m arm
COOK = [['.hhhh.', '.hhhh.', '.fffk.', '.effk.', 'ffff..', '..aas.', '.aasss', 'msssss', '.aaass', '.aaas.', '.aaas.'],
        ['.hhhh.', '.hhhh.', '.fffk.', '.effk.', 'ffff..', '..aas.', 'mssss.', '.aasss', '.aaass', '.aaas.', '.aaas.']]
COOK_F = [['.hhh.', '.hhh.', '.ffk.', '.efk.', '.aas.', 'mssss', '.aaas', '.aaas'], ['.hhh.', '.hhh.', '.ffk.', '.efk.', 'mass.', '.asss', '.aaas', '.aaas']]


def window(T, P, p):
    """The steamed window: soft gold, the steel range with its lit glass cabinet, the fryer in a paper hat, vinegar and salt on the sill, wet runs down the glass."""
    x0, x1, y0, y1 = P['window']
    pane = box(x0, y0, x1, y1)
    T.put(pane, 'uk_lamp', 5.0)
    big = P['fascia'] is not None
    r = y1 - (6 if big else 4)                                             # the cabinet's foot
    a, b = x0 + 1, x1 - (7 if big else 6)
    T.put(box(a - 1, r - (4 if big else 3), b + 1, r - (4 if big else 3)), 'uk_granite', 6.4)
    T.put(box(a, r - (3 if big else 2), b, r - 1), 'uk_lamp', 9.0)
    for i, x in enumerate(range(a + 1, b - 1, 4)):                          # battered fish keeping warm
        T.put(box(x, r - 1, x + 2, r - 1), 'uk_chippy_batter', 5.4)
        T.put(box(x + (i % 2), r - 2, x + 1 + (i % 2), r - 2), 'uk_chippy_batter', 6.6)
    T.put(box(a - 1, r, b + 1, r), 'uk_granite', 8.6)
    T.put(box(a - 1, r + 1, b + 1, y1), 'uk_granite', 6.2)
    T.put(box(a - 1, r + 2, b + 1, r + 2), 'uk_granite', 4.8)


def cook(T, P, p):
    x0, x1, y0, y1 = P['window']
    ink = dict(h=('uk_white', 9.6), f=('uk_skin', 7.6), e=('uk_hair', 1.0), k=('uk_hair', 4.0), s=('uk_chippy_tile', 4.4), a=('uk_white', 9.0), m=('uk_skin', 7.0))
    k = 1 if p % 8 in (2, 3, 6, 7) and 6 <= p < 26 else 0
    if P['fascia']:
        T.sprite(COOK[k], x1 - 5, y1, ink)
        y = y1 - 3 - k                                                      # the basket at the end of its handle, chips in it
        T.put(box(x1 - 9, y - 1, x1 - 7, y - 1), 'uk_chippy_chip', 7.0)
        T.put(box(x1 - 9, y, x1 - 6, y), 'uk_iron', 3.0)
    else:
        T.sprite(COOK_F[k], x1 - 4, y1, ink)


def mist_on_glass(im, P, p):
    """Steam on the glass, thickest low down and in the corners, and three runs of water clearing narrow lines in it."""
    x0, x1, y0, y1 = P['window']
    pane = box(x0, y0, x1, y1)
    u = (YY - y0) / (y1 - y0)
    side = np.minimum(XX - x0, x1 - XX)
    fog = 0.25 + 0.26 * (vn(XX, YY, 3.4, 51) - 0.5) + 0.25 * np.clip(u - 0.75, 0, 1) + 0.22 * np.clip(2 - side, 0, 2) / 2
    runs = ((x0 + 4, 3, 0.0), (x0 + (11 if x1 > 16 else 9), 5, 0.45), (x1 - 1, 2, 0.75))
    for x, start, ph in runs:
        head = y0 + start + (((p // 2 * 2) / BEATS + ph) % 1.0) * (y1 - y0 - start + 5)
        fresh = np.clip(1 - (head - YY) / 7.0, 0, 1) * (YY <= head)
        fog = np.where(XX == x, fog * (1 - 0.9 * fresh) - 0.24 * fresh, fog)
    f = np.clip(fog, 0, 0.7)[..., None]
    out = im * (1 - f) + colours('uk_lamp', np.full((N, N), 7.2)) * f
    dark = np.clip(-fog, 0, 1)[..., None]
    out = out * (1 - dark) + colours('uk_lamp', np.full((N, N), 3.4)) * dark
    im[pane] = out[pane]


def shop(im, P, p):
    """A small shop front: blank fascia, striped awning, the window over a tiled panel, the door standing open."""
    T = Tones()
    right, foot = P['right'], P['foot']
    ax0, ax1 = P['awning']
    front = (XX <= right) & (YY >= ax0) & (YY < foot)
    T.put(front, 'uk_chippy_tile', 3.4)
    if P['roof']:
        a, b = P['roof']
        T.put((YY >= a) & (YY < b) & (XX <= right - 1 - 1.3 * (b - YY)), 'uk_stonetile', 2.6 - 0.8 * ((YY - a) % 2) + 0.7 * (vn(XX, YY, 1.4, 61) > 0.6))
        T.put((YY == a) & (XX <= right - 1 - 1.3 * (b - a)), 'uk_stonetile', 4.4)
        c, d = P['fascia']
        T.put((XX <= right + 1) & (YY == c), 'uk_white', 5.4)
        T.put((XX <= right) & (YY > c) & (YY <= d), 'uk_chippy_tile', 3.0)
        T.put((XX <= right - 1) & (YY == c + 1), 'uk_chippy_tile', 1.8)
        x, y = P['flue']
        T.put(box(x - 1, y, x + 3, a - 1), 'uk_granite', 3.4)                # a broad stack running off the top: a thin one with a cap is a T
        T.put(box(x - 1, y, x, a - 1), 'uk_granite', 4.6)
    else:                                                                   # on the face the taller house next door fills the side column
        gable = (XX <= 8) & (YY < ax0) & (YY >= np.round(13 + 0.9 * XX))
        T.put(gable, 'uk_granite', 2.9 + 0.6 * (vn(XX, YY * 2, 1.6, 7) - 0.5))
        T.put((XX <= 9) & (np.abs(YY - np.round(12 + 0.9 * XX)) < 1), 'uk_granite', 5.4)
        T.put(box(2, 20, 4, 23), 'uk_lamp', 4.4)
        T.put(box(2, 24, 4, 24), 'uk_white', 3.6)
    wx0, wx1, wy0, wy1 = P['window']
    T.put(box(wx0 - 1, wy0, wx1 + 1, wy1 + 1), 'uk_chippy_tile', 1.6)
    window(T, P, p)
    cook(T, P, p)
    # a sill, then glazed tiles, cream over green
    T.put(box(0, wy1 + 1, wx1 + 2, wy1 + 1), 'uk_white', 7.0)
    panel = (XX <= wx1 + 1) & (YY > wy1 + 1) & (YY < foot)
    T.put(panel, 'uk_chippy_tile', np.where((XX // 3 + YY // 2) % 2 == 0, 4.0, 3.2))
    T.put(panel & (YY == foot - 1), 'uk_chippy_tile', 1.0)
    # the open door: a warm way in, the leaf folded back inside
    dx0, dx1, dy0, dy1 = P['door']
    T.put(box(dx0 - 1, dy0, dx1 + 1, dy1), 'uk_chippy_tile', 1.6)
    T.put(box(dx0, dy0, dx1, dy1), 'uk_lamp', 6.4)
    T.put(box(dx0, dy0 + 1, dx1, dy0 + 2), 'uk_lamp', 8.4)                   # a strip light, the counter at the back, the lit floor
    c = dy0 + (dy1 - dy0) * 6 // 10
    T.put(box(dx0, c, dx1, dy1), 'uk_wood', 5.4)
    T.put(box(dx0, c, dx1, c), 'uk_white', 8.0)
    T.put((YY > dy1 - 4) & (YY <= dy1) & (XX >= dx0) & (XX <= dx1), 'uk_wood', 3.4)
    T.put(box(dx0, dy0, dx0, dy1), 'uk_chippy_tile', 3.0)
    T.put(box(dx0 + 1, dy0, dx0 + 1, dy1), 'uk_chippy_tile', 4.4)
    # the awning, its valance shaken by the wind
    wide = 4 if P['fascia'] else 3
    stripe = ((XX + (YY - ax0) * 0.25).astype(int) // wide) % 2 == 0
    on = (XX <= right) & (YY >= ax0) & (YY < ax1)
    T.put(on, 'uk_chippy_tile', 2.4)
    T.put(on & stripe, 'uk_white', 5.4 - 0.3 * (YY - ax0))
    T.put(on & (YY == ax0), 'uk_chippy_tile', 4.4)
    T.put(on & (YY == ax0) & stripe, 'uk_white', 8.0)
    hem = np.round(0.9 * np.sin(2 * np.pi * ((XX + 0.0) / (2 * wide) + (p // 2 * 2) / 16.0)) * 0.6 + 0.4)
    low = (XX <= right) & (YY >= ax1) & (YY < ax1 + 1 + (hem > 0))
    T.put(low, 'uk_chippy_tile', 1.8)
    T.put(low & stripe, 'uk_white', 4.8)
    T.lay(im)


def paving(im, P, p):
    """Wet flagstones: the evening and the shop's light lie in them, broken by the joints."""
    foot = P['foot']
    src = im.copy()
    h = P['horizon']
    ground = np.where(XX <= P['right'], foot, along(P['base']) + 1)
    for y in range(foot - 6, N):
        on = YY[y] >= ground[y]
        d = y - ground[y]
        r = np.clip(ground[y] - 1 - np.round(d * 1.15), 0, N - 1).astype(int)
        s = np.round(0.9 * np.sin(1.9 * (y // 2)) + 0.4 * np.sin(4.1 * y)).astype(int)
        c = np.clip(np.arange(N) + s, 0, N - 1)
        line = sum(src[np.clip(r - e, 0, N - 1), np.clip(c + f, 0, N - 1)] for e in (0, 1, 2) for f in (-1, 0, 1)) / 9
        stone = colours('uk_granite', 1.6 + 0.4 * vn(np.arange(N) / 3.0 + 5 * (y // 3), np.full(N, y / 2.0), 1.0, 77))
        a = np.clip(0.56 - 0.012 * d + 0.24 * (vn(np.arange(N) / 7.0, np.full(N, y / 2.0), 1.0, 71) - 0.5), 0.1, 0.8)[:, None]
        im[y][on] = (stone * (1 - a) * np.array([0.80, 0.86, 1.06]) + line * a * 0.72)[on]
    # joints: level rows that open out toward us, and slanting ones that meet at the horizon
    scale = np.clip(YY - h, 1, None)
    row = np.floor(40.0 / scale)
    course = (YY >= ground) & (row != np.floor(40.0 / np.clip(scale - 1, 1, None))) & (YY > ground + 1)
    across = (XX - 32) / scale * 1.7 + 0.5 * (row % 2)
    file_ = (YY >= ground + 1) & (np.floor(across) != np.floor((XX - 33) / scale * 1.7 + 0.5 * (row % 2)))
    j = course | file_
    im[j] *= 0.86


def lamps(im, P, p):
    """The light that falls out of the door and window over the wet ground, and the lantern on the corner."""
    dx0, dx1, dy0, dy1 = P['door']
    foot = P['foot']
    d = np.clip(YY - foot, 0, None)
    pool = (YY >= foot) * np.clip(1 - np.abs(XX - (dx0 + dx1) / 2 - 0.35 * d) / (3.5 + 0.55 * d), 0, 1) * np.clip(1 - d / 17, 0, 1)
    wx0, wx1 = P['window'][:2]
    glow = (YY >= foot) * np.clip(1 - np.abs(XX - (wx0 + wx1) / 2) / (12 + 0.4 * d), 0, 1) * np.clip(1 - d / 15, 0, 1)
    k = np.clip(0.75 * pool + 0.40 * glow, 0, 0.7)[..., None]
    im[:] = im * (1 - k) + colours('uk_lamp', 3.4 + 2.2 * pool) * k
    if P['lamp']:
        x, y = P['lamp']
        halo = np.where((XX > P['right']) | (YY > y), 1, 0.3) * np.clip(1 - np.hypot(XX - x, YY - y - 2) / 9.0, 0, 1) ** 1.5 * 0.45
        im[:] = im * (1 - halo[..., None]) + colours('uk_lamp', np.full((N, N), 5.4)) * halo[..., None]
        T = Tones()
        T.put(box(P['right'], y - 1, x, y - 1), 'uk_iron', 2.4)
        T.put(box(x - 1, y, x + 1, y), 'uk_iron', 2.4)
        T.put(box(x - 1, y + 1, x + 1, y + 3), 'uk_lamp', 8.0)
        T.put(box(x, y + 2, x, y + 2), 'uk_lamp', 9.6)
        T.put(box(x, y + 4, x, y + 4), 'uk_iron', 2.4)
        T.lay(im)


# drops thrown over the wall and blown across the promenade: (pose, column, row, columns and rows a pose)
DROPS = [(0, 47, 30, -3, 1.0), (1, 52, 22, -4, 1.4), (1, 44, 36, -3, 1.2), (2, 49, 18, -3, 2.0), (3, 55, 30, -4, 1.3), (3, 43, 26, -3, 1.6), (4, 51, 34, -3, 1.5), (5, 46, 21, -4, 2.1), (6, 53, 27, -4, 1.8)]


def spray(im, P, p):
    for i, (a, x, y, vx, vy) in enumerate(DROPS):
        t = (p - a) % BEATS
        if not P['fascia']:
            x, y = x - 3, 28 + 0.7 * y
        if t < 7:
            cx, cy = int(x + vx * t), int(round(y + vy * t + 0.06 * t * t))
            if cy >= (0 if P['fascia'] else 29) and P['right'] < cx < N and cy < 56:
                near = float(np.clip(1 - np.hypot(cx - P['right'], cy - 16) / 30, 0, 1))
                c = (1 - near) * colours('uk_foam', np.array(6.4)) + near * colours('uk_lamp', np.array(8.0))
                for dx in (0, 1)[:1 + i % 2]:
                    if cx + dx < N:
                        im[cy, cx + dx] = 0.3 * im[cy, cx + dx] + 0.7 * c


# ---- on the bench

def bench(im, P):
    y = P['seat']
    end = P['person'][0] + (17 if P['fascia'] else 14)
    under = (YY > y + 2) & (YY < y + 6) & (XX < end - 1)
    im[under] *= 0.62
    T = Tones()
    T.put(box(0, y, end, y), 'uk_wood', 6.0)
    T.put(box(0, y + 1, end, y + 1), 'uk_wood', 4.4)
    T.put(box(0, y + 2, end, y + 2), 'uk_wood', 1.6)
    grain = vn(XX, YY * 9, 5.0, 19) > 0.62
    T.lift(box(0, y, end, y + 1) & grain, 0.8)
    for x in (8, end - 4):
        T.put(box(x, y + 3, x + 1, 63), 'uk_iron', 2.4)
        T.put(box(x, y + 3, x, 63), 'uk_iron', 4.0)
    T.lay(im)


# the parcel, an open sheet of plain paper: W paper, w paper in shade; L c s a thick chip's lit side, dark side and the gap under it; f g h the battered fish lying across the back, its tail to the right; o t the
# little wooden fork laid on the paper
PARCEL = ['.....LL.............',
          '...LLcc.Lc....ff....',
          '..LccLLsLc..fffg.f..',
          '...sscc.fffffgggfg..',
          '...ffffffgggfggghs.W',
          '.ffgfgggggghhhhsLcWW',
          '.gghhhhhhhhssLLcsoWo',
          'W.sssLLssLLsLccsWooo',
          'WWLLLccsLLccssLcsWoW',
          'WLcccssLLccsLLcsWWoW',
          'WWsLLLLccsLLccswWWoW',
          'WWWcccccswccsswwWWtW',
          '.WWWWWwwWWWWWwWWWWW.',
          '......WWWWw.........',
          '.......WWw..........',
          '........w...........']
PARCEL_F = ['...LL..........',
            '..LccLs...ff...',
            '..ss..ffffgfg..',
            '..fffffggggghW.',
            '.fggghhhhhsLcWw',
            'W.hhsLLssLLcsWw',
            'WWLLLccsLLcLLcW',
            'WLcccsLLccsccWW',
            'WWWsLLLLcswwWWW',
            '.WWWccccwWWWWW.',
            '....WWWw.......',
            '.....Ww........']
FOOD = dict(W=('uk_white', 7.8), w=('uk_white', 5.4), L=('uk_chippy_chip', 7.8), c=('uk_chippy_chip', 5.2), s=('uk_chippy_chip', 1.6), f=('uk_chippy_batter', 6.8), g=('uk_chippy_batter', 4.8), h=('uk_chippy_batter', 2.8),
            t=('uk_wood', 7.0), o=('uk_wood', 6.0))

# the gull, facing right: w white, W its shade, g grey back, G darker, b black, y bill, r its red spot, e eye, l legs
GULL = {
    'stand': ['........www....', '.......wwwwww..', '.......wwwewyyy', '.......wwwwwyRy', '......gwwwww...', '...ggggggwwww..', '..ggggggggwwwW.', '.GgggggggwwwwW.', 'bbGGgggggwwwW..', '.bbbbGwwwwwW...', '.....WWWWWW....', '.......l..l....', '.......l..l....'],
    'lean': ['...............', '...............', '..........www..', '.........wwwww.', '...ggggggwwewyyy', '.gggggggggwwwyRy', '.GggggggggwwwW..', 'bbGgggggwwwwW...', '.bbbGGgwwwwW....', '...bbWwwwwW.....', '......WWWW......', '......l...l.....', '.....l....l.....'],
    'tilt': ['........wwww...', '.......wwwwewy.', '.......wwwwwwyy', '........wwwwyRy', '......gwwwww...', '...ggggggwwww..', '..ggggggggwwwW.', '.GgggggggwwwwW.', 'bbGGgggggwwwW..', '.bbbbGwwwwwW...', '.....WWWWWW....', '.......l..l....', '.......l..l....'],
    'step': ['........www....', '.......wwwwww..', '.......wwwewyyy', '.......wwwwwyRy', '......gwwwww...', '...ggggggwwww..', '..ggggggggwwwW.', '.GgggggggwwwwW.', 'bbGGgggggwwwW..', '.bbbbGwwwwwW...', '.....WWWWWW....', '......l....l...', '.....l.....l...'],
    'away': ['.......www.....', '.....wwwwww....', '..yyywewwww....', '..yRywwwwww....', '......wwwwww...', '...ggggggwwww..', '..ggggggggwwwW.', '.GgggggggwwwwW.', 'bbGGgggggwwwW..', '.bbbbGwwwwwW...', '.....WWWWWW....', '.......l..l....', '.......l..l....'],
    'jump': ['bb......www....', '.bGg...wwwwww..', '..Gggg.wwwewyyy', '...ggggwwwwwyRy', '...gggggwwww...', '...Ggggggwwww..', '..ggggggggwwwW.', '.GgggggggwwwwW.', 'bbGGgggggwwwW..', '.bbbbGwwwwwW...', '.....WWWWWW....', '......l....l...', '.....l....l....'],
}
GULL_F = {
    'stand': ['......wwww..', '......wwewyy', '......wwwwyR', '..ggggwwww..', '.gggggggwwW.', 'bGgggggwwwW.', '.bbbGwwwwW..', '....WWWW....', '.....l.l....', '.....l.l....'],
    'lean': ['............', '............', '.......wwww.', '..gggggwwewyy', '.GgggggwwwwyR', 'bGgggggwwwW..', '.bbGgwwwwW...', '....WWWW.....', '....l..l.....', '...l...l.....'],
    'tilt': ['......www...', '.....wwwewy.', '......wwwwyy', '..ggggwwwyR.', '.gggggggwwW.', 'bGgggggwwwW.', '.bbbGwwwwW..', '....WWWW....', '.....l.l....', '.....l.l....'],
    'step': ['......wwww..', '......wwewyy', '......wwwwyR', '..ggggwwww..', '.gggggggwwW.', 'bGgggggwwwW.', '.bbbGwwwwW..', '....WWWW....', '....l...l...', '...l....l...'],
    'away': ['.....wwww...', '...yywewww..', '...Rywwwww..', '..gggwwwww..', '.gggggggwwW.', 'bGgggggwwwW.', '.bbbGwwwwW..', '....WWWW....', '.....l.l....', '.....l.l....'],
    'jump': ['b.....wwww..', '.bGg..wwewyy', '..GgggwwwwyR', '..ggggwwww..', '.gggggggwwW.', 'bGgggggwwwW.', '.bbbGwwwwW..', '....WWWW....', '....l...l...', '...l...l....'],
}
BIRD = dict(w=('uk_gull', 9.4), W=('uk_gull', 6.2), g=('uk_gull', 4.6), G=('uk_gull', 3.4), b=('uk_jackdaw', 1.0), y=('uk_bill', 6.0), r=('uk_cloth_red', 5.0), R=('uk_cloth_red', 5.0), e=('uk_jackdaw', 0.4), l=('uk_chippy_leg', 5.4))
GULL_F = {
    'stand': ['.......www..', '......wwewyy', '......wwwwyr', '..ggggwww...', '.GggggwwW...', 'bbGgggwwW...', '.bb.WWWW....', '.....l.l....', '.....l.l....'],
    'lean': ['............', '........www.', '..ggg..wwewyy', '.GggggwwwwyRy', 'bbGgggwwW...', '.bbGgwwwW...', '....WWWW....', '.....l.l....', '....l..l....'],
    'tilt': ['......wwww..', '......weww..', '......wwwyy.', '..ggggwww.yr', '.GggggwwW...', 'bbGgggwwW...', '.bb.WWWW....', '.....l.l....', '.....l.l....'],
    'step': ['.......www..', '......wwewyy', '......wwwwyr', '..ggggwww...', '.GggggwwW...', 'bbGgggwwW...', '.bb.WWWW....', '....l...l...', '....l...l...'],
    'away': ['.....www....', '...yywewww..', '...ryywwww..', '..gggg.www..', '.GggggwwW...', 'bbGgggwwW...', '.bb.WWWW....', '.....l.l....', '.....l.l....'],
    'jump': ['b......www..', '.bGg..wwewyy', '..GgggwwwwyR', '...gggwww...', '.GggggwwW...', 'bbGgggwwW...', '....WWWW....', '....l..l....', '...l..l.....'],
}


def gull_at(p):
    """(pose, columns from its nearest place): closest as the wave thumps, back in a hop, a long innocent look elsewhere, then nearer again a step at a time."""
    if p >= 28 or p < 2:
        return 'lean', 0
    if p < 5:
        return 'jump', -1
    if p < 7:
        return 'stand', -2
    if p < 15:
        return 'away', -3
    if p < 18:
        return 'stand', -3
    if p < 20:
        return 'step', -2
    if p < 22:
        return 'tilt', -2
    if p < 24:
        return 'step', -1
    if p < 26:
        return 'stand', -1
    return 'step', 0


# the one on the bench: k hair, s skin in shade, S lit, e eye, N nose, m mouth
HEAD = {
    'sea': ['..kkkk..', '.kkkkkk.', 'kkkkkSS.', 'kkkkSeS.', '.kksSSSN', '.kksSSm.', '...sSS..'],
    'shut': ['..kkkk..', '.kkkkkk.', 'kkkkkSS.', 'kkkkSmS.', '.kksSSSN', '.kksSSm.', '...sSS..'],
}
HEAD_F = {
    'sea': ['..kkkk..', '.kkkkSS.', '.kkkSeS.', '..kkSSSN', '...sSm..'],
    'shut': ['..kkkk..', '.kkkkSS.', '.kkkSmS.', '..kkSSSN', '...sSS..'],
}
FACE = dict(k=('uk_hair', 1.0), s=('uk_skin', 3.6), S=('uk_skin', 5.2), e=('uk_jackdaw', 0.4), N=('uk_skin', 6.0), m=('uk_skin', 2.4), c=('uk_cloth_plum', 4.0), C=('uk_cloth_plum', 5.4), d=('uk_cloth_plum', 2.0), b=('uk_wood', 8.4),
            n=('uk_cloth_navy', 4.0), M=('uk_cloth_navy', 2.0), L=('uk_cloth_navy', 5.4), h=('uk_hair', 2.6))
BODY = ['...cccccCcc...',
        '..ccccccCcccc.',
        '..cccccCcccccd',
        '..ccccccCccccd',
        '..dcccccbccccd',
        '..dccccCcccccd',
        '..dcccccCccccd',
        '..dcccccbccccd',
        '..dccccCcccccd',
        '..dcccccCccccd',
        '..dcccccbccccd',
        '.dccccccCccccd',
        '.LLLLLddLLLLLd',
        'LLLLLnMMLLLLLn',
        'LLLLLnMMLLLLLn',
        'LLLLnnMMLLLLnn',
        '.nnnnM..nnnnM.',
        '.MnnMM..MnnMM.',
        '..nnM....nnM..',
        '..nnM....nnM..',
        '..nnM....nnM..',
        '..nnM....nnM..',
        '..hhh....hhh..',
        '..hhhh...hhhh.']
BODY_F = ['..cccCccc..',
          '.ccccCcccd.',
          '.cccccCcccd',
          '.dccccbcccd',
          '.dcccCccccd',
          '.dccccCcccd',
          '.dccccbcccd',
          '.dcccCccccd',
          '.LLLLdLLLLd',
          'LLLLnMLLLLn',
          'LLLLnMLLLLn',
          '.nnnM..nnnM',
          '..nnM..nnM.',
          '..nnM..nnM.',
          '..nnM..nnM.',
          '..nnM..nnM.']


def elbow(a, b, bone, side):
    """The elbow of an arm of two equal bones between shoulder and hand; side 1 or -1: which side of the line it bends to."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    far = max(np.hypot(dx, dy), .1)
    out = side * np.sqrt(max(bone ** 2 - far ** 2 / 4, 0)) / far
    return (a[0] + b[0]) / 2 - dy * out, (a[1] + b[1]) / 2 + dx * out


def limb(T, pts, wide, name, step):
    """A sleeve along a bent line, lit along its upper edge."""
    best, up = np.full((N, N), 99.0), np.zeros((N, N))
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        t = np.clip(((XX - x0) * (x1 - x0) + (YY - y0) * (y1 - y0)) / max(1e-6, (x1 - x0) ** 2 + (y1 - y0) ** 2), 0, 1)
        ex, ey = XX - x0 - t * (x1 - x0), YY - y0 - t * (y1 - y0)
        d = np.hypot(ex, ey)
        up = np.where(d < best, ey + 0.3 * ex, up)
        best = np.minimum(best, d)
    on = best <= wide / 2
    T.put(on, name, step + np.where(up < -0.5, 1.2, np.where(up > 0.7, -1.8, 0)))


def person_at(p):
    """(head, which way it looks, arm)."""
    if p >= 28 or p < 1:
        return 'sea', 1, 'lap'
    if p < 4:
        return 'shut', 1, 'flinch'
    if p < 5:
        return 'sea', -1, 'reach'
    if p < 12:
        return 'sea', -1, 'guard'
    if p < 14:
        return 'sea', 1, 'lift'
    if p < 18:
        return 'sea', 1, 'mouth'
    return 'sea', 1, 'lap'


def arms_at(P, arm):
    """Shoulder, elbow and hand of both arms: first the one toward the parcel, then the one that rests in the lap. Upper arm and forearm have one length in every pose."""
    big = P['fascia'] is not None
    x0, y0 = P['person']
    bone = 6.6 if big else 4.9
    S, R = ((x0 + 4, y0 + 10), (x0 + 12.4, y0 + 10)) if big else ((x0 + 3, y0 + 7), (x0 + 9, y0 + 7))
    px, py = P['parcel']
    hand, side = {'reach': ((px + 12, py - 6) if big else (px + 11, py - 6), -1), 'guard': ((px + 9, py - 5) if big else (px + 9, py - 5), 1), 'lift': ((px + 16, py - 6) if big else (px + 14, py - 6), -1),
                  'mouth': ((x0 + 10, y0 + 7) if big else (x0 + 9, y0 + 5), 1)}.get(arm, ((x0 + 4.6, y0 + 20) if big else (x0 + 3.6, y0 + 14), 1))
    rest = (x0 + 11.6, y0 + 20) if big else (x0 + 8.4, y0 + 14)
    return (S, elbow(S, hand, bone, side), hand, True), (R, elbow(R, rest, bone, -1), rest, False)


def draw_arm(T, a, e, w, big):
    """A sleeve over the elbow, with a dark seam where it lies on the coat, and a hand wider than its cuff."""
    edge = Tones()
    limb(edge, [a, e, w], (3.4 if big else 2.4) + 1.6, 'uk_cloth_plum', 2.0)
    T.put((edge.step >= 0) & (T.name == T.index('uk_cloth_plum')) & (T.step >= 0), 'uk_cloth_plum', 1.8)
    limb(T, [a, e], 3.4 if big else 2.4, 'uk_cloth_plum', 4.0)
    limb(T, [e, w], 2.8 if big else 2.2, 'uk_cloth_plum', 4.0)
    T.sprite(['.SS.', 'SSSS', '.sss'] if big else ['SSS', '.ss'], int(round(w[0])) - (2 if big else 1), int(round(w[1])) + (2 if big else 1), dict(S=('uk_skin', 6.0), s=('uk_skin', 5.0)))


def person(im, P, p):
    """In a plum buttoned coat, facing us with the head turned to the sea, a teal scarf streaming in the wind."""
    big = P['fascia'] is not None
    x0, y0 = P['person']
    head, way, arm = person_at(p)
    low = 1 if arm == 'flinch' else 0
    T = Tones()
    body, hx, neck = (BODY, 4, 6) if big else (BODY_F, 3, 5)
    T.sprite(body, x0 + 1, y0 + neck + len(body) - 1, FACE)
    # the scarf's tail streams away from the sea
    t = (p // 2 * 2) / 8.0
    n, wide = (10, 2) if big else (7, 2)
    sx, sy = x0 + (5 if big else 4), y0 + neck + (1 if big else 0)
    for i in range(n):
        y = sy - 0.10 * i + 1.1 * np.sin(2 * np.pi * (i / 8.0 + t)) * min(1, i / 4.0)
        for j in range(wide):
            T.dot(sx - i, y + j, 'uk_cloth_teal', (7.0, 5.0)[j] - 1.4 * (i % 4 == 3))
    T.sprite((HEAD if big else HEAD_F)[head], x0 + hx - (0 if big or way > 0 else 1), y0 + (6 if big else 4) + low, FACE, flip=way < 0)
    T.put(box(x0 + (4 if big else 3), y0 + neck, x0 + (10 if big else 8), y0 + neck), 'uk_cloth_teal', 6.4)
    T.put(box(x0 + (4 if big else 3), y0 + neck + 1, x0 + (10 if big else 8), y0 + neck + (1 if big else 0)), 'uk_cloth_teal', 4.4)
    px, py = P['parcel']
    for a, e, w, first in arms_at(P, arm):
        if not first:
            draw_arm(T, a, e, w, big)
    a, e, hand, _ = arms_at(P, arm)[0]
    draw_arm(T, a, e, hand, big)
    hx_, hy = int(round(hand[0])), int(round(hand[1]))
    if arm == 'lift' or (arm == 'mouth' and p < 17):
        T.put(box(hx_, hy - (2 if big or arm == 'lift' else 1), hx_, hy - 1), 'uk_chippy_chip', 7.4)
    T.lay(im)


def steam(im, P, p):
    """Steam off the hot parcel, pulled away sideways by the wind: a low ragged streamer that thins as it goes."""
    big = P['fascia'] is not None
    x0, y0 = P['parcel']
    sx, sy = x0 + (7 if big else 5), y0 - (12 if big else 8)
    u = sx - XX
    reach = 26.0 if big else 19.0
    q = p / BEATS
    mid = sy - 0.22 * u - 1.2 * np.sin(2 * np.pi * (u / 15.0 - q * 2))
    thick = 1.3 + 0.075 * np.clip(u, 0, 99)
    n = 0.5 + 0.5 * np.sin(2 * np.pi * (u / 13.0 - 2 * q) + 2.0 * vn(XX * 0 + YY, u, 3.0, 5))
    a = np.clip(1 - np.abs(YY - mid) / thick, 0, 1) * np.clip((u + 3) / 4, 0, 1) * np.clip(1 - u / reach, 0, 1) * (0.55 + 0.45 * n)
    a = np.round(np.clip(1.5 * a, 0, 0.72) * 6) / 6
    im[:] = im * (1 - a[..., None]) + colours('uk_steam', np.full((N, N), 7.4)) * a[..., None]


def scene(art, p):
    P = PLAN[art]
    im = np.zeros((N, N, 3))
    far(im, P, p)
    burst(im, P, p)
    T = Tones()
    seawall(T, P, p)
    T.lay(im)
    shop(im, P, p)
    mist_on_glass(im, P, p)
    paving(im, P, p)
    lamps(im, P, p)
    spray(im, P, p)
    bench(im, P)
    T = Tones()
    T.sprite(PARCEL if art else PARCEL_F, P['parcel'][0] - 1, P['parcel'][1] + (2 if art else 1), FOOD)
    T.lay(im)
    steam(im, P, p)
    pose, dx = gull_at(p)
    T = Tones()
    T.sprite((GULL if art else GULL_F)[pose], P['gull'][0] + dx, P['gull'][1], BIRD)
    T.lay(im)
    person(im, P, p)
    return im


def frame_at(p, art):
    return scene(art, p)


# the picture's colours, six hex digits each: fixed, so that a change to one figure moves no colour elsewhere
PALETTE = ('0A0C140D1019113340143B48153447164450193D4F1A26501A4E581C27471D818D1E24301E45551F141A1F2B4C1F5860204959'
           '224D5D232635233155246268253343255260285664286C702A37492A385C2A5A682B2B322C3B4E2E5F6C2E9A9B2F4052304476'
           '313642313A5431405F324167336470343133343A4934787A354756372222373F5637466A376864386A743948703A3E4C3B3738'
           '3C415A3C4C743C6F783CA6A23D4A5C3E44533F373140507840747C416D6E42484743445C443C36444B5C454E62457A8046286A'
           '46547B487E7C49776E4A475D4A4A474AB2A94B4E534B53654D577E4E64804E65584E84884F3F3D515461515A6C516897536A87'
           '537C88544D45545A815586795962725A5D675A5E845A6B695A708F5B55535D6F5B605146606287607694613B28615C5D618B95'
           '62554C63827D638C78656870665C5667658A69594E696E81697D9A6990876CC6B76D949D6E688D6E91786F5F5571726D717E94'
           '7189A473665E744492746C90756B78757D5E763C33776D8478513579614F7C80607C97787D441D7D68577D6F907D839F7E857C'
           '7E96AE7FCFBE81756884684E85978B867291878BA5889C7789A1938BA2B78C98AA8D5D388D60A78E87818F759291461D926A41'
           '94523994929094A1779588A198789298AEC09A6EB29D7E5B9E92A79EA8B3A05E36A17B92A29586A47A4AA49F93A4B8C6A8AB99'
           'ABB39EAC94A6AEB2B9B0C1CBB38194B3BDC7B48D69B4A791B6C6CEBCC9D0BDAC8DBE7850BFB095C2A275C2BFB5C2CFD3C36F25'
           'C53937C6A683C8C0AEC8D4D6C9B48ECA803DCD7B2AD09255D1DAD8D2B784D5C2A1D78B36D7BD8DD8CCB7DA9464DADFDBDCA270'
           'DCDAD4DFCEADDFD9CEE0B840E2983BE39498E3A32FE3E4DEE4AC45E59E42E6A755E6B45CE7A97CE7B169E7BD72E9C48BEBA749'
           'EDAB4DEDB77CEDDCC4EEEBDFEFE6D6F0B254F2D9A2F4D899F8F4E8F9DC8FFAE8C3FBCD61FBE5B5FCB848FCD66CFCDD86FDC25A'
           'FFDE7CFFE5A9')
# colours halfway between two of them, each with the one it takes
TIES = ('1F2434>232635 202732>232635 252B32>232635 253B4C>2C3B4E 262A32>232635 273447>2A3749 27394D>2C3B4E '
        '273A4C>2C3B4E 27495A>224D5D 29384D>2C3B4E 29394C>2C3B4E 293A4B>2C3B4E 2A3A4B>2C3B4E 2A3B4A>2C3B4E '
        '2B2E3C>253343 2B384C>2C3B4E 2B394B>2C3B4E 2C3444>2A3749 2C394B>2C3B4E 2C3A4A>2C3B4E 2C3F4F>2F4052 '
        '2D2E3C>313642 2D3645>2A3749 2D384B>2C3B4E 2D3B49>2C3B4E 2D3D51>2F4052 2E3032>343133 2E3034>343133 '
        '2E384B>2C3B4E 2E394A>2C3B4E 2E3A49>2C3B4E 2E3E4F>2F4052 2F3547>2A3749 2F3647>2A3749 2F364C>2C3B4E '
        '2F3750>313A54 2F384A>2C3B4E 2F394A>2C3B4E 2F3B49>2C3B4E 2F3E4E>2F4052 30374C>2C3B4E 303946>343A49 '
        '303C4B>2C3B4E 303C50>2F4052 304456>354756 312D2B>343133 313B4F>313A54 313C4F>2F4052 313D4E>2F4052 '
        '323E4D>2F4052 32414B>2F4052 33343A>313642 334054>373F56 343C56>373F56 34424D>2F4052 353D50>373F56 '
        '354351>2F4052 354352>373F56 354353>373F56 35444E>2F4052 35444F>2F4052 363437>3B3738 364352>373F56 '
        '364353>373F56 364354>373F56 364355>373F56 364C5B>3D4A5C 373436>3B3738 373B4C>343A49 373C4B>343A49 '
        '374359>354756 37435A>354756 38405A>373F56 394151>3A3E4C 394241>424847 394353>373F56 394357>3C415A '
        '394457>3C415A 3A322F>3F3731 3A4151>3A3E4C 3A4254>373F56 3A4256>3C415A 3A4456>3C415A 3A4556>354756 '
        '3B4051>3A3E4C 3B4356>3C415A 3B4456>3C415A 3B455E>3D4A5C 3B4657>3C415A 3C3534>3F3731 3C3634>3F3731 '
        '3C3F54>3E4453 3C4356>3C415A 3C4557>3C415A 3C4657>3C415A 3D4457>3C415A 3D4557>3C415A 3D4659>3C415A '
        '3E445E>43445C 3E455D>43445C 3E4658>3C415A 3F4558>3C415A 3F4658>3C415A 3F4659>43445C 3F465A>43445C '
        '3F465D>43445C 3F465E>43445C 3F4857>3E4453 3F7D7A>487E7C 403936>3F3731 404359>3C415A 404758>43445C '
        '404759>43445C 40475A>43445C 40475C>43445C 40475F>43445C 404760>43445C 404A59>444B5C 404B59>444B5C '
        '404C57>444B5C 414857>444B5C 41485F>43445C 414860>43445C 414C60>444B5C 417773>40747C 424860>43445C '
        '424861>43445C 434961>454E62 444855>444B5C 444861>454E62 444F5E>444B5C 454861>454E62 455464>454E62 '
        '457575>40747C 46475C>43445C 46494B>4A4A47 464F57>444B5C 465167>454E62 474A5F>4A475D 475165>454E62 '
        '484B5E>4A475D 485163>454E62 494E66>454E62 495161>454E62 4A515F>454E62 4E556A>515A6C 4F5565>515461 '
        '4F5569>515A6C 515468>515461 515866>515461 525866>515461 535866>515461 535E71>596272 544A60>4A475D '
        '545E70>596272 555E6F>596272 56504D>5B5553 565D6F>596272 58504C>5B5553 5E6877>656870 5E6878>656870 '
        '5F6572>656870 5F6573>656870 5F6674>656870 626B7A>656870 635C59>615C5D 688F78>6E9178 6A452F>763C33 '
        '6B5B53>665C56 6E7998>717E94 6F7D9A>717E94 759478>7C9778 7E6651>84684E BAB8A7>C8C0AE BABEA8>C8C0AE '
        'C2BEAF>C8C0AE C5B393>BFB095 CCB487>C9B48E CEBDA7>D5C2A1 DFD9BD>EDDCC4 E59C3D>E59E42 E9A344>EBA749 '
        'FFDF9A>F4D899 ')
INKS = np.array([rgb('#' + PALETTE[i:i + 6]) for i in range(0, len(PALETTE), 6)], float)


def inked(im):
    """The picture in its fixed colours, each pixel the nearest of them."""
    exact = {tuple(rgb('#' + t[:6])): rgb('#' + t[7:]) for t in TIES.split()}
    cols, back = np.unique(im.reshape(-1, 3), axis=0, return_inverse=True)
    near = np.argmin(((cols[:, None, :] - INKS[None]) ** 2).sum(-1), axis=1)
    out = np.array([exact.get(tuple(int(v) for v in c), INKS[n]) for c, n in zip(cols, near)], float)
    return out[back.reshape(-1)].reshape(im.shape)


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: inked(np.clip(frame_at(p, art), 0, 255).round()) for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'seafront')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('uk_dusk', i / 10))) for t in TEXT_LIGHT for i in range(0, 42)) >= 4.55
    skies = {'seafront dusk': [(y, pk.shade('uk_dusk', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
