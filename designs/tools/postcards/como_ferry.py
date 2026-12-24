"""como-ferry: a rower toils after a ferry, and the ferry's own wake carries the little boat past it, feet up; Italy, for 23 May 2029, on a 64x64 LED panel.

The picture. Deep blue Lake Como late on a clear afternoon in May. Steep green mountains stand on both sides, sunlit at the left and in their own shade at the right, with far summits behind that still carry a little snow. At the foot of the left slope lies a small village of ochre and rose houses. A small white ferry, side-on, makes for it with three people at the rail of the upper deck. In front, large, somebody in a rose headscarf and a yellow life vest rows a slim varnished boat in its wake.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). Whoever rows sits with their back to where they are going: the boat travels left, toward the bow, the blades sweep from the bow to the stern, and the rower looks at the empty lake behind and has to turn round to see the ferry. They pull hard and get no nearer. Then the rower, who looks astern, is the first to see three long smooth waves come up from behind. The eyes go wide, the oars come in, the second wave lifts the stern and the boat runs. The rower leans back with an arm behind the head, shuts the eyes for a moment, slides past the ferry and now, at last, has it in view: a wave of the hand, and everybody at the rail waves back.

How the loop closes. The ferry had eased off near the small boat; it puts on speed again. The waves run on ahead and out of the picture at the left, the boat settles, and the ferry draws past in full view. The rower sits up, looks round, puts the oars out and pulls: the first picture again. Nobody leaves and nothing jumps. The picture travels with the boats, so the water slides to the right by exactly one repeat of its pattern a loop.

The face. The far shore lies on row 34 instead of 25; the mountains stand at the sides with one snowy summit at the right, and clock and date have plain sky. Nothing changes at x 10-54 above row 28.

Facts and sources. Lake Como is 46 km long, at most 4.5 km wide and more than 400 m deep, with steep shores (Wikipedia: Lake Como). Monte Legnone near its northern end is 2,609 m high (Wikipedia: Monte Legnone) and may keep snow into May and June (visitors' reports on a travel site). Ordinary passenger boats call at the villages of the middle lake (como.travel). Slim varnished rowing boats, first built after English models from the Thames, belong to the lake's boatyards (a guide to the lake's boatyards). A ship's wake travels as fast as the ship, so when she slows it runs up on her and past her (boating pages of a state fish and boat commission and of a sailing forum, put together).

Departures. No village, ferry or line is meant: the ferry has no name, colours or flag, the village no church. The ferry would be about 25 m long at this scale, and people are drawn nearly twice too large on it so that they can be seen; the rower's head is drawn large too. The boat's length and the people's sizes are from general knowledge. The waves are higher and the ride is quicker than behind a real passenger boat, and the village comes no nearer in ten seconds.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'como-ferry'
FRAMES, SPEED = 48, 200
META = {"title": "Ferry on Lake Como", "category": "creative",
        "description": "A small white ferry crosses deep blue Lake Como toward a village of ochre houses under steep green mountains, and a rower pulls hard in its wake. Then the wake itself picks up the little boat and carries it past, feet up. "
                       "#lakecomo #rowing #pixelart"}
# the series' text pair for pale skies and lit walls
TEXT = ('#0A1844', '#4A0C28')

# the ramps this picture uses: 0 shadow to 10 light
pk.register_ramps({
    # ---- new here
    'it_lakesky': pk.make_ramp(['#34649A', '#5E94C0', '#92BCCA', '#CBD4BC', '#F2DCA6', '#FFF2CC']),          # a late afternoon sky over a lake: clear blue (0-3), pale sea green (4-5), soft gold at the horizon (7-10)
    'it_comoblue': pk.make_ramp(['#081A48', '#0E3478', '#1C56A4', '#4A88C4', '#A2C0C8', '#FBE6AE']),          # deep blue lake water in late sun: ink blue (0-1), strong deep blue (2-4), bright blue (5-6), pale gold light on it (8-10)
    'it_comoslope': pk.make_ramp(['#0E2A46', '#17464F', '#296648', '#5C903E', '#ACB44C', '#F2DC84']),          # steep wooded slopes in late sun: blue green shade (0-3), deep green (4-5), gold green (6-8), glint (10)
    'it_comosnow': pk.make_ramp(['#24506A', '#44788A', '#7A9CAE', '#B4BCCC', '#F0E2CC', '#FFF8E4']),          # far summits with a little snow: slate blue rock (0-3), lilac shade (4-6), cream snow in the sun (8-10)
    # ---- from Italy's opener (italy-a), unchanged
    'it_plasterochre': pk.make_ramp(['#503050', '#8E5650', '#C88844', '#E6B25C', '#F8D890', '#FFF2CC']),
    'it_plasterrose': pk.make_ramp(['#4C2E58', '#8C5070', '#C87E80', '#E8A894', '#F8CEB2', '#FFEEDC']),
    'it_plastercream': pk.make_ramp(['#5A4A74', '#967E98', '#C8ACA6', '#E6D0B2', '#F8E8C8', '#FFF9EA']),
    'it_varnish': pk.make_ramp(['#2E1626', '#6A3226', '#AE622C', '#DC9640', '#F6CC7C', '#FFF2CC']),
    'it_neonrose': pk.make_ramp(['#240A34', '#6A1458', '#C82478', '#FF5C98', '#FFA8BC', '#FFECE8']),
    'it_neonaqua': pk.make_ramp(['#06182E', '#0A4660', '#128C9C', '#3CCEC8', '#98F0DE', '#EEFFF6']),
    'it_swan': pk.make_ramp(['#40507E', '#7C8CB4', '#B2BCD0', '#DEDEDE', '#F6F0E2', '#FFFDF4']),
    'it_tile': pk.make_ramp(['#3A1C34', '#6E3440', '#A65440', '#CE7C54', '#EAAA7E', '#FCDCB6']),
    'it_foam': pk.make_ramp(['#4C6080', '#7C92AA', '#ACBCC8', '#D2DADA', '#ECEEE8', '#FEFCF4']),
    'it_shutter_green': pk.make_ramp(['#0A1C26', '#143830', '#245A44', '#4C8464', '#94B490', '#DEE8CC']),
    'it_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'it_glass': pk.make_ramp(['#0E1A34', '#203858', '#406280', '#7298AC', '#B0CACC', '#ECF4EA']),
    'it_paint_red': pk.make_ramp(['#340E2C', '#6E1A32', '#B02E34', '#DE523E', '#F6966E', '#FFDAB8']),
    'it_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
    'it_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'it_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'it_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'it_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'it_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'it_slate': pk.make_ramp(['#161C30', '#28344E', '#42526E', '#68788E', '#98A6B2', '#D4DCDC']),
    'it_honeystone': pk.make_ramp(['#3E3040', '#6E5250', '#A27C5C', '#CEA66E', '#EACB90', '#FCEEC8']),
    'it_honeywood': pk.make_ramp(['#3A1C22', '#7C3E22', '#C47A30', '#EBAE50', '#FBD68A', '#FFF0C2']),
})
# drawn in quarter steps
FINE = ('it_lakesky', 'it_comoblue', 'it_foam', 'it_slate')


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


def curve(pts, x):
    """A line through (x, row) points, straight between them (in any order of x)."""
    pts = sorted(pts)
    return np.interp(x, [p[0] for p in pts], [p[1] for p in pts])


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


# ---- the plan of each version. shore: the row of the far waterline; ferry: the last row of the ferry's hull; rim: the row of the rowing boat's edge; deep: rows of its hull; tall: from the hip to the shoulders
PLAN = {
    True: dict(shore=25, ferry=31, rim=53, deep=5, tall=9.6, dip=6.2),
    False: dict(shore=34, ferry=40, rim=56, deep=4, tall=7.6, dip=5.0),
}
SKY = {True: [(0, 1.8), (8, 3.8), (16, 6.4), (24, 8.2)], False: [(0, 3.4), (12, 4.4), (24, 6.2), (34, 8.2)]}


def at_pose(table, p):
    """The last entry at or before a pose."""
    return table[max(q for q in table if q <= p)]


def thick(a, b, ra, rb):
    """The pixels of a limb from a to b, half widths ra and rb."""
    (x0, y0), (x1, y1) = a, b
    dx, dy = x1 - x0, y1 - y0
    t = np.clip(((XX - x0) * dx + (YY - y0) * dy) / max(dx * dx + dy * dy, 1e-6), 0, 1)
    return np.hypot(XX - x0 - t * dx, YY - y0 - t * dy) <= ra + (rb - ra) * t


def stroke(T, a, b, name, step):
    """A line one pixel thick."""
    n = int(max(abs(b[0] - a[0]), abs(b[1] - a[1])) + .5) or 1
    for i in range(n + 1):
        T.dot(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n, name, step)


# ---- the mountains: a crest from left to right, and ribs that run down from it, each lit on its right side and in shade on its left
FAR = {True: [(8, 18), (14, 13), (18, 10), (22, 5), (24, 6), (27, 10), (31, 7), (34, 3), (37, 6), (40, 11), (45, 14), (52, 20)],
       False: [(8, 33), (14, 31), (19, 29), (22, 27), (25, 29), (30, 30), (34, 28), (37, 27), (40, 29), (44, 27), (47, 22), (49, 18), (51, 16), (53, 19), (56, 23), (59, 28)]}
LEFT = {True: ([(0, -4), (3, 0), (6, 3), (9, 9), (12, 11), (15, 16), (19, 18), (23, 23), (27, 26)],
               [[(-9, -4), (-3, 26)], [(0, -4), (3, 10), (4, 26)], [(6, 2), (8, 14), (12, 26)], [(12, 10), (16, 18), (19, 26)], [(19, 17), (25, 26)]]),
        False: ([(0, 6), (2, 9), (4, 12), (6, 18), (9, 21), (12, 27), (16, 29), (20, 33), (23, 35)],
                [[(-9, 5), (-4, 35)], [(0, 6), (2, 18), (2, 35)], [(5, 14), (7, 24), (10, 35)], [(11, 25), (15, 35)], [(16, 28), (21, 35)]])}
RIGHT = {True: ([(36, 26), (39, 22), (43, 20), (46, 14), (49, 12), (52, 6), (55, 4), (58, -2), (63, -6)],
                [[(41, 20), (36, 26)], [(46, 13), (43, 20), (42, 26)], [(52, 6), (50, 16), (50, 26)], [(58, -2), (57, 12), (59, 26)], [(66, -6), (66, 26)]]),
         False: ([(41, 35), (45, 33), (48, 29), (51, 27), (54, 21), (57, 18), (59, 12), (61, 10), (63, 5)],
                 [[(46, 32), (43, 35)], [(51, 26), (50, 35)], [(56, 19), (54, 27), (55, 35)], [(61, 9), (60, 22), (62, 35)], [(68, 5), (68, 35)]])}


def flank(T, on, ribs, name, sun, shade, seed):
    """Folds in two tones: to the right of each rib its sunny side, narrower or wider by the row, then its shade."""
    X = np.array([np.interp(YY[:, 0], [q[1] for q in r], [q[0] for q in r]) for r in ribs])
    gap, frac = np.full((N, N), 1e9), np.ones((N, N))
    for i in range(len(ribs)):
        d = XX - X[i][:, None]
        wide = (X[i + 1] - X[i])[:, None] if i + 1 < len(ribs) else np.full((N, 1), 9.0)
        m = (d >= 0) & (d < gap)
        gap[m], frac[m] = d[m], (d / np.maximum(wide, 1))[m]
    n = vn(XX / 1.6, YY / 1.1, 1.0, seed) - .5
    lit = frac + .35 * (vn(XX * 0 + 2.0, YY / 2.2, 1.0, seed + 3) - .5) < .46
    T.put(on, name, whole(np.where(lit, sun, shade) + 1.0 * n, 2))


def mountains(T, art):
    H = PLAN[art]['shore']
    crest = curve(FAR[art], XX)
    far = (YY >= np.round(crest)) & (YY <= H)
    v = 2.4 + 1.4 * np.clip((YY - crest) / 14.0, 0, 1) + .8 * (vn(XX / 1.7 + YY / 3.0, YY / 2.4, 1.0, 5) - .5)
    T.put(far, 'it_comosnow', whole(v, 2))
    rise = crest - np.roll(crest, 1, 1)                                       # what falls away to the right faces the sun
    deep = np.minimum(6.0, (6.0 if art else 3.4) - (crest - (3 if art else 26)) * .55) + 3.0 * (vn(XX / 1.2, XX * 0, 1.0, 8) - .5)
    snow = far & (YY < np.round(crest + deep))
    T.put(snow, 'it_comosnow', whole(np.where(rise > 0, 8.4, 5.6), 2))
    for table, sun, shade, seed in ((RIGHT, 4.6, 2.2, 31), (LEFT, 6.6, 3.2, 21)):
        c, ribs = table[art]
        on = (YY >= np.round(curve(c, XX))) & (YY <= H) & ((XX <= c[-1][0]) if table is LEFT else (XX >= c[0][0]))
        flank(T, on, ribs, 'it_comoslope', sun, shade, seed)


# ---- the village at the foot of the left mountain: left column, foot (rows above the shore), width, height, plaster, step
HOUSES = [(12, 5, 4, 4, 'it_plasterrose', 5.0), (6, 6, 4, 5, 'it_plasterochre', 5.4), (1, 6, 4, 4, 'it_plastercream', 4.4), (9, 3, 4, 5, 'it_plastercream', 4.8), (3, 3, 4, 5, 'it_plasterochre', 5.8),
          (14, 1, 4, 4, 'it_plasterochre', 5.4), (10, 0, 4, 4, 'it_plasterochre', 6.2), (6, 0, 4, 5, 'it_plasterrose', 5.6), (0, 0, 5, 5, 'it_plasterochre', 5.2)]


def village(T, art):
    H = PLAN[art]['shore']
    for k, (x, up, w, h, name, v) in enumerate(HOUSES):
        f = H - up
        T.put(box(x, f - h + 1, x + w - 1, f), name, whole(v - 1.8 * (XX == x), 2))
        T.put(box(x - (k % 3 == 0), f - h, x + w - 1, f - h), 'it_tile', 5.8 - .8 * (k % 2))
        T.dot(x + 1 + k % 2, f - h + 2 + (k % 4 == 1), 'it_shutter_green', 2.6)
        if k % 3 == 1:
            T.dot(x + 2, f, 'it_shutter_green', 1.8)
    T.put(box(0, H + 1, 18, H + 1), 'it_honeystone', whole(4.6 - .8 * (XX % 7 == 3), 2))


# ---- the lake. Strokes slide to the right, because the picture travels with the boats: one pixel a pose, two while the wave runs
SLIDE = [sum(2 if 8 <= q < 24 else 1 for q in range(p)) for p in range(BEATS + 1)]          # 48 columns a loop, the strokes' own repeat


def lake(T, art, p):
    H, F, R = (PLAN[art][k] for k in ('shore', 'ferry', 'rim'))
    on = YY > H
    t = np.clip((YY - H) / (N - 1.0 - H), 0, 1)
    s = SLIDE[p % BEATS]
    near = pvn((XX - s) / 6.0, YY / 1.0, 8, 51)
    mid = pvn((XX - s // 2) / 6.0, YY / 1.0, 4, 52)
    far = vn(XX / 7.0, YY / 1.0, 1.0, 53)
    n = np.where(YY > F + 9, near, np.where(YY > F + 1, mid, far))
    T.put(on, 'it_comoblue', whole(3.7 - 1.2 * t + np.where(n > .66, .9, 0) - np.where(n < .3, .5, 0), 4))
    # the far shore in the water: the village's ochre, the shade of the right mountain, a little gold sky between them
    for y in range(H + 1, H + 6):
        d = y - H
        for x in range(N):
            m = vn(np.array([x / 3.4]), np.array([y * 1.0]), 1.0, 57)[0]
            if x < 20 - d and m > .38 + .06 * d and d > 1:
                T.dot(x, y, 'it_plasterochre', 3.4 - .2 * d)
            elif x > 40 + d and (d == 1 or m > .26 + .09 * d):
                T.dot(x, y, 'it_comoslope', 2.0)
            elif 21 < x < 39 and m > .42 + .07 * d:
                T.dot(x, y, 'it_comoblue', 8.2 - .4 * d)


# ---- the ferry's own waves: where each crest stands on the row of the rowing boat's edge, by pose, and how high it is
CREST = [
    {5: 82, 6: 75, 7: 68, 8: 60, 9: 52, 10: 45, 11: 39, 12: 33, 13: 28, 14: 23, 15: 18, 16: 13, 17: 8, 18: 2, 19: -4, 20: -11, 21: -18, 22: -26},
    {7: 86, 8: 80, 9: 74, 10: 67, 11: 61, 12: 57, 13: 54, 14: 52, 15: 50, 16: 48, 17: 46, 18: 44, 19: 41, 20: 37, 21: 32, 22: 26, 23: 20, 24: 13, 25: 6, 26: -1, 27: -8, 28: -16, 29: -24},
    {10: 88, 11: 82, 12: 78, 13: 75, 14: 73, 15: 71, 16: 69, 17: 67, 18: 65, 19: 62, 20: 58, 21: 53, 22: 47, 23: 41, 24: 34, 25: 27, 26: 20, 27: 13, 28: 5, 29: -3, 30: -12, 31: -21},
]
HIGH = [2.0, 3.6, 2.4]
SLANT = 1.7


def heave(x, row, art, p):
    """How high the ferry's waves lift the water at a column and a row, in rows; each crest runs slantwise from the ferry's stern toward us."""
    out = 0.0
    for c, h in zip(CREST, HIGH):
        if p in c:
            d = x - (c[p] + SLANT * (row - PLAN[art]['rim']))
            out = out + h * np.exp(-(d / 6.6) ** 2)
    return out


def waves(T, art, p):
    F = PLAN[art]['ferry']
    on = T.isa('it_comoblue') & (YY > F + 2)
    fade = np.clip((YY - F - 2) / 8.0, 0, 1)
    here, ahead = heave(XX, YY, art, p), heave(XX - 3, YY, art, p)
    side = (here - heave(XX + 3, YY, art, p))                                 # what falls away to the right lies in the sun
    T.lift(on, whole(fade * np.clip(.8 * side + .2 * here, -1.3, 1.8), 4))
    top = on & (here > 1.2) & (here >= ahead) & (here >= heave(XX + 1, YY, art, p)) & (here > heave(XX - 1, YY, art, p))
    T.lift(top & (fade > .3), .7)
# ---- the ferry, 28 columns long, its bow to the left. W white in the sun, w its shade, g glass, G a lighter pane, b the dark foot of the hull, d the deck under the people
FERRY = ['....WWWWWW..................',
         '....wgggGw..................',
         '....wgggGw..................',
         '....wWWWWw..................',
         '....wWWWWw..................',
         '..WWWWWWWWWWWWWWWWWWWWWWWW..',
         '..wwggggggGgggggggGgggggww..',
         '..wwggggggGgggggggGgggggww..',
         'WWWWWWWWWWWWWWWWWWWWWWWWWWWW',
         '.WWWWWWWWWWWWWWWWWWWWWWWWWWw',
         '..wwwwwwwwwwwwwwwwwwwwwwwwww',
         '...bbbbbbbbbbbbbbbbbbbbbbbb.']
SHIP = dict(W=('it_swan', 7.0), w=('it_swan', 4.6), g=('it_glass', 4.4), G=('it_glass', 5.6), b=('it_slate', 2.4), d=('it_slate', 3.0))
# those at the rail: column on the ferry, height, coat, skin, hair
RAIL = [(11, 6, ('it_paint_red', 5.0), 3.4, ('it_hair', .6)), (16, 5, ('it_neonaqua', 5.4), 6.6, ('it_hair', 3.4)), (21, 6, ('it_paint_yellow', 6.0), 4.8, ('it_hair', 1.0))]


def ferry(T, art, p):
    x, y = SHIP_AT[p], PLAN[art]['ferry']
    cheer = at_pose(CHEER, p)
    deck = y - 7                                                              # the row above the cabin's roof
    for k, (at, tall, coat, tone, hair) in enumerate(RAIL):
        late = (0, 2, 1)[k]
        left = at_pose(LOOK, max(0, p - late)) == 'ahead'
        cx, top = x + at, deck - tall + 1
        T.put(box(cx, deck - 2, cx + 2, deck), *coat)
        T.put(box(cx + 2, deck - 2, cx + 2, deck - 2), coat[0], coat[1] + 1.2)
        T.put(box(cx, top, cx + 2, top + tall - 4), 'it_skin', tone)
        T.put(box(cx, top, cx + 2, top), *hair)
        T.dot(cx + (2 if left else 0), top + 1, *hair)
        if cheer == 'up' or cheer == 'one' and k == 1:                        # an arm up on the side where the rower is
            i = cx - 1 if left else cx + 3
            T.dot(i, deck - 2, *coat)
            T.dot(i, deck - 3, *coat)
            T.dot(i, deck - 4, 'it_skin', tone + .8)
    T.put(box(x + 10, deck - 1, x + 25, deck - 1), 'it_swan', 7.6)            # the rail before them
    for i in (10, 14, 19, 25):
        T.dot(x + i, deck, 'it_swan', 6.0)
    T.sprite(FERRY, x, y, SHIP)
    go = at_pose(SPEED_AT, p)                                                 # full, slow
    T.put(box(x + 2, y + 1, x + 26, y + 1) & T.isa('it_comoblue'), 'it_comoblue', 1.2)
    foam = ('it_foam', 7.2)
    if go == 'full':
        for i, j in ((0, -1), (0, 0), (1, 0), (2, 0), (-1, 1), (0, 1), (1, 1), (3, 1), (4, 1)):
            T.dot(x + i, y + j, *foam)
    else:
        for i, j in ((1, 0), (0, 1), (1, 1)):
            T.dot(x + i, y + j, 'it_foam', 5.6)
    for i in range(28, 64):                                                   # the churned track behind it, torn and paler near the stern
        if x + i > 63:
            break
        for j in (0, 1, 2):
            n = _hash((i - (p // 2 if go == 'full' else 0)) // 5, j, 77)
            if n > (.25 if go == 'full' else .5) + .018 * (i - 28) + .12 * (j == 0):
                T.dot(x + i, y + j, 'it_comoblue', 6.4 - .06 * (i - 28) - .8 * j)


# ---- the rower
def skin(v):
    return dict(s=('it_skin', v), l=('it_skin', v + .9), S=('it_skin', v - .9), n=('it_skin', v + 1.5), m=('it_skin', v - 1.8), d=('it_skin', v - 1.8), c=('it_skin', v - .8), e=('it_hair', 0), w=('it_skin', v + 2.6))


TONE = 4.4
INK = dict(skin(TONE), h=('it_hair', 1.0), H=('it_hair', 2.6), k=('it_neonrose', 6.6), K=('it_neonrose', 7.8), j=('it_neonrose', 4.8))
VEST, SLEEVE, CUFF, HAND, LEGS = ('it_cloth_yellow', 5.2), ('it_cloth_white', 6.4), ('it_neonrose', 6.4), ('it_skin', TONE + .4), ('it_cloth_plum', 4.0)
WOOD, OAR = 'it_varnish', ('it_honeywood', 7.0)
HEADS = {
    'side': ['...kkkk...',
             '..kkKKkk..',
             '.kkkkkkkk.',
             'jkkkkssss.',
             'hhhhsssll.',
             'HhhSsssel.',
             'hhhSsssssn',
             '.hhSsssss.',
             '...ssssm..',
             '...Sssss..',
             '....SSs...'],
    'over': ['...kkkk...',                                                    # turned toward us and on to the left: a look over the shoulder
             '..kkKKkk..',
             '.kkkkkkkkj',
             '.sssskkkkh',
             '.lssssshhh',
             '.lesSesShh',
             '.nssssssSh',
             '.sssssssh.',
             '..smcssS..',
             '..sssssS..',
             '....SSs...'],
}


def head(T, kind, eye, mood, x, y):
    """A head whose neck ends at (x, y)."""
    r = [list(q) for q in HEADS[kind]]
    es = [(j, i) for j, q in enumerate(r) for i, ch in enumerate(q) if ch == 'e']
    if eye == 'shut':
        for j, i in es:
            r[j][i] = 'd'
    elif eye == 'wide' and kind == 'side':
        r[4][7] = 'e'
        r[5][6] = 'w'
    elif eye == 'up' and kind == 'side':
        r[5][7], r[4][7] = 's', 'e'
    if kind == 'side':
        if mood == 'glad':
            r[8][6], r[7][5] = 'm', 'c'
        elif mood == 'open':
            r[8][6], r[9][7] = 'm', 'm'
            r[8][7] = 'm'
        elif mood == 'puff':
            r[8][7], r[8][6] = 'm', 's'
    T.sprite([''.join(q) for q in r], int(round(x)) - 5, int(round(y)), INK)


def edge(T, on, up, down):
    """Light along the upper edge of a limb and shade along its lower one, in runs, never a lone dot."""
    a, b = on & ~shifted(on, 0, 1), on & ~shifted(on, 0, -1)
    T.lift(a & (shifted(a, 1, 0) | shifted(a, -1, 0)), up)
    T.lift(b & (shifted(b, 1, 0) | shifted(b, -1, 0)), down)


def arm(T, a, b, dim=0.0, bend=2.0, up=False):
    """An arm from the shoulder a to the hand b, its elbow hanging, or lifted."""
    a, b = np.array(a, float), np.array(b, float)
    e = (a + b) / 2 + (0, (-1 if up else 1) * bend * max(0, 1 - np.hypot(*(b - a)) / 13.0) + (0 if up else .4))
    on = thick(a, e, 1.6, 1.3) | thick(e, b, 1.3, 1.05)
    T.put(on, SLEEVE[0], SLEEVE[1] - dim)
    edge(T, on, .8, -1.6)
    d = (b - e) / max(1e-6, np.hypot(*(b - e)))
    T.put(thick(b - d * .3, b, 1.05, 1.05), CUFF[0], CUFF[1] - dim)
    h = b + d * 1.5
    x, y = int(round(h[0] - .5)), int(round(h[1] - .5))
    T.put(box(x, y - up, x + 1, y + 1), HAND[0], HAND[1] - .5 * dim)
    T.lift(box(x, y - up, x + 1, y - up), .7)


class Boat:
    """The rowing boat's frame at a pose: its place, how high the water lifts it and how the water tips it. Points are (columns right of the seat, rows below the boat's edge)."""

    def __init__(self, art, p):
        P = PLAN[art]
        self.art, self.x, self.rim, self.deep, self.tall = art, BOAT_AT[p], P['rim'], P['deep'], P['tall']
        self.up, self.tilt = at_pose(LIFT, p)

    def __call__(self, x, y):
        return self.x + x, self.rim - self.up + y + self.tilt * x


def keel(B):
    """The lowest row of the hull in each column."""
    u = XX[0] - B.x
    q = (u + 23) / 40.0
    low = np.round(B.rim - B.up + B.tilt * u + B.deep - B.deep * np.clip(1 - q / .34, 0, 1) ** 1.4 * 1.2 - 3.4 * np.clip((q - .68) / .32, 0, 1) ** 1.5)
    return np.median([np.roll(low, i) for i in range(-2, 3)], 0)              # no lone foot under the keel


def ok_columns(B):
    return (XX[0] >= B.x - 23) & (XX[0] <= B.x + 17)


def hull(T, B, part):
    """A slim boat of varnished wood, its bow to the left: first the far edge and the inside, then the near side over the rower's legs."""
    x0, x1 = -23, 17
    u = XX - B.x
    ok = (u >= x0) & (u <= x1)
    q = (u - x0) / (x1 - x0)
    sheer = 3.2 * np.clip(1 - q / .34, 0, 1) ** 1.6 + 1.6 * np.clip((q - .76) / .24, 0, 1) ** 1.4
    top = np.round(B.rim - B.up + B.tilt * u - sheer)
    low = np.repeat(keel(B)[None], N, 0)
    if part == 'back':
        back = ok & (q > .10) & (q < .97) & (YY >= top - 2) & (YY < top)
        T.put(back, WOOD, whole(np.where(YY == top - 2, 4.8, 3.4), 2))
        return
    side = ok & (YY >= top) & (YY <= low)
    v = (YY - top) / np.maximum(low - top, 1)
    T.put(side, WOOD, whole(5.4 - 2.6 * np.clip(v - .2, 0, 1), 2))
    T.put(side & (YY == low), WOOD, 2.6)
    T.put(side & (YY == top), WOOD, 7.0)
    T.put(side & (YY == top + 2) & (q > .1), WOOD, 3.6)
    under = ok & (YY > low) & (YY <= low + 1) & (q > .12) & T.isa('it_comoblue')
    T.put(under, 'it_comoblue', .8)


