"""supper-club-fish-fry: two hungry fencers cross celery and carrot over a plate of golden fried fish, and one of them keeps eating the sword; Wisconsin, for Friday 28 January 2028, on a 64x64 LED panel.

The picture. A corner table in a supper club on a Friday night in winter. A white cloth lies in lamplight and turns blue toward its corners. In front stands a white plate with a red line: two golden fried fillets, tapered, with a forked tail and an uneven edge, the front one broken open so its white flakes show; a slice of dark rye with a pat of butter, a potato pancake, a cup of coleslaw, a wedge of lemon. Behind it stands a glass relish tray with radishes, celery and carrot sticks, a bowl of spread and crackers. A cup of coffee and a cherry fizz stand at the sides. A shaded lamp stands in the middle and lights a wall of knotty pine. Snow falls past the window in the blue outside. Two people sit across from each other, a grandparent in a red cardigan and a child in a blue jumper.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses; even poses show one frame, odd poses two). Both want the first piece, so a stick of celery and a stick of carrot are crossed over the plate (0-1). The child thrusts, the elder parries (2-3). But the elder is hungry, looks at the sword and bites the leaves off (4-6), guards with what is left, bites again and guards with a stub (7-10), and eats the stub (11). The child lifts the carrot, has won, lays it down (12), takes the front fillet and bites (13-15). The elder takes the other one (15-17). Both chew with closed eyes.

How the loop closes. A server's arm in a green sleeve comes in from the right (16), takes the plate away and brings it back full (17-29), because the fish fry is all you can eat. On the back edge of the full plate the server has laid a fresh stick of celery. The elder picks it up, the child takes the carrot from the cloth, and they are on guard again (30-31). Every eaten thing is seen eaten and every new one is seen arriving.

Between two places the plate is shown for one frame half in each, so that it slides and does not jump.

The face. The table's back edge lies on row 45 instead of 37 and the window is a narrow one at the right edge, so clock and date stand on plain pine with the light text pair; board joints and knots stay within a step of the wall there, and nothing changes at x 10-54 above row 28. The tale is the same in both versions.

Facts, from written sources (Milwaukee Magazine, "Anatomy of a Wisconsin Supper Club"; Travel Wisconsin, the state's tourism office, on supper clubs and on the fish fry; Wildsam on supper clubs). Friday is the night of the fish fry, with perch, bluegill or walleye, a choice of potato, best of all potato pancakes, coleslaw, rye bread, tartar sauce and lemon. The relish tray comes with the meal and holds raw vegetables such as celery, carrots and radishes, often with crackers and a cheese spread. Many dining rooms are panelled in knotty pine. Some clubs serve the Friday fish as all you can eat.

Sizes. The plate is 42 px wide for about 0.30 m, 140 px to the metre at the front of the table. The fillets are 20 px, 14 cm. The heads are 10 px wide, about 50 px to the metre, for people who sit some 1.5 m further back.

Where it departs from them. The table is seen from above and the people from the side. The step in size between plate and people is about twice what the eye would see. The cloth's shade is bluer than lamplight makes it. The tartar sauce is left out, since a round white cup beside the slaw would read as a second one. Many clubs now set out a salad bar in place of the tray. Nobody would lay a stick of celery on a new plate, except this server. No real place is meant: no name, no sign, no menu.

Helpers: `at_pose`, `thick`, `wall`, `window`, `lamp`, `table`, `tray`, `drinks`, `plate`, `celery`, `carrot`, `head`, `limb`, `body`, `morsel`, `elder`, `child`, `server`, `crumbs`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'supper-club-fish-fry'
FRAMES, SPEED = 48, 200
META = {"title": "Friday Fish Fry", "category": "creative",
        "description": "Friday night at a Wisconsin supper club: lamplight on knotty pine, blue snow past the window, a relish tray and a plate of golden fish. Two hungry fencers cross celery and carrot for the first piece, and one keeps eating the sword. "
                       "#fishfry #wisconsin #pixelart"}
# the series' light text pair, here on lamplit pine
TEXT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- made for this design
    'wi_carrot': pk.make_ramp(['#4A1626', '#9A3420', '#E0661E', '#F8923A', '#FFC078', '#FFE8C4']),
    'wi_celery': pk.make_ramp(['#1E3A2C', '#3E6E36', '#74A447', '#A8CC68', '#D6E8A4', '#F8FCE4']),
    'wi_china': pk.make_ramp(['#342C44', '#75667A', '#C0AA9C', '#E0D2BA', '#F4E8D2', '#FFFAEE']),
    'wi_glassdish': pk.make_ramp(['#3A3048', '#6C6A84', '#9AA6B4', '#C6D2D2', '#EAEEE2', '#FFFFF6']),
    'wi_linen': pk.make_ramp(['#26243C', '#544E66', '#8E8290', '#CCB69E', '#F4E0BA', '#FFF8E4']),
    'wi_rye': pk.make_ramp(['#200F16', '#46241E', '#7A4630', '#A87048', '#D0A070', '#F0D4AC']),
    'wi_slaw': pk.make_ramp(['#3C5A48', '#6E9468', '#A8C48C', '#CFE0AE', '#EAF0CC', '#FAFAEA']),
    # ---- from the opener of the series
    'wi_barnred': pk.make_ramp(['#2C0E24', '#641A2C', '#A82A30', '#D84C40', '#F28E74', '#FCD2BC']),
    'wi_batter': pk.make_ramp(['#3C1A18', '#84461E', '#C8802C', '#EAB04E', '#F8D88C', '#FFF4D0']),
    'wi_beforedawn': pk.make_ramp(['#0C1430', '#1A2A5A', '#2E4C86', '#5478AC', '#8EAACA', '#D2DAE0']),
    'wi_chocolate': pk.make_ramp(['#140A10', '#2C161A', '#4C2822', '#74422E', '#A87450', '#E0B894']),
    'wi_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'wi_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'wi_curd': pk.make_ramp(['#5E5470', '#9C8C94', '#CEBCA8', '#EADCBE', '#F8F0DA', '#FFFCF0']),
    'wi_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'wi_lampamber': pk.make_ramp(['#241026', '#5A2A2A', '#A05A2A', '#DC9438', '#FACA74', '#FFF4CC']),
    'wi_nightsnow': pk.make_ramp(['#101A3C', '#20305A', '#384E7C', '#5C76A0', '#92A6C2', '#D4DCE4']),
    'wi_paint_blue': pk.make_ramp(['#121C4A', '#20407C', '#3A6CAE', '#6C9CC8', '#AACADC', '#ECF2E8']),
    'wi_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'wi_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
    'wi_pine': pk.make_ramp(['#34181C', '#703C24', '#AC6C34', '#D49A54', '#EEC68A', '#FCE8C2']),
    'wi_shutter_green': pk.make_ramp(['#0A1C26', '#143830', '#245A44', '#4C8464', '#94B490', '#DEE8CC']),
    'wi_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'wi_spruce': pk.make_ramp(['#08121E', '#10262E', '#1E3E42', '#3E6264', '#809CA6', '#DAE4EA']),
    'wi_varnish': pk.make_ramp(['#2E1626', '#6A3226', '#AE622C', '#DC9640', '#F6CC7C', '#FFF2CC']),
})
# drawn in quarter steps
FINE = ('wi_beforedawn', 'wi_lampamber', 'wi_nightsnow', 'wi_pine',)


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


# ---- the plan of each version. b: the row the heads begin on; c: the back edge of the table; dish: middle of the plate; win: the window's glass
PLAN = {True: dict(b=19, c=37, dish=(31, 53), win=(45, 0, 61, 13), rx=21.0, ry=8.8),
        False: dict(b=28, c=45, dish=(31, 55), win=(57, 4, 66, 23), rx=21.0, ry=8.2)}


def at_pose(table, p):
    """The last entry at or before a pose."""
    return table[max(q for q in table if q <= p)]


def thick(a, b, ra, rb):
    """The pixels of a limb from a to b, half widths ra and rb."""
    (x0, y0), (x1, y1) = a, b
    dx, dy = x1 - x0, y1 - y0
    t = np.clip(((XX - x0) * dx + (YY - y0) * dy) / max(dx * dx + dy * dy, 1e-6), 0, 1)
    return np.hypot(XX - x0 - t * dx, YY - y0 - t * dy) <= ra + (rb - ra) * t


# ---- the room
BOARDS = [-3, 5, 13, 20, 29, 37, 44, 52, 60, 67]          # where each pine board begins; no two neighbours are equally wide
KNOT = {'big': ['.aaaa.', 'abbbba', 'abccba', '.abbba', '..aaa.'], 'small': ['.aaa.', 'abbba', '.abba', '..aa.'], 'slit': ['..aaa', 'abbba', 'aaa..']}
KNOTS = {True: [(6, 5, 'big'), (22, 11, 'slit'), (31, 2, 'small'), (38, 14, 'small'), (0, 14, 'slit')],
         False: [(-1, 9, 'big'), (6, 20, 'slit'), (46, 30, 'small'), (22, 27, 'slit')]}


def wall(T, art):
    """Upright boards of knotty pine by the light of one shaded lamp."""
    P = PLAN[art]
    k = np.searchsorted(BOARDS, XX, 'right')
    start = np.array([-9] + BOARDS)[k]
    r = np.hypot((XX - 32) * .8, (YY - P['c'] + 10) * 1.0)
    s = .96 + 2.4 * np.exp(-(r / 14.5) ** 1.7) + .45 * (_hash(k, 0 * k, 5) - .5)
    s = s + .5 * (vn(XX * 1.0 + 9 * k, YY / 9.0, 1.6, 8) - .5)                                  # long grain
    s = s - .7 * (XX == start)
    T.put(YY >= 0, 'wi_pine', s)
    for x, y, kind in KNOTS[art]:
        for j, row in enumerate(KNOT[kind]):
            for i, ch in enumerate(row):
                if ch != '.' and 0 <= x + i < N and 0 <= y + j < N:
                    T.step[y + j, x + i] = max(0, T.step[y + j, x + i] - {'a': .4, 'b': 1.0, 'c': 1.5}[ch])


FLAKES = {True: [(47, 1, 1), (50, 8, 1), (53, 4, 1), (56, 11, 1), (59, 6, 1), (61, 0, 1), (48, 12, 1)], False: [(58, 3, 1), (60, 12, 1), (62, 7, 1), (59, 17, 1), (63, 15, 1)]}


SPRUCE = ['...s...', '...s...', '..ss...', '..wss..', '.sss...', '..ssww.', '.wssss.', 'ssssss.', '.sswsss']


def window(T, art, p):
    """Blue snow at dusk: a white hill, two far spruces, slow flakes. One bar only, so that nothing crosses."""
    x0, y0, x1, y1 = PLAN[art]['win']
    T.put(box(x0 - 2, y0 - 2, x1 + 2, y1 + 1), 'wi_varnish', 3.0)
    T.put(box(x0 - 2, y0 - 2, x0 - 2, y1 + 1), 'wi_varnish', 4.0)
    T.put(box(x0 - 3, y1 + 2, x1 + 3, y1 + 2), 'wi_varnish', 5.0)
    T.put(box(x0 - 3, y1 + 3, x1 + 3, y1 + 3), 'wi_varnish', 1.4)
    on = box(x0, y0, x1, y1)
    T.put(on, 'wi_beforedawn', 2.2 + 2.6 * (YY - y0) / (y1 - y0))
    T.put(on & (YY > y1 - 4.2 + 1.5 * np.sin((XX - x0) / 4.6 + 1.0)), 'wi_nightsnow', whole(5.0 + .4 * (y1 - YY), 4))
    for x, rows in ((x0, SPRUCE), (x0 + 10, [r[:7] for r in SPRUCE[:1] + SPRUCE[3:]])) if art else ((x0 + 2, SPRUCE),):
        T.sprite(rows, x, y1 - 1, dict(s=('wi_spruce', 2.4), w=('wi_nightsnow', 6.4)))
    high = y1 - y0 + 1
    for x, y, laps in FLAKES[art]:
        r = int((y + p * laps * high / BEATS) % high)
        T.dot(min(x1, x + int(np.round(.7 * np.sin(2 * np.pi * (p / BEATS + y / 7.0))))), y0 + r, 'wi_nightsnow', 7.2)
    x = x0 + (8 if art else 3)
    T.put(box(x, y0, x, y1), 'wi_varnish', 3.0)
    T.put(on & (YY == y1) & (XX != x), 'wi_nightsnow', 7.6)


def lamp(T, art):
    """A table lamp with a pleated shade between the two, its green foot behind the relish tray."""
    c = PLAN[art]['c']
    T.put(box(30, c - 7, 33, c), 'wi_shutter_green', 5.0)
    T.put(box(29, c - 4, 34, c), 'wi_shutter_green', whole(4.6 + 1.6 * (XX < 31) - 1.2 * (XX > 32), 2))
    for j in range(10):
        y, w = c - 16 + j, 4.6 + .42 * j
        on = (YY == y) & (np.abs(XX - 31.5) <= w)
        T.put(on, 'wi_lampamber', whole(8.4 - .16 * (XX - 31.5) ** 2 / 4 - .5 * (np.floor((XX - 31.5) * (6.0 / w) / 1.5) % 2) - .3 * (j < 2), 2))
        if j in (0, 9):
            T.put(on, 'wi_lampamber', 6.6 - 1.0 * (np.abs(XX - 31.5) > w - 1.5))


def table(T, art):
    """A white cloth, amber near the lamp and blue violet toward the edges."""
    c = PLAN[art]['c']
    r = np.hypot((XX - 31.5) / 30.0, (YY - c - 2) / 24.0)
    on = YY >= c
    T.put(on, 'wi_linen', whole(5.1 - 3.15 * np.clip(r, 0, 1.15) + .4 * (vn(XX / 11.0 + YY / 9.0, YY / 7.0, 1.0, 3) - .5), 4))
    T.lift(YY == c, .8)
    for x0, k in ((7, -.25), (56, .3)):                                   # two ironed folds that run toward us
        T.lift(on & (np.abs(XX - x0 - k * (YY - c)) < .55), -.5)


# ---- the relish tray
def tray(T, art):
    c = PLAN[art]['c']
    T.lift((np.hypot((XX - 32) / 11.0, (YY - c - 5) / 1.6) <= 1) & (YY > c), -1.3)
    for x, dx, h, name, v in ((27, -.3, 5, 'wi_celery', 6.4), (29, 0, 5, 'wi_carrot', 5.6), (31, -.1, 6, 'wi_celery', 7.0), (33, .1, 5, 'wi_carrot', 6.0), (35, .3, 5, 'wi_celery', 6.2)):
        for j in range(h):
            x1 = int(round(x + dx * j))
            T.dot(x1, c + 1 - j, name, v + .8 + (j == h - 1) * 1.2)
            T.dot(x1 + 1, c + 1 - j, name, v - 1.2 + (j == h - 1) * 1.2)
    T.sprite(['...rr....', '.rrRrr.kk', 'rRrrqqkKk', 'rrqqrRrkk'], 20, c + 2, RELISH)
    T.sprite(['.oOoo....', 'wwwwwwkkk', 'wwwwwWKkK', '.wwwWkkKk'], 36, c + 2, RELISH)
    T.put(box(20, c + 3, 44, c + 3), 'wi_glassdish', whole(7.6 - 1.2 * (XX % 4 == 1), 2))
    T.put(box(22, c + 4, 42, c + 4), 'wi_glassdish', whole(5.0 + 1.6 * (XX % 4 == 3), 2))


RELISH = dict(r=('wi_barnred', 5.0), R=('wi_barnred', 7.8), q=('wi_barnred', 3.6), k=('wi_batter', 7.0), K=('wi_batter', 5.0), o=('wi_carrot', 6.6), O=('wi_carrot', 8.0), w=('wi_cloth_white', 7.6), W=('wi_cloth_white', 5.4))


def drinks(T, art):
    """Coffee for the one, a child's cherry fizz for the other."""
    c = PLAN[art]['c']
    T.lift(np.hypot((XX - 5) / 5.4, (YY - c - 9) / 1.5) <= 1, -1.2)
    T.sprite(['.wwwww...', 'wccccWw..', 'wwwwwW.w.', 'wwwwwW.w.', 'wwwwWWw..', '.wwWW....'], 1, c + 9, dict(w=('wi_cloth_teal', 6.4), W=('wi_cloth_teal', 4.6), c=('wi_chocolate', 3.0)))
    T.lift(np.hypot((XX - 60) / 3.6, (YY - c - 11) / 1.3) <= 1, -1.2)
    T.sprite(['....s.', '..Rs..', '.rRr..', 'gwrrwg', 'gffffg', 'gfpfFg', 'gffffg', '.gfFg.', '.gggg.'], 57, c + 11,
             dict(s=('wi_shutter_green', 5.0), r=('wi_barnred', 3.0), R=('wi_barnred', 5.6), g=('wi_glassdish', 7.6), w=('wi_barnred', 7.8), f=('wi_barnred', 5.8), F=('wi_barnred', 4.8), p=('wi_barnred', 7.6)))


