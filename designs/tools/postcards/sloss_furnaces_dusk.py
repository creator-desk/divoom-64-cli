"""sloss-furnaces-dusk: the old ironworks in Birmingham, Alabama, now an open-air museum, against a pink dusk: rusted stoves, a blast furnace and slim stacks, visitors on a brick path, pigeons on a girder; Alabama, on a 64x64
LED panel.

The picture. We stand in the yard and look along the works. Three hot-blast stoves, round towers of riveted plate under domes, come toward us on the left; beyond them stands the blast furnace with its galleries, its hoist frame and
the skip incline going down behind, and from its top the big bent downcomer runs over to the dustcatcher. The hot-blast main, as thick as a person, runs along the foot of the row. Two slim stacks stand against the sky, which goes from
plum overhead to pink and peach; the last light comes low from the right and rakes the rust orange, and the side turned away is blue-violet. Beyond is a low town of invented blocks with a few steady windows. On the path are somebody
taking a picture, a child pointing up and a grandparent, beside a green steel door in a brick wall that a young tree grows out of. On a riveted girder close to us sit three pigeons. Nothing burns and nothing smokes.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The first pigeon looks round and back, the second puffs itself up. Then they go up one after another, pass in front of the nearer stack, turn, go
back behind both stacks, and come down again. The photographer lowers the phone and raises it for the birds; the child's arm comes down and goes up again.

How the loop closes. Each bird lands where it sat, and the last is down one pose before the loop begins again. The path lamps stay lit throughout.

The face. The picture is laid out again for it: one near stove and the two stacks stand in the side columns, a farther row of stoves and the furnace lies whole below the date, and the birds turn below row 28.

The place, from written sources: the National Historic Landmark nomination (two furnaces, rebuilt in 1927-31 at 84 by 21 feet, with skip hoists and in the end five stoves to a furnace) and the encyclopedia article. The order of
the parts, the domes, the galleries and the incline were checked on public photographs for shape only; the view, the yard, the hut, the girder and the town are invented, and the water tank and its lettering are left out.

Scale. One pinhole camera a version. Art: the horizon on row 46, the eye 1.7 m up; people 9.4 px a metre (a grown-up 16 rows, the child 11), the door 17 rows a little farther off; the stoves 25 m high and 6 m across at 1.80, 1.54 and
1.34 px a metre, the furnace 26 m to its top gallery at 1.36, the stacks about 40 m. Face: the horizon on row 51, the near stove at 1.86 px a metre, the far row at 0.80 to 0.94. A pigeon of 0.33 m is 8 px: the girder is about two
metres from us.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'sloss-furnaces-dusk'
FRAMES, SPEED = 48, 200
META = {"title": "Sloss Furnaces", "category": "creative",
        "description": "Pink dusk at an old ironworks in Birmingham, Alabama, now an open-air museum: rust-red stoves and a blast furnace catch the last light, visitors look up, and pigeons wheel once round a stack. "
                       "#alabama #birmingham #pixelart"}
# the series' text pairs: here the light one
TEXT_LIGHT = ('#FFF6E8', '#FFD98C')

pk.register_ramps({
    # the cool side of the rust, where the sky behind us lights it: ink violet to lilac
    'al_rust_cool': pk.make_ramp(['#1C1838', '#3A2C58', '#64486E', '#946880', '#C09490', '#E8C4AE']),
    'al_dusk': pk.make_ramp(['#1E1C4A', '#38306A', '#644684', '#A4628E', '#E48E92', '#FFC6A0']),
    'al_clay': pk.make_ramp(['#34182E', '#662A34', '#A0442E', '#CC6C40', '#EA9C68', '#FFD2A2']),
    'al_grass': pk.make_ramp(['#16303A', '#2A5040', '#4E7842', '#86A050', '#C4C878', '#F0ECB4']),
    'al_bark': pk.make_ramp(['#1E1836', '#3A2A4A', '#64465A', '#986458', '#DC965C', '#FFD088']),
    'al_rust': pk.make_ramp(['#2A1632', '#582838', '#924030', '#C4643A', '#E89A62', '#FFD2A0']),
    'al_iron': pk.make_ramp(['#10122A', '#24263E', '#424458', '#6A6A74', '#A09A94', '#DACCB6']),
    'al_brick': pk.make_ramp(['#281630', '#542838', '#8C403A', '#B86448', '#DE9A70', '#FAD2A8']),
    'al_concrete': pk.make_ramp(['#2E3048', '#565A6C', '#868688', '#B2AEA0', '#D8CEB6', '#F6ECD2']),
    'al_timber': pk.make_ramp(['#241830', '#48303C', '#785040', '#AA7A50', '#DAAC74', '#FADCA8']),
    'al_brass': pk.make_ramp(['#3A2236', '#74482E', '#B07C2C', '#E2AC42', '#FFD97C', '#FFF6CE']),
    'al_glass': pk.make_ramp(['#101C36', '#20385A', '#3C6280', '#74949E', '#B8C4B4', '#F6ECC8']),
    'al_lamp': pk.make_ramp(['#42223E', '#86423A', '#CE7C36', '#FAB44E', '#FFDC8E', '#FFF8DE']),
    'al_paint_green': pk.make_ramp(['#0E2A36', '#18543F', '#307E4C', '#62A85C', '#A8D088', '#E8F4CC']),
    'al_pigeon': pk.make_ramp(['#1C2036', '#3E4460', '#6A6E8A', '#969AAC', '#C6C4C4', '#F2EADC']),
    'al_skin': pk.make_ramp(['#32162E', '#683630', '#A4603C', '#D89662', '#F8C69A', '#FFEAD2']),
    'al_hair': pk.make_ramp(['#140E1E', '#2E1E28', '#583828', '#8A5C3A', '#C2945E', '#EEDAB4']),
    'al_denim': pk.make_ramp(['#181E3C', '#2C3C60', '#486088', '#748CA8', '#A8B8C0', '#E2E6DC']),
    'al_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'al_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'al_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'al_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'al_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
})
FINE = ('al_dusk', 'al_night')   # quarter steps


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


def curve(pts, x):
    """A line through (x, row) points, straight between them (in any order of x)."""
    pts = sorted(pts)
    return np.interp(x, [p[0] for p in pts], [p[1] for p in pts])


def tidy(mask):
    """A shadow's mask without lone pixels and pinholes: a pixel with fewer than two of its four neighbours set goes, one with three or four set comes in."""
    m = mask.copy()
    for _ in range(2):
        n = shifted(m, 1, 0).astype(int) + shifted(m, -1, 0) + shifted(m, 0, 1) + shifted(m, 0, -1)
        m = (m & (n >= 2)) | (~m & (n >= 3))
    return m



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


