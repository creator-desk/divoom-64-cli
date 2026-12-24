"""custard-stand-snow: a child's scoop of frozen custard tips off its cone into a mitten, and the rest of the queue wants it that way too; Wisconsin, for Tuesday 23 January 2029, on a 64x64 LED panel.

The picture. A low custard stand in the style of the fifties on a snowy January night. Its flat roof juts out over the queue and climbs to the right, with snow on top and three neon tubes along the edge, rose, aqua and butter. The tubes burn steadily. Under the roof the hatch is lit: a steel machine lets a thick ribbon of yellow custard down into its pan, and a server in a paper cap leans on the counter beside a stack of cones. Three people wait in thick coats: a child in a violet coat and a red hat, an elder in a magenta coat, a tall one in a quilted blue jacket and an orange hat. The neon and the hatch colour the trodden snow rose, butter and aqua. Behind stand dark spruces. Snow falls everywhere, tinted near the tubes and blue further off.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses; even poses show one frame, odd poses two). The child holds up a cone (0-2) and licks it, and the lick pushes the scoop over (3-5). It falls (6-7) and lands whole in the other mitten (8). All four hold their breath, and no breath shows in the cold (6-13). The child looks at the empty cone, then at the mitten, licks it, and everybody breathes out (14). It is good: a nod (16). So the elder leaves the cones alone and holds out a mitten (17-22). The server looks at the stack of cones and shrugs (19-22). The tall one takes off the hat and holds it out upside down (20-29), which is a much larger helping. The elder gets a scoop in the mitten (24-25) and eats it (26-31).

How the loop closes. The child has licked the mitten empty (21) and holds up the empty cone again (25). The server looks at the hat (26), dips a scoop and puts it on the child's cone (27-29). The tall one is sad about that and puts the hat back on (29-31). Nobody changes places, and all that is eaten is seen eaten. The child has a full cone and will lick it again. Each flake falls 32 rows in a round, two to a lane, so each ends where the one below it began; the ribbon moves by whole repeats of its folds.

The face. The roof lies 15 rows lower and is thinner, so clock and date stand in the open night sky with the light text pair. Flakes keep off the box of the text. A dark rim parts the raised hat from the tubes behind it. The tale is the same in both versions.

Facts, from written sources (Encyclopedia of Milwaukee, University of Wisconsin-Milwaukee, on frozen custard; Milwaukee Magazine, "Frozen Custard Forever"; Travel Wisconsin, the state's tourism office, on the history of frozen custard and on one of the old stands; Wikipedia on frozen custard). Custard came to the state's stands after the world's fair in Chicago in 1933, and the oldest stand dates from 1938. Egg yolk makes it custard, at least 1.4 per cent of it by weight in yolk solids. It is frozen in a barrel and comes slowly out of the front of the machine as a tongue, and the stands put the machines where the customers can see them. The scoops go onto the cones by hand, by people in white aprons and paper hats. One of the old stands keeps its look of the early fifties, with neon, and is open all year.

Sizes. About 18 px to the metre in the queue: the tall one is 32 px (1.8 m), the elder 29 px (1.6 m), the child 19 px (1.05 m), the counter 14 px (0.8 m). The roof's underside hangs about 2.5 m up in the art.

Where it departs from them. Cone and scoop are 10 px, three times too large beside the people, since a true one would be 3 px. A scoop would not land whole, and nobody is served in a mitten. The roof is about 3 m long, because the stand runs out of the picture on the left; a real one is several times wider. On the face the roof hangs lower than the tall one's raised hand. No real place is meant: no name, no sign, no menu.

Helpers: `at_pose`, `thick`, `edge`, `night`, `pools`, `stand`, `machine`, `cones`, `canopy`, `shine`, `snow`, `head`, `coat`, `sleeve`, `scoop`, `palm`, `cone`, `server`, `server_arm`, `queue`, `shadows`, `breath`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'custard-stand-snow'
FRAMES, SPEED = 48, 200
META = {"title": "Custard in January", "category": "creative",
        "description": "Neon glows on falling snow at a frozen custard stand on a January night in Wisconsin. A child's scoop tips off its cone and lands whole in a mitten. The child licks the mitten and nods, so the next in line holds out a mitten too, and the one behind a whole hat. "
                       "#frozencustard #wisconsin #pixelart"}
# the series' light text pair, on a night sky
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- made for this design
    'wi_custard': pk.make_ramp(['#7A4A2C', '#BC8236', '#EBBE54', '#FBDB7C', '#FFEDAA', '#FFF9DA']),
    'wi_enamel': pk.make_ramp(['#081C2C', '#0E3A48', '#1C6468', '#44988E', '#90CCB6', '#E2F6E2']),
    'wi_neonbutter': pk.make_ramp(['#2A1026', '#6E3420', '#C47C1C', '#F8C43C', '#FFE896', '#FFFCE6']),
    'wi_parlour': pk.make_ramp(['#4A2838', '#8A5048', '#C68C60', '#EEC488', '#FCE4B4', '#FFF8E0']),
    'wi_waffle': pk.make_ramp(['#48201E', '#80421F', '#BE7430', '#E0A052', '#F4C888', '#FFEBC4']),
    # ---- from the opener of the series
    'wi_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'wi_cloth_rust': pk.make_ramp(['#30162E', '#6A2C32', '#A84E32', '#D67C48', '#F4B07C', '#FFE2BE']),
    'wi_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'wi_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'wi_floodnight': pk.make_ramp(['#060C22', '#101E46', '#203C74', '#4C74A8', '#9EC0DC', '#F2F6F2']),
    'wi_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'wi_iron': pk.make_ramp(['#1C1626', '#3C2A34', '#6A4238', '#9E6444', '#D09468', '#F6D2A2']),
    'wi_neonaqua': pk.make_ramp(['#06182E', '#0A4660', '#128C9C', '#3CCEC8', '#98F0DE', '#EEFFF6']),
    'wi_neonrose': pk.make_ramp(['#240A34', '#6A1458', '#C82478', '#FF5C98', '#FFA8BC', '#FFECE8']),
    'wi_nightsnow': pk.make_ramp(['#101A3C', '#20305A', '#384E7C', '#5C76A0', '#92A6C2', '#D4DCE4']),
    'wi_parka': pk.make_ramp(['#3A0C2A', '#7A142C', '#C0242C', '#E8443A', '#FA8464', '#FFD0B0']),
    'wi_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'wi_spruce': pk.make_ramp(['#08121E', '#10262E', '#1E3E42', '#3E6264', '#809CA6', '#DAE4EA']),
    'wi_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'wi_vat': pk.make_ramp(['#141C2C', '#38485E', '#647A90', '#98AEBC', '#CAD8DC', '#F8FAF4']),
    'wi_whiteice': pk.make_ramp(['#3C4E86', '#6088B4', '#94BAD6', '#C6DCEA', '#E8EEF0', '#FFFBF0']),
})
# drawn in quarter steps
FINE = ('wi_floodnight', 'wi_nightsnow', 'wi_whiteice',)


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
# foot: the row the queue stands on; every row below is counted from it, so both versions share one drawing. top, slope: where the canopy's upper edge lies at the left border and how fast it climbs; end: its last column;
# bands: what lies at each row of its edge, from the top; under: rows of its lit underside; wall: rows by which the window is taller than on the face; sky: steps by row
PLAN = {
    True: dict(foot=59, top=12.4, slope=.11, end=55, bands='ssddPddAddBd', under=5, wall=11, sky=[(0, .6), (10, 1.6), (22, 3.0), (42, 4.6)]),
    False: dict(foot=62, top=27.4, slope=.055, end=52, bands='sdPdAdBd', under=1, wall=0, sky=[(0, .8), (12, 1.6), (25, 3.0), (32, 3.8), (44, 4.8)]),
}
TUBES = {'P': 'wi_neonrose', 'A': 'wi_neonaqua', 'B': 'wi_neonbutter'}
COUNTER = 14                                                                    # the counter's top, in rows above the feet


def at_pose(table, p):
    """The last entry of a table at or before a pose."""
    return table[max(q for q in table if q <= p)]


def thick(a, b, ra, rb):
    """A straight limb between two (column, row) points, with a radius at each end."""
    ax, ay = a
    dx, dy = b[0] - ax, b[1] - ay
    t = np.clip(((XX - ax) * dx + (YY - ay) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
    return np.hypot(XX - ax - t * dx, YY - ay - t * dy) <= ra + (rb - ra) * t


def edge(art, x):
    """The canopy's upper edge at a column."""
    P = PLAN[art]
    return np.round(P['top'] - P['slope'] * np.minimum(np.asarray(x, float), P['end'] - 4))


