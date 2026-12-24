"""superior-ice-caves: a child calls into an ice cave, and a small hound behind a column of ice answers for the echo; Wisconsin, for 25 January 2028, on a 64x64 LED panel.

The picture. The sea caves in the red sandstone shore of Lake Superior near Meyers Beach, in a winter when the lake has frozen. We stand inside a cave and look out through its arch. The roof is thin beds of dark red rock, each a little undercut, caught from below by the light off the ice. Round the arch hang icicles of unlike lengths, blue where the ice is thick and clear, honey where water has run through the rock; some have grown down to the floor as columns.
Outside lie the snowed lake, the cliff with its own small caves, spruces and a snow edge, and a wide pale sky. The low sun comes in through the arch and lies on the floor as one slanting patch; it lights one side of the nearest column. A child in a raspberry coat and a grandparent in a green one stand well out on the lake; two more walkers pass far off, clear of the cliff.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The child calls, hands round the mouth. Behind the column, where only we can see it, a small hound lifts its muzzle and answers. The child throws up both arms: an echo! The grandparent calls too, and is answered. Then something answers that nobody has called. Both stand stock still, and the grandparent's arm goes out to the child. The hound walks out through the patch of sun and is greeted.

How the loop closes. The hound barks at the cave, and now the cave does answer. It pricks an ear, trots back to look for the other hound behind the column, finds nobody, and sits down to wait. The child calls once more into the cave, and the hound answers. The people took the hound for the echo; the hound takes the echo for a hound. Nobody leaves the picture but the two far walkers, who pass from behind the ice on the left to behind the column on the right, hidden at both ends.

The face. The roof comes down to row 28 and is the calm dark ground for the clock and date, in the light text pair; nothing changes at x 10-54 above row 28. The lake lies lower and the far walkers are left out, for they would pass behind a head. The tale is the same in both versions.

Facts, from written sources (the National Park Service's page on the sea caves of the Apostle Islands and its winter notes on the mainland caves, the state's visitor pages, the friends of the lakeshore). The rock is thinly bedded sandstone that breaks easily; waves undercut it into caves, arches and pillars. In some winters the lake freezes hard enough to walk to the mainland caves over the ice from Meyers Beach. Ice and rock can fall, so nobody should stand below the icicles. Dogs may come on a lead of six feet at most.

Sizes. The two people stand where a metre is about 10 px: the child is 17 px with the hat, the grandparent 21, heads larger than life. The column is about 14 px to the metre, so its ice is about 3 m high and half a metre thick, and the hound, 0.4 m at the shoulder and 14 px long, is drawn in three sizes for near, halfway and far.

Where it departs from them. This arch is no particular one. The mainland cliffs mostly face north-west, so the sun would reach a cave floor only late in the day and through an arch turned to the south-west, as this one is. The hound runs free. The honey and the blue are stronger than in most ice.

New here: `wi_blueicicle`, `wi_caveroof`, `wi_sunfloor`, `wi_hound`, `wi_pinkcoat`; `beds`, `roof`, `flute`, `icicle`, `column`, `cliff`, `far_ice`, `sunpatch`, `floor`, `person`, `puff`, and the hound in `HOUND`. The other ramps and the drawing kit are those of `mendota_iceboats.py`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'superior-ice-caves'
FRAMES, SPEED = 48, 200
META = {"title": "The Ice Caves", "category": "nature",
        "description": "Low sun comes through an arch in the red sandstone sea caves of Lake Superior, hung with blue and honey icicles. A child calls into the cave, and a small hound behind a column of ice answers for the echo. "
                       "#icecaves #wisconsin #pixelart"}
# the series' text pairs: dark for light skies; light for dusk, floodlit nights, lamplight and, here, a dark cave roof
TEXT = ('#0A1844', '#4A0C28')
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this design
    'wi_blueicicle': pk.make_ramp(['#102450', '#1E4A90', '#3E82C8', '#7EBCE6', '#C6E8F4', '#FFFFFF']),  # thick clear icicles with daylight behind them: ink blue (0-1), deep blue (2-3), clear blue (4-5), pale (6-8), glint (10)
    'wi_caveroof': pk.make_ramp(['#1E0E26', '#4C1E2E', '#823630', '#B45840', '#DE906C', '#F6CCAA']),  # red sandstone in the shade of a cave, lit from the ice below: black wine (0-1), wine red (2-3), brick (4-5), rose bounce light (7-10)
    'wi_sunfloor': pk.make_ramp(['#4C649C', '#7C9AC2', '#A6C0D6', '#CCD6DC', '#EADCCA', '#FFF2DA']),  # snowed lake ice in a low sun: blue shade (0-2), pale blue far off (4-5), pearl (6), cream (8-10)
    'wi_hound': pk.make_ramp(['#1A1020', '#40221E', '#86481E', '#C68244', '#F0CC98', '#FFF6E4']),  # a small hound's coat: near black (0-1), chestnut (3-4), tan (6), cream (8-10)
    'wi_pinkcoat': pk.make_ramp(['#3C0E3C', '#821A5C', '#CC2E78', '#F26298', '#FFACBC', '#FFE4E0']),  # a child's raspberry coat: plum (0-1), raspberry (3-5), pink (7-8)
    # ---- from the opener of Wisconsin, unchanged
    'wi_icemorning': pk.make_ramp(['#1E4E96', '#4484C6', '#86B8E2', '#B8D8EE', '#DEEAEE', '#FBF3E0']),
    'wi_whiteice': pk.make_ramp(['#3C4E86', '#6088B4', '#94BAD6', '#C6DCEA', '#E8EEF0', '#FFFBF0']),
    'wi_redsand': pk.make_ramp(['#2A1430', '#5E2838', '#9A4238', '#C86E4E', '#EAA67E', '#FCDEBE']),
    'wi_honeyice': pk.make_ramp(['#4A2E3E', '#8A5A40', '#C8904A', '#E8BC6C', '#F8E2A8', '#FFF8E4']),
    'wi_snowshade': pk.make_ramp(['#26345A', '#42557E', '#6A7BA2', '#979FBE', '#C6BECE', '#F0DCDA']),
    'wi_iron': pk.make_ramp(['#1C1626', '#3C2A34', '#6A4238', '#9E6444', '#D09468', '#F6D2A2']),
    'wi_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
    'wi_paint_blue': pk.make_ramp(['#121C4A', '#20407C', '#3A6CAE', '#6C9CC8', '#AACADC', '#ECF2E8']),
    'wi_paint_green': pk.make_ramp(['#0E2430', '#1A4A3E', '#32744E', '#649E62', '#AACA8C', '#EAF2CE']),
    'wi_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'wi_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'wi_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'wi_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'wi_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'wi_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'wi_spruce': pk.make_ramp(['#08121E', '#10262E', '#1E3E42', '#3E6264', '#809CA6', '#DAE4EA']),
})
# drawn in quarter steps
FINE = ('wi_blueicicle', 'wi_caveroof', 'wi_sunfloor', 'wi_icemorning', 'wi_whiteice', 'wi_snowshade')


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


# ---- the plan of each version

# hor: the row of the lake's horizon; lip: the lower edge of the cave's roof as (column, row); people, near: the rows of the feet far out and of the hound behind the column
PLAN = {
    True: dict(hor=23, lip=[(0, 8), (5, 10), (10, 13), (15, 11.4), (22, 9.4), (30, 10.4), (37, 12.6), (44, 15), (52, 17), (58, 20), (64, 25)], people=49, near=61, sky=[(0, 1.6), (14, 3.2), (24, 6.4)]),
    False: dict(hor=37, lip=[(0, 22), (5, 26), (10, 29), (16, 29.6), (24, 28.6), (32, 28.4), (40, 29.4), (47, 30.4), (54, 31.6), (59, 34), (64, 38)], people=54, near=62, sky=[(0, 2.4), (28, 3.6), (38, 6.6)]),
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


# ---- outside: sky, lake, the cliff that runs on along the shore
def outside(T, art):
    P = PLAN[art]
    H = P['hor']
    T.put(YY < H, 'wi_icemorning', whole(sky_steps(P['sky'], YY), 4))
    if art:                                                                    # the far shore, very low; it stops short of the honey icicle, or the two make a cross. On the face it would touch a head
        T.put((YY == H - 1) & (XX > 12) & (XX < 40), 'wi_snowshade', 4.2)


# the cliff outside: its top and its foot as (column, rows above and below the horizon)
CLIFF_TOP = [(23, -3), (26, -4.4), (30, -7), (34, -8.6), (38, -12), (44, -15), (52, -20), (64, -26)]
CLIFF_FOOT = [(23, .6), (30, 2.2), (36, 4.4), (42, 7), (48, 9), (64, 14)]
# its own caves: column, half width, height as a share of the cliff's, and what hangs in front of them
SPRUCES = [(25, ['.g.', '.gg', 'gg.']), (28, ['.g.', '.g.', 'gg.', '.gs', 'ggg']), (32, ['.g.', '.gg', 'sg.', '.gg', 'ggs', 'ggg'])]
CAVES = [(31.4, 1.4, .42), (36.4, 2.3, .52), (43.0, 2.4, .60)]


def cliff(T, art):
    H = PLAN[art]['hor']
    top, foot = H + np.interp(XX, *zip(*CLIFF_TOP)), H + np.interp(XX, *zip(*CLIFF_FOOT))
    on = (XX >= 23) & (XX < 49) & (YY >= np.round(top)) & (YY <= np.round(foot))
    v = (YY - top) / np.maximum(1, foot - top)                                    # 0 at the top, 1 at the foot: beds run toward one point on the horizon
    bed = np.interp(v + .03 * (vn(XX / 3.0, YY * 0, 1.0, 11) - .5), [0, .13, .16, .33, .38, .5, .56, .72, .78, .9, .94, 1], [5.4, 5.8, 3.8, 5.6, 6.0, 4.0, 5.6, 5.2, 3.6, 5.4, 3.2, 3.6])
    T.put(on, 'wi_redsand', whole(bed + .8 * (vn(XX / 2.0, YY / 1.2, 1.0, 12) - .5), 2))
    for x, w, h in CAVES:
        y0 = np.interp(x, *zip(*CLIFF_FOOT)) + H
        tall = h * (y0 - H - np.interp(x, *zip(*CLIFF_TOP)))
        m = on & (((XX - x - .3) / w) ** 2 + (np.minimum(0, YY - y0 + tall * .45) / (tall * .55)) ** 2 < 1)
        T.put(m, 'wi_redsand', 1.0)
    cap = np.round(top)
    T.put((XX >= 23) & (XX < 49) & (YY >= cap - 1) & (YY <= cap), 'wi_whiteice', 5.4)
    T.put((XX >= 25) & (XX < 49) & (YY == cap - 1) & (vn(XX / 1.3, 0 * YY, 1.0, 9) < .45), 'wi_whiteice', 3.4)
    for x, rows in SPRUCES if art else ():                                        # on the face the roof hides them
        T.sprite(rows, x - 1, int(np.interp(x, *zip(*CLIFF_TOP)) + H) - 1, dict(g=('wi_spruce', 3.6), s=('wi_spruce', 7.0)))


# what hangs on the cliff outside: column, rows from the horizon where it starts, length, width, honey or blue
FAR_ICE = [(35, -2.6, 4, 1, 'b'), (36, -2.8, 6, 1, 'b'), (38, -3, 3, 1, 'h'), (41, -4.6, 5, 1, 'b'), (42, -5, 9, 2, 'b'), (44, -5, 6, 1, 'h'), (45, -5.4, 4, 1, 'b'), (31, -1.2, 2, 1, 'b')]


def far_ice(T, art):
    H = PLAN[art]['hor']
    for x, y, long, w, kind in FAR_ICE:
        T.put(box(x, round(H + y), x + w - 1, round(H + y) + long - 1), 'wi_honeyice' if kind == 'h' else 'wi_blueicicle', 5.4 if kind == 'h' else 6.0)


# ---- the light on the floor: the arch's own shape, thrown toward us and to the right
def sunpatch(art):
    """True where the sun reaches the ice: all of the lake beyond the roof's shadow, and inside it one slanting patch."""
    P = PLAN[art]
    y0 = P['people'] + 4
    t = (YY - y0) / (64.0 - y0)
    rag = 1.6 * (vn(YY / 1.7, 0 * XX, 1.0, 21) - .5)
    left, right = 15 + 15 * t + rag, 37 + 7 * t + rag
    beyond = YY < y0 - .5 - .05 * np.abs(XX - 26) + 2.0 * (vn(XX / 4.0, 0 * YY, 1.0, 22) - .5)
    return beyond | ((XX > left) & (XX < right))


