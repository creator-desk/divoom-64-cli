"""blanchard-caverns: a guide lifts a lamp beside a dark river in a huge Ozark cave, and curtains of flowstone turn gold fold by fold; Arkansas, on a 64x64 LED panel.

The picture. Three depths of light, each its own colour. Near us a great curtain of flowstone hangs down the left wall in folds of unlike width and length, honey and cream where hidden lamps graze it,
violet where it climbs out of their reach, each fold ending in a thin edge that lets the light through. Past it a tall column and a slope stand in rose light, and through the opening behind them a farther
room glows pale jade. The river lies black under the curtain and holds it upside down. A paved path with a low rail and small lamps along its edge comes round the bend beside the water to a landing where
a guide and four visitors stand, one of them a child.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat: 32 poses). At pose 0 the lamp is up, the whole curtain is gold, the visitors look up and the child points. The guide lowers the
lamp and the gold goes back fold by fold, the nearest to the lamp first. The guide steps back from the rail, turns to the visitors, then turns to the river again; three drops fall and their rings cross the
reflection; a small bat crosses the far room. The lamp goes up and the folds light one after another, away from the lamp.

The loop closes without a jump because pose 0 is where that lighting ends: the last fold is gold by pose 30 and stays so through the join. The guide has stepped back to the same place by then, the bat has
gone behind the rose column, every ring has died away, and the ripple moves by two whole waves.

The face. A plain dark vault holds the clock, nothing changes at columns 10-54 above row 28, and the curtain, the river and the group lie whole below it.

The place. Blanchard Springs Caverns near Mountain View, Arkansas: its upper trail has draperies about 17 m long and a column of about 21 m, its lower one the stream that comes out of the hill as
Blanchard Springs. This is an invented room that brings the two together, not a view that can be photographed.

Scale. At the landing a metre is 9.4 px, so the guide (1.7 m) stands 16 rows tall and the child (1.15 m) 11 rows. The curtain is four times as far off, at 2.3 px a metre: its longest fold, 35 rows in the
art, comes to 15 m. The rail is about half a metre high. The landing is wider than the path, which narrows to 1.5 m at the bend.

Set here: the ar_blanchard_* ramps, `drape` (a curtain of flowstone from its creases), `light_up` (the same stone by two lights), `bank`, `column`, `river` (a column-by-column mirror with rings), `GUIDE`,
`HEADS`, `COAT`, `PACK` and `KID` (people 16 and 11 rows tall)."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'blanchard-caverns'
FRAMES, SPEED = 48, 200
META = {"title": "Underground River", "category": "nature",
        "description": "Deep under the Ozarks a lit path follows a dark river through a huge cave: a guide lifts a lamp and curtains of flowstone turn gold, fold by fold. "
                       "#arkansas #cave #pixelart"}
# the series' light text pair
TEXT_LIGHT = ('#FFF6EA', '#FFD482')

pk.register_ramps({
    'ar_foam': pk.make_ramp(['#3A5068', '#688496', '#9CB2B8', '#CCD6D0', '#EEEADA', '#FFFAEA']),
    'ar_wood': pk.make_ramp(['#1A1622', '#382C32', '#5E4A40', '#8C6E50', '#BE9C6E', '#ECD4A2']),
    'ar_iron': pk.make_ramp(['#0C0E18', '#1E222E', '#363C46', '#585E64', '#8C8A82', '#CEC2A4']),
    'ar_lamp': pk.make_ramp(['#38202E', '#80442E', '#CC7C30', '#FAB648', '#FFDE8E', '#FFF8E0']),
    'ar_skin': pk.make_ramp(['#30162A', '#66342E', '#A05C3C', '#D69262', '#F6C29A', '#FFE8D2']),
    'ar_hair': pk.make_ramp(['#120E16', '#2C1E22', '#563628', '#885A38', '#C0905C', '#ECD8B0']),
    'ar_denim': pk.make_ramp(['#141C34', '#263654', '#42587C', '#6C84A0', '#A2B4C0', '#DEE4DE']),
    'ar_cloth_red': pk.make_ramp(['#34122E', '#701A32', '#AC2A32', '#DA4E3E', '#F6906E', '#FFD8BE']),
    'ar_cloth_yellow': pk.make_ramp(['#4C303A', '#926232', '#D49A30', '#F8C84C', '#FFE692', '#FFF8D6']),
    'ar_cloth_green': pk.make_ramp(['#10262A', '#1C4A3A', '#306E44', '#5C9A54', '#A0C680', '#E4F0C8']),
    'ar_cloth_teal': pk.make_ramp(['#0E2A48', '#125870', '#1C8C92', '#4EC0B4', '#A2E2CE', '#EAF8EA']),
    'ar_cloth_navy': pk.make_ramp(['#0E1430', '#1C284E', '#344672', '#6076A0', '#9EB2CA', '#E4EAEC']),
    'ar_cloth_plum': pk.make_ramp(['#22143E', '#482A66', '#76468C', '#A67CB6', '#D6B6D8', '#F6ECF0']),
    'ar_paint_blue': pk.make_ramp(['#162040', '#28426C', '#446C98', '#7498B4', '#AEC6CE', '#E8EEE4']),
    # ---- the cave's own stone, one ramp for each light
    # near, in the hidden lamps' light: blue-black, violet, mauve rust, clay, honey, cream
    'ar_blanchard_stone': pk.make_ramp(['#0D0C24', '#2A1F48', '#623C56', '#A0644E', '#D8A56C', '#FBE8C4']),
    # the same stone when the guide's lamp shines through it: plum, copper, gold, pale gold
    'ar_blanchard_gold': pk.make_ramp(['#1A0F2A', '#4A2240', '#94483A', '#D8863A', '#F8C458', '#FFF2BE']),
    # the middle room: blue-black, violet, mauve, rose, shell
    'ar_blanchard_rose': pk.make_ramp(['#0E0E28', '#262048', '#543660', '#9A5670', '#DC9088', '#FCD6BC']),
    # the far room: blue-black, deep teal, jade, ice
    'ar_blanchard_jade': pk.make_ramp(['#0A1028', '#12284A', '#1C5068', '#3A8C8C', '#82C8B0', '#DCF4D8']),
    # the vault of the ceiling, out of every light
    'ar_blanchard_vault': pk.make_ramp(['#090A1C', '#14142E', '#201E42', '#322C58', '#4C4272', '#7A6A92']),
    # the paved path: slate violet, mauve grey, warm grey, cream
    'ar_blanchard_path': pk.make_ramp(['#16152E', '#302B4C', '#5A4C64', '#8E7674', '#CCAA88', '#FBE4B6']),
    # the river out of the light
    'ar_blanchard_water': pk.make_ramp(['#060A1C', '#0A1530', '#122746', '#22466A', '#4C7E98', '#A8CCD0']),
})
FINE = ('ar_blanchard_vault', 'ar_blanchard_water')        # quarter steps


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


# ---- the stone

def ledge(P, x):
    """The row where the ceiling ends and the curtain hangs from it."""
    return curve(P['ledge'], x)


def drape(T, G, P, glow):
    """The great curtain of flowstone: sheets hanging in folds from the ceiling's slope, no two of one width or length. Each fold turns from a dark crease to a lit crest and ends in a thin edge
    that lets the light through. G takes how far the guide's lamp has reached each pixel, `glow` one number a fold, 0..1."""
    led = np.round(ledge(P, XX))
    k = np.clip((YY - P['top']) / P['fall'], 0, 1.1) ** 1.2
    seams = [a + (b - a) * k + amp * np.sin((YY - P['top']) / wave + ph) * np.clip(k * 3, 0, 1) for a, b, amp, wave, ph in P['seams']]
    near = np.zeros((N, N))
    for lx, ly, r, a in P['hidden']:
        near = np.maximum(near, a * np.clip(1.1 - np.hypot((XX - lx) / r, (YY - ly) / (1.3 * r)), 0, 1))
    for i, up, hem, slope in P['folds']:
        left, right = seams[i], seams[i + 1]
        s = (XX - left) / np.maximum(right - left, 0.6)
        c = np.clip(s, 0, 1)
        foot = np.round(hem + slope * (c - 0.5) + 1.8 * np.sin(c * np.pi))
        on = (s >= 0) & (s < 1) & (YY >= led) & (YY <= foot)
        form = np.interp(s, [0, 0.12, 0.3, 0.62, 0.8, 1.0], [-2.6, -1.9, -0.5, 1.5, 0.9, -0.6])
        step = 1.9 + up + 3.4 * near + form * (0.5 + 0.5 * near) + 0.8 * (vn(XX * 1.2, YY / 4.0, 3.4, 40 + i) - 0.5)
        T.put(on, 'ar_blanchard_stone', whole(step, 2))
        G[on] = glow[i]
        past = YY > led + 5
        T.lift(on & ~shifted(on, -1, 0) & past, whole(0.9 + 1.5 * near, 2))      # the thin free edge: light comes through it
        T.lift(on & (YY == foot) & past, 1.2)