def swell(p, up, full, down, end):
    """0 to 1 and back over poses, eased: rises from `up` to `full`, falls from `down` to `end`."""
    return float(ease((p - up) / (full - up)) * (1 - ease((p - down) / (end - down))))




# ---- the plan of each version, from the measures in metres

# hor: the row of the horizon; eye: metres above the ground; stoves: (middle column, pixels a metre); furnace, dust (the dustcatcher): the same; stacks: (left column, width, top row);
# girder: its left end and top row; perch: the first column of each pigeon and whether it faces right; people: the first column of each sprite; feet: their row; lamps: (column, foot row, height in rows)
PLAN = {
    True: dict(hor=46, eye=1.7, sky=[(0, 2.6), (10, 4.4), (20, 6.2), (32, 7.6), (45, 9.4)],
               stoves=[(21.4, 1.34), (12.0, 1.54), (1.4, 1.80)], furnace=(31.4, 1.36), dust=(38.8, 1.28), stacks=[(46, 2, 5, 0.0), (53, 2, 10, 0.6)],
               girder=(41, 32), perch=[41, 49, 57], hut=(10, 40, 59), path=((19, 58), (31, 38), 50), town=37, shed=(36, 47, 43),
               people=dict(photo=24, child=38, old=45), feet=(62, 61, 61), lamps=[(19, 54, 14), (59, 60, 17)], turn=(50, 14, 11, 4)),
    False: dict(hor=51, eye=1.3, sky=[(0, 1.6), (12, 3.0), (25, 4.5), (31, 6.4), (40, 8.2), (50, 9.6)],
                stoves=[(25.0, 0.86), (18.6, 0.90), (11.8, 0.94), (2.6, 1.86)], furnace=(32.0, 0.80), dust=(38.0, 0.80), stacks=[(55, 2, 13, 0.6), (59, 2, 8, 0.0)],
                girder=(41, 41), perch=[41, 49, 57], hut=(9, 43, 61), path=((19, 58), (31, 38), 54), town=44, shed=(35, 46, 48),
                people=dict(photo=24, child=38, old=45), feet=(63, 62, 62), lamps=[(18, 57, 12), (60, 62, 14)], turn=(52, 32, 10, 2)),
}


def tube(pts, r, per=8):
    """A pipe through (x, row) points, r pixels in radius: for each pixel how far along it lies (0..1), how far off its middle (-1 its upper right, lit edge, 1 the lower left) and whether it is inside."""
    pts = np.array(pts, float)
    t = np.linspace(0, len(pts) - 1, (len(pts) - 1) * per + 1)
    ext = np.vstack([2 * pts[0] - pts[1], pts, 2 * pts[-1] - pts[-2]])
    i = np.minimum(t.astype(int), len(pts) - 2)
    f = (t - i)[:, None]
    a, b, c, d = ext[i], ext[i + 1], ext[i + 2], ext[i + 3]
    line = 0.5 * (2 * b + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f ** 2 + (3 * b - a - 3 * c + d) * f ** 3)
    best, along, off = np.full((N, N), 99.0), np.zeros((N, N)), np.zeros((N, N))
    for k in range(len(line) - 1):
        (x0, y0), (x1, y1) = line[k], line[k + 1]
        dx, dy = x1 - x0, y1 - y0
        q = np.clip(((XX - x0) * dx + (YY - y0) * dy) / max(dx * dx + dy * dy, 1e-9), 0, 1)
        ex, ey = XX - x0 - q * dx, YY - y0 - q * dy
        d_ = np.hypot(ex, ey) / r
        new = d_ < best
        best, along = np.where(new, d_, best), np.where(new, (k + q) / (len(line) - 1), along)
        off = np.where(new, (ey - ex) / 1.414 / r, off)
    return along, off, best <= 1.0


