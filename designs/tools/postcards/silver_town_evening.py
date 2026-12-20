"""silver-town-evening: a narrow brick mining town under a steep forested slope at dusk, two turrets, lit windows, an old pickup at the kerb, mist coming down; for the Idaho series on a 64x64 LED panel.

The picture. An October evening in a silver-mining town in a narrow mountain valley of the Idaho panhandle, seen from the street. Across the street stands one row of old brick business blocks, two
and three storeys, their fronts flat and level: red brick and buff brick, each with a pale cornice and a dark row under it, tall narrow upper windows with pale lintels and sills, shopfronts at the
street with wide display windows and a recessed door, some under a plain canvas awning. The corner block has a round turret at its corner, a drum with narrow windows and a pointed slate cone; a smaller
turret stands at the corner of the buff block. A narrow lane runs back between two blocks, full of mist. Behind the roofs the valley's side rises steep and dark with ranks of fir up to a ragged ridge
against the last rose light in the sky. Low cloud lies over the ridge and slides down the slope in slow lilac bands, between the ranks of fir. The upper windows and shops are lit amber; one street lamp
glows on the far sidewalk; the wet street shows soft broken reflections. On this side of the street an old pickup is parked at the kerb, side on: a long hood, rounded front fenders, a cab set back and
a separate step-side bed. There are no signs, letters or words anywhere.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The mist comes down the slope all the time, a band at a time, slowly. Early in the loop a person in a dark coat steps out
from behind the pickup's cab on the far sidewalk and walks left along the shopfronts, past the lamp, and out of the picture. Window light holds still.

The face. The same street from a little farther off: the roofs lie on row 35 and below, the turrets' tips on rows 22 and 25 outside the clock's columns, the dark forested slope behind the clock and
date, the ridge and a strip of dusk sky above it. The mist moves only in
the side columns and in the band over the roofs; nothing at x 10-54 above row 28 changes.

Scale (a person is 1.7 m). Art: we stand across the way, the eye 1.6 m up and the horizon on row 45; the fronts stand about 20 m off at 1.85 px a metre, their foot on row 48 (1.6 x 1.85 rows under the horizon):
a shop floor 4.3 m (8 rows), upper floors 3.8 m (7 rows), a cornice 1.6 m (3 rows), so a three-storey block is 25 rows (top row 23) and a two-storey block 18 (row 30); the windows are 1.1 x 2.2 m (2 x 4 px).
The walker on the far sidewalk is 1.7 m, 3.1 px true; drawn 4 rows so that a head, a coat and legs show. The turrets' cones rise 10 and 7 rows over their drums (tips on rows 8 and 12). The pickup
is about 8.5 m off at 4.4 px a metre: its tyres on row 52 (7 rows under the horizon), 4.9 m long and 1.9 m to the cab roof, 22 x 8 px true; drawn 24 x 11 px, a little long and a quarter tall, so that the
hood, the cab's window and the separate bed read. The face: horizon row 51, the fronts at 1.3 px a metre (foot row 53, floors 6 and 5 rows), the walker 3 rows, the pickup at 3.2 px a metre (16 x 6 px
true, drawn 17 x 8, tyres on row 56).

Light: the sun has set behind the ridge to the left; the sky's afterglow is rose low in the west, indigo overhead. The slope is in deep shade; the brick fronts take the soft light of the sky, a little
brighter on the left; the warm light comes from the windows, the shops and the lamp. Frame-0 luma sits in the dusk band: dark forest and street against lit windows, rose sky and lilac mist.

Text: the series' light pair over a dark ground. SAFE_LIGHT gives the highest step of each ramp that may lie behind it, checked in __main__.

Helpers from the opener (sawtooth_stanley_dawn.py on idaho-a): beat, _hash, vn, colours, whole, curve, Tones, uncross, sky, veil, the series' ramps. Its own: the fir ranks of the slope, the mist
that comes down it, the brick blocks (cornices, windows, shopfronts, awnings), the turrets, the lane, the street with its lamp and reflections, the pickup and the walker."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'silver-town-evening'
FRAMES, SPEED = 48, 200
META = {"title": "Silver Town", "category": "creative",
        "description": "Mist comes down the steep forested slope over an old brick silver-mining town in an Idaho mountain valley at dusk: lit windows, two turreted corners, a lamp on the wet street and an old pickup parked at the kerb. "
                       "#idaho #smalltown #pixelart"}
# the series' light pair, for dusk and night (from the opener)
TEXT_LIGHT = ('#FFF8EC', '#FFD266')

# the series' ramps (from the opener, sawtooth_stanley_dawn.py), those this picture uses: shadow .. full light, 11 steps (0-10)
pk.register_ramps({
    # dusk to blue hour: night blue (0-1), indigo (2-3), violet (4-5), mauve (6-7), coral rose (8-9), peach (10)
    'id_dusk': pk.make_ramp(['#0E1446', '#2A2A78', '#5C3C92', '#A0589A', '#E88A92', '#FFC8A8']),
    # lodgepole and fir: ink (0-1), blue green (2-3), pine (4-5), green (6-7), pale needles (8-9), sunlit (10)
    'id_lodgepole': pk.make_ramp(['#081626', '#102C3A', '#1C4646', '#366656', '#76987A', '#C4D8A6']),
    # fieldstone, chimneys, walls: ink (0-1), slate (2-3), grey (4-5), warm grey (6-7), pale (8-9), sunlit (10)
    'id_stone': pk.make_ramp(['#1E1E30', '#3E3E52', '#666478', '#928C98', '#C2BAB8', '#EEE6DC']),
    # steel, tyres, black paint: ink (0-1), blue black (2-3), slate (4-5), blue grey (6-7), sheen (8-9), pale (10)
    'id_steel': pk.make_ramp(['#0A0C20', '#1A2040', '#343E66', '#5C6C94', '#9CAACC', '#E4ECF6']),
    # red paint, a truck, a boat: plum (0-1), deep red (2-3), red (4-5), bright red (6-7), coral (8-9), pale (10)
    'id_red': pk.make_ramp(['#3E0C38', '#7E1036', '#C01C30', '#F04030', '#FF8A66', '#FFDCC4']),
    # warm lamplight, lit windows, torches: night violet (0-1), plum (2-3), brick rose (4-5), orange (6-7), honey (8-9), cream (10)
    'id_lamp': pk.make_ramp(['#1A1E58', '#5A2A66', '#B84E50', '#FF963E', '#FFD06C', '#FFF8D8']),
    # smoke, steam, breath and mist: blue violet (0-1), slate lilac (2-3), lilac grey (4-5), pearl (6-7), pale (8-9), white (10)
    'id_smoke': pk.make_ramp(['#2A2E5A', '#545A86', '#8A8CAE', '#B8B6CC', '#E0DAE2', '#FFF8F2']),
    # bay and chestnut coats, hair, bark: ink (0-1), dark brown (2-3), chestnut (4-5), russet (6-7), tan (8-9), pale (10)
    'id_fur': pk.make_ramp(['#1A1020', '#3E2230', '#6E3A30', '#A45E3C', '#D89A64', '#FFE6C4']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'id_skin': pk.make_ramp(['#34162E', '#6A3436', '#A45E3E', '#DC9666', '#FAC49E', '#FFEAD6']),
    # denim and blue cloth: navy (0-1), denim (2-3), blue (4-5), sky (6-7), pale (8-9), white (10)
    'id_denim': pk.make_ramp(['#101C56', '#20448A', '#3A70BE', '#6EA4E0', '#AED2F2', '#F0F6F8']),
})
# this picture's own
pk.register_ramps({
    # red brick in the evening: violet shade (0-1), plum brown (2-3), brick (4-5), rose brick (6-7), warm pale (8-9), lit (10)
    'id_silver_brick': pk.make_ramp(['#1E1426', '#42202E', '#6E2E34', '#9A4A42', '#C67A62', '#ECB894']),
    # buff brick and pale stone trim in the evening: violet shade (0-1), grey plum (2-3), dusky buff (4-5), buff (6-7), pale buff (8-9), cream (10)
    'id_silver_buff': pk.make_ramp(['#22202E', '#4A3E4A', '#7A6668', '#A88E84', '#D2B8A4', '#F2E2CC']),
    # an old truck's faded sage-green paint: ink (0-1), blue green (2-3), sage (4-5), pale sage (6-7), mint (8-9), sheen (10)
    'id_silver_paint': pk.make_ramp(['#14202A', '#2A3E44', '#4A6662', '#729286', '#A8C2AE', '#E2EEDC']),
})
# the highest step of each ramp safe behind TEXT_LIGHT (4.55:1 or more); checked in __main__
SAFE_LIGHT = {'id_dusk': 4.8, 'id_lodgepole': 6.0, 'id_stone': 3.5, 'id_smoke': 2.0, 'id_silver_brick': 5.7, 'id_silver_buff': 3.3, 'id_silver_paint': 3.8}
FINE = ('id_dusk', 'id_smoke')


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


def _hash(ix, iy, seed):
    v = np.sin(ix * 127.1 + iy * 311.7 + seed * 74.7) * 43758.5453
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
    """Round tones to whole steps, so that shapes stay crisp."""
    return np.round(step * per) / per


YY, XX = np.mgrid[0:N, 0:N].astype(float)
LUMA = np.array([0.299, 0.587, 0.114])


def curve(pts, x):
    """A smooth line through (x, row) points."""
    xs, ys = np.array([p[0] for p in pts], float), np.array([p[1] for p in pts], float)
    x = np.asarray(x, float)
    i = np.clip(np.searchsorted(xs, x, side='right') - 1, 0, len(xs) - 2)
    t = np.clip((x - xs[i]) / (xs[i + 1] - xs[i]), 0, 1)
    h = xs[i + 1] - xs[i]
    m = np.gradient(ys, xs)
    return ((2 * t ** 3 - 3 * t ** 2 + 1) * ys[i] + (t ** 3 - 2 * t ** 2 + t) * h * m[i]
            + (3 * t ** 2 - 2 * t ** 3) * ys[i + 1] + (t ** 3 - t ** 2) * h * m[i + 1])


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour, so that light can be laid on afterwards along each material's own ramp and never turns grey. A step of -1: nothing."""

    def __init__(self):
        self.step = np.full((N, N), -1.0)
        self.name = np.full((N, N), -1)
        self.names = []

    def copy(self):
        T = Tones()
        T.step, T.name, T.names = self.step.copy(), self.name.copy(), list(self.names)
        return T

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

    def rect(self, x0, y0, x1, y1, name, step):
        """Fill columns x0..x1 and rows y0..y1, both ends included."""
        self.put((XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1), name, step)

    def sprite(self, rows, x0, foot, legend, flip=False, light=0.0):
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}."""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in legend:
                    self.dot(x0 + i, foot - len(rows) + 1 + j, legend[ch][0], legend[ch][1] + light)

    def lay(self, im):
        """Colour it over im."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]