def column(T, pts, ramp, base, light, seed, tiers=0, hung=0):
    """A column or stalagmite from its outline: (row, middle, half width) down its length. light: which side is lit and how strongly; tiers: rows between the skirts of stone that ran down it;
    hung: over how many rows it grows out of the dark ceiling."""
    r = [p[0] for p in pts]
    c, w = np.interp(YY, r, [p[1] for p in pts]), np.interp(YY, r, [p[2] for p in pts])
    skirt = np.zeros((N, N))
    if tiers:
        skirt = np.mod((YY - r[0]) / tiers + 0.35 * np.sin(YY / 4.0 + seed), 1.0)
        w = w * (0.9 + 0.2 * skirt)
    s = (XX - c) / np.maximum(w, 0.4)
    on = (np.abs(XX - c) <= np.maximum(w, 0.5)) & (YY >= r[0]) & (YY <= r[-1])
    dark = 2.8 * np.clip(1 - (YY - r[0]) / hung, 0, 1) if hung else 0
    T.put(on, ramp, whole(base + light * s * 1.7 + 1.1 * (vn(XX * 1.6, YY / 2.6, 2.2, seed) - 0.5) + (0.9 - 1.6 * skirt if tiers else 0) - dark, 2))


def straws(T, P):
    """Stalactites: a few thin ones in loose groups, no two alike in length."""
    for x, up, n, w, ramp, st in P['straws']:
        for j in range(n):
            T.dot(x, up + j, ramp, st + 1.4 * j / n)
            if w > 1 and j < n * 0.55:
                T.dot(x + 1, up + j, ramp, st - 0.8)
            if w > 2 and j < n * 0.3:
                T.dot(x - 1, up + j, ramp, st - 0.4)


def vault(T, P):
    """The ceiling: broad slabs of dark rock, quiet behind the clock."""
    g = vn(XX + 0.6 * YY, YY * 1.9 - 0.3 * XX, 17.0, 5)
    T.put(YY < N, 'ar_blanchard_vault', whole(P['vault'][0] + P['vault'][1] * g + P['vault'][2] * YY / 30.0, 4))


def bank(T, P):
    """The foot of the wall: one low shelf of set stone along the water, its crest rising and dipping, a dark undercut over the river."""
    crest = np.round(curve(P['shelf'], XX) + 0.5 * np.sin(XX * 0.55))
    line = np.round(curve(P['water'], XX))
    on = (YY >= crest) & (YY < line) & (XX <= P['shelf'][-1][0])
    d = (YY - crest) / np.maximum(line - crest, 1)
    lit = np.zeros((N, N))
    for lx, ly, r, a in P['hidden']:
        lit = np.maximum(lit, a * np.clip(1.1 - np.abs(XX - lx) / r, 0, 1))
    T.put(on, 'ar_blanchard_stone', whole(2.6 + 3.0 * lit - 2.0 * d + 1.8 * (vn(XX + 1.4 * YY, YY / 2.0, 3.2, 71) - 0.5), 2))
    T.lift(on & (YY == crest), 1.4)


