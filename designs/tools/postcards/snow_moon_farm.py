"""snow-moon-farm: a farmer crosses a snowy yard by torchlight and hears small steps behind, which are only the cat's; Iowa, the opener, for 10 February 2028, on a 64x64 LED panel.

The picture. The February full moon, called the Snow Moon, has just come up over rolling snow, huge and amber, its foot still behind the far hill. In front of it stand a concrete silo and a red barn, their near sides in shade, their left edges bright. The moon is the light of the whole picture: every fence post throws a long blue shadow, and all of them spread from the point under the moon toward us. One torch makes a small warm pool on the snow. In it, or just behind it, walk a farmer in a corn gold coat and a black cat with white feet.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The farmer crosses the yard, the cat three steps behind. The farmer hears something and stops; the cat takes one step too many. The farmer looks over a shoulder, turns, and lays the light on it: nobody but the cat, which sits with its back turned and looks at the moon. The farmer scratches the hat, goes back past the cat to see who else was there, and as soon as they are by, the cat gets up and follows. At the other side the same again; but this time the farmer looks where the cat is looking, and for a moment both of them watch the moon. Then the farmer walks on, the cat waits, and follows.

How the loop closes. The search is the loop: whoever turns back to look has the cat behind them again. The way there and the way back are both walked in view, nobody leaves the picture, and the tracks lie in the trodden path from the start. The moon stands still. In the ten seconds of a loop the real one climbs about an eighteenth of its own width, less than two pixels here; a moon that climbs would have to fall back, so it waits.

The face. The moon has risen only half way out of the hill and stands below row 27, silo and barn are smaller and the yard is lower; clock and date stand on plain night blue with the light text pair, and nothing changes at x 10-54 above row 28. The tale is the same in both versions.

How far the moon is enlarged. The full moon is half a degree wide. At the scale of the yard (80 px to the metre at one metre from the eye) that is 0.7 px; here it is 31 px wide in the art and 29 on the face, some 40 times too large. Seen from about two kilometres away the moon would really stand this large against a barn of this size.

Facts. An almanac's table and a university's lunar calendar put the full moon on Thursday 10 February 2028 at 15:04 UTC, about nine in the morning in Iowa. Worked out from there with the usual short formulas, it rises that evening at about a quarter past six, a little north of east, when the sun is six degrees down: that is the sky shown here. The almanacs call February's full moon the Snow Moon, after the snow of midwinter. The state university's pages on its own farm buildings and the state's barn foundation describe silos of concrete staves; a silo 16 feet across and 60 feet high stands in a barn at Grand Junction. A moon that rises in the northern half of the world leans to the left, so its dark seas make an arc over the top and down the left side; that follows from the sky's geometry.

Sizes. The height of a barn is general knowledge, not a measured one. The farm: 1.7 px to the metre in the art and 1.3 on the face; the barn's gable is 8.6 m wide and 9.8 m high, the silo 17 m high (14 m on the face). The walkers: 12 px to the metre, the farmer 22 rows with the hat. The cat is 11 px long and 7 at the ears, about 1.7 times life size, or it would be a dot.

Where it departs from them. The moon's size. The moon is four degrees up for its shadows, which gives a fence post one of 17 m, and stands higher than that in the picture. Moonlight would show the barn's red as grey to the eye. Heads are larger than life. There is no wire on the fence: a wire across a post makes a cross.

Set here for the series: the ramps ia_moonrise, ia_moon, ia_moonsnow, ia_silo, ia_corngold, ia_torch, ia_barncat; the light text pair on ia_moonrise; `disc`, `sky` with `SEAS`, `on_yard`, `shade`, `swells`, `snow`, `trail`, `fence`, `silo`, `barn`, `farmer`, `cat`, `torchlight`, `breath`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'snow-moon-farm'
FRAMES, SPEED = 48, 200
META = {"title": "Snow Moon", "category": "nature",
        "description": "A huge full moon comes up behind a silo and a red barn on rolling Iowa snow, and the fence posts throw long blue shadows. A farmer crosses the yard with a torch and hears small steps behind: only the barn cat, looking at the moon. "
                       "#fullmoon #iowa #pixelart"}
# the series' text pairs: dark for clear mornings, pale and pink skies; light for dusk, moonrise, night and lamplight
TEXT = ('#0A1844', '#4A0C28')
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'ia_moonrise': pk.make_ramp(['#0C1434', '#1C2A5C', '#3C4684', '#70669C', '#AC86A4', '#E2B2A2']),
    'ia_moon': pk.make_ramp(['#5E3650', '#A05E54', '#D48E50', '#F2BC64', '#FCDE98', '#FFF6DA']),
    'ia_moonsnow': pk.make_ramp(['#0E1A44', '#20366E', '#3E5C98', '#7090BE', '#B0C0D4', '#F6EACE']),
    'ia_silo': pk.make_ramp(['#12162E', '#2A3052', '#4C5378', '#7E819C', '#B8B4B8', '#F4E4C6']),
    'ia_corngold': pk.make_ramp(['#3A1E2E', '#784426', '#B67A24', '#E2AA34', '#F8D670', '#FFF4C4']),
    'ia_torch': pk.make_ramp(['#3A3054', '#74566A', '#BA8662', '#ECBC78', '#FCE4AC', '#FFF9E4']),
    'ia_barncat': pk.make_ramp(['#0A0A16', '#1C1A2A', '#38324A', '#6A6072', '#AEA09A', '#F2E6D0']),
    # ---- from Wisconsin (wi_*) and through it from earlier series, unchanged
    'ia_barnred': pk.make_ramp(['#2C0E24', '#641A2C', '#A82A30', '#D84C40', '#F28E74', '#FCD2BC']),
    'ia_iron': pk.make_ramp(['#1C1626', '#3C2A34', '#6A4238', '#9E6444', '#D09468', '#F6D2A2']),
    'ia_darkwood': pk.make_ramp(['#1A1426', '#3A2A32', '#66483C', '#967050', '#C8A074', '#F0D6A8']),
    'ia_lamp': pk.make_ramp(['#44243C', '#8C4838', '#D48436', '#F8BA54', '#FFE092', '#FFF9DE']),
    'ia_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
    'ia_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'ia_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'ia_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'ia_wool': pk.make_ramp(['#2E2A3E', '#5A5058', '#8E7E74', '#BEAC94', '#E4D6BC', '#FCF6E4']),
    'ia_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'ia_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
})
# drawn in quarter steps
FINE = ('ia_moonrise', 'ia_moon', 'ia_moonsnow', 'ia_torch',)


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

# hor: the row of the level horizon; eye: metres above the yard; moon: middle and radius; farm: columns and foot row of silo and barn, and pixels to the metre there; foot, cat: foot rows of the two walkers
PLAN = {
    True: dict(hor=37, eye=1.95, moon=(23.0, 21.2, 15.4), silo=(34, 41, 12, 40), barn=(42, 40, 1.7), foot=60, cat=61,
               sky=[(0, .5), (8, 1.2), (16, 2.4), (24, 4.0), (31, 5.8), (37, 7.4)]),
    False: dict(hor=43, eye=1.55, moon=(29.0, 42.0, 14.3), silo=(40, 46, 27, 45), barn=(47, 45, 1.3), foot=61, cat=62,
                sky=[(0, .7), (12, 1.5), (25, 2.7), (31, 4.4), (37, 6.4), (43, 7.8)]),
}
FOCAL = 80.0                                                                  # pixels to the metre at one metre from the eye
SLOPE = .07                                                                   # the moon's height over the horizon, as rise over run: 4 degrees


def at_pose(table, p):
    return table[max(q for q in table if q <= p)]


def disc(x, y, a, b=None):
    return np.hypot((XX - x) / a, (YY - y) / (b or a))


# ---- the sky and the moon
# the seas as they stand at moonrise in Iowa, the moon's north leaning to the left: middle and radii in shares of the moon's radius, how much darker
SEAS = [(-.60, -.10, .34, .30, 1.0), (-.16, -.52, .25, .20, 1.0), (.20, -.44, .27, .20, 1.0), (.52, -.30, .20, .21, .9), (-.60, .36, .30, .36, .8), (-.38, -.36, .22, .18, .8), (.37, -.78, .11, .09, 1.0), (-.14, .60, .17, .12, .6)]


def sky(T, art):
    P = PLAN[art]
    mx, my, r = P['moon']
    st = sky_steps(P['sky'], YY)
    near = np.clip(1 - (disc(mx, my, 1) - r) / (17.0 if art else 11.0), 0, 1)
    st = st + (1.2 if art else 1.3) * near ** 2 * (1 if art else np.clip((YY - 24) / 6.0, 0, 1))
    T.put(YY < 64, 'ia_moonrise', whole(st, 4))
    d = disc(mx, my, r)
    tone = 6.4 - .8 * (YY - my) / r - 1.2 * np.clip((d - .7) / .3, 0, 1) ** 2
    dark = np.zeros((N, N))
    u, v = (XX - mx) / r + .16 * (vn(XX / 4.0, YY / 4.0, 1.0, 11) - .5), (YY - my) / r + .16 * (vn(XX / 4.0, YY / 4.0, 1.0, 12) - .5)
    for x, y, a, b, k in SEAS:
        dark = np.maximum(dark, k * np.clip((1.12 - np.hypot((u - x) / a, (v - y) / b)) / .4, 0, 1))
    T.put(d <= 1, 'ia_moon', whole(tone - 1.7 * dark, 4))
    for x, y, v in STARS[art]:
        T.dot(x, y, 'ia_moonrise', v)


STARS = {True: [(50, 5, 6.0), (59, 14, 5.4), (3, 4, 5.6), (57, 2, 5.0)], False: [(4, 4, 5.4), (59, 9, 6.0), (6, 19, 5.0), (61, 23, 5.0)]}


# ---- the snow
def ground(art):
    """Every pixel of the yard in metres: right of the middle and away from the eye."""
    P = PLAN[art]
    z = FOCAL * P['eye'] / np.maximum(YY - P['hor'] + .5, .5)
    return (XX - 32) * z / FOCAL, z


def on_yard(art, x, row):
    """The metres of a point of the yard given by its column and row."""
    P = PLAN[art]
    z = FOCAL * P['eye'] / max(row - P['hor'], .5)
    return (x - 32) * z / FOCAL, z


def shade(art, x, z, wide, tall, bend=0.0):
    """Where the moon's shadow of an upright thing falls: it stands x metres right and z metres off, wide and tall in metres. True perspective: the shadows spread from the point under the moon toward us."""
    P = PLAN[art]
    ux, uz = (P['moon'][0] - 32) / FOCAL, 1.0
    n = np.hypot(ux, uz)
    ux, uz = ux / n, uz / n
    seen = np.zeros((N, N))
    for part in (-.375, -.125, .125, .375):                                    # four looks at each row, or a slanting line breaks into dots
        Z = FOCAL * P['eye'] / np.maximum(YY + part - P['hor'] + .5, .3)
        X = (XX + bend - 32) * Z / FOCAL
        s = (x - X) * ux + (z - Z) * uz
        off = np.abs((x - X) * uz - (z - Z) * ux)
        seen += (off <= np.maximum(wide / 2, .7 * Z / FOCAL)) & (s > -.02 * Z) & (s * SLOPE < tall)
    return (seen >= 2) & (YY > P['hor'])