# ---- the plate
# batter: h crisp light, l, m gold, d brown, b the dark lower edge; w, W white flakes where the thick end has broken open
CRUST = dict(b=('wi_batter', 2.0), d=('wi_batter', 3.8), m=('wi_batter', 5.0), l=('wi_batter', 6.2), h=('wi_batter', 7.6), w=('wi_curd', 8.4), W=('wi_curd', 5.4))
FIRST = ['......hhhhh...........',
         '...hhllllllhhh.....hl.',
         '.wwhllllhlllllhhh.hlld',
         'wwWlllmllllhlllllhllm.',
         'wWwmlllmmllllmllmlmmd.',
         'wwWmmmmllmmmmmmmdbmmmd',
         'bwdmmmmddmmmddbb..bdmb',
         '.bbddddbbbbbb.......b.']
SECOND = ['....hhhhhh..........',
          '..hhlllllllhhh....l.',
          '.hllhlllllhlllhh.hlm',
          '.lllllmllllhllllllm.',
          'dllmllllmllllmmlllm.',
          'dmmmmlmmmmmmmmmdmmmd',
          'bdmmddmmmmddddb..dmd',
          '.bbbbbbbbbbb......b.']
CAKE = ['...bdbdb...', '.bdmdmmldb.', 'bdmlmdmmmdb', 'bmdmmldmdmb', '.bbdmdmdbb.', '...bbbbb...']
SLAW = ['..gcgg..',
        '.gcggcg.',
        'gggcggcg',
        'wwwwwwwW',
        'wwwwwwWW',
        '.wwwwWW.',
        '..wwWW..']