def far_room(T, P):
    """Two rooms beyond: rose light on the middle one, and past its opening the far one, pale jade, with its own floor and the path's lights going on into it."""
    on = poly(P['middle'])
    lx, ly, r = P['rose']
    d = np.hypot((XX - lx) / r, (YY - ly) / (1.1 * r))
    T.put(on, 'ar_blanchard_rose', whole(np.clip(5.4 - 4.2 * d, 0.7, 9) + 1.5 * (vn(XX * 1.3 + 0.3 * YY, YY / 2.4, 3.0, 12) - 0.5), 2))
    on = poly(P['far'])
    lx, ly, r = P['jade']
    d = np.hypot((XX - lx) / r, 1.1 * (YY - ly) / r)
    T.put(on, 'ar_blanchard_jade', whole(np.clip(7.6 - 6.4 * d ** 1.2, 0.8, 9) + 1.1 * (vn(XX * 1.4, YY / 2.2, 2.4, 22) - 0.5), 2))
    T.put(on & (YY >= P['floor']), 'ar_blanchard_jade', 2.6)


def above(P, glow):
    """Everything over the waterline, back to front; and how far the guide's lamp has reached each pixel of the curtain."""
    T, G = Tones(), np.zeros((N, N))
    vault(T, P)
    far_room(T, P)
    for c in P['far_columns']:
        column(T, *c)
    straws(T, P)
    for c in P['columns']:
        column(T, *c)
    T.put(poly(P['recess']) & (YY >= ledge(P, XX)), 'ar_blanchard_stone', whole(1.6 + 1.2 * vn(XX, YY / 2, 3.0, 9), 2))
    drape(T, G, P, glow)
    before = T.copy()
    bank(T, P)
    G[(T.step != before.step) | (YY >= P['shore'] - 3) & T.isa('ar_blanchard_stone')] = 0.6 * float(np.mean(glow))
    if P['still']:
        G[(XX >= 10) & (YY < 28)] = 0                      # nothing changes beside the clock
    return T, G


def light_up(T, G, down=0.0):
    """The picture in colour, the curtain between its own light and the guide's lamp; down: ramp steps darker, as in the water."""
    a, b = np.zeros((N, N, 3)), np.zeros((N, N, 3))
    D = T.copy()
    D.step = np.clip(D.step - down, 0, 10)
    D.lay(a)
    E = D.copy()
    E.name[E.isa('ar_blanchard_stone')] = E.index('ar_blanchard_gold')
    E.step = np.clip(E.step + 0.4, 0, 10)
    E.lay(b)
    g = (np.round(G * 8) / 8)[..., None]
    return a * (1 - g) + b * g


# ---- the river and the path

def river(src, P, p, rings):
    """Still black water: each column mirrors the stone above its own waterline, a little softened, dimmer toward us, with a slow ripple and rings where drops have fallen."""
    line = np.round(curve(P['water'], XX))
    j = YY - line
    dx = 0.9 * np.sin(2 * np.pi * (np.floor(YY / 2) / 5.3 - p / BEATS * 2)) * np.clip(j / 14, 0, 1)
    wide = np.pad(src, ((0, 0), (1, 1), (0, 0)), 'edge')
    soft = 0.8 * src + 0.1 * wide[:, :-2] + 0.1 * wide[:, 2:]
    sx = np.clip(XX + dx, 0, N - 1.001)
    x0 = np.floor(sx).astype(int)
    t = np.round((sx - x0) * 4)[..., None] / 4
    sy = np.clip(2 * line - YY - 1, 0, N - 1).astype(int)
    im = soft[sy, x0] * (1 - t) + soft[sy, x0 + 1] * t
    fade = np.clip(0.98 - 0.012 * j, 0.55, 0.98)[..., None]
    im = im * fade + colours('ar_blanchard_water', np.array(1.4)) * (1 - fade)
    for cx, cy, age in rings:
        d = np.hypot((XX - cx) / 2.4, YY - cy)
        on = np.abs(d - 0.85 * age - 0.15) < 0.42
        a = (0.75 - 0.11 * age) * np.clip(0.05 + 1.1 * np.abs(YY - cy) / np.maximum(d, 0.5), 0, 1) * on      # brightest on its near and far sides
        im = im * (1 - a[..., None]) + colours('ar_blanchard_water', np.array(8.6)) * a[..., None]
    shore = (j >= 0) & (j < 1)
    im[shore] = im[shore] * 0.55
    return im


def way(T, P):
    """The bank, the paved path along the river, and the lights along its edge."""
    rock = poly(P['rock'])
    T.put(rock, 'ar_blanchard_stone', whole(1.3 + 1.7 * vn(XX + YY, YY * 2, 4.0, 31) + 0.6 * vn(XX, YY, 1.6, 33), 2))
    pave = poly(P['path'])
    glow = np.zeros((N, N))
    for x, y, r in P['lights']:
        glow = np.maximum(glow, np.clip(1 - np.hypot((XX - x) / (2.0 * r), (YY - y) / r), 0, 1))
    T.put(pave, 'ar_blanchard_path', whole(3.0 + 3.6 * glow + 0.5 * (vn(XX, YY * 2, 5.0, 35) - 0.5), 2))
    T.lift(rock & ~pave, whole(1.0 * glow, 2))
    for x, y, r in P['lights']:
        T.dot(x, y, 'ar_lamp', 8.6 if r > 3 else 7.4)