def floor(T, art):
    P = PLAN[art]
    lit = sunpatch(art)
    d = (YY - P['hor'] + .5) / (P['people'] - P['hor'])
    ground = YY >= P['hor']
    soft = vn(XX / (3 + 7 * np.clip(d, 0, 1.4)), YY / (.8 + 1.2 * np.clip(d, 0, 1.4)), 1.0, 23) - .5
    T.put(ground, 'wi_sunfloor', whole(np.interp(d, [0, .3, .8, 1.15, 1.7], [4.4, 4.6, 5.3, 7.4, 8.5]) + .7 * soft, 4))
    near = np.clip((YY - P['people']) / 16.0, 0, 1)
    T.put(ground & ~lit, 'wi_whiteice', whole(1.9 - .8 * near + .5 * soft, 4))


# ---- the cave's roof and walls
BEDS = [0, 3.2, 5.0, 9.6, 11.4, 13.0, 17.6, 19.4, 23.4, 25.2, 30.0, 32.0, 36.6, 38.4, 43.6, 45.4, 50.0, 52.0, 57.0, 59.0, 64, 66, 70]


def beds(y, seed, hard):
    """Thin beds of unlike thickness, each a little undercut by the next: a caught edge at the foot, a dark line below it that stops and starts."""
    B = np.array(BEDS)
    i = np.clip(np.searchsorted(B, y, side='right') - 1, 0, len(B) - 2)
    thickness = B[i + 1] - B[i]
    up, down = y - B[i], B[i + 1] - y
    there = vn(XX / 6.0 + 13 * i, 0 * YY, 1.0, seed + 1)
    tone = (_hash(i, 0 * i, seed) - .5) * 1.1 + np.where((down < 1.0) & (there > .3), .9, 0) - np.where((up < 1.0) & (there > .42), 1.3, 0)
    block = _hash(np.floor(XX / (4.0 + thickness) + 7.3 * i), i, seed + 2)                 # joints cut each bed into blocks that lie a little back or forward
    return hard * (tone + 1.0 * (block - .5))