CRESTS = {True: [(46.5, 1.5, 13.0, .4, 6.0), (54.5, 1.3, 16.0, 3.3, 7.0)], False: [(50.0, 1.2, 13.0, .4, 5.0), (56.5, 1.2, 16.0, 3.0, 6.0)]}


def swells(art):
    """The yard's long soft waves: the back of each faces the moon and is lit up to its crest, the side toward us falls into shade and comes out of it again."""
    out = np.zeros((N, N))
    for row, amp, wide, at, deep in CRESTS[art]:
        c = np.round(row + amp * np.sin(XX / wide + at))
        d = YY - c
        k = .75 + .45 * np.sin(XX / 9.0 + at * 2)                               # a crest that sharpens and melts away
        out = out + k * np.where(d < 0, 1.0 * np.exp(d / 1.6), -1.1 * np.exp(-d / (deep / 2.6)))
    return out


def posts(art):
    """The fence: a line of posts from near at the left to the silo, each (column, foot row, rows tall)."""
    return FENCE[art]


FENCE = {True: [(2, 47, 6), (19, 45, 5), (23, 44, 4), (26, 43, 4), (31, 42, 3)],
         False: [(2, 53, 6), (19, 50, 5), (24, 49, 4), (28, 48, 4), (34, 47, 3)]}