def rail(T, P):
    """A low rail on the river side: one line of steel, a post every few metres."""
    for (x0, y0), (x1, y1) in zip(P['rail'], P['rail'][1:]):
        for x, y in pk.line(x0, y0, x1, y1):
            T.dot(x, y, 'ar_iron', 7.4 if y > P['shore'] + 6 else 6.4)
    for x, y0, y1 in P['posts']:
        for r in range(y0 + 1, y1 + 1):
            T.dot(x, r, 'ar_iron', 4.4)


# ---- the people

# the guide's lamp arm is 5.7 px from shoulder over elbow to hand in every pose, the child's 3.4
# all face left, three-quarter view. h H hair, L S s skin lit to shaded, e eye, m closed smile, J j d jacket lit to shaded, t its trim, P p trousers, b shoes, g a hand
GUIDE = {
    'low': ['....hhhh.',
            '...hHhhhh',
            '...LLLShh',
            '...LeSSsh',
            '...LSSSs.',
            '...LmSs..',
            '....tts..',
            '...JJjjd.',
            '..JJjjjjd',
            '.JJJjjjjd',
            '.JJdjjjjd',
            '..Jdjjjdd',
            '...pPpppg',
            '...pP.pp.',
            '...pP.pp.',
            '..bbb.bbb'],
    'mid': ['....hhhh.',
            '...hHhhhh',
            '...LLLShh',
            '...LeSSsh',
            '...LSSSs.',
            '...LmSs..',
            '....tts..',
            'J..JJjjd.',
            '.JJJjjjjd',
            '.JJdjjjjd',
            '...djjjjd',
            '...jjjjdd',
            '...pPpppg',
            '...pP.pp.',
            '...pP.pp.',
            '..bbb.bbb'],
    'high': ['....hhhh.',
             '...LHhhhh',
             '...LLSShh',
             '.J.LeSSsh',
             '..JLSSSs.',
             '..J.mSs..',
             '..J.tts..',
             '..JJJjjd.',
             '...JjjjJd',
             '...djjjjd',
             '...jjjjjd',
             '...jjjjdd',
             '...pPpppg',
             '...pP.pp.',
             '...pP.pp.',
             '..bbb.bbb'],
    # turned to the visitors, the lamp still on the river side
    'talk': ['...hhhh..',
             '..hhhhHh.',
             '..hhSLLL.',
             '..hsSSeL.',
             '...sSSSL.',
             '....sSmL.',
             '....stt..',
             '...djjJJ.',
             '..JjjjjJJ',
             '.JJjjjjJJ',
             '.JdjjjjJJ',
             '..JjjjjJJ',
             '...ppPppg',
             '...pp.Pp.',
             '...pp.Pp.',
             '..bbb.bbb']}
GUIDE_INK = dict(h=('ar_hair', 0.8), H=('ar_hair', 2.4), L=('ar_skin', 4.4), S=('ar_skin', 3.2), s=('ar_skin', 2.0), e=('ar_hair', 0.0), m=('ar_skin', 1.0), g=('ar_skin', 4.0),
                 J=('ar_cloth_green', 6.0), j=('ar_cloth_green', 4.6), d=('ar_cloth_green', 3.0), t=('ar_cloth_yellow', 5.4), P=('ar_wood', 5.4), p=('ar_wood', 4.0), b=('ar_iron', 2.6))

HEADS = {'level': ['.hhhh.',
                   'hHhhhh',
                   'LLLShh',
                   'LeSSsh',
                   'LSSSs.',
                   'LmSs..'],
         'up': ['..hhh.',
                'LLHhhh',
                'LLSShh',
                'eSSSsh'.replace('eS', 'Le'),
                'LSSSs.',
                '.mSs..']}
LONG = {'level': ['.hhhh.',
                  'hHhhhh',
                  'LLLShh',
                  'LeSShh',
                  'LSSShh',
                  'LmSshh'],
        'up': ['..hhh.',
               'LLHhhh',
               'LLSShh',
               'LeSShh',
               'LSSShh',
               '.mSshh']}
COAT = ['..tts..',
        '.JJjjd.',
        'JJjjjdd',
        'JJjjjdd',
        'JJdjjdd',
        '.gdjjd.',
        '.pPpp..',
        '.pP.pp.',
        '.pP.pp.',
        'bbb.bbb']
PACK = ['..tts...',
        '.JJjqkk.',
        'JJjjqkKk',
        'JJjjqkKk',
        'JJdjqkkk',
        '.gdjjdk.',
        '.pPpp...',
        '.pP.pp..',
        '.pP.pp..',
        'bbb.bbb.']
KID = {'level': ['.hhhh.',
                 'hHhhhh',
                 'LLLShh',
                 'LeSSsh',
                 'LSmSs.',
                 '.JJjd.',
                 'JJjjjd',
                 'JJjjjd',
                 'gpPppg',
                 '.pP.p.',
                 'bbb.bb'],
       'point': ['.........',
                 '.........',
                 '.....hhh.',
                 '...LLHhhh',
                 '.g.LLSShh',
                 '.g.LeSSsh',
                 '..JLSmSs.',
                 '...JJJjd.',
                 '...Jjjjjd',
                 '....jjjjd',
                 '....pPppg',
                 '....pP.p.',
                 '...bbb.bb']}


def person(T, spec, up):
    x, foot = spec['at']
    ink = dict(spec['ink'])
    body = PACK if spec.get('pack') else COAT
    T.sprite(body, x, foot, ink)
    head = (LONG if spec.get('long') else HEADS)['up' if up else 'level']
    T.sprite(head, x + (1 if up and not spec.get('long') else 0), foot - len(body), ink)