def uncross(T, lum=12, rounds=4):
    """Break every small plus of five pixels that stands out from its four corners: its left arm takes the tone of the corner above it. Run it on still parts only."""
    for _ in range(rounds):
        im = np.zeros((N, N, 3))
        T.lay(im)
        g = im @ LUMA
        c = np.stack([g[1:-1, 1:-1], g[:-2, 1:-1], g[2:, 1:-1], g[1:-1, :-2], g[1:-1, 2:]])
        d = np.stack([g[:-2, :-2], g[:-2, 2:], g[2:, :-2], g[2:, 2:]])
        whole_ = (T.step[1:-1, 1:-1] >= 0) & (T.step[:-2, :-2] >= 0) & (T.step[1:-1, :-2] >= 0)
        hits = list(zip(*np.where(whole_ & ((c.min(0) > d.max(0) + lum) | (c.max(0) < d.min(0) - lum)))))
        if not hits:
            return
        for y, x in hits:
            T.step[y + 1, x], T.name[y + 1, x] = T.step[y, x], T.name[y, x]


def sky(T, stops, glow=None, ramp='id_dusk'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, reach, lift) of the afterglow low in the west."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, r, up = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2) * np.clip(YY / 12.0, 0, 1)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


def veil(im, thick, ramp='id_smoke', step=8.0, most=0.9, levels=5):
    """Lay mist over a coloured picture as a veil: each pixel mixed toward one pale step of its ramp by its thickness, in a few fixed levels so nothing shimmers."""
    a = np.round(np.clip(thick, 0, 1) * most * (levels - 1)) / (levels - 1)
    col = colours(ramp, np.full((N, N), step))
    return im + (col - im) * a[..., None]


