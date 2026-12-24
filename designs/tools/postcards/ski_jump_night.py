"""ski-jump-night: a ski jumper hangs over a floodlit hill, waves back at the crowd and wobbles; Wisconsin, for 26 January 2028, on a 64x64 LED panel.

The picture. A January night in the coulees near Westby. The jumper lies in the air, seen from the side and a little below: body flat over the skis, arms back, head up, the skis open in a V with the far one partly behind the near one. Below, the landing hill falls away from the left border to the flat, white in the floodlight, with twigs of spruce along both edges, the dents of old landings and thin blue lines across it.
On the flat a small crowd stands round three little fires. Behind them wooded spurs with open snow, a red barn, a few farm lamps, one floodlight on its pole.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The crowd throws its mittens up. The jumper peeks down, grins and cannot help waving back. One arm out of place is enough: the skis tip, both arms fly out, the eyes go wide, and far below all the mittens go to the cheeks. The jumper snaps the arms back, shuts the eyes and lies flat again.
The mittens go up once more, the eyes open, and the grin comes back.

How the loop closes. The cheer for the save is the same cheer that tempts the jumper to wave: the end is the cause of the beginning. The jumper never lands and nobody falls. The hill slides past below; its lines, twigs and pools of light stand at even distances and pass by a whole number of them in a loop, slow at the foot and faster close by. The valley and the crowd are far enough off to stay where they are.

The face. The ridge lies nine rows lower, the jumper is drawn at 0.86 of the size and the hill is flatter, so the helmet stays below the clock box; clock and date stand on plain night sky with the light text pair, and nothing changes at x 10-54 above row 28. The tale is the same in both versions.

Facts, from written sources (the Snowflake Ski Club and its page at USA Ski Jumping, the encyclopedia article on the Snowflake Ski Jump, a travel article on the Westby meet, the equipment rules for ski jumping). The hill stands in Timber Coulee north of Westby; a meet has been held there each winter since 1961. Spectators stand on the flat floor of the coulee round bonfires. Jumping skis are at most about 145 percent of the jumper's height, and in the air they are held in a V.

Sizes. About 17 px to the metre at the jumper in the art and 15 on the face: skis 41 px (2.4 m), helmet and all from heel to crown 37 px. The people by the near fire are 9 px, those by the middle one 7, the farthest 5.

Where it departs from them. A real flight lasts a few seconds and a jumper keeps both hands still. The crowd is larger than it would be from up there, the hill shorter, and the helmet and head are larger than life. The scaffold the jumper came from is outside the picture. Suits, helmets and skis carry no numbers, letters or marks.

Set here for the series: the light text pair on `wi_floodnight` on a built face; `hill_at` and `on_hill` (a slope seen aslant whose marks slide in perspective), `outrun`, `marks`, `valley`, `crowd`, `fires`, `glow`, `ski`, `jumper` and its helmeted `head`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'ski-jump-night'
FRAMES, SPEED = 48, 200
META = {"title": "The Big Hill", "category": "creative",
        "description": "A ski jumper hangs over a floodlit hill in the snowy coulees near Westby, Wisconsin, on a January night. Far below, the crowd round the bonfires throws its mittens up, the jumper cannot help waving back, and the skis wobble. "
                       "#skijumping #wisconsin #pixelart"}
# the series' text pair for dusk, floodlit nights and lamplight: clock, date
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- from the opener of the series, unchanged
    'wi_whiteice': pk.make_ramp(['#3C4E86', '#6088B4', '#94BAD6', '#C6DCEA', '#E8EEF0', '#FFFBF0']),
    'wi_sailcloth': pk.make_ramp(['#46588E', '#7E94BE', '#B4C6DC', '#E2E6E6', '#F8F2E2', '#FFFEF6']),
    'wi_barnred': pk.make_ramp(['#2C0E24', '#641A2C', '#A82A30', '#D84C40', '#F28E74', '#FCD2BC']),
    'wi_floodnight': pk.make_ramp(['#060C22', '#101E46', '#203C74', '#4C74A8', '#9EC0DC', '#F2F6F2']),
    'wi_lampamber': pk.make_ramp(['#241026', '#5A2A2A', '#A05A2A', '#DC9438', '#FACA74', '#FFF4CC']),
    'wi_ember': pk.make_ramp(['#1C0C18', '#5A1A1C', '#B03A1C', '#EE7A24', '#FEC058', '#FFF4C4']),
    'wi_iron': pk.make_ramp(['#1C1626', '#3C2A34', '#6A4238', '#9E6444', '#D09468', '#F6D2A2']),
    'wi_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'wi_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
    'wi_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'wi_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'wi_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'wi_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'wi_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'wi_drift': pk.make_ramp(['#4A5C90', '#7288B4', '#A2B4D0', '#CED6E0', '#F0EAE0', '#FFF9EA']),
    'wi_spruce': pk.make_ramp(['#08121E', '#10262E', '#1E3E42', '#3E6264', '#809CA6', '#DAE4EA']),
    'wi_hemlock': pk.make_ramp(['#0A1A28', '#14302E', '#26503E', '#4A7654', '#86A47C', '#D6E0BE']),
    'wi_nightsnow': pk.make_ramp(['#101A3C', '#20305A', '#384E7C', '#5C76A0', '#92A6C2', '#D4DCE4']),
    'wi_parka': pk.make_ramp(['#3A0C2A', '#7A142C', '#C0242C', '#E8443A', '#FA8464', '#FFD0B0']),
})
# drawn in quarter steps
FINE = ('wi_whiteice', 'wi_floodnight', 'wi_lampamber', 'wi_drift', 'wi_nightsnow')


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


def pvn(x, y, period, seed=0):
    """Smooth value noise that repeats every `period` cells in x, so that what drifts by whole periods closes its loop."""
    x0, y0 = np.floor(x), np.floor(y)
    tx, ty = x - x0, y - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    a, b = _hash(x0 % period, y0, seed), _hash((x0 + 1) % period, y0, seed)
    c, d = _hash(x0 % period, y0 + 1, seed), _hash((x0 + 1) % period, y0 + 1, seed)
    return (a + (b - a) * tx) * (1 - ty) + (c + (d - c) * tx) * ty


# ---- the plan of each version
# at: column and row of the near boot's toe; s: the jumper's size against the art's; foot: where the hill runs out; far, near: the hill's far and near edge at the left border of the picture;
# bump: how much it bulges; flat: the row where the flat below begins; ridge: the row of the valley's far ridge; sky: steps by row; shadow: the middle of the jumper's shadow; lamp: the floodlight
PLAN = {
    True: dict(at=(14.0, 29.0), s=1.0, foot=(37.0, 56.5), far=(-6.0, 41.0), near=(14.0, 69.0), bump=3.5, flat=50, ridge=23.0, sky=[(0, .8), (10, 1.6), (16, 2.6), (23, 4.2)], shadow=(20, 49), lamp=(62, 33)),
    False: dict(at=(14.5, 46.5), s=.86, foot=(37.0, 59.0), far=(-6.0, 50.0), near=(14.0, 71.0), bump=2.5, flat=52, ridge=32.0, sky=[(0, .8), (12, 1.6), (25, 3.0), (32, 4.4)], shadow=(19, 56), lamp=(62, 41)),
}


def at_pose(table, p):
    return table[max(q for q in table if q <= p)]


def thick(a, b, ra, rb):
    """A straight limb between two (column, row) points, with a radius at each end."""
    ax, ay = a
    dx, dy = b[0] - ax, b[1] - ay
    t = np.clip(((XX - ax) * dx + (YY - ay) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
    return np.hypot(XX - ax - t * dx, YY - ay - t * dy) <= ra + (rb - ra) * t


def stroke(T, a, b, name, step):
    """A line one pixel thick."""
    n = int(max(abs(b[0] - a[0]), abs(b[1] - a[1]))) + 1
    for i in range(n + 1):
        T.dot(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n, name, step)


# ---- night sky, ridge and valley
STARS = [(4, 5, 5.6), (13, 2, 6.4), (31, 3, 5.4), (58, 6, 6.6), (61, 17, 5.2), (50, 2, 5.0), (3, 19, 5.4), (24, 9, 5.0)]
FARMS = [(52, 9), (57, 12), (61, 6)]                                            # far lamps: column, rows below the ridge


def valley(T, art):
    P = PLAN[art]
    R = P['ridge']
    T.put(np.ones((N, N), bool), 'wi_floodnight', whole(sky_steps(P['sky'], YY), 4))
    for x, y, v in STARS:
        if art or not (10 <= x <= 54):
            T.dot(x, y, 'wi_floodnight', v)
    # three spurs of the coulee, one before the other: open snow with a lit crest, and woods in the hollows and down the sides
    for drop, high, wide, seed, snow, wood in ((0, 3.4, 15.0, 5, 3.2, 2.4), (6, 3.6, 16.0, 12, 3.6, 1.8), (15, 3.0, 14.0, 19, 4.0, 1.3)):
        top = R + drop + high * 2 * (vn(XX / wide, 0 * XX, 1.0, seed) - .5)
        d = YY - np.round(top)
        T.put(d >= 0, 'wi_nightsnow', whole(snow + .9 * (d == 0) - .05 * d, 2))
        lean = XX + (1.1 if seed != 12 else -1.1) * d
        rag = 1.4 * (vn(XX / 1.3, 0 * XX, 1.0, seed + 1) - .5)
        w = vn(lean / 8.0, (d + rag) / 9.0, 1.0, seed + 2) + .05 * np.clip(d, 0, 6) - .25 * (d < 1)
        T.put((d >= 0) & (w > .52), 'wi_spruce', whole(wood + .8 * vn(XX / 1.4, YY / 1.6, 1.0, seed + 3), 2))
    # a farm between the hills: a red barn with snow on its roof
    x, y = 46 if art else 44, int(R) + 15
    T.put(box(x, y, x + 3, y + 1), 'wi_barnred', 3.0)
    T.put(box(x - 1, y - 1, x + 4, y - 1), 'wi_nightsnow', 6.4)
    T.put(box(x, y - 2, x + 3, y - 2), 'wi_nightsnow', 6.4)
    T.dot(x + 1, y + 1, 'wi_lampamber', 7.6)
    for x, d in FARMS:
        T.dot(x, R + d, 'wi_lampamber', 7.6)


# ---- the hill
def hill_at(art):
    """For every pixel: how near it is (0 at the foot, 1 at the left border) and where it lies across the hill (0 far edge, 1 near edge)."""
    P = PLAN[art]
    F, a, b = (np.array(P[k], float) for k in ('foot', 'far', 'near'))
    e, d = a - F, b - a
    u = np.zeros((N, N))
    det = e[0] * d[1] - e[1] * d[0]
    for _ in range(8):
        x, y = XX - F[0], YY - F[1] + P['bump'] * np.clip(4 * u * (1 - u), 0, 1)
        u = (x * d[1] - y * d[0]) / det
        ut = (e[0] * y - e[1] * x) / det
        u = np.clip(u, 0, 3)
    return u, ut / np.maximum(u, 1e-6)


def on_hill(art, u, t):
    P = PLAN[art]
    F, a, b = (np.array(P[k], float) for k in ('foot', 'far', 'near'))
    x, y = F + u * (a - F) + u * t * (b - a)
    return x, y - P['bump'] * np.clip(4 * u * (1 - u), 0, 1)


STEP = 2.0                                                                    # the lines across the hill stand one apart along it, and two pass a loop


def outrun(T, art):
    """The flat below the hill where the crowd stands, lit by the floodlight."""
    P = PLAN[art]
    top = P['flat'] + 1.2 * (vn(XX / 9.0, 0 * XX, 1.0, 41) - .5)
    v = 5.0 + .08 * (YY - P['flat']) - .03 * np.abs(XX - 46) + .6 * (vn(XX / 9.0, YY / 2.4, 1.0, 42) - .5)
    v = v + 3.2 * np.clip(1 - np.hypot((XX - P['foot'][0]) / 17.0, (YY - P['foot'][1]) / 7.0), 0, 1)
    T.put(YY >= np.round(top), 'wi_nightsnow', whole(v, 2))
    T.flat = v
    x, y = P['lamp']
    T.put(box(x, y, x, P['flat'] + 1), 'wi_steel', 3.6)
    T.put(box(x - 1, y - 1, x, y), 'wi_sailcloth', 9.0)
    T.dot(x + 1, y, 'wi_steel', 3.6)


def hill(T, art, p):
    u, t = hill_at(art)
    z = 1 / np.maximum(u, .02) + p / BEATS * STEP
    on = (u > .03) & (t >= 0) & (t <= 1)
    pool = .5 + .5 * np.cos(2 * np.pi * z)
    v = 6.0 + .9 * (pool - .5) - 1.6 * np.clip(t - .45, 0, 1) + np.clip(3 * u, 0, 1) * .8 * (pvn(z * 6, t * 5, 6, 51) - .5)
    T.put(on, 'wi_drift', whole(v, 4))
    line = np.abs(z - np.round(z)) * u * 22 < .55
    T.lift(on & line & (u > .2), -1.0)
    below = (u > .03) & (t > 1)
    T.put(below & (XX < 38), 'wi_nightsnow', whole(np.clip(T.flat - 5.5 * np.clip(u - .04, 0, 1), 3.4, 10) + .5 * (pvn(z * 4, t * 4, 4, 53) - .5), 2))
    T.put(on & ~shifted(on, 0, 1), 'wi_drift', 7.6)
    for g in (.42, .54):                                                        # two old landing tracks
        T.lift(on & (np.abs(t - g) * u * 34 < .6) & (u > .12), -.9)
    return on


def jumper_shadow(T, art, p, on):
    x, y = PLAN[art]['shadow']
    q = np.hypot((XX - x) / 11.0, (YY - y - .32 * (XX - x)) / 1.7)
    T.lift(on & (q < 1), -1.3)


def marks(T, art, p):
    """Twigs of spruce stuck into both edges, and young spruces outside them, bigger as they come."""
    for i in range(-1, 24):
        z = .55 + i / 4 - p / BEATS * STEP
        if z < .55:
            continue
        for t in (.0, 1.0):
            x, y = on_hill(art, 1 / z, t)
            h = 4.0 / z
            if h > .8:
                x, y = round(x), round(y)
                n = int(min(4, max(1, round(h))))
                T.put(box(x, y - n + 1, x, y), 'wi_spruce', 2.2)
                if n > 2:
                    T.dot(x + 1, y - n + 2, 'wi_spruce', 3.0)


# ---- fires and people
# the fires: column, foot row, size, where in its flicker each begins
FIRES = [(39.4, 56.0, .7, .1), (55.4, 62.0, .95, .45), (55.4, 51.4, .45, .8)]


def fires(T, art, p):
    for x, y, s, ph in FIRES:
        y += 0 if art else 1 + (s < .5)
        T.put(thick((x - 2.6 * s, y), (x + 2.4 * s, y - .6), .55, .5), 'wi_ember', 2.0)
        for k, (dx, h, w) in enumerate(((-1.3, 3.2, 1.0), (.4, 5.4, 1.4), (1.7, 2.8, .8))):
            a = 2 * np.pi * (p / BEATS * (2 + k % 2) + ph + k * .37)
            hh = h * s * (1 + .13 * np.sin(a))
            up = np.clip((y - YY) / hh, -1, 2)
            wide = w * s * np.clip(1.1 - up, 0, 2) ** .8
            q = np.abs(XX - x - dx * s - .5 * np.sin(a) * np.clip(up, 0, 1)) / np.maximum(wide, .01)
            fl = (up > 0) & (up < 1.05) & (q < 1)
            T.put(fl, 'wi_ember', np.select([(q < .5) & (up < .45), (q < .75) & (up < .7)], [8.8, 7.4], 5.4))


def glow(im, art, p):
    """Firelight on the snow: warm where the flat is near a fire."""
    snow = im.sum(-1) > 200
    for x, y, s, _ in FIRES:
        y += 0 if art else 1 + (s < .5)
        w = np.clip(1 - np.hypot((XX - x) / (9.5 * s), (YY - y) / (4.2 * s)), 0, 1) ** 1.2 * .8
        w = np.round(w * 6) / 6 * snow * (YY > PLAN[art]['flat'])
        im[:] = im * (1 - w[..., None]) + np.array([250, 176, 92.]) * w[..., None]


COATS = {'t': ('wi_cloth_teal', 4.6), 'r': ('wi_parka', 4.6), 'y': ('wi_paint_yellow', 5.0), 'p': ('wi_cloth_plum', 5.4), 'g': ('wi_hemlock', 5.4), 'b': ('wi_whiteice', 1.4)}
# the crowd: column of the left foot, foot row, coat, hat, skin step, size (0 far off, 1 by the middle fire, 2 near), how late it moves
CROWD = [(51, 51, 'r', 'b', 6, 0, 1), (58, 51, 'y', 'p', 6, 0, 2), (35, 56, 't', 'y', 3, 1, 1), (43, 56, 'p', 'r', 6, 1, 2), (48, 63, 'g', 'p', 3, 2, 0), (60, 63, 'r', 't', 6, 2, 1)]


def crowd(T, art, p):
    """Small people in coats round the fires, seen from the front: hat, face, coat, legs, and arms that tell what they feel."""
    for x, y, c, h, sk, size, late in sorted(CROWD, key=lambda q: q[1]):
        y += 0 if art else (2, 1, 0)[size]
        q = (p - late) % BEATS
        how = at_pose(HANDS, q)
        w, legs, coat = ((1, 1, 2), (1, 1, 3), (2, 2, 3))[size]
        for e in (x, x + w):
            T.put(box(e, y - legs + 1, e, y), 'wi_denim', 2.2)
        T.put(box(x, y - legs - coat + 1, x + w, y - legs), *COATS[c])
        sh = y - legs - coat + 1                                                 # the shoulders' row
        T.put(box(x, sh - 1 - (size == 2), x + w, sh - 1), 'wi_skin', sk)
        T.put(box(x, sh - 2 - (size == 2) - (size > 0), x + w, sh - 2 - (size == 2)), *COATS[h])
        if size == 2:
            T.dot(x + 1, sh - 4, COATS[h][0], COATS[h][1] + 1.4)
        for side, e in ((-1, x - 1), (1, x + w + 1)):
            if how == 'up':
                low = (q // 3 + (side > 0)) % 2 if size else 0                       # mittens go up and down in turn
                T.dot(e, sh, *COATS[c])
                T.dot(e + side * low * (size == 2), sh - 1, *COATS[c])
                if low or not size:
                    T.dot(e + side * (size > 0), sh - 2, 'wi_paint_cream', 7.0)
                else:
                    T.dot(e, sh - 2, *COATS[c])
                    T.dot(e, sh - 3, 'wi_paint_cream', 7.0)
            elif how == 'cheek':
                T.dot(e, sh, *COATS[c])
                T.dot(e, sh - 1, 'wi_paint_cream', 7.0)
            else:
                T.dot(e, sh, *COATS[c])
                T.dot(e, sh + 1, *COATS[c])
                if size == 2:
                    T.dot(e, sh + 2, 'wi_paint_cream', 7.0)


# ---- the jumper
INK = dict(w=('wi_cloth_plum', 6.6), W=('wi_cloth_plum', 8.0), v=('wi_cloth_plum', 5.0), p=('wi_cloth_plum', 3.0), q=('wi_cloth_plum', 1.8), g=('wi_iron', 2.0), L=('wi_cloth_teal', 6.4), l=('wi_cloth_teal', 7.8), e=('wi_iron', .4),
           s=('wi_skin', 4.4), S=('wi_skin', 5.2), n=('wi_skin', 5.8), d=('wi_skin', 3.4), m=('wi_skin', 2.6), c=('wi_skin', 1.6))
HEAD = ['..vwwwww...',
        '.vwwWWWWw..',
        '.vwwwWWWww.',
        '.vwwwwwwww.',
        '.ppppppppp.',
        '.qppgllLLg.',
        '.qqpgLLLLg.',
        '..qpssSSSn.',
        '...pssSSS..',
        '....sssS...']


def head(T, x, y, look, mouth):
    x, y = int(round(x)), int(round(y))
    T.sprite(HEAD, x, y + len(HEAD) - 1, INK)
    ey = {'ahead': (7, 5), 'down': (7, 6), 'wide': (6, 5), 'shut': None}[look]
    if ey:
        T.dot(x + ey[0], y + ey[1], *INK['e'])
    else:
        T.put(box(x + 6, y + 6, x + 7, y + 6), *INK['c'])
    if mouth == 'smile':
        T.dot(x + 8, y + 8, *INK['m'])
    elif mouth == 'grin':
        T.dot(x + 8, y + 8, *INK['m'])
        T.dot(x + 7, y + 8, *INK['d'])
    elif mouth == 'oh':
        T.put(box(x + 8, y + 8, x + 8, y + 8), *INK['m'])
        T.dot(x + 7, y + 9, *INK['m'])
    else:
        T.dot(x + 8, y + 8, *INK['d'])


def turn(v, deg):
    a = np.radians(deg)
    return np.array([v[0] * np.cos(a) + v[1] * np.sin(a), -v[0] * np.sin(a) + v[1] * np.cos(a)])


def limb(T, a, b, name, step, ra, rb):
    on = thick(a, b, ra, rb)
    T.put(on, name, step)
    T.lift(on & ~shifted(on, 0, 1), 1.0)
    T.lift(on & ~shifted(on, 0, -1), -1.2)
    return on


def ski(T, boot, deg, s, name, step, wide):
    """A ski seen from a little below: a long blade, its tip bent up."""
    a, b = boot + turn((-13 * s, 0), deg), boot + turn((25 * s, 0), deg)
    c = b + turn((3 * s, 0), deg + 28)
    for k in range(wide):
        o = np.array([0, k])
        stroke(T, a + o, b + o, name, step - 1.8 * k)
        stroke(T, b + o, c + o, name, step - 1.8 * k)


def glove(T, h, step=5.6):
    T.put(box(round(h[0]) - 1, round(h[1]) - 1, round(h[0]) + 1, round(h[1])), 'wi_paint_yellow', step)


def jumper(T, art, p):
    """The jumper from the side and a little below: J(f, o) is a point f along the body from the heels and o above it. Far arm, ski and leg first."""
    P = PLAN[art]
    s = P['s']
    k = dict(lean=0, near=0, far=0, dy=0, skis=0, arm='back', other='back', look='ahead', mouth='smile')
    for name, table in ACT.items():
        k[name] = at_pose(table, p)
    toe = np.array(P['at']) + (0, k['dy'])
    under = np.array((0, k['skis'] - k['dy']))
    lean = (23 if art else 20.5) + k['lean']
    boot2 = toe + np.array((2.5, -2.0)) * s
    J = lambda f, o=0: toe + np.array((-1.5, -3.2)) * s + turn((f * s, -o * s), lean)
    knee, hip, sh = J(8), J(13.5, .8), J(24, 0)
    knee2 = knee + (1.5, -1.0)
    # far side first: arm, ski, leg
    far = {'back': [J(18, 0), J(11, .5)], 'front': [J(28, -7), J(35, -8)], 'low': [J(27, -8), J(32, -12)]}[k['other']]
    limb(T, sh, far[0], 'wi_parka', 2.4, 1.4 * s, 1.2 * s)
    limb(T, far[0], far[1], 'wi_parka', 2.4, 1.2 * s, 1.0 * s)
    glove(T, far[1], 3.6)
    ski(T, boot2 + under, (15.5 if art else 12) + k['far'], s, 'wi_cloth_teal', 5.0, 2)
    limb(T, boot2 + np.array((-1.5, -2.4)) * s, knee2, 'wi_parka', 2.0, 1.4 * s, 1.7 * s)
    # near ski, boot, legs, back
    ski(T, toe + under, (6 if art else 5) + k['near'], s, 'wi_cloth_teal', 7.2, 2)
    T.put(thick(toe + np.array((0, -1.2)) * s, toe + np.array((-2.6, -3.4)) * s, 1.3 * s, 1.5 * s), 'wi_steel', 6.0)
    limb(T, J(1.5), knee, 'wi_parka', 4.4, 1.6 * s, 2.0 * s)
    limb(T, knee, hip, 'wi_parka', 4.4, 2.1 * s, 2.6 * s)
    limb(T, hip, sh, 'wi_parka', 4.6, 2.7 * s, 2.8 * s)
    n = J(28.0, 1.0)
    T.put(thick(sh, J(27, 0), 1.6, 1.6), 'wi_cloth_plum', 2.4)
    head(T, n[0] - 4.2, n[1] - 6.5, k['look'], k['mouth'])
    near = {'back': [J(16, -2.2), J(8.0, -2.8)], 'loose': [J(18, -5), J(12, -9)], 'out': [J(18.5, 4.5), J(12, 8 if art else 6.5)], 'high': [J(20, 6), J(16, 11 if art else 6.5)], 'wave': [J(29, -8), J(39, -4)], 'wave2': [J(29, -8), J(39.5, .5)], 'mid': [J(23, -8), J(26, -13)]}[k['arm']]
    a = J(22.5, -.6)
    limb(T, a, near[0], 'wi_parka', 5.8, 1.5 * s, 1.35 * s)
    limb(T, near[0], near[1], 'wi_parka', 5.8, 1.3 * s, 1.1 * s)
    if k['arm'] == 'back':
        T.put(box(round(near[1][0]) - 1, round(near[1][1]) + 1, round(near[1][0]) + 1, round(near[1][1]) + 1) & T.isa('wi_parka'), 'wi_paint_yellow', 3.6)
    glove(T, near[1])


# ---- the tale, by pose
# what the crowd's hands do (each person as much later as CROWD says), then the jumper: body and skis up or down, lean and the two skis in degrees, arms, eyes, mouth
HANDS = {0: 'up', 13: 'cheek', 22: 'down', 26: 'up'}
ACT = {
    'dy': {0: 0, 16: 1, 22: 0},
    'skis': {0: 0, 17: 1, 24: 0},
    'lean': {0: 0, 15: 1, 19: -1, 21: 0, 25: -1, 30: 0},
    'near': {0: 0, 14: -2, 15: -4, 17: -1, 18: 3, 20: 0, 21: -2, 22: 0},
    'far': {0: 0, 15: 2, 16: 3, 17: 1, 18: -3, 20: 0, 21: 2, 22: 0},
    'arm': {0: 'back', 6: 'loose', 7: 'mid', 8: 'wave', 10: 'wave2', 12: 'wave', 14: 'mid', 15: 'out', 17: 'high', 19: 'out', 21: 'back'},
    'other': {0: 'back', 16: 'front', 18: 'low', 20: 'back'},
    'look': {0: 'ahead', 4: 'down', 14: 'wide', 21: 'shut', 25: 'ahead'},
    'mouth': {0: 'smile', 5: 'grin', 14: 'oh', 21: 'flat', 25: 'smile', 28: 'grin', 31: 'smile'},
}


def scene(p, art):
    p %= BEATS
    T = Tones()
    valley(T, art)
    outrun(T, art)
    on = hill(T, art, p)
    jumper_shadow(T, art, p, on)
    marks(T, art, p)
    im = np.zeros((N, N, 3))
    T.lay(im)
    glow(im, art, p)
    T = Tones()
    fires(T, art, p)
    crowd(T, art, p)
    jumper(T, art, p)
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'a jumper over the hill')


if __name__ == '__main__':
    skies = {'floodlit night': [(y, pk.shade('wi_floodnight', s)) for y, s in PLAN[False]['sky'] if y < 27]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