def snow(T, art):
    P = PLAN[art]
    H = P['hor']
    mx = P['moon'][0]
    # a far hill that hides the foot of the moon, then the hill the farm stands on
    far = H - 1.6 - 1.5 * np.sin(XX / 10.0 + (2.4 if art else 1.0)) - .6 * np.sin(XX / 4.7 + 1)
    T.put(YY >= np.round(far), 'ia_moonsnow', 2.9)
    T.lift((YY >= np.round(far)) & (YY < np.round(far) + 1), 1.2 + 1.6 * np.exp(-((XX - mx) / 13.0) ** 2))
    near = H + 1.6 - 1.3 * np.sin(XX / 14.0 - .3)
    on = YY >= np.round(near)
    d = np.clip((YY - H) / (64.0 - H), 0, 1)
    X, Z = ground(art)
    lane = np.exp(-((XX - mx - (32 - mx) * d * .15) / (9.0 + 26 * d)) ** 2)                # the snow under the moon throws its light toward us
    st = 2.8 + 1.95 * lane * (1 - .45 * d) + .9 * swells(art) - .3 * d
    T.put(on, 'ia_moonsnow', whole(st, 4))
    T.lift(on & (YY < np.round(near) + 1), 1.3)


def trail(T, art):
    """The trodden way across the yard, there from the start: a shallow trough with a shaded near side and a crumbly lit lip."""
    P = PLAN[art]
    y = P['foot'] + .4 * np.sin(XX / 6.0)
    rough = vn(XX / 1.9, YY, 1.0, 41)
    T.lift((np.abs(YY - np.round(y)) < .6) & (rough > .34) & T.isa('ia_moonsnow'), -1.1)
    T.lift((np.abs(YY - np.round(y) - 1) < .6) & (rough > .52) & T.isa('ia_moonsnow'), .7)


