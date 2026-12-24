"""guanajuato-dusk: somebody waters a roof garden, and each time the can tips, windows come on across the ravine; Guanajuato, Mexico, for 16 March 2028, on a 64x64 LED panel.

The picture. Dusk. Small box houses in rose, ochre, turquoise, violet, brick red, cream and blue climb both sides of a narrow dark ravine that winds away between them; the last light still lies on the top rows, and the walls darken toward the foot. On the left slope a funicular runs in a cut between the houses: one track that opens into two halfway, a car going up, a car coming down, both with lit windows. Near us a flat roof with a low wall, two pots, and a woman in mustard dungarees with a blue watering can; on the roof opposite a neighbour, with a room, a window and washing under it.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). She waters the first pot, and windows come on across the ravine, low down. She waters the second pot, and higher ones come on. Meanwhile the neighbour closes the shutters of his own lit window. She has noticed; to try it she tips the can over the bare floor, and one more window lights, near the top. She lifts the can and looks at it, then into it. He holds up a pot and points at his dark window. She tips the can once more: his window fills with light, and his flower opens.

How the loop closes. One after another, a column at a time, the shutters across the ravine close, and she walks back to the first pot. His window stays lit over the first frame, until he shuts it himself in order to ask again. The two cars change places in a loop and are alike, so the last frame leads into the first. Most lamps that burn all evening, and a few on her own slope that light and close in their own time, keep the number of lights close to even.

The face. The skyline is lower and the V between the slopes wider; clock and date stand on plain dusk sky with the light text pair. No window, lamp or car changes at x 10-54 above row 28. The tale is the same in both versions.

Facts, each from a page that was read. Wikipedia on Guanajuato City: built in a narrow valley, winding streets, alleys closed to cars, long stairways up the slopes. A Mexican travel site's page on the funicular: a ramp of 102 m, 76 m high, 42 degrees, two cars for about 10 to 14 people; it recommends the hour of sunset. Travel by Mexico: open since 2001; two cars of a funicular hang on one cable, one rises as the other sinks. Triptipedia: painted houses on the hillsides and the valley floor. Roads Less Traveled: every house has another colour, lavender, turquoise, pink, green, and roofs serve as terraces. Seen only as a search summary: that the roofs are flat.

Sizes. The woman is 26 rows, about 15 px to the metre; the neighbour, farther off, shows 12 rows above his wall. The houses behind are about 1 px to the metre: fronts 3 to 9 px wide, a car 6 px, for the 5 to 6 m that were assumed; no source gave a car's length.

Where it departs from them. The pages do not say whether there is one track or two: one track with a passing place is the usual form and is drawn here. The slope of the track is steeper than 42 degrees in the art (56) and flatter on the face (34). The funicular's lower end, the monument at its top, the churches, the theatre and the university are left out; the car's white and blue are invented. The ravine is deeper and narrower than the valley, and all roofs are flat.

New here: `slope`, `house`, `openings`, `window` with its shutters, `ravine`, `rail`, `track`, `car`, `roof`, `elbow`, `gardener` with `CAN`, `thread` (the water), `neighbour`, `small_pot`. No new ramps.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'guanajuato-dusk'
FRAMES, SPEED = 48, 200
META = {"title": "Hill of Colours", "category": "creative",
        "description": "Houses in every colour climb both sides of a ravine in Guanajuato at dusk, and two small funicular cars pass on the slope. Somebody waters a roof garden, and each time the can tips, windows light up across the ravine. The neighbour opposite holds up a pot and points at a dark window. "
                       "#guanajuato #mexico #pixelart"}
# the series' text pairs: dark for hazy mornings, late gold and pale walls; light for dusk, deep shade, fir woods and dim rooms
TEXT = ('#0A1844', '#4A0C28')
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'mx_dusk': pk.make_ramp(['#1A1848', '#3A2E72', '#74508E', '#C0748C', '#F0A47E', '#FFDCA4']),
    'mx_willow': pk.make_ramp(['#0C2832', '#184840', '#38743C', '#78A03C', '#BCCA5C', '#F4F0A4']),
    'mx_marigold': pk.make_ramp(['#5A1E34', '#A8441E', '#E8820E', '#FFB220', '#FFD860', '#FFF4B8']),
    'mx_jacaranda': pk.make_ramp(['#2A1E5C', '#583C96', '#8C66C8', '#B694E2', '#DAC4F2', '#F8EEFC']),
    'mx_wallpink': pk.make_ramp(['#4E1C4A', '#9A2C66', '#DA4E82', '#F4869A', '#FCC0B4', '#FFEADA']),
    'mx_wallblue': pk.make_ramp(['#1A2060', '#28429C', '#3E74C6', '#74A8DC', '#B4D4E4', '#F0F4E8']),
    'mx_wallochre': pk.make_ramp(['#4A2848', '#8A4838', '#CA8430', '#EEB44E', '#FADA8C', '#FFF4D0']),
    'mx_clay': pk.make_ramp(['#34182A', '#6E3630', '#A86040', '#CE9062', '#ECC496', '#FFF0D2']),
    'mx_talavera': pk.make_ramp(['#0E1A5C', '#1C3C9C', '#3E6CC4', '#8CA6D4', '#DCD8D4', '#FFF8E6']),
    # ---- carried over from Italy's opener and through it from earlier series, colours unchanged
    'mx_haywood': pk.make_ramp(['#241C2E', '#483A46', '#766260', '#A28C7C', '#CEB89A', '#F6E4C0']),
    'mx_shingle': pk.make_ramp(['#1C2032', '#383E50', '#5E6672', '#8C9290', '#BEBCA8', '#F0E6C6']),
    'mx_plasterbrick': pk.make_ramp(['#3E1E40', '#74344A', '#AE4E44', '#D67A56', '#F2AE84', '#FEDFC0']),
    'mx_plastercream': pk.make_ramp(['#5A4A74', '#967E98', '#C8ACA6', '#E6D0B2', '#F8E8C8', '#FFF9EA']),
    'mx_cove': pk.make_ramp(['#0A3C62', '#0E6C8C', '#22A2AC', '#70CCBE', '#B8E4C8', '#F0F2D2']),
    'mx_basalt': pk.make_ramp(['#10121E', '#262A3C', '#444A5E', '#70727E', '#B09C94', '#F2D4B0']),
    'mx_tile': pk.make_ramp(['#3A1C34', '#6E3440', '#A65440', '#CE7C54', '#EAAA7E', '#FCDCB6']),
    'mx_window': pk.make_ramp(['#3A1C38', '#74383A', '#BE6C36', '#EEA648', '#FFD47E', '#FFF4D2']),
    'mx_lamp': pk.make_ramp(['#44243C', '#8C4838', '#D48436', '#F8BA54', '#FFE092', '#FFF9DE']),
    'mx_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
    'mx_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'mx_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'mx_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'mx_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'mx_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
})
# drawn in quarter steps
FINE = ('mx_dusk', 'mx_cove',)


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

# sky: steps by row; far: row of the V where the two slopes meet; left, right: rows of the skyline at the panel's edges; down: how many rows the near roof stands lower
PLAN = {
    True: dict(sky=[(0, 1.4), (6, 2.8), (13, 4.8), (20, 7.0), (27, 8.4)], mid=(35, 27), left=5, right=2, down=0),
    False: dict(sky=[(0, 0.6), (12, 1.3), (25, 2.6), (30, 4.6), (36, 7.4)], mid=(35, 39), left=22, right=19, down=2),
}


def at_pose(table, p):
    """The last entry of a {pose: value} table at or before pose p."""
    return table[max(q for q in table if q <= p)]


def stroke(T, a, b, name, step, r=.6):
    """A straight limb from a to b."""
    ax, ay = a
    dx, dy = b[0] - ax, b[1] - ay
    t = np.clip(((XX - ax) * dx + (YY - ay) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
    T.put(np.hypot(XX - ax - t * dx, YY - ay - t * dy) <= r, name, step)


# ---- the two slopes. Letters of the paints: r rose, o ochre, t turquoise, v violet, b brick red, c cream, u blue
PAINT = dict(r=('mx_wallpink', 4.2), o=('mx_wallochre', 3.9), t=('mx_cloth_teal', 4.0), v=('mx_jacaranda', 3.5), b=('mx_plasterbrick', 3.9), c=('mx_plastercream', 3.0), u=('mx_wallblue', 3.8))
# a slope seen along its length: rows of houses from the skyline down, each row from the ravine's far end to the panel's edge
ROWS = {
    'left': ['obtrcvo', 'vcrotbr', 'tovbrco', 'rvctobv', 'cbtrvoc', 'ovrcbtr'],
    'right': ['crvobtc', 'btoruvb', 'ovtcrob', 'rcbvtou', 'vorbcrt', 'tbcovrb'],
}
JIT = [0, -1.6, .8, -.6, 1.4, -1.2, .5, 1.1, -.9]


def slope(art, side):
    """The houses of one slope, back to front: first and last column, roof row, paint, nearness 0-1, height in the town 0 top to 1 foot, and a number of its own."""
    P = PLAN[art]
    mx, my = P['mid']
    edge = P[side]
    out = []
    for k, paints in enumerate(ROWS[side]):
        x = 1.0 + (k % 3) * .8
        for i, c in enumerate(paints):
            w = 3.0 + .85 * i + (.9, -.4, .3, 1.2, -.7)[(i * 2 + k * 3) % 5]
            s = min(1.0, (x + w / 2) / 33)
            top = my + (edge - my) * s ** .9 + k * (3.2 + 4.6 * s) + JIT[(i * 4 + k * 5 + (side == 'left')) % 9] * (.5 + s)
            a, b = (mx - x - w + 1, mx - x) if side == 'left' else (mx + x, mx + x + w - 1)
            out.append((round(a), round(b), round(top), c, s, k / 5, k * 10 + i))
            x += w
    return out


def house(T, x0, x1, top, paint, s, low, n, side):
    """One plain box house: a flat roof with a light edge, a front that darkens toward its foot, a shaded flank toward the ravine, now and then a water tank or a stair hut on the roof."""
    name, base = PAINT[paint]
    h = 14 + round(4 * s)
    late = max(0.0, 1 - low * 2.6)                                             # the last sun still lies on the upper rows
    v = base + 1.7 * late - .14 * (YY - top) - .9 * min(1, low * 4) - 1.2 * low + .35 * (vn(XX / 2.6, YY / 1.6, 1.0, 40 + n) - .5) + (1 - s) * .4
    if s > .4 and n % 3 == 1:                                                  # a tank or a hut, set to one side
        a = x0 + 1 if n % 2 else x1 - 3
        T.put(box(a, top - 2, a + 2, top - 1), *(('mx_haywood', 2.8 + 1.6 * late) if n % 2 else (name, base - 1.0 + late)))
        T.put(box(a, top - 2, a + 2, top - 2), *(('mx_haywood', 4.2 + 1.8 * late) if n % 2 else (name, base + .6 + late)))
    T.put(box(x0, top, x1, top + h), name, whole(v, 2))
    f = x1 if side == 'left' else x0
    if x1 - x0 > 3:
        T.put(box(f, top + 1, f, top + h), name, whole(base - 1.8 - low + .9 * late - .06 * (YY - top), 2))
    T.put(box(x0, top, x1, top), name, base + 1.3 - 1.3 * low + 1.8 * late)


# windows that light: (side, number of the house, which of its windows): (pose it lights, pose its shutters start to close), or None: it burns all evening. All others stay dark
LAMPS = {
    # the far slope, which she waters: first pot, second pot, and the one that comes on for no pot at all
    ('right', 51, 0): (1, 25), ('right', 31, 0): (2, 24), ('right', 41, 0): (3, 26), ('right', 10, 0): (4, 28), ('right', 21, 0): (10, 27), ('right', 11, 0): (10, 27), ('right', 22, 0): (11, 29), ('right', 2, 0): (13, 30),
    ('right', 14, 0): (19, 31),
    # lamps that burn all evening
    ('right', 12, 0): None, ('right', 24, 0): None, ('left', 12, 0): None, ('left', 15, 0): None, ('left', 4, 0): None,
    # her own slope, a few in their own time
    ('left', 11, 0): (6, 20), ('left', 25, 0): (22, 8), ('left', 0, 0): (15, 3), ('left', 53, 0): (29, 17),
}


def openings(T, own, art, side, h):
    """The windows of a house that no other house hides: column, row, columns, rows. Uneven heights; big houses have a second one."""
    x0, x1, top, _, s, _, n = h
    w, tall = (1, 2) if s < .22 else (2, 2) if s < .62 or n % 4 == 1 else (2, 3)
    if x1 - x0 < 3:
        w = 1
    if (side, n) == ('left', 43):                                              # a plain wall behind her face
        return []
    lo, hi = x0 + (x1 - x0 > 3 or side == 'left'), x1 - w + (x1 - x0 <= 3 and side == 'right')
    if x1 - x0 > 3 and side == 'left':
        hi -= 1
    if x1 - x0 > 3 and side == 'right':
        lo, hi = lo + 1, hi
    out = []
    for i in range(24):                                                        # a fixed order of places, unlike from house to house
        x, y = lo + (n * 7 + i * 5) % max(1, hi - lo + 1), top + 2 + (n * 5 + i * 3) % 10
        if any(abs(y - b) < c + 2 and abs(x - a) < w + 2 for a, b, _, c, _ in out) or any(b == y for _, b, _, _, _ in out):
            continue
        on = box(x - (x > x0), y - 1, x + w, y + tall - 1)
        full = (on & (XX >= 0) & (XX < N)).sum() == (w + 1 + (x > x0)) * (tall + 1)
        if full and (own[on] == n + 100 * (side == 'right')).all():
            out.append((x, y, w, tall, len(out)))
            if len(out) == (2 if x1 - x0 > 5 else 1):
                break
    return out


def lit(p, when):
    """How bright a window is, 0 to 1: it comes up over three poses and stays until its shutters close."""
    if when is None:
        return 1.0
    if when == 0:
        return 0.0
    on, off = when
    since = (p - on) % BEATS
    return min(1.0, (since + 1) / 3) if since < (off - on) % BEATS else 0.0


def shut(p, when):
    """How many columns of a window its shutters cover, from 0, while the light still burns behind them: they close over three poses."""
    if not when:
        return 0
    return max(0, 3 - (when[1] - p) % BEATS) if (p - when[0]) % BEATS < (when[1] - when[0]) % BEATS else 0


def window(T, x, y, w, h, p, when):
    """One window: dark glass, or a lamp behind it with a little glow on the wall round it."""
    on = box(x, y, x + w - 1, y + h - 1)
    a = lit(p, when) if when != 0 else 0.0
    if a:
        n = min(w, shut(p, when))
        T.lift(box(x - 1, y - 1, x + w, y + h) & ~on, 1.7 * a * (1 - .5 * n / w))
        T.put(on, 'mx_window', 1.0 + a * (6.4 + .8 * (YY == y)))
        T.put(on & (XX >= x + w - n), 'mx_haywood', 2.6)
    else:
        T.put(on, 'mx_dusk', .8 + .5 * (YY > y))


def ravine(T, art):
    """The bottom of the ravine: a narrow dark cleft that winds toward us between the lowest walls, its edges in steps like the walls."""
    mx, my = PLAN[art]['mid']
    far = (XX >= mx - 2) & (XX <= mx + 2) & (YY >= my + 1) & (T.step < 0)        # the last house, far up the ravine
    T.put(far, 'mx_plasterbrick', whole(3.6 - .12 * (YY - my), 2))
    T.put(far & (YY == my + 1), 'mx_plasterbrick', 6.4)
    T.put((YY >= my + 1) & (T.step < 0), 'mx_dusk', 1.0)
    lo = np.array([35, 34, 34, 33, 33, 33, 34, 36, 38, 38, 38])
    hi = np.array([36, 37, 39, 40, 41, 42, 44, 46, 47, 47, 47])
    i = np.clip((YY - my - 9) // 3, 0, len(lo) - 1).astype(int)
    on = (YY >= my + 9) & (XX >= lo[i]) & (XX <= hi[i])
    T.put(on, 'mx_dusk', whole(.5 + .6 * (vn(XX / 1.6, YY / 1.4, 1.0, 13) - .5), 4))
    T.put(on & (XX >= hi[i] - 1), 'mx_dusk', 1.25)
    way = np.array([35, 35, 36, 38, 38, 36, 36, 38, 41, 42, 41])[i]            # the lane, wider toward us
    T.put(on & (XX >= way) & (XX <= way + (YY - my - 9) // 7), 'mx_dusk', whole(2.6 - .03 * (YY - my), 4))
    for x, y in ((35, 11), (39, 17)):                                          # two street lamps on the lane that burn all evening
        T.lift(on & (np.hypot(XX - x, YY - my - y - 1) < 2.6), .9)
        T.put(box(x, my + y, x, my + y), 'mx_lamp', 8.0)
        T.put(box(x, my + y + 1, x, my + y + 1), 'mx_lamp', 3.0)


# ---- the funicular: a cut between the houses, one track that opens into two halfway, one car going up while the other comes down
TRACK = {True: ((33, 51), (7, 12)), False: ((37, 53), (4, 31))}
PHASE = {True: .70, False: .32}                                               # where the cars stand at pose 0, so that none passes behind her can


def rail(art, y, half):
    """The middle of the track at a row; half: -1 or 1, the side of the passing place."""
    (x0, y0), (x1, y1) = TRACK[art]
    t = np.clip((y0 - y) / (y0 - y1), 0, 1)
    return x0 + (x1 - x0) * t + half * 3.0 * np.clip((.20 - np.abs(t - .5)) / .06, 0, 1)


def track(T, art):
    (x0, y0), (x1, y1) = TRACK[art]
    on = (YY <= y0 + 3) & (YY >= y1)
    a, b = np.round(rail(art, YY, -1)), np.round(rail(art, YY, 1))
    for c in (a, b):
        T.put(on & (XX >= c - 2) & (XX <= c + 1), 'mx_shingle', 2.0)
        T.put(on & ((XX == c - 2) | (XX == c + 1)), 'mx_shingle', 4.4)
    T.put(box(x1 - 4, y1 - 5, x1 + 3, y1 + 1), 'mx_plastercream', 2.8)         # the upper station: a plain shed
    T.put(box(x1 - 4, y1 - 6, x1 + 3, y1 - 6), 'mx_plastercream', 5.4)
    T.put(box(x1 - 2, y1 - 3, x1 + 2, y1 + 1), 'mx_dusk', .8)


# two compartments, the upper one a step higher, as the slope wants it
CAR = ['WWWW..',
       'Ayyy..',
       'AyyyWW',
       'AAAAyy',
       '.kAAyy',
       '...kAA']


def car(T, art, u, half):
    (x0, y0), (x1, y1) = TRACK[art]
    y = round(y0 + 4 + (y1 + 1 - y0 - 4) * u)
    x = round(float(rail(art, y - 1, half)))
    B = Tones()
    B.sprite(CAR, x - 3, y + 1, dict(W=('mx_cloth_white', 7.4), y=('mx_window', 7.8), A=('mx_talavera', 3.4), k=('mx_basalt', .6)))
    for i, n in enumerate(B.names):
        T.put((B.name == i) & (B.step >= 0) & (YY >= y1 - 3), n, B.step)


def town(T, art, p):
    own = np.full((N, N), -1)
    houses = [(side, h) for side in ('left', 'right') for h in slope(art, side)]
    for side, h in houses:
        before = T.step.copy(), T.name.copy()
        house(T, *h, side)
        own[(T.step != before[0]) | (T.name != before[1]) | box(h[0], h[2], h[1], h[2] + 14)] = h[6] + 100 * (side == 'right')
    B = T.copy()
    ravine(T, art)
    track(T, art)
    own[(T.step != B.step) | (T.name != B.name)] = -1
    for side, h in houses:
        for x, y, w, tall, j in openings(T, own, art, side, h):
            window(T, x, y, w, tall, p, LAMPS.get((side, h[6], j), 0))
    car(T, art, (p / BEATS + PHASE[art]) % 1, 1)
    car(T, art, 1 - (p / BEATS + PHASE[art]) % 1, -1)


# ---- the near roof and the pots
def roof(T, d):
    on = XX <= 40
    T.put(on & (YY >= 53 + d), 'mx_jacaranda', whole(1.9 + .5 * (vn(XX / 3.0, YY / 1.5, 1.0, 17) - .5), 2))
    T.put(on & (YY == 52 + d), 'mx_plastercream', 4.4)                          # the low wall round it
    T.put(on & (YY == 53 + d), 'mx_plastercream', 1.6)
    T.put(on & (YY >= 58 + d), 'mx_tile', whole(3.2 + .8 * (vn(XX / 2.0, YY, 1.0, 16) - .5), 2))
    T.put(on & (YY == 58 + d), 'mx_tile', 1.6)
    T.put((XX == 40) & (YY >= 53 + d), 'mx_jacaranda', .6)


POT_X = (21, 28)


def pots(T, d):
    for x, plant in zip(POT_X, (GERANIUM, HERB)):
        T.sprite(['PPPPP', 'qpppr', '.ppr.'], x - 2, 61 + d, dict(P=('mx_clay', 7.0), p=('mx_clay', 5.0), q=('mx_clay', 6.0), r=('mx_clay', 3.4)))
        T.sprite(plant, x - 3, 58 + d, dict(g=('mx_willow', 4.0), G=('mx_willow', 5.4), d=('mx_willow', 2.4), f=('mx_wallpink', 5.2), F=('mx_wallpink', 7.0), m=('mx_marigold', 5.6), M=('mx_marigold', 7.0)))


GERANIUM = ['..fF...',
            '.ffFfF.',
            'gFf.ffG',
            '.gGgGg.',
            '..dgd..']
HERB = ['...M...',
        '.M.mM..',
        'mGMGgm.',
        '.gGgG..',
        '..dgd..']

# ---- the one who waters. t hair tie, c shirt, C lit shirt, k strap, d dungarees, D their shade, f their lit edge, o shoe
HEAD = ['.hh......',
        'hhhhhhh..',
        'hhthHHhh.',
        '..hhhhss.',
        '..hhhsss.',
        '..hhsses.',
        '..hhssssn',
        '...hsmms.',
        '....ssss.']
BODY = ['...cccC..',
        '..cckcCk.',
        '.ccckddk.',
        '.cccdddf.',
        '.cccdddf.',
        '..ccdddf.',
        '..Ddddff.',
        '..Ddddff.',
        '..Dddddf.',
        '..Dddddf.',
        '..Dddddf.',
        '..DDddff.',
        '..DD.ddf.',
        '..DD.ddf.',
        '..DD.ddf.',
        '..DD.ddf.',
        '..oo.ooo.']


STEP = ['.DDDddff.', '.DD..ddf.', 'DDD...ddf', 'DD....ddf', 'oo....ooo']


def ink(skin, hair):
    """The letters of a head: h hair, H lit hair, s skin, n nose, m mouth, e eye."""
    return dict(h=('mx_hair', hair), H=('mx_hair', hair + 1.2), s=('mx_skin', skin), n=('mx_skin', skin + .7), m=('mx_skin', skin - 1.0), e=('mx_hair', 0))


SHE = dict(ink(4.0, .5), t=('mx_wallpink', 5.4))
WEAR = dict(c=('mx_cloth_white', 5.4), C=('mx_cloth_white', 7.0), k=('mx_paint_yellow', 3.0), d=('mx_paint_yellow', 4.4), D=('mx_paint_yellow', 2.8), f=('mx_paint_yellow', 5.8), o=('mx_denim', 2.0))
# the can and where the hand sits on it: column and row in the sprite
CAN = {
    'level': (['..hhhh......',
               '.h....h...RR',
               '.TTTTTT..tR.',
               '.Tttttt.tt..',
               '.Tttttttt...',
               '.ttttttd....',
               '.dddddd.....'], 3, 0),
    'tip': (['....TT......',
             '..hTttT.....',
             '.h.TtttT....',
             '.h.TttttT...',
             '..httttttd..',
             '....ttttdtt.',
             '.....dd...tR',
             '..........RR'], 1, 2),
}
METAL = dict(h=('mx_wallblue', 6.4), T=('mx_wallblue', 7.4), t=('mx_wallblue', 4.8), d=('mx_wallblue', 3.0), R=('mx_wallblue', 8.6))


def elbow(a, b, bone, side=1):
    """The elbow of an arm of two equal bones between shoulder and hand; side 1 bends it below the line of a reach to the right."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    far = max(np.hypot(dx, dy), .1)
    out = side * np.sqrt(max(bone ** 2 - far ** 2 / 4, 0)) / far
    return (a[0] + b[0]) / 2 - dy * out, (a[1] + b[1]) / 2 + dx * out