def roof(T, art):
    """The roof hangs in thin beds that step up into the dark; it is lit from below, by the ice."""
    P = PLAN[art]
    lip0 = np.interp(XX, *zip(*P['lip']))
    lip = lip0 + 2.0 * (_hash(np.floor(XX / 3.0), 0 * YY, 31) - .5) * (1 if art else .6)
    m = YY < np.round(lip)
    rise = lip - YY                                                            # rows above the arch
    y = YY + (lip0.min() - lip0) * .62 * np.exp(-np.maximum(rise, 0) / 16.0) + (4.0 if art else 4.6) * (vn(XX / (13.0 if art else 11.0), YY / 9.0, 1.0, 32) - .5) + (0 if art else .8)
    tone = 2.7 + beds(y, 33, .9 if art else .74) + 1.9 * np.clip(1 - rise / (8.0 if art else 5.0), 0, 1) - (.0 if art else .2)
    tone = whole(tone, 2)
    same = sum((np.roll(tone, k, a) == tone).astype(int) for k, a in ((1, 0), (-1, 0), (1, 1), (-1, 1)))
    tone = np.where(same < 1, np.roll(tone, 1, 1), tone)                         # no grain stands alone
    T.put(m, 'wi_caveroof', tone)
    wall = np.interp(YY, [0, 20, 34, 44, 54, 64], [60, 58, 56, 56, 58, 61]) - (0 if art else .5)      # the wall at the right, behind the column
    w = (XX >= np.round(wall)) & ~m & (YY < P['near'] - 4)
    T.put(w, 'wi_caveroof', whole(2.2 + beds(YY + .25 * XX, 36, .9) + 1.2 * np.clip(1 - (XX - wall) / 3.0, 0, 1), 2))
    return m