def shadows(T, art):
    """All the shadows that stand still: posts, silo and barn, thrown toward us and away from the moon."""
    P = PLAN[art]
    bend = .8 * np.clip(swells(art), -1, 1)
    snow_ = T.isa('ia_moonsnow')
    on = np.zeros((N, N), bool)
    for x, row, tall in posts(art):
        X, Z = on_yard(art, x + .5, row + .5)
        on |= shade(art, X, Z, .24, tall * Z / FOCAL, bend)
    d = np.clip((YY - P['hor']) / (64.0 - P['hor']), 0, 1)
    T.lift(on & snow_, -2.1 + .7 * d)                                          # a long shadow softens on its way
    on[:] = False
    a, b, top, foot = P['silo']
    X, Z = on_yard(art, (a + b) / 2, foot + 1)
    on |= shade(art, X, Z, (b - a + 1) * Z / FOCAL, 99, bend)
    for x in range(P['barn'][0], 70, 3):
        X, Z = on_yard(art, x, foot + 1)
        on |= shade(art, X, Z, 5 * Z / FOCAL, 99, bend)
    T.lift(on & snow_, -1.7)


def fence(T, art):
    for x, row, tall in posts(art):
        T.put(box(x, row - tall + 1, x + (1 if tall > 4 else 0), row), 'ia_darkwood', 1.6)
        if tall > 4:
            T.put(box(x, row - tall + 1, x, row), 'ia_darkwood', 2.8)
        T.put(box(x, row - tall, x + (1 if tall > 4 else 0), row - tall), 'ia_moonsnow', 7.6)