RYE = ['..bbbbbb..',
       '.bccccccb.',
       'bccsccccsb',
       'bcCcyycccb',
       'bscyYYycsb',
       'bccyyyyccb',
       'bcccccsccb',
       '.bbbbbbbb.']
LEMON = ['...y..',
         '..yY..',
         '.yYpY.',
         'yYpYYy',
         '.yyyy.']
BITS = dict(g=('wi_slaw', 7.0), G=('wi_slaw', 5.0), c=('wi_carrot', 6.4), w=('wi_cloth_white', 7.2), W=('wi_cloth_white', 5.6))
BREAD = dict(b=('wi_rye', 2.4), c=('wi_rye', 7.0), C=('wi_rye', 7.8), s=('wi_rye', 4.6), y=('wi_paint_yellow', 7.4), Y=('wi_paint_yellow', 8.4))
SOUR = dict(y=('wi_paint_yellow', 6.0), Y=('wi_paint_yellow', 7.6), p=('wi_paint_cream', 8.4))


def plate(T, art, dx, dy, first, second, stick):
    """A white plate with a red line: rye, a cup of coleslaw, two potato pancakes, lemon, two whole fillets and one broken open."""
    P = PLAN[art]
    x, y, rx, ry = P['dish'][0] + dx, P['dish'][1] + dy, P['rx'], P['ry']
    low = np.hypot((XX - x) / (rx + .3), (YY - y - 1.4 - .3 * dy) / ry) <= 1
    T.lift(low & (YY > P['c']), -.6)
    r = np.hypot((XX - x) / rx, (YY - y) / ry)
    T.put(r <= 1, 'wi_china', whole(4.4 - .4 * (r < .76) + 1.4 * (YY < y - 6) - .4 * (YY > y + 5), 2))
    line = (r <= .96)
    T.put(line & ~(shifted(line, 0, 1) & shifted(line, 0, -1) & shifted(line, 1, 0) & shifted(line, -1, 0)), 'wi_barnred', 5.2)
    T.sprite(CAKE, x - 6, y - 4, CRUST)
    T.sprite(RYE, x - 18, y + 1, BREAD)
    T.sprite(SLAW, x + 8, y - 2, BITS)
    for there, rows, i, j in ((second, SECOND, -5, 1), (first, FIRST, -14, 7)):
        if there:
            on = np.zeros((N, N), bool)
            for q, row in enumerate(rows):
                for k, ch in enumerate(row):
                    if ch != '.' and 0 <= x + i + k < N and 0 <= y + j - len(rows) + 1 + q < N:
                        on[y + j - len(rows) + 1 + q, x + i + k] = True
            T.lift((shifted(on, 0, 1) | shifted(on, 1, 1)) & ~on, -1.8)
            T.lift((shifted(on, 0, -1) | shifted(on, 1, -1)) & ~on & T.isa('wi_batter'), -2.6)
            T.sprite(rows, x + i, y + j, CRUST)
    T.sprite(LEMON, x + 11, y + 6, SOUR)
    if stick:
        celery(T, x + 9, y - 7, 9, -1, .12)