# ---- the forested slope

def slope(T, P, seed=3):
    """The valley's side behind the roofs: ranks of fir one below the other from the ridge down, each a row of narrow pointed crowns of unlike heights over a dark body. Each crown is lit on its west
    (left) side by the afterglow and shaded on the other; below the crowns the rank's body darkens. Returns each rank's crown line (per column) and the mask of the whole slope."""
    ridge = curve(P['ridge'], XX[0])
    on_all = np.zeros((N, N), bool)
    lines = []
    for k in range(P['ranks']):
        base = ridge + P['gap'] * k + (0 if k == 0 else 1.4 * (vn(XX[0], float(k), 5.0, seed + k) - 0.5))
        top, own, tall = base.copy(), np.full(N, -99.0), np.ones(N)
        cx = -2.0 + 2.6 * _hash(float(k), 1.0, seed)
        i = 0
        while cx < N + 3:
            h = P['crown'][0] + (P['crown'][1] - P['crown'][0]) * _hash(float(i), float(k), seed + 7)
            w = 0.5 * h + 0.7
            tip = np.where(np.abs(XX[0] - cx) < w, base - h * np.clip(1 - np.abs(XX[0] - cx) / w, 0, 1), 99)
            won = tip < top
            top, own, tall = np.where(won, tip, top), np.where(won, cx, own), np.where(won, h, tall)
            cx += 2.6 + 1.8 * _hash(float(i), float(k), seed + 11)
            i += 1
        lines.append(top)
        t = np.round(top)[None, :]
        on = YY >= t
        crown = YY < np.round(base)[None, :]
        west = (XX - own[None, :]) < -0.2
        s = np.where(crown, np.where(west, P['lit'], P['lit'] - 1.2), P['lit'] - 1.4 - 0.15 * (YY - base[None, :]))
        s = s + 0.3 * (vn(XX * 1.4, YY * 0.6, 1.6, seed + 3 * k) - 0.5)
        T.put(on, 'id_lodgepole', whole(np.clip(s, P['dark'], 9), 2))
        T.put(on & (YY == t) & west, 'id_lodgepole', P['lit'] + 0.8)
        on_all |= on
    return lines, on_all