# ---- silo and barn, between us and the moon: their near sides lie in shade, their edges catch the light
def silo(T, art):
    a, b, top, foot = PLAN[art]['silo']
    w = b - a + 1
    t = (XX - a) / (w - 1.0)
    body = box(a, top + 3, b, foot)
    T.put(body, 'ia_silo', whole(3.0 - 1.5 * np.sin(np.pi * np.clip(t, 0, 1)) ** .8, 2))
    T.lift(body & (XX == a), 5.2)
    T.lift(body & (XX == a + 1), .8)
    for y in range(top + 6, foot, 4):                                          # hoops
        T.lift(body & (YY == y), -.6)
    c = (a + b) / 2
    dome = (np.hypot((XX - c) / (w / 2.0), (YY - top - 3) / 3.4) <= 1) & (YY < top + 3)
    T.put(dome, 'ia_silo', whole(4.4 - 2.4 * t, 2))
    T.lift(dome & ~shifted(dome, 1, 1), 2.6)


def barn(T, art):
    x0, foot, s = PLAN[art]['barn']
    m = lambda x, y: (x0 + x * s, foot + 1 - y * s)
    wide = 8.6
    gable = poly([m(0, 0), m(0, 5.0), m(1.2, 7.6), m(wide / 2, 9.8), m(wide - 1.2, 7.6), m(wide, 5.0), m(wide, 0)])
    side = poly([m(wide, 0), m(wide, 5.0), m(wide + 20, 5.0), m(wide + 20, 0)])
    roof = poly([m(wide, 4.8), m(wide - 1.2, 7.6), m(wide / 2, 9.8), m(wide / 2 + 20, 9.8), m(wide + 20, 7.6), m(wide + 20, 4.8)])
    T.put(side, 'ia_barnred', 2.4)
    T.put(roof, 'ia_moonsnow', whole(3.6 + .25 * (foot - YY - 8), 2))
    T.put(gable, 'ia_barnred', 3.8)
    T.lift(gable & (np.mod(XX - x0, 3) == 1), -.5)                              # boards
    # the snow on the roof's edge, brightest toward the moon
    edge = gable & ~shifted(gable, 0, 1)
    T.put(edge, 'ia_moonsnow', whole(np.where(XX < m(wide / 2, 0)[0], 8.4, 5.6), 2))
    T.put(gable & (XX == x0) & ~edge, 'ia_barnred', 5.6)
    # one wide sliding door, off the middle, and one small hatch under the ridge
    a, b = m(3.2, 3.9), m(6.8, 0)
    T.put(box(round(a[0]), round(a[1]), round(b[0]), foot), 'ia_barnred', 1.6)
    T.put(box(round(a[0]) - 1, round(a[1]) - 1, round(b[0]) + 1, round(a[1]) - 1), 'ia_barnred', 5.4)
    c = m(wide / 2, 7.6)
    T.put(box(round(c[0]) - 1, round(c[1]), round(c[0]) + 1, round(c[1]) + 1), 'ia_barnred', 1.2)


# ---- the farmer, drawn by hand looking right
INK = dict(H=('ia_cloth_teal', 2.4), h=('ia_cloth_teal', 4.0), b=('ia_cloth_red', 5.8), B=('ia_cloth_red', 4.8), k=('ia_hair', .8), s=('ia_skin', 4.4), S=('ia_skin', 5.2), n=('ia_skin', 5.8), d=('ia_skin', 3.6), m=('ia_skin', 2.8), e=('ia_hair', 0),
           c=('ia_corngold', 4.6), C=('ia_corngold', 6.0), D=('ia_corngold', 3.4), r=('ia_cloth_red', 4.6), R=('ia_cloth_red', 3.4), l=('ia_denim', 2.2), L=('ia_denim', 3.2), o=('ia_iron', 1.4), w=('ia_wool', 6.4), g=('ia_iron', .6), G=('ia_lamp', 9.0))