# ---- the works: rusted plate, lit from the right by the last light, blue-violet on the left

def plate(T, on, u, seed, base=0.0, wide=2.0):
    """Rusted steel plate over the mask `on`; u runs from -1 (the side turned away) to 1 (the lit side). Rust runs down it in streaks of unlike length."""
    run = vn(XX / 1.3, YY / 11.0, 1.0, seed) - 0.5
    blot = vn(XX / wide, YY / 3.2, 1.0, seed + 3) - 0.5
    step = 3.3 + base + 1.7 * u + 1.5 * np.clip(u, 0, 1) ** 2 + 2.6 * run + 1.4 * blot
    T.put(on, 'al_rust', whole(np.clip(step, 1.0, 8.2), 2))
    cool = on & (u < -0.42 + 0.35 * run)
    T.put(cool, 'al_rust_cool', whole(np.clip(1.7 + 0.6 * base + 1.0 * (-u - 0.4) + 1.2 * run, 0.8, 3.4), 2))


def stove(T, P, cx, s, seed):
    """A hot-blast stove: a round tower of riveted plate 25 m high and 6 m across under a dome, with bolted bands, a railed gallery below the dome and a caged ladder."""
    H, r = P['hor'], 3.0 * s
    foot, eaves, dome = H + P['eye'] * s, H - (22.6 - P['eye']) * s, 2.4 * s
    u = (XX + 0.5 - cx) / r
    on = (np.abs(u) < 1) & (YY >= round(eaves)) & (YY <= foot)
    cap = (np.abs(u) ** 2.4 + np.abs((YY + 0.5 - round(eaves)) / dome) ** 2.4 < 1) & (YY < round(eaves))
    plate(T, on, u, seed, 0.5 * np.sin(seed))
    plate(T, cap, u * 0.8 - 0.1, seed + 1, 0.9)
    top = int(round(eaves - dome))
    T.put(box(round(cx + 0.2 * r), top - 1, round(cx + 0.2 * r), top), 'al_rust', 5.6)      # the relief valve on the dome, its lever to one side
    T.dot(round(cx + 0.2 * r) - 1, top - 1, 'al_iron', 3.0)
    for m in (18.0, 12.6, 7.0):                                                           # bolted bands
        q = round(H - (m - P['eye']) * s)
        T.lift(on & (YY == q), -1.2)
        if s > 1.2:                                                                       # and a row of rivets under each
            T.lift(on & (YY == q + 1) & (XX % 2 == 0), 0.8)
    y = int(round(eaves))
    ring = (np.abs(XX + 0.5 - cx) < r + 1.1)
    T.put(ring & (YY == y + 1), 'al_iron', whole(2.6 + 1.6 * np.clip(u, -1, 1), 2))
    T.put(ring & (YY == y - 1) & ((XX - round(cx)) % 2 == 0), 'al_rust', whole(3.4 + 2.0 * np.clip(u, -1, 1), 2))
    if s > 1.2:                                                                           # the caged ladder, off to the shaded side
        x = int(round(cx - 0.42 * r))
        for q in range(y + 2, int(foot)):
            T.dot(x, q, 'al_rust_cool', 4.4 if q % 2 else 1.4)


def furnace(T, P, cx, s):
    """The blast furnace: hearth and bosh behind their columns, the tapering stack with its cooling rings, galleries, and the top works."""
    H, e = P['hor'], P['eye']

    def row(m):
        return H - (m - e) * s
    prof = [(0, 4.0), (5, 4.0), (6.4, 3.7), (8, 3.5), (19, 2.5), (21, 2.4), (21.1, 1.7), (26, 1.5)]
    m = (H + 0.5 - (YY + 0.5)) / s + e
    half = np.interp(m, [a for a, _ in prof], [b for _, b in prof]) * s
    u = (XX + 0.5 - cx) / half
    on = (np.abs(u) < 1) & (m >= 0) & (m <= 26)
    plate(T, on, u, 71, -0.7)
    for k, a in enumerate((9.4, 11.6, 13.8, 16.0, 18.2)):                                  # cooling rings
        T.lift(on & (YY == round(row(a))), 1.0 if k % 2 else -1.1)
    r = np.abs(XX + 0.5 - cx)
    v = np.clip((XX + 0.5 - cx) / (4 * s), -1, 1)
    T.put((r < 4.6 * s) & (np.abs(YY - row(6.6)) < 0.55 * s), 'al_rust', whole(4.0 + 2.6 * v, 2))      # the bustle pipe, round the furnace
    for a, w in ((20.6, 4.4), (26.0, 3.6)):                                                # the two galleries
        y = round(row(a))
        T.put((r < w * s) & (YY == y), 'al_iron', whole(2.4 + 1.8 * v, 2))
        T.put((r < w * s) & (YY == y - 1) & ((XX - round(cx)) % 2 == 1), 'al_rust', whole(3.6 + 2.0 * v, 2))
    y1, y0 = round(row(26.6)), round(row(30.4))                                            # the hoist's head frame: two posts leaning together under a small deck, open to the sky
    for side, lit in ((-1, 2.6), (1, 5.4)):
        for y in range(y0 + 1, y1):
            T.dot(np.floor(cx + side * (1.0 + 1.3 * (y - y0) / (y1 - y0)) * s), y, 'al_rust', lit)
    T.put((r < 1.9 * s) & (YY == y0), 'al_iron', whole(2.6 + 1.6 * v, 2))