def oars(T, B, part, swing, wet):
    """One oar for each side, turning on the boat's edge. swing: where the blade points, -1 toward the bow, 1 toward the stern; wet: whether the blade is in the water. Never upright and never level."""
    if swing == 'in':                                                         # both drawn in, the blades over the stern
        if part == 'near':
            stroke(T, B(5, -1), B(20, -5), *OAR)
            T.put(thick(B(20, -5), B(23, -5.8), .9, .9), OAR[0], 6.2)
        elif part == 'far':
            stroke(T, B(6, -3), B(18, -8), OAR[0], 5.4)
            T.put(thick(B(18, -8), B(21, -9.2), .8, .8), OAR[0], 5.0)
        return
    lock = 6
    if part == 'near':
        a, b = B(lock - 4.6 * swing, -3.4), B(lock + 13 * swing, (PLAN[B.art]['dip'] if wet else 2.6) + 3.0 * (1 - abs(swing)))
        stroke(T, a, b, *OAR)
        k = B(lock, 0)
        T.dot(k[0], k[1], 'it_steel', 2.0)
        s = np.sign(swing)
        T.put(thick(b, (b[0] + 2.4 * s, b[1] + 1.0), .9, 1.0), OAR[0], 6.0)
        if wet:
            for i in (-2, -1, 0, 1, 2, 3):
                T.dot(b[0] + s * 2 + i, b[1] + 2, 'it_foam', 6.6)
        elif wet is None:
            T.dot(b[0] + s, b[1] + 3, 'it_foam', 6.0)
    else:
        a, b = B(lock + 1 - 3.0 * swing, -4.6), B(lock + 1 + 14 * swing, (-6.0 if wet else -8.6))
        stroke(T, B(lock + 1, -2.6), b, OAR[0], 5.6)
        s = np.sign(swing)
        T.put(thick(b, (b[0] + 2.4 * s, b[1] - .6), .8, .8), OAR[0], 5.0)