SIDE = ['...bb...',
        '..hHH...',
        '.hHHHH..',
        '.HHHHHH.',
        '.BbbbbB.',
        '.kksSSS.',
        '.kksseS.',
        '.kdssSSn',
        '..dsssm.',
        '...dss..']
BACK = ['...bb...',
        '..hHH...',
        '.hHHHH..',
        '.HHHHHH.',
        '.BbbbbB.',
        '.kkkkkk.',
        '.skkkks.',
        '..kkkk..',
        '..dkkd..',
        '...dd...']
COAT = ['..rrrR..',
        '.CcccrD.',
        'CcccccD.',
        'CcccccD.',
        'CcccccD.',
        'CcccccD.',
        'CcccccDD',
        'CccccccD']
LEGS = {'a': ['.LLlll..',
              'LLl..ll.',
              'LLl..ll.',
              'LL....ll',
              'oo....oo'],
        'b': ['..LLll..',
              '..LLl...',
              '..LLl...',
              '..LLll..',
              '..oooo..'],
        's': ['.LLlll..',
              '.LL.ll..',
              '.LL.ll..',
              '.LL.ll..',
              '.oo.oo..']}


def limb(T, a, b, name, step, ra=1.1, rb=1.0):
    ax, ay = a
    dx, dy = b[0] - ax, b[1] - ay
    t = np.clip(((XX - ax) * dx + (YY - ay) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
    T.put(np.hypot(XX - ax - t * dx, YY - ay - t * dy) <= ra + (rb - ra) * t, name, step)


# the tale, by pose. Farmer: column, way (-1 left, 1 right), what they do; cat: column, way, what it does
FARMER = {0: (27, -1, 'a'), 1: (22, -1, 'b'), 2: (17, -1, 'a'), 3: (12, -1, 'b'), 4: (12, -1, 'listen'), 5: (12, 0, 'back'), 6: (12, 1, 'find'), 8: (12, 1, 'puzzle'), 10: (12, 1, 'find'),
          11: (16, 1, 'a'), 12: (22, 1, 'b'), 13: (28, 1, 'a'), 14: (33, 1, 'b'), 15: (38, 1, 'a'), 16: (43, 1, 'b'), 17: (47, 1, 'a'), 18: (51, 1, 'b'), 19: (51, 1, 'listen'),
          20: (51, 0, 'back'), 21: (51, -1, 'find'), 23: (51, 0, 'moon'), 27: (51, -1, 'still'), 28: (46, -1, 'a'), 29: (41, -1, 'b'), 30: (36, -1, 'a'), 31: (31, -1, 'b')}
CAT = {0: (38, -1, 'a'), 1: (35, -1, 'b'), 2: (31, -1, 'a'), 3: (28, -1, 'b'), 4: (26, -1, 'a'), 5: (26, -1, 'still'), 6: (26, 0, 'sit'), 13: (26, 1, 'look'), 14: (26, 1, 'still'), 15: (27, 1, 'a'), 16: (30, 1, 'b'), 17: (33, 1, 'a'), 18: (36, 1, 'b'), 19: (38, 1, 'a'),
       20: (38, 1, 'still'), 21: (38, 0, 'sit'), 30: (38, -1, 'look'), 31: (38, -1, 'still')}
BREATHS = (7, 21)                                                             # the poses at which the farmer, standing still, breathes out


def breath(im, art, p):
    """A little breath that grows, rises and thins out, clear of the face by two columns and never on it."""
    for b in BREATHS:
        k = p - b
        if 0 <= k < 3:
            x, way, _ = at_pose(FARMER, b)
            y = PLAN[art]['foot'] - 13 - k
            for i, j in [[(7, 0), (8, 0)], [(7, 0), (8, 0), (9, 0), (8, -1), (9, -1)], [(8, 0), (9, 0), (10, -1), (9, -1)]][k]:
                u, v = x + i * way, y + j
                im[v, u] += (colours('ia_moonsnow', np.array(8.6)) - im[v, u]) * (.7, .5, .3)[k]


def farmer(T, art, p):
    """Draws the farmer; returns where the torch is and which way it points (0: hanging, on the snow beside the boots)."""
    x, way, act = at_pose(FARMER, p)
    foot = PLAN[art]['foot']
    flip = way < 0
    s = -1 if flip else 1
    legs = LEGS[act if act in 'ab' else 's']
    up = 1 if act == 'b' else 0
    x0 = x - (4 if flip else 3)
    top = foot - len(legs) - up
    if act not in ('back', 'moon'):                                             # the far arm, swinging or up at the hat
        pass
    T.sprite(legs, x0, foot, INK, flip)
    T.sprite(COAT, x0, top, INK, flip)
    head = BACK if act in ('back', 'moon') else SIDE
    look = flip if act != 'listen' else not flip
    T.sprite(head, x0 + (0 if act != 'listen' else 0), top - len(COAT) + 1, INK, look)
    if act in ('back', 'moon'):
        T.sprite(['CcccccDC'] + ['CcccccDC'] * 3, x0, top - 3, INK)
        h = (x + 5, top - 1)
        T.put(box(h[0] - 1, h[1], h[0], h[1] + 1), 'ia_wool', 5.4)
        T.dot(h[0], h[1] + 2, 'ia_iron', .6)
        return h[0], h[1] + 3, 0
    sh = (x + .5 * s, top - 4)
    if act == 'puzzle':
        limb(T, (x - 2.4 * s, top - 5), (x - 6 * s, top - 7), 'ia_corngold', 5.2, 1.1, .9)
        limb(T, (x - 6 * s, top - 7), (x - 4.4 * s, top - 11), 'ia_corngold', 5.2, .9, .8)
        T.put(box(min(x - 4 * s, x - 3 * s), top - 13, max(x - 4 * s, x - 3 * s), top - 12), 'ia_wool', 6.2)
    low = act in ('find', 'puzzle')                                             # the torch held close, its light laid round the cat
    hand = (x + (4 if low else 5) * s, top - (1 if low else 2))
    limb(T, sh, (hand[0] - s, hand[1]), 'ia_corngold', 5.2)
    a, b = sorted((round(sh[0]), hand[0] - s))
    T.put(box(a, hand[1] + 1, b, hand[1] + 1) & T.isa('ia_corngold'), 'ia_corngold', 3.8)     # the sleeve's shade on the coat
    T.put(box(min(hand[0], hand[0] + s), hand[1], max(hand[0], hand[0] + s), hand[1] + 1), 'ia_wool', 6.2)
    T.dot(hand[0] + 2 * s, hand[1] + 1, 'ia_iron', .8)
    T.dot(hand[0] + 3 * s, hand[1] + 1, 'ia_lamp', 9.0)
    return hand[0] + 3 * s, hand[1] + 1, s * (.6 if low else 1)


# ---- the cat, drawn by hand walking left and sitting with its back to us
FUR = dict(k=('ia_barncat', 1.6), K=('ia_barncat', 3.4), j=('ia_barncat', .8), w=('ia_barncat', 9.0), W=('ia_barncat', 7.4), e=('ia_paint_yellow', 6.6), p=('ia_barncat', 5.0))
PUSS = {'a': ['.........w.',
              '..........k',
              'k..k......k',
              'KkkK.....kk',
              'kekkKKKKKk.',
              'wwkkkkkkk..',
              '.wwkkkkkk..',
              '..k.k..k.k.',
              '.w..w.w..w.'],
        'b': ['..........w',
              '.........k.',
              'k..k.....k.',
              'KkkK.....k.',
              'kekkKKKKKk.',
              'wwkkkkkkk..',
              '.wwkkkkkk..',
              '...kk..kk..',
              '...ww..ww..'],
        'still': ['..........w',
                  '..........k',
                  'k..k.....k.',
                  'KkkK.....k.',
                  'kekkKKKKKk.',
                  'wwkkkkkkk..',
                  '.wwkkkkkk..',
                  '..k.k..k.k.',
                  '..w.w..w.w.'],
        'sit': ['.k...k...',
                '.Kk.kK...',
                '.KkkkK...',
                '.kkkkk...',
                '..kkk....',
                '.KkkkK...',
                'KkkkkkK..',
                'KkkkkkkK.',
                'kkkkkkkk.',
                '.kkkkkkkw'],
        'look': ['k..k.....',
                 'KkkK.....',
                 'kekkk....',
                 'wwkkk....',
                 '..kkkk...',
                 '.KkkkkK..',
                 'KkkkkkkK.',
                 'KkkkkkkK.',
                 'kkkkkkkk.',
                 '.kkkkkkkw']}


def cat(T, art, p):
    x, way, act = at_pose(CAT, p)
    foot = PLAN[art]['cat']
    rows = PUSS[act]
    if act in ('sit', 'look'):
        T.sprite(rows, x - 4, foot, FUR, way > 0)
    else:
        T.sprite(rows, x - 5, foot, FUR, way > 0)


def walkers_shade(T, art, p):
    """The two moving shadows, thrown like the others."""
    P = PLAN[art]
    x, _, _ = at_pose(FARMER, p)
    X, Z = on_yard(art, x + .5, P['foot'] + .5)
    on = shade(art, X, Z, .42, 9)
    x, _, act = at_pose(CAT, p)
    X, Z = on_yard(art, x + .5, P['cat'] + .5)
    on |= shade(art, X, Z, .45, .9)
    T.lift(on & T.isa('ia_moonsnow'), -1.7)


def torchlight(im, T, art, p, torch):
    """The torch: a soft pool low on the snow in front of the farmer, and a faint cone of lit air down to it. Figures take a third of it."""
    x, y, s = torch
    foot = PLAN[art]['foot']
    snow_ = T.isa('ia_moonsnow')
    if s:
        cx, rx, ry = x + 11 * s, 10.5, 3.6
    else:
        cx, rx, ry = x + 1, 5.0, 2.4
    a = np.clip(1.3 - 1.3 * np.hypot((XX - cx) / rx, (YY - foot - .4) / ry), 0, 1)
    ring = np.interp(whole(a, 6), [0, .16, .34, .67, 1], [0, .45, .8, .95, 1])
    warm = colours('ia_torch', whole(np.clip(1.6 + .62 * T.step + 3.4 * a, 0, 9.4), 4))      # rose brown at the rim, pale gold in the middle
    k = np.where(snow_, 1, np.where(T.isa('ia_barncat'), .12, .34)) * ring
    # the cone of air between lamp and pool
    if s:
        t = (XX - x) * np.sign(s) / (14.0 * abs(s))
        mid = y + (foot + .5 - y) * np.clip(t, 0, 1)
        air = (t > .04) & (t < 1.1) & (np.abs(YY - mid) < .4 + 2.6 * np.clip(t, 0, 1)) & (YY <= foot)
        k = np.maximum(k, air * np.clip(.42 - .26 * t, .1, .4) * np.where(snow_, 1, .5))
    for i in range(3):
        im[..., i] += (warm[..., i] - im[..., i]) * k


def still(art):
    """Everything that never moves, painted once."""
    if art not in _STILL:
        T = Tones()
        sky(T, art)
        snow(T, art)
        trail(T, art)
        shadows(T, art)
        silo(T, art)
        barn(T, art)
        fence(T, art)
        _STILL[art] = T
    return _STILL[art].copy()


_STILL = {}


def scene(p, art):
    p %= BEATS
    T = still(art)
    walkers_shade(T, art, p)
    torch = farmer(T, art, p)
    cat(T, art, p)
    im = np.zeros((N, N, 3))
    T.lay(im)
    torchlight(im, T, art, p, torch)
    breath(im, art, p)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'snow moon')


if __name__ == '__main__':
    skies = {'moonrise': [(y, pk.shade('ia_moonrise', s)) for y, s in PLAN[False]['sky'] if y < 26]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