def works(T, P, art):
    H, e = P['hor'], P['eye']
    fx, fs = P['furnace']
    dx, ds = P['dust']

    def row(m, s):
        return H - (m - e) * s
    # the stacks, slim and dark, with a rolled rim
    for x, w, top, lag in P['stacks']:
        on = box(x, top, x + w - 1, H + 1)
        T.put(on, 'al_rust_cool', whole(2.2 + 1.0 * (vn(XX * 0, YY / 6.0, 1.0, x) - 0.5), 2))
        if w > 1:
            T.put(on & (XX == x + w - 1), 'al_rust', whole(4.6 + 2.2 * (vn(XX * 0, YY / 5.0, 1.0, x + 3) - 0.5), 2))
        T.put(on & (YY == top + 1), 'al_iron', 2.0)
    # the skip hoist's incline goes down behind the stoves
    a, b = (fx - 1.0 * fs, row(28, fs)), (fx - 15 * fs, row(0, fs))
    t = np.clip((YY - a[1]) / (b[1] - a[1]), 0, 1)
    d = XX - (a[0] + (b[0] - a[0]) * t)
    on = (np.abs(d) < 1.6 * fs) & (YY >= a[1]) & (YY <= b[1])
    T.put(on, 'al_rust', whole(2.2 + 0.0 * XX, 2))
    T.put(on & ~shifted(on, -1, 0), 'al_rust', 4.6)
    furnace(T, P, fx, fs)
    # the dustcatcher: a fat bottle with a cone below, on legs with one slanting brace
    u = (XX + 0.5 - dx) / (2.5 * ds)
    m = (H - YY) / ds + e
    half = np.interp(m, [2.4, 5.4, 11.6, 14.0], [0.25, 1.0, 1.0, 0.36])
    on = (np.abs(u) < half) & (m > 2.4) & (m < 14.2)
    # the downcomer: the big bent pipe from the furnace top to the dustcatcher
    pts = [(fx + 0.6 * fs, row(23.4, fs)), (fx + 2.6 * fs, row(25.6, fs)), (dx - 1.4 * ds, row(24.4, ds)), (dx, row(20.4, ds)), (dx, row(13.0, ds))]
    along, off, inside = tube(pts, max(1.0, 1.15 * ds))
    T.put(inside, 'al_rust', whole(np.clip(5.0 - 2.6 * off + 1.2 * (vn(XX / 2, YY / 2.5, 1.0, 91) - 0.5), 1.6, 8), 2))
    for q in (0.36, 0.62, 0.84):
        T.lift(inside & (np.abs(along - q) < 0.018), -1.6)
    plate(T, on, u, 83, 0.4)
    T.lift(on & (YY == round(row(11.4, ds))), -1.2)
    for k in (-1.9, 1.7):
        T.put((XX == round(dx + k * ds - 0.5)) & (YY > row(6.0, ds)) & (YY <= row(0, ds)), 'al_rust', 3.0 if k < 0 else 5.0)
    # the stoves, far to near
    for i, (cx, s) in enumerate(P['stoves']):
        stove(T, P, cx, s, 11 + 7 * i)
    # the hot-blast main, as thick as a person, along the foot of the row; one bend goes down into the ground
    n = P['stoves'][-2]
    y0, y1 = row(4.6, n[1] * 1.04), row(4.6, fs)
    pts = [(-3, y0 + (0.8 if art else 0)), (n[0], y0), (P['stoves'][0][0], (y0 + y1) / 2), (fx + 0.5 * fs, y1)]
    along, off, inside = tube(pts, 1.25 * (n[1] ** 0.6))
    T.put(inside, 'al_rust', whole(np.clip(4.8 - 2.6 * off + 1.4 * (vn(XX / 2.2, YY / 2.0, 1.0, 93) - 0.5), 1.6, 7.6), 2))
    T.lift(inside & (XX % 7 == 3), -1.5)
    for x in range(int(P['hut'][0]) + 4, int(fx), 6):
        T.put((XX == x) & (YY > y0 + 1) & (YY <= row(0, n[1])), 'al_iron', 2.6)