def gardener(T, x, foot, act, sink, walks):
    """She stands or takes a step; the can hangs, tips, or is held up to be looked at. Returns where the water leaves the rose."""
    # the far arm hangs: in front of her while she stands at the first pot, else behind her back; it ends at mid-thigh
    front = x == 0 and act == 'tip'
    a, e, b = ((x + 6, foot - 14), (x + 9.5, foot - 10.4), (x + 9.5, foot - 5.4)) if front else ((x + 3, foot - 14), (x - .5, foot - 10.4), (x - .5, foot - 5.4))
    stroke(T, a, e, 'mx_cloth_white', 4.0, .8)
    stroke(T, e, b, 'mx_cloth_white', 4.0, .8)
    hx = x + (9 if front else -1)
    T.put(box(hx, foot - 5, hx + 1, foot - 4) | box(hx + 2, foot - 5, hx + 2, foot - 5), 'mx_skin', 4.0)
    T.sprite(BODY[:-5] + STEP if walks else BODY, x, foot, WEAR)
    if sink < 0:
        T.put(box(x + 4, foot - len(BODY), x + 6, foot - len(BODY)), 'mx_skin', 3.6)
    T.sprite(HEAD, x + max(0, sink), foot - len(BODY) + sink, SHE)
    a = x + 3, foot - 14
    can, i, j = CAN['level' if act == 'peer' else 'tip' if act == 'throw' else act]
    hx, hy = {'level': (x + 9, foot - 11), 'tip': (x + 10, foot - 13), 'peer': (x + 12, foot - 16), 'throw': (x + 10, foot - 16)}[act]
    T.sprite(can, hx - i, hy - j + len(can) - 1, METAL)
    e = elbow(a, (hx, hy), 5)                                                  # upper arm 5 px, forearm with hand 5 px, in every pose
    for (p, q), step in (((a, e), 6.6), ((e, (hx - 1, hy)), 7.6)):
        stroke(T, (p[0], p[1] + 1), (q[0], q[1] + 1), 'mx_cloth_white', 4.2, .8)
        stroke(T, p, q, 'mx_cloth_white', step, .8)
    T.put(box(hx, hy - 1, hx + 1, hy + 1) | box(hx - 1, hy - 1, hx - 1, hy - 1), 'mx_skin', 4.8)
    return hx - i + 11, hy - j + 8