# ---- the blades
def celery(T, x, y, n, way, slope):
    """A celery stick n columns long from the hand at (x, y), way 1 right or -1 left, rising by `slope` a column; whole, it ends in a leaf."""
    for i in range(n):
        yy = int(round(y - slope * i))
        T.dot(x + way * i, yy, 'wi_celery', 8.6)
        T.dot(x + way * i, yy + 1, 'wi_celery', 5.6)
    if n >= 9:
        yy = int(round(y - slope * n))
        for i, j, v in ((n - 1, -1, 5.0), (n, -1, 4.0), (n, 0, 5.2), (n + 1, -1, 5.0), (n, 1, 3.6), (n + 1, 0, 3.8), (n, -2, 5.0), (n + 1, -2, 4.0)):
            T.dot(x + way * i, yy + j, 'wi_celery', v)


def carrot(T, x, y, n, way, slope):
    for i in range(n):
        yy = int(round(y - slope * i))
        T.dot(x + way * i, yy, 'wi_carrot', 7.4)
        if i < n - 2:
            T.dot(x + way * i, yy + 1, 'wi_carrot', 4.8)


# ---- people. s skin, S its shade, l lit; h, H hair; e eye; n nose; m mouth; c its corner; d a shut eye; b brow
def skin(v):
    return dict(s=('wi_skin', v), l=('wi_skin', v + .7), S=('wi_skin', v - .8), n=('wi_skin', v + 1.0), m=('wi_skin', v - (2.2 if v > 5.5 else 1.8)), c=('wi_skin', v - .8), d=('wi_skin', v - 1.7), e=('wi_hair', 0))