# ---- the ice that hangs in the arch
# column of the middle, width at the top, length in rows (0: down to the floor), kind, and how far it leans
ICE = {
    True: [(3.4, 8, 15, 'b'), (9.4, 7, 7, 'b'), (1.4, 3.6, 0, 'b'), (5.2, 3.6, 33, 'b'), (8.4, 3.2, 21, 'h'), (11.4, 3.2, 28, 'b'), (14.2, 2.4, 12, 'b'), (16.6, 1.6, 6, 'h'), (19, 1, 3, 'b'),
           (38.4, 1, 4, 'b'), (40.6, 2.2, 10, 'b'), (43, 2, 6, 'b')],
    False: [(3.4, 8, 10, 'b'), (9.4, 7, 5, 'b'), (1.4, 3.6, 0, 'b'), (5.2, 3.6, 24, 'b'), (8.4, 3.2, 15, 'h'), (11.4, 3.2, 20, 'b'), (14.2, 2.4, 8, 'b'),
            (38.4, 1, 3, 'b'), (40.6, 2.2, 7, 'b'), (43, 2, 4, 'b')],
}
# the ice the hound sits behind, back to front: (column of the middle, width at the roof, at the waist, at the foot, share of the height where it starts and ends, kind)
COLUMN = [(56.5, 4, 2.6, 5, 0, .62, 'b'), (59.8, 3, 2, 1, 0, .42, 'h'), (62.4, 3, 2, 1, 0, .55, 'b'), (53.8, 4.4, 2.6, 4.6, 0, 1, 'b'), (50.8, 3.2, 1.8, 1, 0, .52, 'h'), (47.6, 6.4, 4.4, 7.4, 0, 1, 'b'), (44.8, 2.6, 1.6, .8, 0, .46, 'b')]