def thread(T, x, y, foot, p):
    """The water: a thin thread from the rose that bends outward and breaks into drops on its way down."""
    for i, row in enumerate(range(y, foot + 1)):
        if i < 5 or (i + p % 2) % 3:
            T.dot(x + (i > 1) + (i > 5), row, 'mx_wallblue', 8.6 if i < 5 else 7.6)


# ---- the neighbour across the ravine, behind the low wall of the roof opposite. r shirt, R lit shirt, D its shade
NHEAD = ['.hhhh..',
         'hhHHhh.',
         'hhhsss.',
         'hhsses.',
         'hhssssn',
         '.hsmms.',
         '..ssss.']
NBODY = ['.rrRR..',
         'DrrrRR.',
         'DrrrrR.',
         'DrrrrR.',
         'DrrrrR.']
HE = dict(ink(5.0, 1.2), r=('mx_cove', 6.0), R=('mx_cove', 7.2), D=('mx_cove', 4.4))
NEXT = (26, 13)
# what the neighbour does, by pose
DOES = {0: 'cheer', 3: 'idle', 11: 'reach', 15: 'idle', 18: 'hold', 21: 'point', 26: 'cheer'}


def small_pot(T, x, y, bloom):
    """A small pot, its foot on row y: one thin green stem, or a flower."""
    T.sprite(['PPP', 'ppr'], x - 1, y, dict(P=('mx_clay', 7.0), p=('mx_clay', 5.0), r=('mx_clay', 3.4)))
    T.sprite(['fF', 'gf', 'g.'] if bloom else ['g.', 'g.'], x, y - 2, dict(g=('mx_willow', 5.0), f=('mx_marigold', 5.4), F=('mx_marigold', 7.0)))