ELDER = ['...hhhhh...',
         '..hHHHhhh..',
         '.hHHhhhhhh.',
         '.hHhhsssss.',
         '.hhhssbbbl.',
         '.hhhssssel.',
         '.hhSssssssn',
         '..hssssssss',
         '...sssssss.',
         '...ssssssl.',
         '....sssss..',
         '....SSs....']
CHILD = ['.hhh.......',
         'hHhhthhhh..',
         'hhhhthHHhh.',
         '.hh.hhhhhh.',
         '...hhhhsss.',
         '...hhssssl.',
         '...hSsssel.',
         '....ssssssn',
         '....ssssss.',
         '....sssssl.',
         '.....ssss..',
         '.....SS....']
EINK = dict(skin(6.4), h=('wi_hair', 7.6), H=('wi_hair', 8.8), b=('wi_hair', 7.4))
CINK = dict(skin(4.4), h=('wi_hair', .8), H=('wi_hair', 2.2), t=('wi_paint_yellow', 6.4))


def head(T, rows, ink, x, y, eye='on', mood='flat', left=False):
    """A head in profile with its first row at y. Eye: on, down, up, shut; mood: flat, glad, gape, chew."""
    r = [list(q) for q in rows]
    i, j = next((i, j) for j, q in enumerate(r) for i, a in enumerate(q) if a == 'e')
    if eye == 'down':
        r[j][i], r[j + 1][i] = 'S', 'e'
    elif eye == 'shut':
        r[j][i] = r[j][i - 1] = 'd'
    k = 8 if rows is ELDER else 9
    if mood == 'glad':
        r[k][9], r[k][8], r[k - 1][7] = 'm', 'm', 'c'
    elif mood == 'gape':
        r[k][9], r[k + 1][9], r[k][8] = 'd', 'd', 'c'
    elif mood == 'chew':
        r[k][9], r[k][7] = 'c', 'l'
    else:
        r[k][9] = 'm'
    T.sprite([''.join(q) for q in r], x, y + len(r) - 1, ink, flip=left)