# a stroke. lean: the shoulders' columns from the hip, toward the stern; swing and wet of the oars; hands: columns and rows from the hip
WORK = {
    'catch': (4.0, -.95, True, (11.0, -4.4)),
    'pull': (1.4, -.42, True, (8.4, -4.8)),
    'draw': (-1.6, .42, True, (5.0, -5.0)),
    'finish': (-3.4, .95, True, (2.2, -5.2)),
    'back': (-.6, .60, None, (4.8, -5.2)),
    'reach': (2.8, -.60, None, (8.8, -5.0)),
    'hold': (-1.6, .95, None, (2.6, -5.0)),
    'lean': (-3.6, 'in', None, (3.4, -3.4)),
    'ride': (-6.0, 'in', None, None),
    'wave': (-6.0, 'in', None, None),
    'wave2': (-6.0, 'in', None, None),
    'sit': (-1.0, 'in', None, (5.0, -3.0)),
}


def rower(T, art, p):
    B = Boat(art, p)
    kind, look, eye, mood = at_pose(ROW, p)
    lean, swing, wet, hands = WORK[kind]
    hull(T, B, 'back')
    oars(T, B, 'far', swing, wet)
    tall = B.tall - .10 * lean * lean * (1 if abs(lean) < 5 else .75)
    sh = B(lean, 1 - tall)
    hip = B(0, 1)
    knee = B(6.5, -2.4 if swing != 'in' else -3.4)
    if hands:
        T.put(thick(B(.5, .5), knee, 1.6, 1.3) | thick(knee, B(10, 1), 1.3, 1.1), *LEGS)
        T.lift(thick(B(1, -1), knee, .6, .6), 1.0)
    if hands:
        arm(T, (sh[0] + 1.2, sh[1] + 1.2), B(hands[0] + .8, hands[1] - 1.0), 1.8)
    elif kind != 'ride':
        x = 7.6 if kind == 'wave' else 5.8
        arm(T, (sh[0] + 1.6, sh[1] + 1.4), (sh[0] + 1.6 + x, sh[1] - (4.6 if kind == 'wave' else 5.6)), .6, 1.0, True)
    # the body: chest and back, the life vest over a pale shirt
    a, b = np.array(sh), np.array(hip)
    trunk = thick(a + (0, 1.4), b, 3.1, 2.7) & (YY >= sh[1] - .4)
    T.put(trunk, *VEST)
    T.lift(trunk & ~shifted(trunk, 1, 0), -1.4)
    T.lift(trunk & ~shifted(trunk, -1, 0), 1.0)
    belt = trunk & (np.round(YY - (a[1] + 6 + B.tilt * (XX - a[0]))) == 0)
    T.lift(belt, -1.8)
    nx = lean * .28 + (0 if abs(lean) < 5 else -.3)
    hd = (sh[0] + nx + .6, sh[1] - 0)
    if kind in ('ride', 'wave', 'wave2'):                                     # the near arm behind the head
        T.put(thick((sh[0] - 1, sh[1] + 1.4), (sh[0] - 6, sh[1] - 1.6), 1.6, 1.3) | thick((sh[0] - 6, sh[1] - 1.6), (sh[0] - 4, sh[1] - 3.4), 1.3, 1.1), *SLEEVE)
        T.put(thick((sh[0] - 5, sh[1] - 3.2), (sh[0] - 4.4, sh[1] - 3.8), 1.0, 1.0), *CUFF)
    head(T, look, eye, mood, *hd)
    hull(T, B, 'front')
    oars(T, B, 'near', swing, wet)
    if hands:
        arm(T, (sh[0] - .2, sh[1] + 1.8), B(*hands), 0.0)
    if not hands:                                                             # feet up on the stern seat, over the oars
        T.put(thick(B(4.5, -.6), B(10.5, -3.4), 1.5, 1.2) & (YY < np.round(B.rim - B.up + B.tilt * (XX - B.x))), *LEGS)
        f = B(12, -4)
        x, y = int(round(f[0])), int(round(f[1]))
        T.put(box(x, y - 2, x + 1, y + 1), 'it_cloth_white', 7.0)
        T.put(box(x + 1, y - 2, x + 1, y + 1), 'it_neonrose', 6.4)
    fast = 11 <= p <= 19
    skirt = {int(x): int(y) for x, y in zip(XX[0][ok_columns(B)], keel(B)[ok_columns(B)])}   # water thrown up along the bow
    for i, (x, y) in enumerate(sorted(skirt.items())[:11 if fast else 6]):
        T.dot(x, y + 1, *(('it_foam', 6.6) if fast else ('it_comoblue', 5.8)))
        if fast and i < 3:
            T.dot(x - 2, y + 1, 'it_foam', 6.6)