# ---- night, trees, lot
SPRUCE = ['....a....',
          '...aa....',
          '...aab...',
          '..saab...',
          '..aaabb..',
          '.aaabb...',
          '..saabb..',
          '.aaaabbb.',
          'ssaaabb..',
          '.aaaabbbb',
          'aasaaabb.',
          '.aaaabbbb']
GROVE = [(57, 0, 0), (50, 2, 2), (43, 1, 4), (36, 2, 3), (29, 0, 5), (23, 2, 4), (63, 1, 3)]        # column, rows lower, rows cut off the foot: the trees behind the lot


def night(T, art):
    P = PLAN[art]
    f = P['foot']
    T.put(np.ones((N, N), bool), 'wi_floodnight', whole(sky_steps(P['sky'], YY), 4))
    ink = dict(a=('wi_spruce', 2.0), b=('wi_spruce', 1.2), s=('wi_nightsnow', 5.0))
    for x, low, cut in GROVE:
        T.sprite(SPRUCE, x - 4, f - 17 + low, ink)
    back = f - 17 + np.round(1.2 * (vn(XX / 11.0, 0 * XX, 1.0, 7) - .5))
    d = YY - back
    v = 4.6 - .02 * d + .9 * (vn(XX / 13.0, YY / 3.0, 1.0, 8) - .5)
    T.put(d >= 0, 'wi_nightsnow', whole(v, 2))