def mist(P, art, p, lines, seed=17):
    """The thickness of the mist at pose p: a cloud lying over the ridge and coming down the slope in slow level bands, ragged across, one band a loop past each point (so the loop has no seam); thickest
    high up, thinning toward the roofs; and the still mist lying low in each rank, out of which the next rank's crowns rise. On the face none comes into the clock's space."""
    top, low = P['mist']
    env = np.clip((low - YY) / (low - top), 0, 1) ** 0.9 * np.clip((YY - top + 5) / 5.0, 0, 1)
    L = P['band']
    run = L / BEATS
    phase = 0.55 * vn(XX, 0 * YY, 9.0, seed) + 0.2 * vn(XX, 0 * YY, 3.0, seed + 1)
    band = 0.5 + 0.5 * np.cos(2 * np.pi * ((YY - run * p) / L - phase))
    patch = 0.6 + 0.4 * vn(XX * 0.5, YY * 0.25, 4.0, seed + 2)
    thick = env * (0.2 + 0.8 * band ** 2) * patch
    lie = np.zeros((N, N))
    for top_ in lines[1:]:
        d = np.round(top_)[None, :] - YY                         # rows above the next rank's crowns
        lie = np.maximum(lie, np.where((d >= 0) & (d < 3), (0.55 - 0.15 * d) * (0.6 + 0.4 * vn(XX, YY, 3.0, seed + 4)), 0))
    thick = np.maximum(thick, lie * P['lie'])
    if not art:
        out = np.maximum.reduce([10 - XX, XX - 54, YY - 28])            # how far outside the clock's space
        thick = thick * np.clip(out / 3.0, 0, 1)
    return thick


# ---- the brick blocks