def ink(skin, hair, cloth, st, legs, trim=('ar_foam', 7.0)):
    c, n = cloth
    return dict(h=('ar_hair', hair), H=('ar_hair', hair + 1.4), L=('ar_skin', skin + 1.1), S=('ar_skin', skin), s=('ar_skin', skin - 1.1), e=('ar_hair', 0.0), m=('ar_skin', max(0.8, skin - 1.8)),
                g=('ar_skin', skin + 0.8), J=(c, n + 1.3), j=(c, n), d=(c, n - 1.6), t=trim, P=(legs[0], legs[1] + 1.2), p=legs, b=('ar_iron', st), k=('ar_wood', 4.0), K=('ar_wood', 5.6), q=('ar_iron', 3.0))


CAST = {'child': ink(4.6, 1.6, ('ar_paint_blue', 5.6), 5.0, ('ar_wood', 3.6), ('ar_cloth_red', 5.0)),
        'parent': ink(4.4, 0.8, ('ar_cloth_red', 4.6), 2.6, ('ar_denim', 3.6)),
        'elder': dict(ink(7.4, 8.4, ('ar_cloth_yellow', 4.2), 2.6, ('ar_denim', 3.0), ('ar_cloth_teal', 4.4)), h=('ar_foam', 4.6), H=('ar_foam', 6.4)),
        'friend': ink(2.4, 0.6, ('ar_cloth_plum', 5.6), 2.6, ('ar_cloth_navy', 3.4), ('ar_cloth_yellow', 5.4))}

LAMP = ['.g.',                                             # the hand on its bail
        'iIi',
        'wWw',
        'wWw',
        'iIi']
LAMP_INK = dict(g=('ar_skin', 4.2), i=('ar_iron', 5.6), I=('ar_iron', 7.6), w=('ar_lamp', 7.0), W=('ar_lamp', 9.8))


# ---- the story

def story(q):
    """Pose q of the loop. 0: the lamp is up and the whole curtain is gold. It comes down, the glow eases back fold by fold; the guide turns to the visitors; drops fall, a bat crosses far off;
    the guide turns to the curtain again, lifts the lamp, and the folds light one after another until pose 0 comes round."""
    return 'high' if q <= 5 or q >= 23 else 'mid' if q in (6, 7, 21, 22) else 'talk' if 10 <= q <= 17 else 'low'


def glows(q, n):
    """How far each fold has taken the lamp's light, 0..1, the nearest to the lamp (the last) first; the light goes back the same way."""
    out = []
    for i in range(n):
        lag = (n - 1 - i) * 0.55
        rise = ease((q - 22.0 - lag) / 4.0)
        fall = 1 - ease((q - 5.0 - 0.7 * lag) / 5.0)
        out.append(float(max(rise if q >= 16 else 0, fall if q < 16 else 0)))
    return out


def step_out(q):
    """How many pixels back from the rail the guide stands: a step to the visitors and a step out again."""
    return int(np.interp(q, [8, 10, 18, 20], [0, 2, 2, 0]).round())


HAND = {'low': (0, 6), 'talk': (0, 6), 'mid': (-1, 8), 'high': (0, 12)}        # where the lamp hand is: columns in, rows above the feet
LIGHT = dict(HAND, high=(-1, 14))                                              # and where its light on the path and the water is reckoned from


def lamp_at(P, q, at=HAND):
    arm = story(q)
    dx, up = at[arm]
    x, foot = P['guide']
    x += step_out(q)
    return x + dx, foot - up, arm


def warm(T, x, y, reach, by):
    """The lamp's pool: what it reaches moves up its own ramp."""
    d = np.hypot(XX - x, 1.15 * (YY - y)) / reach
    a = whole(by * np.clip(1 - d, 0, 1) ** 1.2, 2)
    T.lift(a > 0, a)


def drops(P, q):
    """Drops falling and the rings they leave: [(x, row)], [(x, row, age)]."""
    fall, rings = [], []
    for x, y0, y1, start in P['drops']:
        k = (q - start) % BEATS
        if k < 4:
            fall.append((x, int(round(y0 + (y1 - y0) * ((k + 0.6) / 4.2) ** 1.7))))
        elif k < 10:
            rings.append((x, y1, k - 4))
    return fall, rings


BAT = [['b.b', '.b.'], ['.b.', 'b.b']]


def scene(art, p=0):
    P = PLAN[art]
    n = len(P['seams']) - 1
    glow = glows(p, n)
    lx, ly, arm = lamp_at(P, p, LIGHT)
    hx, hy, _ = lamp_at(P, p)
    T, G = above(P, glow)
    ly += 2                                                # the flame, under the hand
    out = light_up(T, G)
    bat(out, P, p)
    fall, rings = drops(P, p)
    wet = river(light_up(T, G, 1.3), P, p, rings)
    on = poly(P['river'])
    out[on] = wet[on]
    pool(out, on, lx, ly, P)
    W = Tones()
    way(W, P)
    warm(W, lx + 1, P['guide'][1] + 1, 15 if arm != 'high' else 19, 3.4 if arm != 'high' else 2.6)
    rail(W, P)
    for s in P['cast']:
        if s['who'] == 'child':
            up = p <= 6 or p >= 24
            rows = KID['point' if up else 'level']
            W.sprite(rows, s['at'][0] - (3 if up else 0), s['at'][1], CAST['child'])
        else:
            person(W, dict(s, ink=CAST[s['who']]), p <= 7 + s['lag'] or p >= 23 + s['lag'])
    W.sprite(GUIDE[arm], P['guide'][0] + step_out(p), P['guide'][1], GUIDE_INK)
    W.sprite(LAMP, hx - 1, hy + 4, LAMP_INK)
    W.lay(out)
    for x, y in fall:
        if 0 <= y < N:
            out[y, x] = out[y, x] * 0.35 + colours('ar_foam', np.array(8.0)) * 0.65
    return out


def pool(out, on, lx, ly, P):
    """The lamp in the water: a few level bars under it."""
    for y, x0, x1, a in ((-2, -4, -1, 0.34), (0, -7, -2, 0.40), (3, -5, -3, 0.22)):
        r = P['guide'][1] + y - (2 if ly < P['guide'][1] - 8 else 0)
        m = on & (YY == r) & (XX >= lx + x0) & (XX <= lx + x1)
        out[m] = out[m] * (1 - a) + colours('ar_lamp', np.array(7.0)) * a