def flute(T, m, u, kind, seed, dim=0.0):
    """Ice shaded across its width: a lit edge on the left, a clear deep middle, a pale rim on the right, and swellings down its length."""
    ring = 1.6 * (vn(YY / 2.1, 0 * XX + 3.1 * seed, 1.0, seed) - .5)
    if kind == 'b':
        T.put(m, 'wi_blueicicle', whole(np.interp(u, [-1, -.55, .1, .6, 1], [8.0, 6.0, 3.6, 3.8, 5.6]) + ring - dim, 2))
    else:
        T.put(m, 'wi_honeyice', whole(np.interp(u, [-1, -.5, .1, .6, 1], [8.2, 6.2, 4.0, 3.2, 4.6]) + ring - dim, 2))


def icicle(T, art, x, w, long, kind, seed, roofed):
    """One icicle: broad at the roof, narrowing in swellings to a drop; or, with length 0, a pillar that has met the floor and spread there."""
    P = PLAN[art]
    top = np.interp(x, *zip(*P['lip'])) - 1.5
    end = P['near'] + .4 if long == 0 else top + long
    t = (YY - top) / max(1, end - top)
    half = w / 2 * (np.interp(t, [0, .5, .85, .95, 1], [1.05, .7, .8, 1.3, 1.9]) if long == 0 else np.interp(t, [0, .2, .6, .9, 1], [1.05, .8, .52, .26, .1]))
    half = half * (1 + .4 * (vn(YY / 2.1, 0 * XX, 1.0, seed) - .5))
    cx = x + .7 * (vn(YY / 7.0, 0 * XX, 1.0, seed + 50) - .5)
    m = (t >= 0) & (t <= 1) & (np.abs(XX - cx) <= np.maximum(half, .5)) & ~roofed
    flute(T, m, (XX - cx) / np.maximum(half, .5), kind, seed)
    if long:                                                                  # the drop at the tip holds the light
        T.dot(cx[int(min(N - 1, end)), 0], np.floor(end), 'wi_blueicicle' if kind == 'b' else 'wi_honeyice', 8.0)


def column(T, art, roofed):
    P = PLAN[art]
    # a frozen flow over the foot of the wall
    crown = P['near'] - (17 if art else 13) + np.interp(XX, [51, 54, 56, 58, 60, 62, 64], [1, -1, -9, -11, -8, -6, -10])
    flow = (YY >= np.round(crown)) & (XX >= 51) & (YY <= P['near'] - 1 + (XX > 58))
    T.put(flow, 'wi_blueicicle', whole(3.4 + 1.8 * (vn(XX / 1.5, YY / 5.0, 1.0, 59) - .5) + 2.2 * np.clip(1 - (YY - crown) / 3.0, 0, 1) - .8 * (np.sin(XX * 1.9) > .3), 2))
    stain = flow & (np.abs(XX - 61 + .8 * np.sin(YY / 3.0)) < np.interp(YY, [P['near'] - 16, P['near'] - 5], [1.5, .5])) & (YY > crown + 2) & (YY < P['near'] - 5)      # where the water ran through the rock
    T.put(stain, 'wi_honeyice', whole(3.6 + 1.4 * (XX < 61) + 1.2 * (vn(YY / 2.0, 0 * XX, 1.0, 57) - .5), 2))
    for k, (x, a, b, c, t0, t1, kind) in enumerate(COLUMN):
        top = np.interp(x, *zip(*P['lip'])) - 1.5
        foot = top + (P['near'] - 1 - top) * t1
        t = np.clip((YY - top) / (foot - top), 0, 1)
        prof = np.interp(t, [0, .3, .62, .86, .95, 1], [a, (a + b) / 2, b, (b + c) / 2, c, c + 1.6]) if t1 == 1 else np.interp(t, [0, .25, .7, 1], [a, b * 1.15, b * .7, .8])
        half = prof / 2 * (1 + .3 * (vn(YY / 2.1, 0 * XX, 1.0, 60 + k) - .5))
        cx = x + 1.2 * (vn(YY / 9.0, 0 * XX, 1.0, 70 + k) - .5)
        m = (YY >= top) & (YY <= foot) & (np.abs(XX - cx) <= np.maximum(half, .5)) & ~roofed
        flute(T, m, (XX - cx) / np.maximum(half, .5), kind, 61 + k, .9 if x > 55 else 0)
        if k == 5:                                                             # the low sun strikes the side turned to the arch
            sunny = np.clip(1.2 - np.abs(YY - (P['near'] - 9)) / 8.0, 0, 1)
            T.lift(m & (XX - cx < -.1 * half), 1.8 * sunny)
            T.put(m & ~shifted(m, 1, 0) & (sunny * (.5 + vn(YY / 1.6, 0 * XX, 1.0, 90)) > .42), 'wi_sunfloor', 8.6)