class Block:
    """One business block, its front flat and level: columns x0..x1, `floors` storeys, its ramp and a tone; upper windows at columns `wins` (2 px each), lit per floor from the top as a string ('L'
    lamplit, 'l' dim behind a blind, '.' dark glass); shopfronts (x0, x1, lit?) with doors at `doors`; an awning over the shop if `awning`."""

    def __init__(self, x0, x1, floors, ramp, tone, wins, lit, shops, doors, awning=None):
        self.x0, self.x1, self.floors, self.ramp, self.tone = x0, x1, floors, ramp, tone
        self.wins, self.lit, self.shops, self.doors, self.awning = wins, lit, shops, doors, awning

    def top(self, R):
        return R['foot'] - R['ground'] - R['floor'] * (self.floors - 1) - R['cornice']

    def paint(self, T, R):
        x0, x1, ramp, b = self.x0, self.x1, self.ramp, self.tone
        foot, g, F = R['foot'], R['ground'], R['floor']
        top = self.top(R)
        T.rect(x0, top, x1, foot - 1, ramp, b)
        T.rect(x0, top + 2, x0, foot - g - 1, ramp, b + 0.6)                         # the lit left edge of the front
        T.rect(x1, top + 2, x1, foot - g - 1, ramp, b - 0.8)                         # and its shaded right edge
        # the cornice: a pale cap, a dark row under it (and on a buff block a frieze row)
        T.rect(x0, top, x1, top, 'id_silver_buff', 6.6)
        T.rect(x0, top + 1, x1, top + 1, ramp, b - 2.2)
        # the upper floors' windows: a pale lintel, the glass, a pale sill
        lo, gl = R['win']
        for f in range(self.floors - 1):
            r0 = top + R['cornice'] + F * f
            for i, x in enumerate(self.wins):
                ch = self.lit[f][i]
                T.rect(x, r0 + lo, x + 1, r0 + lo, 'id_silver_buff', 6.0)
                y0, y1 = r0 + lo + 1, r0 + lo + gl
                if ch == 'L':
                    T.rect(x, y0, x + 1, y1, 'id_lamp', 7.6)
                    T.rect(x, y0, x + 1, y0, 'id_lamp', 8.4)
                elif ch == 'l':
                    T.rect(x, y0, x + 1, y1, 'id_lamp', 5.4)
                    T.rect(x, y1, x + 1, y1, 'id_lamp', 6.4)
                else:
                    T.rect(x, y0, x + 1, y1, 'id_steel', 1.6)
                    T.rect(x, y0, x, y0 + 1, 'id_dusk', 2.4)                         # the sky's light in the top corner of the glass
                T.rect(x, y1 + 1, x + 1, y1 + 1, 'id_silver_buff', 5.0)
        # the shop floor: a beam, a transom, the display glass, a dark kick row
        beam = foot - g
        T.rect(x0, beam, x1, beam, 'id_stone', 4.6)
        for a, c, on in self.shops:
            if on:
                T.rect(a, beam + 1, c, beam + 1, 'id_lamp', 4.6)
                T.rect(a, beam + 2, c, foot - 2, 'id_lamp', 6.0)
                T.rect(a, beam + 2, c, beam + 2, 'id_lamp', 6.8)
                for m in range(a + 3, c - 1, 4):                                      # the display glass's mullions, upright only
                    T.rect(m, beam + 2, m, foot - 2, 'id_lamp', 4.6)
            else:
                T.rect(a, beam + 1, c, beam + 1, 'id_steel', 2.2)
                T.rect(a, beam + 2, c, foot - 2, 'id_steel', 1.2)
                T.rect(a, beam + 2, a + 1, beam + 3, 'id_dusk', 2.2)
            T.rect(a, foot - 1, c, foot - 1, ramp, b - 1.6)
        for d in self.doors:
            T.rect(d, beam + 2, d + 1, foot - 1, 'id_steel', 1.2)
            T.rect(d, beam + 2, d + 1, beam + 2, 'id_steel', 2.2)
        if self.awning:                                                               # a plain canvas awning, sloping out over the shop
            a, c, name, s = self.awning
            T.rect(a, beam + 1, c, beam + 1, name, s + 1.4)
            T.rect(a, beam + 2, c, beam + 2, name, s)
            T.rect(a, beam + 3, c, beam + 3, ramp, 1.0)                                # its shadow on the glass


class Turret:
    """A round corner turret, symmetrical about column `cx`: a drum `w` px wide from row `y0` (where it springs from the front) up to `y1`, with a band at each floor and narrow window slits, then a
    pale ring and a pointed slate cone `h` rows tall, one column wider than the drum at each side, its tip one pixel. Lit a little from the left."""

    def __init__(self, cx, w, y0, y1, h, ramp, floors, lit):
        self.cx, self.w, self.y0, self.y1, self.h, self.ramp, self.floors, self.lit = cx, w, y0, y1, h, ramp, floors, lit

    def paint(self, T, R):
        cx, w, ramp = self.cx, self.w, self.ramp
        half = w // 2
        lo, gl = R['win']
        for i in range(-half, half + 1):
            u = i / half
            s = 4.8 - 1.6 * u - 0.8 * u * u
            T.rect(cx + i, self.y1, cx + i, self.y0, ramp, s)
        for f, r0 in enumerate(self.floors):                                          # the floor bands and slits
            T.rect(cx - half, r0 + lo, cx + half, r0 + lo, 'id_silver_buff', 6.0)
            for j, i in enumerate(range(-half + 1, half, 2)):
                ch = self.lit[f][j]
                step = 7.6 if ch == 'L' else (5.4 if ch == 'l' else 1.6 + 0.6 * (i < 0))
                T.rect(cx + i, r0 + lo + 1, cx + i, r0 + lo + gl, 'id_lamp' if ch != '.' else 'id_steel', step)
            T.rect(cx - half, r0 + lo + gl + 1, cx + half, r0 + lo + gl + 1, 'id_silver_buff', 5.0)
        T.rect(cx - half, self.y1, cx + half, self.y1, 'id_silver_buff', 6.8)            # the ring under the cone
        base = self.y1 - 1
        for r in range(self.h):
            y = base - r
            hw = (half + 1) * (1 - r / self.h)                                       # half width, from half + 1 at the eave to 0 at the tip
            n = int(round(hw))
            for i in range(-n, n + 1):
                s = 2.6 - 0.25 * i
                if i == -n and n > 0:
                    s = 4.6                                                            # the lit left edge
                T.dot(cx + i, y, 'id_stone', s)
        T.dot(cx, base - self.h, 'id_stone', 3.6)