# ---- the town, the yard and the path

# invented blocks: (column, width, height in rows, tone)
TOWN = [(34, 5, 4, 0.2), (39, 4, 7, 0.0), (43, 3, 5, 0.5), (46, 5, 9, 0.3), (51, 3, 6, 0.0), (54, 5, 8, 0.5), (59, 5, 5, 0.1), (18, 6, 5, 0.3), (8, 6, 6, 0.0)]
WINDOWS = [(1, 2), (3, 4), (2, 6), (1, 5), (3, 2)]


def town(T, P):
    """A low skyline of plain blocks in violet haze, a few steady warm windows in each, no two side by side."""
    H = P['hor']
    for i, (x, w, h, tone) in enumerate(TOWN):
        on = box(x, H - h + 1, x + w - 1, H + 1)
        T.put(on, 'al_dusk', whole(4.0 + tone + 0.8 * (YY - H + h) / h, 4))
        T.put(on & (XX == x + w - 1), 'al_dusk', whole(5.6 + tone, 4))
        for j, (a, b) in enumerate(WINDOWS):
            behind = P['people']['old'] - 1 <= x + a <= P['people']['old'] + 9 and H + 1 - b > P['feet'][2] - 18      # none behind a head
            if a < w - 1 and b < h and (i + j) % 2 == 0 and not behind:
                T.dot(x + a, H + 1 - b, 'al_lamp', 5.6 + (i * 3 + j) % 3)


def yard(T, P, art):
    """The yard: worn ground with weeds, and a path of old brick that runs in from the bottom edge to the furnace's foot."""
    H = P['hor']
    on = YY > H
    t = (YY - H) / (N - 1.0 - H)
    T.put(on, 'al_grass', whole(1.9 + 0.7 * t + 1.3 * (vn(XX / 5.0, YY / 1.3, 1.0, 101) - 0.5) + 0.5 * (XX / 63.0), 2))
    dirt = on & (vn(XX / 9.0, YY / 1.8, 1.0, 103) > 0.72)
    T.put(dirt, 'al_clay', whole(1.8 + 0.8 * t + 1.4 * (vn(XX / 3.0, YY / 1.2, 1.0, 104) - 0.5), 2))
    (a0, a1), (b0, b1), far = P['path']
    q = np.clip((YY - far) / (N - 1.0 - far), 0, 1)
    left, right = b0 + (a0 - b0) * q, b1 + (a1 - b1) * q
    edge = 1.0 * (vn(YY / 1.4, XX * 0, 1.0, 105) - 0.5)
    path = (YY >= far) & (XX > left + edge) & (XX < right - edge)
    course = np.floor((YY - far) / 2.0)
    wide = 3.0 + 1.6 * q
    brick = np.floor((XX - 32) / wide + 0.5 * course)
    T.put(path, 'al_brick', whole(4.3 + 0.7 * q + 1.7 * (_hash(brick, course, 107) - 0.5), 2))
    joint = path & (((YY - far) % 2 == 1) & (_hash(brick, course, 108) > 0.35))
    T.lift(joint, -1.3)
    return path


def shed(T, P):
    """The cast shed beyond the path: a long low roof of rusted sheets over an open side."""
    x0, x1, y = P['shed']
    H = P['hor']
    foot = H + 2
    T.put(box(x0 + 1, y + 3, x1 - 1, foot), 'al_rust_cool', 1.2)
    for x in range(x0 + 2, x1, 5):
        T.put(box(x, y + 3, x, foot), 'al_rust', 4.0)
    roof = poly([(x0 + 2, y), (x1 - 3, y), (x1 + 1, y + 3), (x0 - 1, y + 3)])
    T.put(roof, 'al_rust', whole(4.6 + 2.4 * (vn(XX / 1.5, YY / 5, 1.0, 111) - 0.5) + 0.8 * (YY == y), 2))