# ---- people, small
CHILD = dict(h=('wi_hair', .8), s=('wi_skin', 5.2), S=('wi_skin', 6.0), n=('wi_skin', 6.4), m=('wi_skin', 1.4), M=('wi_skin', 3.6), e=('wi_hair', 0), r=('wi_skin', 4.0),
             a=('wi_paint_yellow', 5.6), A=('wi_paint_yellow', 6.8), b=('wi_cloth_teal', 5.0), B=('wi_cloth_teal', 6.4), q=('wi_paint_yellow', 4.2),
             C=('wi_pinkcoat', 6.0), c=('wi_pinkcoat', 4.8), k=('wi_pinkcoat', 3.2), l=('wi_denim', 3.6), L=('wi_denim', 2.4), f=('wi_iron', 1.6), v=('wi_cloth_teal', 4.6), t=('wi_cloth_teal', 3.4))
ELDER = dict(h=('wi_hair', 8.8), s=('wi_skin', 3.4), S=('wi_skin', 4.2), n=('wi_skin', 4.7), m=('wi_skin', .8), M=('wi_skin', 2.0), e=('wi_hair', 0), r=('wi_skin', 2.6),
             a=('wi_cloth_plum', 4.6), A=('wi_cloth_plum', 6.0), b=('wi_paint_green', 6.6), B=('wi_paint_green', 7.8), q=('wi_cloth_plum', 3.2),
             C=('wi_paint_green', 6.0), c=('wi_paint_green', 4.8), k=('wi_paint_green', 3.4), l=('wi_denim', 2.6), L=('wi_denim', 1.6), f=('wi_iron', 1.2), v=('wi_cloth_plum', 6.4), t=('wi_cloth_plum', 4.8))
# heads, looking right; the hat is part of them. The last row is the scarf
HAT = ['..bB...',
       '.aAAa..',
       'qaaAAa.',
       'qBBBBb.']
FACE = {'shut': ['hhssSs.', 'hhsses.', 'hrsssSn', '.ssssM.', '..sss..'],
        'call': ['hhssSs.', 'hhsses.', 'hrsssSn', '.sssmm.', '..sssS.'],
        'glad': ['hhssSs.', 'hhsses.', 'hrsssSn', '.ssMmS.', '..sss..'],
        'wide': ['hhsses.', 'hhsses.', 'hrsssSn', '.ssssm.', '..sss..']}
SCARF = '.tvvvt.'
BODY = {'child': ['.Ccck.', 'Cccckk', 'Cccckk', 'Cccckk', 'Cccckk', '.ll.L.', '.ll.LL', '.ff.ff'],
        'elder': ['.Ccck..', 'Cccckk.', 'Cccckkk', 'Cccckkk', 'Cccckkk', 'Cccckkk', 'Ccccckk', 'Ccccckk', '.ll.LL.', '.ll.LL.', '.ll.LL.', '.fff.ff']}