def lane(T, x0, x1, top, foot):
    """A narrow lane running back between two blocks: dark side walls, the far end lost in dark mist, the paving a little lighter."""
    T.rect(x0, top, x1, foot - 1, 'id_silver_brick', 0.8)
    T.rect(x0, top, x0, foot - 1, 'id_silver_brick', 1.4)
    T.rect(x0 + 1, top + 4, x1 - 1, foot - 3, 'id_stone', 1.0)
    T.rect(x0 + 1, foot - 2, x1 - 1, foot - 1, 'id_stone', 2.0)


# ---- the street

def street(T, R, seed=29):
    """The far sidewalk, its kerb, and the wet street toward us: dark asphalt, a little lighter toward us, with soft level grain."""
    foot = R['foot']
    T.rect(0, foot, N - 1, foot + 1, 'id_stone', 2.6)
    T.rect(0, foot + 1, N - 1, foot + 1, 'id_stone', 3.2)
    T.rect(0, foot + 2, N - 1, foot + 2, 'id_stone', 4.4)                                  # the kerb's lit edge
    road = YY >= foot + 3
    q = np.clip((YY - foot - 3) / (N - foot - 3), 0, 1)
    T.put(road, 'id_stone', whole(1.4 + 0.6 * q + 0.4 * (vn(XX * 0.5, YY * 2, 2.0, seed) - 0.5), 2))


def mirror(im, R, seed=31):
    """The wet street's reflection of the lit fronts: each road row shows the row as far above the kerb as it lies below it, softened across and shifted a pixel by the ripples, fading toward us and laid
    only where it is brighter than the road (the lamps and windows, not the dark brick), in a few fixed levels."""
    foot = R['foot']
    g = (np.roll(im, 1, 1) + 2 * im + np.roll(im, -1, 1)) / 4
    out = np.zeros((N, N, 3))
    a = np.zeros((N, N))
    for y in range(foot + 3, N):
        d = y - foot - 3
        src = int(np.clip(foot - 1 - d * 1.2, 0, N - 1))
        out[y] = np.roll(g[src], int(round(0.9 * np.sin(1.3 * d + seed))), 0)
        a[y] = R['shine'] * np.exp(-d / R['fade'])
    lift = (out @ LUMA) > (im @ LUMA) + 30
    a = np.round(np.where(lift, a, 0) * 4) / 4
    return out, a


def street_lamp(T, x, y, foot):
    """A street lamp on the far sidewalk: a plain dark post from the sidewalk up to a round lit globe two pixels wide; no arms, nothing that crosses."""
    T.rect(x, y + 2, x, foot, 'id_steel', 1.4)
    T.rect(x - 1, y, x, y + 1, 'id_lamp', 9.0)
    T.rect(x - 1, y + 2, x, y + 2, 'id_steel', 2.2)


def glow(x, y, r):
    """A soft warm glow round a lamp, as a thickness 0..1."""
    return np.exp(-((XX - x) ** 2 + (YY - y) ** 2) / (r * r))


# ---- the pickup, side on, facing left: an old step-side with a long hood, rounded front fenders, a cab set back, a separate bed lower than the cab, a running board between the fenders