def bat(out, P, q):
    x0, x1, y, a, b = P['bat']                              # it comes from behind the stone at column b and goes behind the column at a
    k = q - 9
    if 0 <= k < 12:
        x = x0 + (x1 - x0) * k / 11.0
        r = y + 1.2 * np.sin(k * 0.9)
        for j, row in enumerate(BAT[k // 2 % 2]):
            for i, ch in enumerate(row):
                c, w = int(round(x)) + i, int(round(r)) + j
                if ch == 'b' and a <= c <= b:
                    out[w, c] = colours('ar_blanchard_vault', np.array(0.6))


CAST_AT = [dict(who='friend', at=(57, 55), lag=1, long=True), dict(who='elder', at=(44, 58), lag=0), dict(who='parent', at=(51, 60), lag=1, pack=True), dict(who='child', at=(38, 61), lag=0)]
ART = dict(
    ledge=[(-4, -3), (9, -1), (20, 3), (28, 7), (34, 10), (42, 12)], top=0, fall=34, shore=39,
    # (column at the top, column at the hem, sway, its wave, its phase) of each crease; the folds between them: (which, lift, hem row, how the hem slants)
    seams=[(-7, -10, 0, 5, 0), (1, -1, 1.0, 6, 0.4), (5, 6.5, 1.5, 6.5, 2.0), (6.5, 9.5, 1.2, 6, 2.6), (14, 19, 1.7, 7, 0.9), (15.5, 22, 1.3, 7, 1.4), (22, 30, 1.6, 6.5, 3.0), (24.5, 33.5, 1.2, 6, 3.6), (31, 39.5, 0.9, 6, 1.2)],
    folds=[(7, 0.0, 19, -5), (0, -0.2, 34, 1), (2, -0.7, 28, 1), (1, 0.3, 32, -2), (4, -0.7, 26, -2), (3, 0.5, 32, -3), (6, -0.4, 21, -4), (5, 0.5, 28, -5)],
    hidden=[(5, 33, 22, 1.0), (26, 25, 18, 1.1)],
    recess=[(-1, 0), (30, 6), (32, 14), (33, 40), (-1, 40)],
    shelf=[(-1, 35.4), (5, 36), (10, 34.4), (17, 35.6), (22, 33.6), (27, 34.4), (33, 34.6), (38, 35.6)],
    vault=(1.6, 2.4, 0.6),
    middle=[(30, 6), (44, 8), (52, 5), (64, 2), (64, 48), (30, 40)], rose=(56, 34, 27),
    far=[(41, 38), (41, 26), (43, 21), (46, 18), (51, 15), (56, 16), (59, 20), (61, 26), (61, 37)], jade=(52, 32, 18), floor=33,
    far_columns=[([(16, 53.6, 2.4), (20, 53.2, 1.2), (26, 53, 0.9), (30, 53.2, 1.4), (34, 53.4, 2.8)], 'ar_blanchard_jade', 6.6, -1.0, 5, 0, 6), ([(27, 46.4, 0.5), (30, 46.4, 1.0), (34, 46.6, 2.3)], 'ar_blanchard_jade', 4.2, 1.0, 3),
                 ([(30, 49.6, 0.5), (34, 49.6, 1.0)], 'ar_blanchard_jade', 2.6, 0.6, 5)],
    columns=[([(8, 39.6, 4.6), (12, 39.4, 2.8), (18, 39, 1.8), (26, 39.2, 2.0), (36, 39.5, 3.6)], 'ar_blanchard_rose', 5.8, 0.9, 7, 6.5, 9),
             ([(25, 58, 0.5), (28, 58, 1.2), (35, 58.3, 2.0), (41, 58.5, 3.4)], 'ar_blanchard_rose', 5.0, -0.9, 11, 5.0),
             ([(0, 65, 9), (6, 64.5, 5.0), (16, 64, 3.4), (28, 64, 4.0), (44, 64, 6.0)], 'ar_blanchard_rose', 5.0, -1.1, 9, 8.0, 14)],
    straws=[(35, 11, 4, 2, 'ar_blanchard_rose', 2.4), (44, 9, 10, 2, 'ar_blanchard_rose', 2.6), (47, 8, 5, 1, 'ar_blanchard_rose', 2.4), (49, 7, 14, 3, 'ar_blanchard_rose', 3.0), (57, 4, 9, 2, 'ar_blanchard_rose', 2.4)],
    water=[(-1, 40), (24, 40), (31, 38), (38, 37), (44, 35), (54, 33)],
    river=[(-1, 40), (24, 40), (31, 38), (38, 37), (44, 35), (54, 33), (55, 35), (49, 38), (44, 41), (39, 45), (34, 51), (30, 57), (27, 64), (-1, 64)],
    rock=[(54, 33), (49, 38), (44, 41), (39, 45), (34, 51), (30, 57), (27, 64), (64, 64), (64, 36)],
    path=[(56, 33), (51, 37.5), (46, 41), (41, 45), (36, 51), (32, 57), (29, 64), (64, 64), (64, 50), (59, 44), (56, 40), (57, 36), (61, 33)],
    lights=[(31, 61, 5), (39, 48, 4.2), (46, 41, 3.2), (51, 38, 2.4), (55, 35, 2)],
    rail=[(27, 60), (32, 52), (36, 46), (41, 41), (46, 38), (54, 33)], posts=[(27, 60, 63), (32, 52, 56), (37, 45, 49), (43, 40, 42)],
    still=False,
    guide=(27, 59), cast=CAST_AT,
    bat=(61, 38, 19, 42, 58), drops=[(18, 8, 52, 9), (6, 34, 58, 14), (23, 28, 46, 19)])
FACE = dict(
    ART, still=True,
    ledge=[(-4, 3), (0, 8), (4, 16), (9, 26), (13, 29), (24, 31), (34, 33), (42, 34)], top=8, fall=36, shore=45,
    seams=[(-7, -9, 0, 5, 0), (-1, -1, 0.6, 5, 0.4), (2.5, 5.5, 0.9, 5, 2.0), (4, 8, 0.8, 5, 2.6), (8.5, 15.5, 1.0, 6, 0.9), (10, 18, 0.8, 6, 1.4), (15, 25, 0.9, 6, 3.0), (17.5, 28, 0.7, 5, 3.6), (23, 34, 0.6, 5, 1.2)],
    folds=[(7, 0.0, 35, -1), (0, -0.2, 40, 1), (2, -0.7, 37, 1), (1, 0.3, 40, -1), (4, -0.7, 36, -1), (3, 0.5, 40, -2), (6, -0.4, 34.6, -1), (5, 0.5, 38.4, -5)],
    hidden=[(4, 40, 18, 1.0), (22, 36, 14, 1.1)],
    recess=[(-1, 8), (9, 26), (28, 31), (30, 46), (-1, 46)],
    shelf=[(-1, 42.2), (4, 42.6), (9, 41.4), (15, 42.4), (20, 41), (25, 41.2), (34, 42)],
    middle=[(28, 31), (40, 33), (52, 31), (64, 28), (64, 52), (28, 46)], rose=(56, 40, 20),
    far=[(38, 44), (38, 37), (41, 34), (46, 32), (52, 32), (57, 35), (59, 39), (59, 44)], jade=(50, 41, 13), floor=41,
    far_columns=[([(33, 51.6, 2.2), (36, 51.4, 1.1), (39, 51.4, 1.0), (42, 51.6, 2.2)], 'ar_blanchard_jade', 6.6, -1.0, 5, 0, 6), ([(37, 44.4, 0.5), (39, 44.4, 0.9), (42, 44.6, 1.9)], 'ar_blanchard_jade', 4.2, 1.0, 3)],
    columns=[([(32, 36, 4), (35, 36, 2.4), (39, 36, 1.7), (43, 36, 3)], 'ar_blanchard_rose', 5.8, 0.9, 7, 5, 7),
             ([(36, 57, 0.5), (39, 57, 1.2), (45, 57.4, 2.8)], 'ar_blanchard_rose', 5.0, -0.9, 11, 5.0),
             ([(0, 66, 7), (12, 65.5, 4.0), (28, 64, 3.0), (36, 64, 4.0), (48, 64, 5.4)], 'ar_blanchard_rose', 4.6, -1.1, 9, 8.0, 34)],
    straws=[(41, 32, 4, 1, 'ar_blanchard_rose', 2.6), (47, 31, 6, 2, 'ar_blanchard_rose', 3.0)],
    water=[(-1, 46), (22, 46), (29, 45), (36, 44), (42, 42), (54, 41)],
    river=[(-1, 46), (22, 46), (29, 45), (36, 44), (42, 42), (54, 41), (54, 42.5), (48, 44), (42, 47), (37, 50), (33, 54), (30, 59), (27, 64), (-1, 64)],
    rock=[(54, 41), (54, 42.5), (48, 44), (42, 47), (37, 50), (33, 54), (30, 59), (27, 64), (64, 64), (64, 43)],
    path=[(57, 41), (50, 44.5), (44, 47), (39, 50), (35, 54), (32, 59), (29, 64), (64, 64), (64, 50), (59, 47), (57, 45), (61, 41)],
    lights=[(31, 62, 5), (39, 51, 4.2), (47, 45, 2.6), (52, 43, 2)],
    rail=[(27, 62), (32, 54), (36, 49), (41, 46), (47, 43), (55, 41)], posts=[(27, 62, 63), (32, 54, 58), (37, 48, 52), (43, 45, 47)],
    guide=(27, 61), cast=[dict(c, at=(c['at'][0], c['at'][1] + 2)) for c in CAST_AT],
    bat=(59, 35, 34, 39, 56), drops=[(18, 40, 55, 9), (6, 44, 59, 14), (23, 41, 51, 19)])
PLAN = {True: ART, False: FACE}


def frame_at(p, art):
    return scene(art, p)


# The 240 colours the picture was first fitted to, three numbers each: red, green and blue, two digits each and two more for the part below one, which settles near ties. Held here, so that a change in one place cannot shift a shade anywhere else.
HELD = np.array([int(v, 16) for v in '0EEB 1058 28B7 0F20 1C60 37EC 1025 2208 40FE 108C 0D9E 20DC 124C 287D 488C 1280 0E80 1680 13FA 1289 2DE3 147C 323B 51FA 17C2 11C9 272A 18C1 15C4 31C2 18D2 3CB2 593C 198D 10F7 1C52 1A87 4698 6047 1BDB 17D7 36C7 1CBF 50A7 6864 1D19 4519 4819 1F22 14E8 285C 1F80 1680 1C80 233C 1BAB 3EF0 2427 1B5E 3507 249B 5F48 70F4 255D 277D 34DE 2680 1A80 1F80 2680 5C80 3F80 2750 1701 26FF 2880 9980 9A80 2A0E 1FB8 47F1 2B74 6E68 7A68 2BAB 2F42 4AD7 2BBD 202F 3F9D 2C80 1E80 2280 303C 1A2D 2514 307A 1EC8 2FCA 3230 1EA5 37E8 3286 7D80 8379 334D 242D 4442 3534 3A1A 57B4 3699 4471 64B9 3809 26BD 4B9F 387A 207E 2576 3A80 8C80 8C80 3B80 7980 4880 3C82 20A2 398E 3EBA 4427 4E89 3ED2 27C1 40C0 3ED5 2A65 48FD 3F72 2C65 5413 4261 26D7 261E 42F8 5064 6D2E 4480 6C80 9880 44ED 26C5 382A 4571 3C8F 588A 4634 2E65 4F02 475A 2DD9 4719 4899 4BF3 598C 49AD 35AA 3CA1 49C0 23CD 4050 49F7 3145 59A9 4AE6 2779 2BD7 4C80 9B80 9580 4D37 31DB 4D11 4E25 5B61 7431 4FDE 2A3B 3ADA 508E 566E 5C8A 50A1 4480 5E77 5113 41DD 4381 5365 34E8 49AC 539F 6970 813C 541A 3560 5225 54CC 36D8 5F0C 56A0 2F34 4258 58A9 3011 3885 5A5A 4CDD 647F 5AE3 38B3 4EB3 5AEC 38EB 4577 5C49 2CD1 3E32 5C80 9A80 5480 5E80 AA80 9E80 5F1D 4A50 4097 60C5 332B 3963 6197 6D8E 8025 6224 3C5E 564C 6267 3D1F 4C64 632A 3DC2 61AE 63DC 3596 42B4 6574 6872 6D61 663F 34C4 2EA3 675A 568C 683F 67C5 374B 38B9 6880 8D80 AD80 6966 41B4 489C 6A0F 40B8 5143 6A4E 399C 42E9 6C79 41E9 63A7 6EF8 57E5 5276 6F6A 35AA 3D41 700D 5B06 4565 7059 78CC 8200 7080 B980 A780 7169 3CE6 3753 7199 46D2 4CC7 7278 4683 547B 736C 3B2F 3E96 7446 48C1 3B7D 746E 3EFD 4490 7483 6190 6C5F 74EA 458F 65D7 7680 4680 8C80 7972 4B6A 50BA 7A53 4C5A 4A1B 7A92 40BD 399A 7B63 4198 433B 7F7B 7F8D 7A9B 7FBD 6479 4E46 8176 6C8F 7074 8183 508A 51E8 827D 3E96 3C6A 8280 C880 B080 82E7 488E 370E 83CE 44B1 4029 8426 4BA6 4636 84F9 5541 3E4C 8840 4EF0 6C24 893A 55AB 4D80 89AF 6561 55E1 8AAB 4B9A 3965 8C40 4DCC 444D 8E71 76A3 745D 8E80 2280 3280 8F2A 8E80 8380 909B 5AA1 500A 9180 AF80 C180 9201 5327 3859 9357 5313 415A 9376 57BA 46BC 9429 60C0 3D39 9474 4892 3A7C 96AC 6D0A 53CF 96FE 554F 6F29 970B 761F 6000 9950 6003 4C02 9A80 6E80 AC80 9B29 5849 3A61 9C77 5C47 4428 9E6F 8390 7973 A09C 7153 42A8 A0AB 64A7 4DFD A248 5F12 3C46 A257 66EE 39CB A26F 63A5 72F1 A3F8 6427 44E5 A4F1 7B8C 56E4 A580 5880 3A80 A704 6CDA 4C00 A7E1 86C6 64B8 A880 BB80 BE80 AA80 6480 7680 AB70 666E 3AAD AD78 9088 7E85 ADAB 69C1 4508 AE7A 7482 567A AFC4 A6A2 A76E B0A5 6F55 39C5 B321 711C 469A B37E 79DB 49EB B506 7B2B 5458 B540 6ED7 408A B676 781B 3C9D B67D 6783 3A7F B763 9391 6CBB B880 3380 3580 BB80 7380 7C80 BBBE 8142 5179 BC73 8485 5D7B BC80 9D80 8380 BD7D 75DF 4109 BDB8 7DF6 45B1 BE80 9980 C780 C207 8B23 5B0C C270 8843 4E63 C400 B280 A980 C52C 7C58 3F9A C77B 7683 3A7E C7B5 845D 459B C880 8480 5880 C940 90C3 5A6D CA3F 94A4 6478 CA53 8DB0 4E5F CC48 AC6D 7356 CC80 8280 8280 CC80 AA80 8880 CE4C 97FD 58F6 CE92 9D5D 645A CF80 8080 3D80 D042 89DD 4568 D1DA 93D5 4E68 D480 9A80 3080 D4DA DBB2 D29E D680 9C80 5780 D7B4 A1F2 6142 D880 8680 3A80 D880 8F80 4380 D880 B880 9480 D8AB A608 6C7C DA80 4E80 3E80 DA80 9980 4C80 DC80 A280 5580 DE19 9419 8B19 DE80 9E80 7080 DEED C912 AEED E080 9680 4280 E180 9F80 4B80 E180 AC80 5E80 E1D0 B6EA 829A E1E6 B1E6 6DC7 E380 A880 5480 E480 C780 9F80 E7D1 B2E2 5D5F E880 A580 4980 EA80 AE80 5280 EB2C C727 98D8 EBC7 C491 8597 ED5D BF85 6FCF EE80 B680 8C80 EF80 BC80 4580 F080 B480 5080 F1C9 D742 ACF4 F280 BE80 5A80 F610 D29A 8995 F636 D9BC A006 F880 C480 5880 F880 CC80 A880 F9B9 E388 B5CA FA3A D011 728A FB96 E8D7 C439 FC80 CA80 6B80 FC80 DB80 8B80 FE63 E63B A460 FF17 F1A8 BECE FF80 F880 E080'.split()]).reshape(-1, 3)


def hold(im):
    """Every pixel in the nearest of the held colours."""
    near = ((im[..., None, :] - HELD // 256 - (HELD % 256 - 127.5) / 256) ** 2).sum(-1).argmin(-1)
    return HELD[near] // 256


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: hold(np.clip(frame_at(p, art), 0, 255).round()) for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'cavern')


if __name__ == '__main__':
    skies = {'cave vault': [(0, pk.shade('ar_blanchard_vault', 4.5)), (63, pk.shade('ar_blanchard_vault', 4.5))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