def hut(T, P):
    """The corner of a brick engine house at the left: a steel door as high as a door is beside the people, moss and a young tree growing out of the wall."""
    x1, y0, foot = P['hut']
    on = box(0, y0, x1, foot)
    course = YY - y0
    off = np.floor((XX + (course % 2) * 2) / 4)
    T.put(on, 'al_brick', whole(3.0 + 1.5 * (_hash(off, course, 121) - 0.5) + 0.5 * (XX / x1), 2))
    T.lift(on & ((XX + (course % 2) * 2) % 4 == 0) & (_hash(off, course, 122) > 0.4), -0.7)
    T.put(on & (XX == x1), 'al_brick', whole(5.6 + 1.0 * (_hash(XX, YY, 123) - 0.5), 2))
    T.put(box(0, y0, x1 + 1, y0), 'al_brick', whole(5.4 + 1.2 * (_hash(XX, YY, 124) - 0.5), 2))
    dx, top = x1 - 7, foot - 16
    T.put(box(dx - 1, top - 1, dx + 5, top - 1), 'al_concrete', 3.4)                    # lintel
    T.put(box(dx, top, dx + 4, foot), 'al_paint_green', whole(2.6 + 0.5 * (XX - dx) / 4, 2))
    T.put(box(dx, top, dx, foot), 'al_iron', 1.6)
    T.put(box(dx, top + 8, dx + 4, top + 8), 'al_paint_green', 1.6)
    T.dot(dx + 3, top + 9, 'al_brass', 6.4)
    T.put(box(dx - 1, foot + 1, dx + 5, foot + 1), 'al_concrete', 4.0)
    # the young tree on the wall's corner, and weeds
    for x, y, k in SAPLING:
        T.dot(x1 - 5 + x, y0 - 1 - y, *LEAF[k])


LEAF = dict(b=('al_bark', 3.0), d=('al_grass', 3.4), g=('al_grass', 4.8), l=('al_grass', 6.6))
SAPLING = [(3, 0, 'b'), (3, 1, 'b'), (3, 2, 'b'), (4, 3, 'b'), (4, 4, 'b'), (5, 5, 'b'), (2, 3, 'd'), (1, 3, 'd'), (1, 4, 'g'), (2, 5, 'g'), (3, 5, 'd'), (3, 6, 'g'), (4, 6, 'd'), (4, 7, 'g'), (5, 7, 'l'), (6, 6, 'l'), (6, 5, 'g'), (6, 4, 'g'),
           (7, 4, 'l'), (5, 3, 'd'), (7, 5, 'l'), (5, 8, 'l'), (0, 0, 'g'), (1, 0, 'd'), (5, 0, 'd'), (6, 0, 'g'), (0, 4, 'd'), (2, 4, 'd'), (5, 6, 'g'), (5, 4, 'd')]


def weeds(T, P, path):
    """Loose tufts at the edges of the path and at the foot of the walls: each blade its own height and tone."""
    H = P['hor']
    for i in range(34):
        x, y = int(64 * _hash(i, 1, 131)), int(H + 4 + (62 - H - 2) * _hash(i, 2, 131))
        if path[min(63, y), x] and (_hash(i, 3, 131) > 0.2 or 22 < x < 54):
            continue
        for j in range(1 + int(2.6 * _hash(i, 4, 131))):
            T.dot(x + (j == 2), y - j, 'al_grass', 3.6 + 1.1 * j + 1.6 * float(_hash(i, 5, 131)))


def lamp(T, x, foot, high):
    """A path lamp: one post, a round hood as wide as its glass, lit."""
    T.put(box(x, foot - high + 3, x, foot), 'al_iron', 2.4)
    T.put(box(x - 1, foot, x + 1, foot), 'al_iron', 1.6)
    y = foot - high
    T.put(box(x - 1, y + 1, x + 1, y + 2), 'al_lamp', 9.0)
    T.put(box(x - 1, y, x + 1, y), 'al_iron', 2.4)
    T.put(box(x - 1, y + 3, x + 1, y + 3), 'al_lamp', 6.4)


def glow(T, x, foot, high, on):
    """The lamp's light: a pool on the ground and a little on what stands near it, along each material's own ramp."""
    d = np.hypot(XX - x, (YY - foot) * 2.6)
    T.lift(on & (YY > foot - 7), whole(2.4 * np.clip(1 - d / 13.0, 0, 1), 2))


def girder(T, P):
    """The near girder: a riveted channel that comes in from the right, its top flange lit."""
    x0, y = P['girder']
    on = box(x0, y, 63, y + 4)
    T.put(on, 'al_rust', whole(3.0 + 1.6 * (vn(XX / 2.4, YY / 1.6, 1.0, 141) - 0.5), 2))
    T.put(on & (YY == y), 'al_rust', whole(6.4 + 1.6 * (vn(XX / 3.0, YY * 0, 1.0, 142) - 0.5), 2))
    T.put(on & (YY == y + 1), 'al_rust_cool', 1.6)
    T.put(on & (YY == y + 4), 'al_rust', whole(4.4 + 1.6 * (vn(XX / 3.0, YY * 0, 1.0, 143) - 0.5), 2))
    T.put(on & (YY == y + 2) & ((XX - x0) % 4 == 2), 'al_rust', 6.0)                    # rivets
    T.put(on & (XX == x0), 'al_rust_cool', 2.0)


# ---- the visitors