def limb(T, a, b, c, sleeve, cuff, hand, wide=2.0):
    """An arm from shoulder a over elbow b to wrist c: sleeve, cuff and hand, each (ramp, step)."""
    a, b, c = (np.array(q, float) for q in (a, b, c))
    name, v = sleeve
    on = thick(a, b, wide, wide * .9) | thick(b, c, wide * .9, wide * .75)
    T.put(on, name, v)
    T.lift(on & ~shifted(on, 0, 1), .7)
    T.lift(on & ~shifted(on, 0, -1), -.9)
    d = (c - b) / max(1e-6, np.hypot(*(c - b)))
    T.put(thick(c - d * .8, c, wide * .8, wide * .8), *cuff)
    q = c + d * 2.1
    on = thick(q - d * .5, q + d * .5, 1.4, 1.3)
    T.put(on, *hand)
    T.lift(on & ~shifted(on, 0, 1), .7)


def body(T, pts, name, v):
    on = poly(pts)
    T.put(on, name, whole(v - .7 * (on & (~shifted(on, -1, 0) | ~shifted(on, 1, 0))) + .7 * (on & ~shifted(on, 0, 1)), 2))


# a fillet in the hand, its thick end at the left; c, C the pale inside where it was bitten
MORSEL = {12: ['..hhhh.......',
               '.hllllhhh...d',
               'hllmllllhhddm',
               'mmlllmlllldmd',
               '.dmmllmmmdmb.',
               '..bbmmmdb.dmd',
               '....bbbb...bb'],
          10: ['...hhh....d',
               '.cllllhh.dm',
               'cCllmlllddd',
               '.cmmllmmdb.',
               '..dmmmmb.dm',
               '...bbbb...b'],
          8: ['..hh...d',
              '.cllhhdm',
              'cClmlldd',
              '.cmmmdb.',
              '..bbb.db'],
          5: ['....d',
              '.chdm',
              'cClmd',
              '.cdb.',
              '...db']}


def morsel(T, x, y, n, way):
    """A fillet in the hand: the end at the mouth in column x, its second row on row y; it points right (way 1) or left (-1)."""
    rows = MORSEL[n]
    w = len(rows[0])
    T.sprite(rows, x if way > 0 else x - w + 1, y + len(rows) - 2, dict(CRUST, c=('wi_batter', 8.4), C=('wi_batter', 7.8)), flip=way < 0)
    return len(rows), w


# ---- the tale by pose
# the elder: what the hand does, columns of celery (or of fish), eye, mood
E_AT = {0: ('guard', 9, 'on', 'flat'), 3: ('parry', 9, 'on', 'flat'), 4: ('guard', 9, 'down', 'flat'), 5: ('mouth', 9, 'down', 'gape'), 6: ('mouth', 6, 'shut', 'chew'), 7: ('guard', 6, 'on', 'chew'),
        9: ('mouth', 6, 'down', 'gape'), 10: ('guard', 3, 'down', 'chew'), 11: ('mouth', 3, 'down', 'gape'), 12: ('open', 0, 'on', 'chew'), 14: ('open', 0, 'on', 'glad'),
        15: ('reach', 0, 'down', 'flat'), 16: ('lift', 12, 'down', 'glad'), 17: ('eat', 12, 'on', 'gape'), 19: ('eat', 10, 'shut', 'chew'), 21: ('eat', 8, 'shut', 'chew'), 23: ('eat', 5, 'shut', 'chew'), 25: ('rest', 0, 'on', 'chew'), 27: ('rest', 0, 'down', 'glad'),
        30: ('take', 0, 'down', 'glad'), 31: ('raise', 9, 'down', 'glad')}