def person(T, x, foot, who, face, far=None, near=None, flip=False, nod=0, lean=0):
    """A small walker in a thick coat. `x` is the middle; `far` and `near` are the hands, in columns before the shoulder and rows from it; `flip` looks left; `nod` lowers the head."""
    look, rows, mit = (CHILD, BODY['child'], ('wi_cloth_teal', 5.4)) if who == 'child' else (ELDER, BODY['elder'], ('wi_cloth_plum', 5.0))
    coat = look['c']
    s = -1 if flip else 1
    top = foot - len(rows) + 1                                                # the row of the shoulders
    sx = x + s * lean

    def arm(hand, by, back):
        a = (sx + s * (1 if back else -.4), top + 1.4)
        h = (sx + s * hand[0], top + hand[1])
        out = (s * 1.4, 2.0) if hand[1] < 0 and hand[0] > 3 else (0, .6)            # hands round the mouth: the elbow points down and out
        e = ((a[0] + h[0]) / 2 + out[0], (a[1] + h[1]) / 2 + out[1])
        m = thick(a, e, 1.0, .9) | thick(e, h, .9, .7)
        T.put(m, coat[0], coat[1] + by)
        if not back:
            T.lift(shifted(m, s, 0) & ~m & T.isa(coat[0]), -1.2)
        T.put(box(round(h[0]) - (s < 0), round(h[1]) - 1, round(h[0]) + (s > 0), round(h[1])), mit[0], mit[1] - back)
    if far:
        arm(far, -1.6, True)
    w = len(rows[0])
    T.sprite(rows, x - w // 2, foot, look, flip)
    head = HAT + FACE[face]
    hx, hy = sx - 3, top - 1 + nod
    T.sprite(head, hx, hy, look, flip)
    T.sprite([SCARF], hx, top, look, flip)
    if near:
        arm(near, 1.2, False)
    return sx, top - 2 + nod                                                 # the mouth's row


def shadow(T, x, foot, tall):
    """Flat blue, thrown to the right and toward us."""
    m = thick((x + 1, foot + .4), (x + tall * .75, foot + 2.4), 1.3, 1.5) & (YY >= foot)
    T.put(m & T.isa('wi_sunfloor'), 'wi_whiteice', 2.2)


PUFF = [['.ww', 'www', '.s.'], ['..ww..', '.wwww.', 'wwwwws', '..ss..'], ['...ww.', 'w.wwww', '.wwws.', 's..s..']]


def puff(T, x, y, k):
    """Breath: a small pale cloud that widens, then tears."""
    T.sprite(PUFF[k], x, y + 1, dict(w=('wi_cloth_white', (8.4, 8.0, 7.4)[k]), s=('wi_cloth_white', (6.6, 6.4, 6.4)[k])))


# the walkers further out along the shore: (rows below the horizon, coat, how far behind the first), one column a pose
WALKERS = [(3, 'wi_paint_yellow', 5.6, 0), (3, 'wi_paint_blue', 4.6, 4)]


# ---- the hound
COAT = dict(k=('wi_hound', .8), K=('wi_hound', 2.0), t=('wi_hound', 5.2), T=('wi_hound', 6.4), w=('wi_hound', 8.8), W=('wi_hound', 7.4), e=('wi_hound', 0), n=('wi_hound', 0), E=('wi_hound', 2.8), r=('wi_paint_yellow', 5.4), m=('wi_hound', 1.4))
SAT = ['..wwwttkkkk.',
       '..Wwwttkkkkk',
       '...wwttttkkk',
       '...ww.tttttk',
       '..www.wwttt.']
HOUND = {
    'sit': ['...tTt......', '..tTttE.....', '..tetEEE....', 'nwTttEEE....', '.wwttEEE....', '...wwEEkk...', '...rrrkkkk..', '..wwtkkkkk..', '..wwwtkkkkk.'] + SAT[1:],
    'howl': ['..n.........', '.wt.........', '.wtt........', 'mwwtt.......', '..wtet......', '..wwttE.....', '...rtEEEk...', '..wwrEEEEk..', '..wwtkEEkk..'] + SAT,
    # on its feet, near, middle and far
    'near': ['...tTt.........', '..tTttE........', '..tetEEE......w', 'nwTttEEE.....k.', '.wwttEErkkkkkk.', '....wwrkkkkkkk.', '....wwtkkkkkkt.', '....wwttttkktt.', '....ww.ttt..tt.', '...ww...t....tt', '..ww....w.....w'],
    'seek': ['..tT...........', '.tTtE..........', 'nwtetE.........', '.wwtEEE.......w', '...wtEErkkkkkk.', '....wwrkkkkkkk.', '....wwtkkkkkkt.', '....wwttttkktt.', '....ww.ttt..tt.', '....ww..t...tt.', '...www.ww..ww..'],
    'mid': ['..tT........', '.tetE......w', 'nwtEE.....k.', '.wtErkkkkkk.', '...wtkkkkkt.', '...wwttttkt.', '...w.t..t.t.', '..w..w..w..w'],
    'far': ['.tT.......', 'tetE.....w', 'nwtE....k.', '.wrkkkkk..', '..wtkkkt..', '..wttttt..', '..w.t.t.t.', '..w.w.w.w.'],
    'bark': ['n.........', 'wt........', 'mwetE....w', '..wtEE..k.', '..rkkkkk..', '..wtkkkt..', '..wttttt..', '..w.t.t.t.', '..w.w.w.w.'],
    'hark': ['.tT.E.....', 'tetE......', 'nwtE....w.', '.wrkkkkkk.', '..wtkkkt..', '..wttttt..', '..w.t.t.t.', '..w.w.w.w.'],
}

# ---- the tale, by pose: face and hands (far, near) of each, where they stand, and the hound: drawing, column of its left edge, share of the way from the column (0) to the walkers (1), looks right
CUP = ((5, -2), (4, -1))
REST = (None, (-1, 4))
KID = {0: ('call', *CUP, 0), 1: ('glad', None, (5, -5), 0), 3: ('glad', (5, -6), (-4, -5), 0), 5: ('shut', *REST, 0), 8: ('glad', None, (5, -5), 0), 11: ('shut', *REST, 0), 13: ('wide', (3, 3), (2, 4), -2),
       16: ('wide', None, (6, 1), -2), 18: ('glad', (6, 1), (5, 2), 0), 22: ('glad', None, (5, 4), 0), 24: ('glad', None, (2, 3), 0), 27: ('glad', None, (6, 1), 0), 29: ('shut', *REST, 0), 30: ('call', *CUP, 0)}
OLD = {0: ('shut', None, (-1.6, 6), 0), 3: ('glad', None, (-1.6, 6), 0), 5: ('call', (5, -2), (4, -1), 0), 8: ('glad', None, (-1.6, 6), 0), 11: ('shut', None, (-1.6, 6), 0), 13: ('wide', None, (6, 3), 0),
       16: ('wide', None, (6, 3), 0), 18: ('glad', None, (2, 3), 0), 21: ('glad', None, (-1.6, 6), 0), 27: ('glad', None, (2, 3), 0), 29: ('shut', None, (-1.6, 6), 0)}
DOG = {0: ('howl', 48, 0, 0), 2: ('sit', 48, 0, 0), 8: ('howl', 48, 0, 0), 11: ('sit', 48, 0, 0), 13: ('howl', 48, 0, 0), 15: ('sit', 47, 0, 0), 16: ('near', 40, 0, 0), 18: ('near', 33, .1, 0), 19: ('mid', 36, .55, 0), 20: ('far', 37, 1, 0),
       23: ('bark', 36, 1, 1), 24: ('hark', 36, 1, 1), 26: ('mid', 34, .55, 1), 27: ('near', 36, .1, 1), 28: ('near', 43, 0, 1), 29: ('seek', 46, 0, 1), 30: ('sit', 48, 0, 0)}
# breath: pose, whose (column, rows above the feet are found from the mouth), age
BREATH = {30: ('kid', 0), 31: ('kid', 1), 0: ('kid', 2), 5: ('old', 0), 6: ('old', 1), 7: ('old', 2)}


def scene(p, art):
    p %= BEATS
    P = PLAN[art]
    T = Tones()
    outside(T, art)
    floor(T, art)
    cliff(T, art)
    far_ice(T, art)
    f = P['people']
    y = P['hor']
    for dy, name, v, back in WALKERS if art else ():                        # on the face they would pass behind a head
        x = 12 + p + back
        dy = max(dy, round(np.interp(x, *zip(*CLIFF_FOOT)) + 3.6)) if x > 21 else dy               # they keep well out from the cliff and its ice
        T.put(box(x, y + dy - 2, x, y + dy - 2), 'wi_skin', 4.4)
        T.put(box(x, y + dy - 1, x, y + dy - 1), name, v)
        T.put(box(x, y + dy, x, y + dy), 'wi_iron', 2.0)
    kx, ox = 29, 19 if art else 17                                             # on the face two columns stay free before the elder's nose
    shadow(T, ox, f - 1, 17)
    shadow(T, kx, f + 1, 13)
    face, far, near, nod = at_pose(OLD, p)
    omx, omy = person(T, ox, f - 1, 'elder', face, far, near, nod=nod)
    face, far, near, dx = at_pose(KID, p)
    kmx, kmy = person(T, kx + dx, f + 1, 'child', face, far, near)
    if p in BREATH:
        who, k = BREATH[p]
        mx, my = (kmx, kmy) if who == 'kid' else (omx, omy)
        puff(T, *((mx + 7 + k, my - k // 2) if who == 'kid' else (mx + 8 + k, my - 4 - k)), k)
    name, dx, share, right = at_pose(DOG, p)
    foot = round(P['near'] + (f + 2 - P['near']) * share)
    if share > .3:
        shadow(T, dx + 4, foot, 6)
        rows = HOUND[name]
        if name == 'far' and p % 2:                                              # the tail wags
            rows = [rows[0], rows[1][:-1] + '.', rows[2][:-3] + '.kw'] + rows[3:]
        T.sprite(rows, dx, foot, COAT, bool(right))
        if name == 'bark':
            puff(T, dx + 9, foot - 10, 0)
    roofed = roof(T, art)
    for k, (x, w, long, kind) in enumerate(ICE[art]):
        icicle(T, art, x, w, long, kind, 41 + k, roofed)
    column(T, art, roofed)
    if share <= .3:
        T.sprite(HOUND[name], dx, foot, COAT, bool(right))
        if name == 'howl':
            puff(T, dx + 1 - p % 2, foot - 16 - p % 2, p % 2)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the ice caves')


if __name__ == '__main__':
    skies = {'cave roof': [(y, pk.shade('wi_caveroof', 3.4)) for y in (0, 26)]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