TRUCK = {
    True: ['..........RRRR..........',
           '.........RPPPPD.........',
           '.........gggPPD.........',
           '.........gggPPD.........',
           '....LLLLLPPPPPDkLLLLLLLK',
           '..LLPPPPPPPPPPDkPPPPPPPr',
           '.lPPDDDDDPPPPPDkPPPPPPPK',
           'CLPPPPPPPPPPPPDkPLLLLLPK',
           'CPPttttPPkkkkkkkPttttPPK',
           '...thht.........thht....',
           '....tt...........tt.....'],
    False: ['.......RRR.......',
            '......RPPPD......',
            '......ggPPD......',
            '...LLLPPPPDkLLLLK',
            '.lLPDDPPPPDkPPPPr',
            'CPPPPPPPPPDkLLLPK',
            'CPtttPkkkkkktttPK',
            '...t.........t...'],
}
TRUCK_INK = dict(R=('id_silver_paint', 6.4), P=('id_silver_paint', 4.6), L=('id_silver_paint', 6.0), D=('id_silver_paint', 2.8), K=('id_silver_paint', 1.2), g=('id_dusk', 2.2),
                 C=('id_stone', 6.2), t=('id_steel', 0.8), h=('id_stone', 5.0), k=('id_steel', 1.6), r=('id_red', 3.0), l=('id_stone', 7.0))

# the walker, facing left, in a dark coat: s face, c coat, C its lit front edge, t trousers; two steps
WALKER = {
    True: [['s.', 'Cc', 'Cc', 't.'], ['s.', 'Cc', 'Cc', '.t']],
    False: [['s.', 'Cc', 't.'], ['s.', 'Cc', '.t']],
}
WALKER_INK = dict(h=('id_steel', 1.0), s=('id_skin', 6.0), c=('id_denim', 1.0), C=('id_denim', 2.6), t=('id_steel', 1.6))


# ---- the picture

PLAN = {
    True: dict(
        sky=[(0, 3.0), (4, 4.0), (9, 5.4), (14, 6.4)], glow=(4, 18, 1.4),
        ridge=[(-2, 12), (8, 10), (17, 13), (27, 11), (36, 8), (47, 11), (57, 7), (66, 9)], ranks=5, gap=5.0, crown=(3.0, 6.0), lit=3.6, dark=1.0,
        mist=(10, 32), band=11.0, lie=1.0, most=0.7,
        R=dict(foot=48, ground=8, floor=7, cornice=3, win=(1, 4), shine=0.5, fade=6.0),
        lamp=(9, 36), lane=(42, 45),
        truck=(13, 52), walk=(24, 0.0),
    ),
    False: dict(
        sky=[(0, 3.0), (8, 4.4), (14, 4.6)], glow=(0, 10, 0.6),
        ridge=[(-2, 9), (10, 7), (22, 9), (34, 6.5), (46, 8), (58, 5.5), (66, 7)], ranks=5, gap=5.0, crown=(2.4, 4.6), lit=4.4, dark=1.4,
        mist=(0, 36), band=10.0, lie=0.8, most=0.7,
        R=dict(foot=53, ground=6, floor=5, cornice=2, win=(0, 3), shine=0.5, fade=5.0),
        lamp=(8, 42), lane=(52, 55),
        truck=(14, 56), walk=(22, 0.0),
    ),
}
BLOCKS = {
    True: [Block(0, 11, 2, 'id_silver_brick', 4.2, (1, 5, 9), ('L.l',), ((0, 4, True), (7, 11, True)), (5,)),
           Block(12, 22, 3, 'id_silver_buff', 5.0, (17, 20), ('.L', 'l.'), ((12, 22, True),), (15,), awning=(12, 22, 'id_red', 2.6)),
           Block(23, 41, 3, 'id_silver_brick', 3.6, (24, 28, 32), ('LL.', '.lL'), ((23, 30, True), (33, 41, False)), (31,)),
           Block(46, 56, 2, 'id_silver_buff', 4.6, (47, 50, 53), ('lL.',), ((46, 56, True),), (49,), awning=(46, 56, 'id_silver_paint', 2.4)),
           Block(57, 63, 3, 'id_silver_brick', 4.0, (58, 61), ('Ll', 'L.'), ((57, 63, False),), (60,))],
    False: [Block(0, 10, 2, 'id_silver_brick', 4.2, (1, 5, 8), ('L.l',), ((0, 3, True), (6, 10, True)), (4,)),
            Block(11, 24, 3, 'id_silver_buff', 5.0, (17, 21), ('.L', 'l.'), ((11, 24, True),), (14,), awning=(11, 24, 'id_red', 2.6)),
            Block(25, 50, 3, 'id_silver_brick', 3.6, (26, 30, 34, 38), ('L.LL', '.l.L'), ((25, 33, True), (36, 44, False)), (34,)),
            Block(56, 63, 2, 'id_silver_buff', 4.6, (57, 60), ('lL',), ((56, 63, True),), (61,), awning=(56, 63, 'id_silver_paint', 2.4))],
}
TURRETS = {
    True: lambda R: [Turret(39, 7, 39, 19, 10, 'id_silver_brick', (26, 33), ('.L.', 'L..')),
                     Turret(13, 5, 39, 20, 7, 'id_silver_buff', (26, 33), ('..', 'l.'))],
    False: lambda R: [Turret(47, 7, 46, 31, 8, 'id_silver_brick', (37, 42), ('.L.', 'L..')),
                      Turret(12, 5, 46, 32, 6, 'id_silver_buff', (37, 42), ('..', 'l.'))],
}
CALM = (YY < 28) & (XX >= 10) & (XX <= 54)
TEXT_BOX = (XX >= 16) & (XX <= 46) & (YY >= 3) & (YY <= 25)
_BACK = {}