PHOTO = {
    'up': ['.....hhhh.',
           '....hhhhhh',
           '....nsshhh',
           'Pq..nesshh',
           'Pq..nssss.',
           'fa...sS...',
           '.aaaYyyy..',
           '..aaYyyyY.',
           '....YyyyY.',
           '....YyyyY.',
           '....yyyYY.',
           '....ddddD.',
           '....ddxDD.',
           '....ddxDD.',
           '....ddxDD.',
           '...kkk.KK.'],
    'low': ['.....hhhh.',
            '....hhhhhh',
            '....nsshhh',
            '....nesshh',
            '....nssss.',
            '.....sS...',
            '....Yyyy..',
            '....YyyyY.',
            'Pq..YyyyY.',
            'PfaaaayyY.',
            '....yyyYY.',
            '....ddddD.',
            '....ddxDD.',
            '....ddxDD.',
            '....ddxDD.',
            '...kkk.KK.'],
}
CHILD = {
    'point': ['f.......',
              '.a.hhhh.',
              '.a.shhhh',
              '..aeshhh',
              '..asssh.',
              '...rrrR.',
              '...rrrR.',
              '...rrrR.',
              '...dddD.',
              '...ddxD.',
              '..kkk.KK'],
    'down': ['........',
             '...hhhh.',
             '...shhhh',
             '...eshhh',
             '...sssh.',
             '...rrrR.',
             '..rrrrR.',
             '..rrrrR.',
             '..fdddD.',
             '...ddxD.',
             '..kkk.KK'],
}
OLD = ['...hhhh..',
       '..hhhhhh.',
       '..sshhhh.',
       '..seshhh.',
       '..ssssh..',
       '...sS....',
       '..Ttttt..',
       '..TttttT.',
       '..TttttT.',
       '.aTttttT.',
       '.f.tttTT.',
       '...ddddD.',
       '...ddxDD.',
       '...ddxDD.',
       '...ddxDD.',
       '..kkk.KK.']
INK_PHOTO = dict(x=('al_denim', 1.0), h=('al_hair', 0.8), s=('al_skin', 3.0), n=('al_skin', 4.0), S=('al_skin', 2.2), q=('al_glass', 8.6), e=('al_hair', 0.0), f=('al_skin', 3.4), a=('al_cloth_yellow', 6.6), Y=('al_cloth_yellow', 6.8), y=('al_cloth_yellow', 5.2), P=('al_iron', 1.0),
                 d=('al_denim', 4.0), D=('al_denim', 2.4), k=('al_cloth_white', 7.0), K=('al_cloth_white', 4.2))
INK_CHILD = dict(x=('al_denim', 0.8), h=('al_hair', 2.4), s=('al_skin', 7.2), e=('al_hair', 0.0), f=('al_skin', 7.6), a=('al_cloth_red', 6.4), r=('al_cloth_red', 5.6), R=('al_cloth_red', 4.0), d=('al_denim', 3.0), D=('al_denim', 1.8), k=('al_cloth_white', 7.0), K=('al_cloth_white', 4.2))
INK_OLD = dict(x=('al_cloth_plum', 0.8), h=('al_concrete', 7.6), s=('al_skin', 5.0), S=('al_skin', 3.6), e=('al_hair', 0.0), f=('al_skin', 4.6), a=('al_cloth_teal', 4.4), T=('al_cloth_teal', 4.0), t=('al_cloth_teal', 5.6), d=('al_cloth_plum', 3.0), D=('al_cloth_plum', 1.8),
               k=('al_timber', 5.0), K=('al_timber', 3.0))


def people(T, P, p):
    w, (a, b, c) = P['people'], P['feet']
    T.sprite(OLD, w['old'], c, INK_OLD)
    T.sprite(CHILD['down' if 7 <= p <= 12 else 'point'], w['child'], b, INK_CHILD)
    T.sprite(PHOTO['low' if 8 <= p <= 14 else 'up'], w['photo'], a, INK_PHOTO)


# ---- the pigeons

SIT = ['..hh....',
       'bheh....',
       '.hnh....',
       '.vnww...',
       '.vvwwww.',
       '.vvwwBwB',
       '..vvBwtt',
       '...l.l..']
PUFF = ['..hhh...',
        '.bheh...',
        '.vnnww..',
        'vvnwwww.',
        'vvvwwwww',
        'vvvwwBwB',
        '.vvvBwtt',
        '...l.l..']