def neighbour(T, d, p):
    act = at_pose(DOES, p)
    # the room on the roof, with the window it is all about
    T.put(box(55, 35 + d, 63, 49 + d), 'mx_wallblue', whole(2.8 - .08 * (YY - 36 - d), 2))
    T.put(box(55, 34 + d, 63, 34 + d), 'mx_wallblue', 5.4)
    T.put(box(55, 35 + d, 55, 49 + d), 'mx_wallblue', 1.4)
    window(T, 58, 39 + d, 3, 4, p, NEXT)
    left = act != 'reach'
    # a calm wall in shade behind him, so that face and pot stand clear
    T.put(box(41, 32 + d, 54, 47 + d), 'mx_jacaranda', whole(1.7 - .05 * (YY - 32 - d), 2))
    T.put(box(41, 31 + d, 54, 31 + d), 'mx_jacaranda', 4.0)
    window(T, 45, 33 + d, 2, 2, p, (11, 30))
    x, y = 47, 47 + d
    T.sprite(NBODY, x, y, HE, left)
    T.sprite(NHEAD, x, y - 5, HE, left)
    # both arms, 4 px from shoulder to elbow and 4 px on to the hand in every pose; an arm at rest drops behind the wall
    right = {'reach': (57, 41), 'point': (57, 42)}.get(act)
    left = {'hold': (45, 45), 'cheer': (44, 42)}.get(act, (47, 46))
    pot = {'hold': (44, 43), 'cheer': (43, 40)}.get(act, (45, 45))
    small_pot(T, pot[0], pot[1] + d, act == 'cheer' or act == 'idle' and p < 11)
    if not right:
        stroke(T, (52, 43 + d), (54, 46 + d), 'mx_cove', 4.4)
    for a, hand, side, step in ((51, right, 1, 7.2), (49, left, -1, 7.6)):
        if hand:
            a, b = (a, 43 + d), (hand[0], hand[1] + d)
            e = elbow(a, b, 4, side)
            stroke(T, a, e, 'mx_cove', step)
            stroke(T, e, b, 'mx_cove', step)
            T.put(box(b[0], b[1] - 1, b[0] + 1, b[1]), 'mx_skin', 5.4)
    # the low wall and the front under it
    T.put(box(45, 47 + d, 63, 63), 'mx_plasterbrick', whole(3.4 - .10 * (YY - 47 - d) + .5 * (vn(XX / 3.0, YY / 1.5, 1.0, 18) - .5), 2))
    T.put(box(45, 47 + d, 63, 47 + d), 'mx_plasterbrick', 6.0)
    T.put(box(45, 48 + d, 45, 63), 'mx_plasterbrick', 1.6)
    window(T, 48, 51 + d, 2, 3, p, (1, 28))
    # washing on a line along the front
    line = (56 + d + np.round(1.4 * np.sin(np.pi * np.clip((XX - 46) / 20.0, 0, 1)))).astype(int)
    T.put((XX > 45) & (YY == line), 'mx_haywood', 5.0)
    for a, w, h, name, step in ((48, 3, 3, 'mx_cloth_white', 4.6), (52, 4, 5, 'mx_wallpink', 3.4), (57, 2, 3, 'mx_wallochre', 4.6), (60, 4, 4, 'mx_cloth_teal', 3.6)):
        T.put((XX >= a) & (XX < a + w) & (YY > line) & (YY <= line + h), name, whole(step - .25 * (YY - line) + .8 * (XX == a), 2))