# the child: the same, with columns of carrot
C_AT = {0: ('guard', 9, 'on', 'flat'), 2: ('thrust', 9, 'on', 'flat'), 4: ('guard', 9, 'on', 'flat'), 6: ('guard', 9, 'on', 'gape'), 8: ('thrust', 9, 'on', 'flat'), 9: ('guard', 9, 'on', 'flat'), 10: ('guard', 9, 'on', 'gape'), 11: ('high', 9, 'on', 'glad'),
        12: ('lay', 9, 'down', 'glad'), 13: ('reach', 0, 'down', 'glad'), 14: ('lift', 12, 'down', 'glad'), 15: ('eat', 12, 'on', 'gape'), 16: ('eat', 10, 'shut', 'chew'), 20: ('eat', 8, 'shut', 'chew'), 22: ('eat', 5, 'shut', 'chew'), 24: ('rest', 0, 'on', 'chew'),
        26: ('rest', 0, 'down', 'glad'), 31: ('lay', 9, 'down', 'glad')}
FED = {'child': 14, 'elder': 16, 'full': 24}          # when each takes a fillet, and from when the plate that comes is a full one
RED, REDCUFF = ('wi_barnred', 4.4), ('wi_cloth_white', 7.0)
BLUE, BLUECUFF = ('wi_paint_blue', 4.2), ('wi_paint_yellow', 5.6)


def elder(T, art, p, part):
    P = PLAN[art]
    b, c = P['b'], P['c']
    x, y = P['dish']
    at, n, eye, mood = at_pose(E_AT, p)
    if part == 'body':
        body(T, [(0, b + 14), (4, b + 11.5), (10, b + 11.5), (14, b + 14), (16, c + .5), (-1, c + .5)], *RED)
        T.put(box(5, b + 12, 9, b + 12), 'wi_cloth_white', 7.0)
        head(T, ELDER, EINK, 2, b, eye, mood)
        return
    sh, hand = (9, b + 15), ('wi_skin', 6.2)
    if at in ('guard', 'parry'):
        up = 3 if at == 'parry' else 0
        celery(T, 21, c - 5 - up, n, 1, .42)
        limb(T, sh, (12, c + 1), (17.4, c - 3.2 - up), RED, REDCUFF, hand)
    elif at == 'raise':
        celery(T, 25, c - 1, n, 1, .3)
        limb(T, sh, (13, c + 1.2), (21, c + .4), RED, REDCUFF, hand)
    elif at == 'mouth':                                                    # the tip at the lips, the stick held level in front
        celery(T, 12 + n + (n == 9), b + 8, n, -1, 0)
        limb(T, sh, (14 + n * .5, c + 1), (13 + n, b + 12.4), RED, REDCUFF, hand)
    elif at == 'open':
        limb(T, sh, (12, c + 1), (17.4, c - 2.6), RED, REDCUFF, hand)
        T.put(box(20, c - 6, 20, c - 4), 'wi_skin', 6.8)
    elif at == 'rest':
        limb(T, sh, (9, c + 1.6), (15, c + 2.4), RED, REDCUFF, hand)
    elif at in ('reach', 'take'):
        tx, ty = (x - 8, y - 6) if at == 'reach' else (x - 5, y - 8)
        limb(T, sh, (12, c + 2), (tx - 1.6, ty - 1), RED, REDCUFF, hand)
    elif at == 'lift':
        morsel(T, 11, c + 1, n, 1)
        limb(T, sh, (6, c + 3), (12.8, c + 5.4), RED, REDCUFF, hand)
    elif at == 'eat':
        h, w = morsel(T, 13, b + 8, n, 1)
        limb(T, sh, (14, c + .9), (12.4 + w * .4, b + 7.6 + h), RED, REDCUFF, hand)