# street pigeons come in many coats: slate, dark chequered, and a rusty one with pale wings
COATS = [dict(), dict(w=('al_pigeon', 3.6), h=('al_pigeon', 1.8)), dict(w=('al_pigeon', 7.4), B=('al_rust', 4.0), h=('al_rust', 3.0), v=('al_rust', 4.2), t=('al_rust', 3.0))]
PINK = dict(h=('al_pigeon', 2.6), b=('al_pigeon', 0.6), e=('al_lamp', 3.2), n=('al_paint_green', 2.6), v=('al_cloth_plum', 3.4), w=('al_pigeon', 5.0), B=('al_pigeon', 2.0), t=('al_pigeon', 1.8), l=('al_cloth_red', 4.6))
# in the air, flying left: near, middling and far, wings up and wings down
FLY = {
    ('n', 0): ['.....WW...', '....WWw...', '.hh.Www...', 'bhnwwww.t.', '..vwwwwtt.', '...vvww...'],
    ('n', 1): ['.hh.......', 'bhnwwww.t.', '..vwwwwtt.', '...vwWw...', '....WWW...', '.....WW...'],
    ('m', 0): ['..w...WW', '...w.WWw', 'hhvwwww.', '...vwwtt'],
    ('m', 1): ['hh......', '.hvwww..', '...wwwtt', '...WWw..', '..WW....'],
    ('s', 0): ['.w..W.', '..wWw.', 'hvwwtt'],
    ('s', 1): ['hvw...', '..wwtt', '..Ww..', '.W....'],
}
FINK = dict(PINK, W=('al_pigeon', 6.6), w=('al_pigeon', 4.0))
AIRBORNE = [dict(), dict(w=('al_pigeon', 3.0), W=('al_pigeon', 5.4)), dict(h=('al_rust', 3.0), v=('al_rust', 4.2), t=('al_rust', 3.0), w=('al_pigeon', 6.4), W=('al_pigeon', 8.4))]
LIFT = 11                              # the pose at which the first bird goes up
AIR = 14                               # poses in the air


def flight(P, i, u):
    """Where bird i is at u (0..1) of its turn round the stack, the middle of its body: up and to the left past the front of the stack, round, back behind it, and down to its own place on the girder."""
    cx, cy, rx, ry = P['turn']
    x = P['perch'][i]
    y = P['girder'][1] - 4
    k = i - 1
    pts = [(x + 4, y), (min(x + 1, cx + 3 + k), (cy + ry + 2 + y) / 2), (cx - rx * 0.75, cy + ry * 0.7 + k), (cx - rx, cy - 0.3 * ry + k), (cx - rx * 0.4, cy - ry + k), (cx + rx * 0.4, cy - ry + k), (cx + rx * 1.05, cy - ry * 0.4 + k), (cx + rx * 1.15 + k, cy + ry * 0.8), (x + 6, y - 2), (x + 4, y)]
    pts = np.array(pts, float)
    t = u * (len(pts) - 1)
    j = int(min(t, len(pts) - 2))
    f = t - j
    ext = np.vstack([2 * pts[0] - pts[1], pts, 2 * pts[-1] - pts[-2]])
    a, b, c, d = ext[j:j + 4]
    return 0.5 * (2 * b + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f ** 2 + (3 * b - a - 3 * c + d) * f ** 3)


def pigeons(T, P, p, front):
    """The three birds: on the girder, or in the air. front: those before the stack; else those behind it."""
    y = P['girder'][1]
    for i, x in enumerate(P['perch']):
        n = p - LIFT - 3 * i
        if 0 < n < AIR:
            u = n / AIR
            qx, qy = flight(P, i, u)
            if front != (u < 0.42 or u > 0.74):
                continue
            size = 'n' if n in (1, AIR - 1) else 's' if 0.42 <= u <= 0.74 else 'm'
            rows = FLY[(size, (n + i) % 2)]
            T.sprite(rows, round(qx - len(rows[0]) / 2), round(qy + len(rows) / 2), dict(FINK, **AIRBORNE[i]), flip=0.34 < u < 0.7)
        elif front:
            rows, turn = SIT, i == 0 and 3 <= p <= 6                       # the first looks round, and back
            if i == 1 and 7 <= p <= 10:
                rows = PUFF
            T.sprite(rows, x + (1 if turn else 0), y - 1, dict(PINK, **COATS[i]), flip=turn)


_STILL = {}


def still(art):
    """What never changes: (the picture, the stacks' and works' mask that hides birds behind them, the tones in front)."""
    if art not in _STILL:
        P = PLAN[art]
        im = colours('al_dusk', whole(sky_steps(P['sky'], YY) + 0.9 * np.clip(1 - np.hypot((XX - 60) / 1.6, YY - P['hor']) / 22.0, 0, 1) * (YY > (0 if art else 28)), 4))
        B = Tones()
        town(B, P)
        B.lay(im)
        T = Tones()
        path = yard(T, P, art)
        shed(T, P)
        works(T, P, art)
        hut(T, P)
        weeds(T, P, path)
        ground = T.isa('al_grass', 'al_clay', 'al_brick', 'al_concrete')
        for x, foot, high in P['lamps']:
            glow(T, x, foot, high, ground)
        for x, foot, high in P['lamps']:
            lamp(T, x, foot, high)
        _STILL[art] = (im, T)
    return _STILL[art]


def scene(p, art):
    P = PLAN[art]
    back, near = still(art)
    im = back.copy()
    T = Tones()
    pigeons(T, P, p, False)
    T.lay(im)
    T = near.copy()
    people(T, P, p)
    girder(T, P)
    pigeons(T, P, p, True)
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'evening')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('al_dusk', i / 10))) for t in TEXT_LIGHT for i in range(0, 47)) >= 4.55
    skies = {'dusk': [(y, pk.shade('al_dusk', s)) for y, s in PLAN[False]['sky'] if y <= 25]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