def pools(im, art, ground):
    """The neon and the window on the snow: rose near the stand, aqua further out, butter under the hatch."""
    f = PLAN[art]['foot']
    wave = 2.4 * (vn(XX / 6.0, YY / 1.6, 1.0, 31) - .5)
    for x, y, a, b, c, s in ((10, f + 1, 24, 6.5, (255, 84, 150), .66), (52, f + 1, 26, 7.5, (52, 206, 200), .50), (29, f - 2, 13, 8.0, (255, 206, 110), .56)):
        w = np.clip(1 - np.hypot((XX - x + wave) / a, (YY - y) / b), 0, 1) ** .7 * s * ground
        im[:] = im * (1 - w[..., None]) + np.array(c, float) * w[..., None]


# ---- the stand
def stand(T, art, p):
    P = PLAN[art]
    f = P['foot']
    c = f - COUNTER
    roof = edge(art, XX) + len(P['bands'])
    inside = (XX <= 20) & (YY < c) & (YY >= roof)
    T.put(inside, 'wi_parlour', whole(np.clip(7.8 - .16 * np.hypot((XX - 13) * .8, YY - (c - 9 - P['wall'] * .6)), 4.6, 9), 2))
    if art:                                                                     # a shelf with tubs above the machine, a plain round lamp
        T.put(box(0, c - 23, 9, c - 23), 'wi_steel', 6.0)
        for x, r, s in ((1, 'wi_neonrose', 5.4), (5, 'wi_enamel', 6.0)):
            T.put(box(x, c - 26, x + 2, c - 24), r, s)
            T.put(box(x, c - 26, x + 2, c - 26), 'wi_cloth_white', 7.0)
    machine(T, art, p)
    # the front: enamel panels, one light band, snow blown against the foot
    T.put(box(0, c + 2, 21, f), 'wi_enamel', 3.0)
    T.put(box(0, c + 2, 21, c + 2), 'wi_enamel', 1.6)
    for x in (5, 13):
        T.put(box(x, c + 3, x, f), 'wi_enamel', 2.0)
    T.put(box(0, c + 5, 21, c + 6), 'wi_neonrose', 4.0)
    T.put(box(21, c + 2, 21, f), 'wi_enamel', 4.4)
    T.put(box(0, c, 24, c), 'wi_vat', 8.6)
    T.put(box(0, c + 1, 24, c + 1), 'wi_vat', 5.0)
    T.put(box(21, int(edge(art, 21)) + len(P['bands']), 21, c - 1), 'wi_vat', 6.6)
    heap = f - 1.2 - 1.6 * vn(XX / 6.0, 0 * XX, 1.0, 3) + np.clip(XX - 18, 0, 9) * .5
    T.heap = (XX <= 23) & (YY >= np.round(heap))
    T.put(T.heap, 'wi_nightsnow', whole(np.maximum(7.6 - 1.0 * (YY - np.round(heap)), 5.6) + .5 * (vn(XX / 5.0, YY / 2.0, 1.0, 13) - .5), 2))


def machine(T, art, p):
    """The steel machine: a drum with a gauge, a chute, and a thick ribbon of custard that runs down it into the tub without a stop."""
    c = PLAN[art]['foot'] - COUNTER
    h = c - (18 if art else 16)
    T.put(box(0, h, 7, c - 1), 'wi_vat', 5.4)
    T.put(box(0, h, 6, h), 'wi_vat', 8.6)
    T.put(box(2, h + 1, 2, c - 1), 'wi_vat', 8.0)
    T.put(box(7, h, 7, c - 1), 'wi_vat', 3.4)
    T.put(box(3, h + 4, 7, h + 4), 'wi_vat', 3.4)
    T.put(box(6, h + 5, 9, h + 6), 'wi_vat', 7.4)                              # the mouth
    T.put(box(5, c - 3, 10, c - 1), 'wi_vat', 6.6)                             # the tub
    T.put(box(5, c - 3, 10, c - 3), 'wi_vat', 9.0)
    top, low = h + 7, c - 4
    fold = np.cos(2 * np.pi * ((YY - top) / 4.0 - 4 * p / BEATS))
    T.put(box(6, top, 9, low), 'wi_custard', whole(6.4 + .9 * fold - 1.6 * (XX == 9) + .8 * (XX == 7), 2))
    T.put(box(5, low, 10, low), 'wi_custard', 6.6)
    T.put(box(6, low - 1, 8, low - 1), 'wi_custard', 7.4)


def cones(T, art):
    """A stack of empty cones, one over the other, upside down on the end of the counter."""
    c = PLAN[art]['foot'] - COUNTER
    for j, (a, b) in enumerate(((23, 23), (22, 23), (22, 24), (22, 23), (22, 24), (22, 24))):
        T.put(box(a, c - 6 + j, b, c - 6 + j), 'wi_waffle', 6.0 if j % 2 == 0 else 4.0)
        T.dot(a, c - 6 + j, 'wi_waffle', 7.4 if j % 2 == 0 else 5.4)