# ---- the tale by pose
SHIP_AT = dict(enumerate([14, 14, 14, 14, 14, 14, 14, 14, 14, 16, 16, 18, 18, 20, 22, 22, 23, 23, 25, 23, 21, 21, 21, 19, 17, 17, 17, 17, 16, 16, 15, 15]))
BOAT_AT = dict(enumerate([45, 45, 45, 45, 45, 45, 45, 45, 44, 44, 42, 42, 41, 40, 39, 37, 36, 34, 34, 34, 35, 36, 37, 37, 38, 40, 41, 41, 41, 43, 45, 45]))
# how many rows the water lifts the boat, and how it tips it, in rows for each column
LIFT = {0: (0, 0), 8: (1, 0), 10: (2, -.06), 19: (2, -.03), 22: (1, .06), 26: (0, 0)}
SPEED_AT = {0: 'full', 9: 'slow', 22: 'full'}
LOOK = {0: 'behind', 14: 'ahead', 25: 'behind'}                               # where those at the rail look for the rower
CHEER = {0: 'none', 3: 'one', 5: 'none', 14: 'one', 16: 'up', 20: 'one', 22: 'none'}
# the rower: what the body does, the head, the eye, the mouth
ROW = {0: ('catch', 'side', 'on', 'puff'), 1: ('pull', 'side', 'on', 'puff'), 2: ('draw', 'side', 'on', 'flat'), 3: ('back', 'over', 'on', 'flat'), 4: ('reach', 'over', 'on', 'flat'), 5: ('catch', 'side', 'on', 'puff'),
       6: ('pull', 'side', 'on', 'puff'), 7: ('draw', 'side', 'wide', 'open'), 8: ('hold', 'side', 'wide', 'open'), 9: ('sit', 'side', 'wide', 'open'), 11: ('lean', 'side', 'on', 'glad'), 12: ('ride', 'side', 'shut', 'glad'),
       15: ('wave', 'side', 'on', 'glad'), 16: ('wave2', 'side', 'on', 'glad'), 17: ('wave', 'side', 'on', 'glad'), 18: ('wave2', 'side', 'on', 'glad'), 19: ('ride', 'side', 'on', 'glad'), 21: ('lean', 'side', 'on', 'flat'),
       23: ('sit', 'side', 'on', 'flat'), 24: ('sit', 'over', 'on', 'flat'), 25: ('hold', 'side', 'on', 'flat'), 27: ('reach', 'side', 'on', 'flat'), 28: ('catch', 'side', 'on', 'puff'), 29: ('pull', 'side', 'on', 'puff'),
       30: ('draw', 'side', 'on', 'puff'), 31: ('reach', 'side', 'on', 'flat')}


def scene(p, art):
    p %= BEATS
    im = np.zeros((N, N, 3))
    T = Tones()
    T.put(YY >= 0, 'it_lakesky', whole(sky_steps(SKY[art], YY), 4))
    mountains(T, art)
    village(T, art)
    lake(T, art, p)
    waves(T, art, p)
    ferry(T, art, p)
    rower(T, art, p)
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the lake and the boats')


if __name__ == '__main__':
    skies = {'late sun': [(y, pk.shade('it_lakesky', s)) for y, s in SKY[False] if y < 26]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