def child(T, art, p, part):
    P = PLAN[art]
    b, c = P['b'], P['c']
    x, y = P['dish']
    at, n, eye, mood = at_pose(C_AT, p)
    if part == 'body':
        body(T, [(64, b + 15), (60, b + 12.5), (54, b + 12.5), (50, b + 15), (48, c + .5), (66, c + .5)], *BLUE)
        T.put(box(55, b + 16, 64, b + 16) & T.isa('wi_paint_blue'), 'wi_cloth_white', 7.0)
        head(T, CHILD, CINK, 51, b + 1, eye, mood, left=True)
        return
    if 12 <= p < 32:
        carrot(T, 54, c + (6 if art else 4), 9, -1, -.12)
    sh, hand = (55, b + 16), ('wi_skin', 4.8)
    if at in ('guard', 'thrust', 'high'):
        dx, up, sl = dict(guard=(0, 0, .42), thrust=(-3, 1, .42), high=(1, 4, .75))[at]
        carrot(T, 42 + dx + 2 * (at == 'high'), c - 5 - up + (at == 'high'), n, -1, sl)
        limb(T, sh, (51 + dx * .5, c + 1), (45.6 + dx, c - 3.2 - up), BLUE, BLUECUFF, hand)
    elif at == 'lay':
        limb(T, sh, (55, c + 2), (56, c + 4), BLUE, BLUECUFF, hand)
    elif at == 'rest':
        limb(T, sh, (55, c + 1.6), (49, c + 2.4), BLUE, BLUECUFF, hand)
    elif at == 'reach':
        limb(T, sh, (52, c + 3), (x + 11, y - 3), BLUE, BLUECUFF, hand)
    elif at == 'lift':
        morsel(T, 53, c + 1, n, -1)
        limb(T, sh, (58, c + 3), (50.6, c + 5.4), BLUE, BLUECUFF, hand)
    elif at == 'eat':
        h, w = morsel(T, 50, b + 10, n, -1)
        limb(T, sh, (50, c + .9), (50.6 - w * .4, b + 9.6 + h), BLUE, BLUECUFF, hand)


# the plate on its way: how far right and down it is; two places in one pose are drawn half and half, as a quick hand blurs
GONE = (9, 24)
WAY = {18: ((0, 0), (1, 4)), 19: ((1, 4),), 20: ((1, 4), (5, 13)), 21: ((5, 13),), 22: ((5, 13), GONE), 23: (GONE,), 24: (GONE, (5, 13)), 25: ((5, 13),), 26: ((5, 13), (1, 4)), 27: ((1, 4),), 28: ((1, 4), (0, 0))}


def server(T, art, p, dx, dy):
    """An arm from the right with the thumb on the plate's rim."""
    if not 16 <= p <= 30:
        return
    x, y = PLAN[art]['dish'][0] + 18 + dx, PLAN[art]['dish'][1] + 2 + dy
    if p in (16, 30):
        x += 9
    limb(T, (x + 26, y - 7), (x + 13, y - 3.6), (x + 5.4, y - 1.0), ('wi_shutter_green', 5.4), ('wi_cloth_white', 5.6), ('wi_skin', 2.8), wide=3.2)
    T.sprite(['..tt..', '.tTsss', 'tTssss', '..dsss', '..ddd.'], x - 1, y + 2, dict(t=('wi_skin', 4.4), T=('wi_skin', 3.6), s=('wi_skin', 3.0), d=('wi_skin', 2.0)))


FALL = {6: ('E', 'wi_celery', 0), 7: ('E', 'wi_celery', 1), 10: ('E', 'wi_celery', 0), 16: ('C', 'wi_batter', 0), 17: ('C', 'wi_batter', 1), 19: ('E', 'wi_batter', 0), 20: ('EC', 'wi_batter', 1), 21: ('E', 'wi_batter', 0), 22: ('EC', 'wi_batter', 1), 23: ('E', 'wi_batter', 0)}


def crumbs(T, art, p):
    """Crumbs of a loud bite: three by the lips, a pose later further down."""
    if p not in FALL:
        return
    b = PLAN[art]['b']
    who, name, k = FALL[p]
    for w in who:
        for i, j in (((3, 4), (1, 6)) if k == 0 else ((2, 8), (4, 7))):
            x, y = (13 + i, b + 7 + j) if w == 'E' else (50 - i, b + 9 + j)
            T.dot(x, y, name, 8.0 - j * .1)


def scene(p, art):
    p %= BEATS
    out = []
    for dx, dy in WAY.get(p, ((0, 0),)):
        T = Tones()
        wall(T, art)
        window(T, art, p)
        lamp(T, art)
        elder(T, art, p, 'body')
        child(T, art, p, 'body')
        table(T, art)
        tray(T, art)
        drinks(T, art)
        full = p >= FED['full']
        if (dx, dy) != GONE:
            plate(T, art, dx, dy, first=full or p < FED['child'], second=full or p < FED['elder'], stick=full and p < 31)
        server(T, art, p, dx, dy)
        child(T, art, p, 'arm')
        elder(T, art, p, 'arm')
        crumbs(T, art, p)
        im = np.zeros((N, N, 3))
        T.lay(im)
        out.append(im)
    return sum(out) / len(out)


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the supper club')


if __name__ == '__main__':
    skies = {'lamplit pine': [(y, pk.shade('wi_pine', s)) for y, s in ((4, 2.0), (12, 2.4), (24, 3.0))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