def canopy(T, art):
    """The flat roof that juts out over the queue, seen a little from below: snow, then the edge with its tubes, then the lit underside."""
    P = PLAN[art]
    e = edge(art, XX)
    d = YY - e
    n = len(P['bands'])
    on = (XX <= P['end'] - np.clip(d, 0, 99) // 3) & (d >= 0) & (d < n + P['under'])
    T.roof = on
    T.put(on & (d >= n) & (d < n + P['under']), 'wi_parlour', whole(4.4 - .05 * XX - .35 * (d - n), 2))
    for j, ch in enumerate(P['bands']):
        m = on & (d == j)
        if ch == 's':
            T.put(m & (XX <= P['end'] - 1), 'wi_nightsnow', 8.0 if j == 0 else 6.0)
        elif ch == 'd':
            T.put(m, 'wi_cloth_plum', .8)
            if not art and j > 1:
                T.put(m, TUBES[P['bands'][j - 1]], 2.4)
        else:
            T.put(m, TUBES[ch], 7.2)
            if art:                                                             # the tube's own colour on the metal above and below it
                T.put(on & (np.abs(d - j) == 1), TUBES[ch], 2.6)
    cap = on & ~shifted(on, -1, 0) & (d > 1) & (d < n)
    T.put(cap, 'wi_cloth_plum', 4.0)
    if art:
        hump = np.round(edge(art, XX) - 1.3 * vn(XX / 9.0, 0 * XX, 1.0, 21) - .2)
        T.put((YY >= hump) & (d < 0) & (XX <= P['end'] - 3), 'wi_nightsnow', 8.0)


def shine(im, art, roof):
    """The tubes' glow on what is near: air, snow on the roof, the underside, the hats."""
    P = PLAN[art]
    e = edge(art, XX)
    n = len(P['bands'])
    side = np.clip(XX - P['end'] + np.clip(YY - e, 0, n) // 3, 0, None)
    for ch in 'PAB':
        j = P['bands'].index(ch)
        d = np.hypot(YY - e - j, side * 1.0)
        far = {'P': 5.0, 'A': 5.0, 'B': 6.0}[ch] * (1.3 if art else .8)
        w = np.clip(1 - d / far, 0, 1) ** 1.7 * .42
        w = np.round(w * 12) / 12
        w = w * np.where(roof & (YY < e + n), 0, np.where(side > 0, .55, 1))
        col = np.array(rgb(pk.shade(TUBES[ch], 5.4)), float)
        im[:] = im + (255 - im) / 255 * col * w[..., None]


# ---- falling snow
FLAKES = [(56, 3), (59, 19), (62, 9), (54, 25), (57, 13), (61, 27), (63, 1), (60, 6), (52, 17), (49, 5), (45, 22), (40, 11), (35, 29), (30, 2), (26, 16), (21, 8), (15, 24), (10, 13), (5, 4), (1, 20),
          (3, 29), (7, 21), (55, 16), (58, 30), (56, 23), (47, 13), (38, 20), (32, 14), (28, 25), (18, 17), (12, 3), (43, 1), (60, 14), (62, 20), (53, 9), (57, 22), (59, 26), (50, 29), (55, 6), (34, 7), (24, 28), (8, 8), (46, 31), (63, 16)]


def snow(im, art, p, front):
    """Flakes fall a row a pose, two in each lane 32 rows apart, so that each comes to the place of the one below it as the loop ends. The roof keeps them off whatever is under it."""
    P = PLAN[art]
    for i, (x, y) in enumerate(FLAKES):
        if (x >= 61) != front:
            continue
        for k in range(2):
            r = (y + p + 32 * k) % 64
            q = x + (1 if (r + 5 * i) % 32 < 12 else 0)
            if q > 63 or r > P['foot'] - 9 + (i * 7) % 12:
                continue
            if not art and r < 29 and 9 <= q <= 55:
                continue
            c = np.array(rgb(pk.shade('wi_nightsnow', 7.4 if i % 3 else 6.4)), float)
            d = .25 + np.hypot(max(0, q - P['end']), min(abs(r - edge(art, q) - 3), 40)) / 13
            if q <= P['end'] and r > edge(art, q) + 4:                          # beyond the roof: far off and dim
                c = np.array(rgb(pk.shade('wi_nightsnow', 5.6)), float)
            elif d < 1:
                t = np.array(rgb(pk.shade(TUBES['PAB'[i % 3]], 6.6)), float)
                c = c * d + t * (1 - d)
            im[r, q] = c


# ---- people
INK = dict(e=('wi_hair', .2))


def skin(s):
    """Letters for a face whose lit skin lies at step s: s, S lit, n nose, d shade, m mouth."""
    return dict(s=('wi_skin', s), S=('wi_skin', s + .6), n=('wi_skin', s + 1.0), d=('wi_skin', s - .9), m=('wi_skin', max(.6, s - 2.0)))


# heads look to the right here and are turned round for the queue; the last letter of the nose's row is its tip
CHILD = ['..hhHH...',
         '.hhhhHH..',
         '.hhhhHHH.',
         '.bbbbbbb.',
         '.kksssSS.',
         '.kksssSS.',
         '.kkdsssSn',
         '..kdssSS.',
         '...dsssS.',
         '....sss..']
ELDER = ['...hhH...',
         '.hhhhHHh.',
         '.hhhhhHH.',
         '.bbbbbbb.',
         '.GGgssSS.',
         'GGggssSS.',
         'GGggsssSn',
         'GGgdsssS.',
         '.GgdsssS.',
         '....sss..']
TALL = ['...hhhH..',
        '..hhhhHH.',
        '.hhhhhHH.',
        '.bbbbbbb.',
        '.bbbbbbb.',
        '.kksssSS.',
        '.kksssSS.',
        '.kkdsssSn',
        '..kdsssS.',
        '..kdsssS.',
        '....sss..']
BARE = ['.........',
        '..kKKk...',
        '.kkkKKkk.',
        '.kkkkkkk.',
        '.kkkkkSS.'] + TALL[5:]
HATFUL = ['bbbbbbbb', 'hhhhhhhH', '.hhhhhH.', '..hhhH..']       # the same hat upside down, held out like a bowl
SERVER = ['..wwwwW..',
          '.wwwwwwW.',
          '.kkkkkkk.',
          '.kkkssSS.',
          'kkkkssSS.',
          'kkkdsssSn',
          '.kkdsssS.',
          '...dsssS.',
          '....sss..']
FACE = {'CHILD': (5, 8), 'ELDER': (5, 8), 'TALL': (6, 9), 'BARE': (6, 9), 'SERVER': (4, 7)}     # the rows of eye and mouth
CAST = {
    'CHILD': dict(rows=CHILD, ink=dict(skin(3.4), h=('wi_parka', 3.8), H=('wi_parka', 5.0), b=('wi_cloth_plum', 7.0), k=('wi_hair', .6))),
    'ELDER': dict(rows=ELDER, ink=dict(skin(7.0), n=('wi_skin', 7.0), h=('wi_enamel', 5.6), H=('wi_enamel', 7.0), b=('wi_enamel', 4.4), g=('wi_hair', 8.8), G=('wi_hair', 9.8))),
    'TALL': dict(rows=TALL, ink=dict(skin(5.4), h=('wi_cloth_rust', 5.0), H=('wi_cloth_rust', 6.2), b=('wi_cloth_rust', 3.8), k=('wi_hair', 1.6))),
    'BARE': dict(rows=BARE, ink=dict(skin(5.4), k=('wi_hair', 1.6), K=('wi_hair', 2.8))),
    'SERVER': dict(rows=SERVER, ink=dict(skin(6.5), n=('wi_skin', 6.4), w=('wi_cloth_white', 7.4), W=('wi_cloth_white', 9.0), k=('wi_hair', .8))),
}


def head(T, who, x, y, look='ahead', mouth='flat', left=True):
    """A head with its top left corner at (x, y), its eye and its mouth."""
    C = CAST[who]
    x, y = int(x), int(y)
    T.sprite(C['rows'], x, y + len(C['rows']) - 1, C['ink'], flip=left)
    col = (lambda i: x + 8 - i) if left else (lambda i: x + i)
    e, m = FACE[who]
    if look == 'shut':
        for i in (5, 6):
            T.dot(col(i), y + e + 1, *C['ink']['m'])
    else:
        T.dot(col(6), y + e + {'down': 1, 'up': -1}.get(look, 0), *INK['e'])
    ink = C['ink']
    if mouth in ('flat', 'smile', 'oh', 'sad'):
        T.dot(col(7), y + m, *ink['m'])
    if mouth == 'smile':
        T.dot(col(6), y + m, *ink['d'])
    if mouth == 'sad':
        T.dot(col(6), y + m + 1, *ink['d'])
    if mouth == 'oh':
        T.dot(col(7), y + m, *ink['m'])
        T.dot(col(6), y + m, *ink['m'])
    if mouth == 'tongue':
        T.dot(col(7), y + m, 'wi_neonrose', 5.6)
        T.dot(col(8), y + m, 'wi_neonrose', 6.4)


def coat(T, x, foot, rows, ramp, base):
    """A coat from (left, right) columns row by row, the last row on `foot`, lit from the left where the stand is."""
    on = np.zeros((N, N), bool)
    for j, (a, b) in enumerate(rows):
        on |= box(x + a, foot - len(rows) + 1 + j, x + b, foot - len(rows) + 1 + j)
    T.put(on, ramp, base)
    T.lift(on & ~shifted(on, 1, 0), 1.2)
    T.lift(on & ~shifted(on, -1, 0), -1.4)
    T.lift(on & ~shifted(on, -2, 0) & shifted(on, -1, 0), -.7)
    return on


def sleeve(T, a, b, c, ramp, step, r=1.5):
    """An arm from shoulder a over elbow b to wrist c, dark along its lower edge."""
    on = thick(a, b, r + .2, r) | thick(b, c, r, r - .25)
    rim = shifted(on, 0, 1) & ~on
    T.lift(rim, -1.2)
    T.put(on, ramp, step)
    T.lift(on & ~shifted(on, 0, 1), .8)
    T.lift(on & ~shifted(on, 0, -1), -1.0)


# a mitten from the side, palm up, a cuff at the right end; a scoop lies in it
PALM = ['rr......', 'rrrrrrcC', 'rrrrrrcC', '.rrrr...']
FLAT = ['........', 'rrrrrrcC', 'rrrrrrcC', '.rrrr...']
FIST = ['.rrr', 'rrrr', 'rrrr']
SCOOP = {3: ['.YYy.', 'YYyyy', 'YYyyz', 'yyyyz', '.yyz.'],
         2: ['.....', '.YY..', 'YYyyz', 'yyyyz', '.yyz.'],
         1: ['.....', '.....', '.....', 'YYyz.', '.yyz.']}
BUTTER = dict(Y=('wi_custard', 7.6), y=('wi_custard', 5.6), z=('wi_custard', 3.4))


def scoop(T, x, y, fill, lean=0):
    """A scoop of custard whose lowest row is y, middle column x."""
    if fill:
        rows = SCOOP[fill]
        for j, row in enumerate(rows):
            T.sprite([row], x - 2 + (-lean if j < 2 else 0), y - len(rows) + 1 + j, BUTTER)


def palm(T, x, y, fill, ramp, step, cuff):
    """An open mitten, its left end at column x, its upper edge at row y, with what is left of a scoop in it."""
    scoop(T, x + 3, y + 1, fill)
    ink = dict(r=(ramp, step), c=cuff, C=(cuff[0], cuff[1] - 1))
    T.sprite(PALM if fill else FLAT, x, y + 3, ink)
    if fill:
        T.put(box(x, y, x + 1, y) | box(x + 5, y - 1, x + 5, y), ramp, step + 1.2)
    else:
        T.put(box(x, y + 1, x + 3, y + 1) | box(x + 4, y, x + 5, y), ramp, step + 1.2)


def cone(T, x, y, tilt=0):
    """An empty waffle cone, its mouth at row y, columns x to x + 3."""
    for j, (a, b) in enumerate(((0, 3), (0, 3), (0, 2), (1, 2), (1, 2), (1, 1))):
        o = -tilt * (1 if j < 2 else 0)
        for i in range(a, b + 1):
            T.dot(x + i + o, y + j, 'wi_waffle', (7.0 if (i + j) % 2 else 5.0) - 1.4 * (i == 3))


# ---- the tale, by pose
CHILD_ACT = {
    'cone': {0: (25, -11), 6: (26, -12), 8: (27, -15), 13: (30, -9), 24: (26, -9), 25: (24, -12), 30: (25, -11)},
    'tilt': {0: 0, 5: 1, 9: 0},
    'on': {0: 3, 6: 0, 29: 3},
    'lean': {0: 0, 4: 1, 5: 2, 29: 0},
    'palm': {0: None, 6: (21, -4), 12: (21, -5), 13: (22, -7), 14: (24, -9), 16: (24, -7), 17: (24, -9), 18: (24, -7), 19: (24, -9), 20: (24, -7), 21: (24, -9), 22: None},
    'full': {0: 0, 8: 3, 15: 2, 19: 1, 21: 0},
    'look': {0: 'ahead', 3: 'shut', 5: 'ahead', 6: 'down', 11: 'ahead', 12: 'down', 14: 'shut', 16: 'ahead', 17: 'shut', 18: 'ahead', 19: 'shut', 20: 'ahead', 21: 'shut', 23: 'ahead'},
    'mouth': {0: 'smile', 3: 'tongue', 5: 'oh', 11: 'flat', 14: 'tongue', 16: 'smile', 17: 'tongue', 18: 'smile', 19: 'tongue', 20: 'smile', 21: 'tongue', 22: 'smile'},
    'nod': {0: 0, 16: 1, 17: 0},
}
ELDER_ACT = {
    'palm': {0: None, 17: (33, -24), 18: (27, -26), 26: (33, -25), 27: (37, -23)},
    'full': {0: 0, 25: 3, 28: 2, 30: 1, 31: 0},
    'look': {0: 'ahead', 6: 'down', 11: 'ahead', 27: 'shut', 31: 'ahead'},
    'mouth': {0: 'flat', 6: 'oh', 11: 'flat', 16: 'smile', 27: 'tongue', 28: 'smile', 29: 'tongue', 30: 'smile'},
}
TALL_ACT = {
    'hat': {0: None, 20: (49, -32), 21: (44, -34), 30: (49, -32), 31: None},
    'look': {0: 'ahead', 6: 'down', 11: 'ahead', 29: 'down', 31: 'ahead'},
    'mouth': {0: 'flat', 6: 'oh', 11: 'flat', 21: 'smile', 29: 'sad', 31: 'flat'},
}
SERVER_ACT = {
    'hand': {0: 'rest', 19: 'point', 21: 'shrug', 23: 'dip', 24: 'high', 26: 'rest', 27: 'dip', 28: 'low', 30: 'rest'},
    'look': {0: 'ahead', 6: 'down', 11: 'ahead', 19: 'down', 21: 'shut', 23: 'down', 24: 'ahead', 26: 'up', 27: 'down', 28: 'ahead'},
    'mouth': {0: 'smile', 6: 'oh', 11: 'flat', 21: 'flat', 24: 'smile', 26: 'oh', 27: 'flat', 28: 'smile'},
}


def now(table, p):
    return {k: at_pose(v, p) for k, v in table.items()}


def server(T, art, p):
    f = PLAN[art]['foot']
    c = f - COUNTER
    a = now(SERVER_ACT, p)
    coat(T, 9, c - 1, [(2, 7), (1, 8), (1, 8), (1, 8)], 'wi_neonaqua', 6.4)
    T.put(box(13, c - 3, 16, c - 1), 'wi_cloth_white', 7.6)
    head(T, 'SERVER', 10, c - 13, a['look'], a['mouth'], left=False)


def server_arm(T, art, p):
    f = PLAN[art]['foot']
    c = f - COUNTER
    h = now(SERVER_ACT, p)['hand']
    s = (13, c - 3)
    hold = {'rest': [(16, c - 1), (19, c - 2)], 'point': [(17, c - 2), (21, c - 4)], 'shrug': [(16, c - 2), (20, c - 6)], 'dip': [(12, c - 1), (11, c - 4)], 'high': [(17, c - 6), (22, c - 11)], 'low': [(18, c - 2), (23, c - 4)]}[h]
    sleeve(T, s, hold[0], hold[1], 'wi_neonaqua', 7.0, 1.2)
    T.put(box(0, c, 24, c), 'wi_vat', 8.6)
    x, y = hold[1]
    if h == 'shrug':
        T.put(box(x, y - 1, x + 2, y), 'wi_skin', 6.8)
        sleeve(T, (11, c - 3), (8, c - 2), (7, c - 5), 'wi_neonaqua', 5.4, 1.2)
        T.put(box(5, c - 7, 7, c - 6), 'wi_skin', 6.4)
        T.put(box(0, c, 24, c), 'wi_vat', 8.6)
        return
    T.put(box(x, y - 1, x + 1, y), 'wi_skin', 6.8)
    if h in ('high', 'low', 'dip'):
        d = -1 if h == 'dip' else 1
        for k in range(1, 4):
            T.dot(x + (1 if d > 0 else 0) + d * k, y - (h == 'high'), 'wi_vat', 8.0)
        if (h == 'high' and p == 24) or (h == 'low' and p == 28):
            scoop(T, x + 6, y + 1, 3)


def queue(T, art, p):
    f = PLAN[art]['foot']
    # the tall one at the back, out in the snow, who holds out a hat
    a = now(TALL_ACT, p)
    for x in (57, 61):
        T.put(box(x, f - 8, x + 2, f - 3), 'wi_denim', 3.4 if x < 58 else 2.4)
        T.put(box(x - 1, f - 2, x + 2, f), 'wi_iron', 2.6)
    on = coat(T, 55, f - 8, [(2, 8), (1, 9), (1, 9)] + [(0, 9)] * 9 + [(1, 9)], 'wi_denim', 5.6)
    for j in (f - 17, f - 14, f - 11):
        T.lift(on & (YY == j), -1.4)
    head(T, 'BARE' if a['hat'] else 'TALL', 55, f - 32, a['look'], a['mouth'])
    T.put(box(57, f - 21, 62, f - 20), 'wi_cloth_rust', 3.0)
    T.put(box(61, f - 20, 63, f - 20), 'wi_nightsnow', 8.0)
    if a['hat']:
        x, y = a['hat']
        C = CAST['TALL']['ink']
        sleeve(T, (57, f - 17), (53.4, f - 20), (52.6, f + y + 2), 'wi_denim', 6.4, 1.2)
        if not art:                                                             # a dark rim parts the hat from the tubes behind it
            for i, j in ((-1, 0), (0, 1), (-1, 1)):
                T.sprite(HATFUL, x + i, f + y + 3 + j, dict(b=('wi_cloth_plum', .8), h=('wi_cloth_plum', .8), H=('wi_cloth_plum', .8)))
        T.sprite(HATFUL, x, f + y + 3, dict(C, b=('wi_cloth_rust', 7.0), h=('wi_cloth_rust', 5.4)))
        T.put(box(51, f + y, 53, f + y + 2), 'wi_cloth_white', 7.0)
    else:
        sleeve(T, (59, f - 18), (59, f - 13), (57, f - 10), 'wi_denim', 6.4, 1.6)
        T.sprite(FIST, 54, f - 8, dict(r=('wi_cloth_white', 7.0)))
    # the elder one before
    a = now(ELDER_ACT, p)
    T.put(box(45, f - 3, 47, f), 'wi_iron', 2.6)
    T.put(box(49, f - 3, 51, f), 'wi_iron', 2.0)
    if a['palm']:                                                              # the far arm reaches out, the near one hangs
        x, y = a['palm']
        sleeve(T, (47, f - 15), (44, f - 18), (x + 7, f + y + 2), 'wi_neonrose', 4.0)
        palm(T, x, f + y, a['full'], 'wi_whiteice', 3.6, ('wi_whiteice', 2.2))
    coat(T, 43, f - 3, [(2, 8), (1, 9)] + [(1, 10)] * 9 + [(0, 10)] * 5 + [(0, 11)], 'wi_neonrose', 3.4)
    head(T, 'ELDER', 43, f - 29, a['look'], a['mouth'])
    T.put(box(44, f - 19, 51, f - 18), 'wi_cloth_white', 6.4)
    sleeve(T, (48, f - 15), (47, f - 10), (44, f - 9), 'wi_neonrose', 4.4)
    T.sprite(FIST, 41, f - 8, dict(r=('wi_whiteice', 3.6)))
    # the child at the hatch
    a = now(CHILD_ACT, p)
    for x in (33, 36):
        T.put(box(x, f - 3, x + 1, f - 2), 'wi_denim', 3.0)
        T.put(box(x - 1, f - 1, x + 1, f), 'wi_iron', 3.0)
    cx, cy = a['cone'][0], f + a['cone'][1]
    if a['palm']:
        x, y = a['palm']
        sleeve(T, (34, f - 8), (32, f - 5), (x + 7, f + y + 2), 'wi_cloth_plum', 4.0, 1.2)
    coat(T, 31, f - 3, [(2, 7), (1, 8), (1, 8), (1, 8), (0, 9), (0, 9), (0, 9)], 'wi_cloth_plum', 5.0)
    head(T, 'CHILD', 31, f - 19 + a['nod'], a['look'], a['mouth'])
    T.put(box(35, f - 10 + a['nod'], 38, f - 10 + a['nod']) | box(32, f - 9, 38, f - 9), 'wi_cloth_plum', 7.4)
    if a['palm']:
        palm(T, x, f + y, a['full'], 'wi_parka', 4.4, ('wi_cloth_plum', 7.4))
    cone(T, cx, cy, a['tilt'])
    if a['on']:
        scoop(T, cx + 2, cy, a['on'], a['lean'])
    if p == 6:
        scoop(T, cx - 1, cy + 1, 3)
    elif p == 7:
        scoop(T, cx - 2, f - 6, 3)
    sleeve(T, (37, f - 7), (34, f - 4), (cx + 4.4, cy + 5.4), 'wi_cloth_plum', 6.2, 1.1)
    T.put(box(cx, cy + 4, cx + 2, cy + 6), 'wi_parka', 4.8)
    T.put(box(cx + 3, cy + 4, cx + 3, cy + 6), 'wi_cloth_plum', 7.4)


def shadows(T, art):
    """Soft shade on the snow, away from the stand."""
    f = PLAN[art]['foot']
    for x, w in ((36, 8), (49, 10), (61, 11)):
        m = np.hypot((XX - x - 4) / w, (YY - f - .6) / 1.7) < 1
        T.lift(m & T.isa('wi_nightsnow'), -1.2)


CLOUD = [['ab'], ['.ab', 'aab'], ['.aab', 'abb.']]


def breath(im, art, p):
    """White breath before the noses. Nobody breathes out while the scoop is in the air or while the child decides; then everybody does at once."""
    f = PLAN[art]['foot']
    for x, y, away, starts in ((41, f - 23, 1, (0, 14, 22)), (53, f - 25, 0, (2, 14)), (30, f - 12, 1, (25,))):
        for s in starts:
            k = p - s
            if 0 <= k < 3:
                for j, row in enumerate(CLOUD[k]):
                    for i, ch in enumerate(row):
                        if ch != '.':
                            a = (.60, .48, .30)[k] * (1 if ch == 'b' else .7)
                            q, r = x - k * away - len(row) + 1 + i, y - k + j
                            im[r, q] = im[r, q] * (1 - a) + np.array([206, 220, 236.]) * a


def scene(p, art):
    p %= BEATS
    T = Tones()
    night(T, art)
    shadows(T, art)
    ground = T.isa('wi_nightsnow') & (YY > PLAN[art]['foot'] - 18)
    im = np.zeros((N, N, 3))
    T.lay(im)
    pools(im, art, ground)
    snow(im, art, p, False)
    T = Tones()
    stand(T, art, p)
    canopy(T, art)
    T.lay(im)
    m = T.heap
    im[m] = im[m] * .84 + np.array([255, 96, 160.]) * .16
    shine(im, art, T.roof)
    T = Tones()
    server(T, art, p)
    cones(T, art)
    server_arm(T, art, p)
    queue(T, art, p)
    T.lay(im)
    breath(im, art, p)
    snow(im, art, p, True)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'a queue at the custard stand')


if __name__ == '__main__':
    skies = {'snowy night': [(y, pk.shade('wi_floodnight', s)) for y, s in PLAN[False]['sky'] if y < 25]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