def backdrop(art):
    """The still parts: sky, slope, blocks, turrets, lane, street, lamp. Also the mask the mist may lie on and the slope's rank lines."""
    if art not in _BACK:
        P = PLAN[art]
        R = P['R']
        T = Tones()
        sky(T, P['sky'], glow=P['glow'])
        lines, wood = slope(T, P)
        if not art:
            T.step = np.where(TEXT_BOX & (T.name == T.index('id_dusk')), np.minimum(T.step, SAFE_LIGHT['id_dusk'] - 0.2), T.step)
        behind = np.ones((N, N), bool)                                              # where the mist may lie: sky, slope, the lane
        a, b = P['lane']
        lane(T, a, b, BLOCKS[art][2].top(R) + 2, R['foot'])
        for bl in BLOCKS[art]:
            bl.paint(T, R)
            behind &= ~((XX >= bl.x0) & (XX <= bl.x1) & (YY >= bl.top(R)))
        for tu in TURRETS[art](R):
            tu.paint(T, R)
            half = tu.w // 2 + 1
            behind &= ~((np.abs(XX - tu.cx) <= half) & (YY >= tu.y1 - tu.h - 1) & (YY <= tu.y0))
        behind &= (YY < R['foot']) & ~((XX >= a) & (XX <= b) & (YY >= BLOCKS[art][2].top(R)))
        street(T, R)
        street_lamp(T, P['lamp'][0], P['lamp'][1], R['foot'])
        uncross(T)
        im = np.zeros((N, N, 3))
        T.lay(im)
        shine = mirror(im, R)
        tx, tf = P['truck']
        V = Tones()
        V.sprite(TRUCK[art], tx, tf, TRUCK_INK)
        truck = V.step >= 0
        T.put((YY == tf + 1) & (XX >= tx + 1) & (XX <= tx + len(TRUCK[art][0]) - 2), 'id_stone', 0.8)   # the truck's shadow on the wet street
        _BACK[art] = (T, lines, behind, shine, truck)
    return _BACK[art]


def frame_at(p, art):
    P = PLAN[art]
    R = P['R']
    T0, lines, behind, (shine, a), truck = backdrop(art)
    T = T0.copy()
    # the walker: out from behind the cab at pose 0, walking left past the shops and out of the picture by the loop's end
    wx, speed = P['walk'][0], (P['walk'][0] + 3) / BEATS
    x = int(round(wx - speed * p))
    T.sprite(WALKER[art][(x // 2) % 2], x, R['foot'], WALKER_INK)
    tx, tf = P['truck']
    T.sprite(TRUCK[art], tx, tf, TRUCK_INK)
    im = np.zeros((N, N, 3))
    T.lay(im)
    a = np.where(truck | (YY == tf + 1), 0, a)
    im = im + (shine - im) * a[..., None]
    lx, ly = P['lamp']
    warm = glow(lx - 0.5, ly + 0.5, 2.6 if art else 2.0) * 0.55
    warm = np.where((YY > ly + 1) | (XX < lx - 2) | (XX > lx + 1), warm, 0)
    im = veil(im, warm, ramp='id_lamp', step=6.4, most=1.0, levels=4)
    thick = mist(P, art, p, lines)
    return veil(im, np.where(behind, thick, 0), step=5.6, most=P['most'])


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        if not art:                                                       # the clock's space holds frame 0's pixels in every pose
            for p in poses:
                poses[p][CALM] = poses[0][CALM]
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'silver town')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade(n, i / 10))) for t in TEXT_LIGHT for n, v in SAFE_LIGHT.items() for i in range(round(v * 10) + 1)) >= 4.55
    skies = {'silver town slope': [(y, pk.shade('id_lodgepole', 1.6)) for y in (6, 16, 26)]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