# ---- the tale of the one who waters: column, what the can does, head: rows it sinks
TALE = {0: (0, 'tip', 0), 6: (0, 'level', 0), 7: (3, 'level', 0), 8: (6, 'level', 0), 9: (7, 'tip', 0), 14: (7, 'level', 0), 15: (7, 'level', -1), 16: (9, 'level', 0), 17: (11, 'level', 0), 18: (11, 'tip', 0), 21: (11, 'peer', 0),
        23: (11, 'peer', 1), 25: (11, 'throw', 0), 28: (9, 'level', 0), 29: (6, 'level', 0), 30: (4, 'level', 0), 31: (2, 'level', 0)}
WALKS = (7, 8, 16, 28, 30)                                                     # poses with a leg out


def scene(p, art):
    p %= BEATS
    im = np.zeros((N, N, 3))
    im[:] = colours('mx_dusk', whole(sky_steps(PLAN[art]['sky'], YY), 4))
    T = Tones()
    town(T, art, p)
    d = PLAN[art]['down']
    neighbour(T, d, p)
    roof(T, d)
    pots(T, d)
    x, act, sink = at_pose(TALE, p)
    u, v = gardener(T, x, 61 + d, act, sink, p in WALKS)
    if act in ('tip', 'throw'):
        thread(T, u, v, 54 + d if x < 10 else 60 + d, p)
        if x >= 10:
            T.put(box(u, 61 + d, u + 4, 61 + d), 'mx_wallblue', 4.6)       # no pot there: a puddle
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'hill of colours')


if __name__ == '__main__':
    skies = {'dusk': [(y, pk.shade('mx_dusk', s)) for y, s in PLAN[False]['sky'] if y < 26]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
