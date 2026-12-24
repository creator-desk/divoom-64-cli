"""storm-barrier: the steel gates of the Eastern Scheldt barrier come down one after another as a grey swell bursts against them, and a gull tired of the wind settles on the calm water behind; the Netherlands, for 1 May 2028, on a 64x64 LED panel.

The picture. We look along the barrier from 28 m up. It runs away from the lower right to a point outside the frame at the left: five concrete piers, each of its own height, the nearest one large and cut by the frame, and between them broad ribbed steel gates that hang from two cylinders each. To the left and below lies the open sea, a dark lead-blue swell in broad bands that run at the barrier aslant, with long torn foam on their crests and the sky lying level in their troughs, and that burst white on gate and pier. Nothing in it has the green of the land, or the slope would be a hillside; the piers stand in it with a wet dark edge. To the right and beyond lies the Eastern Scheldt: smooth silver water with a shine under the one gap in the clouds and a low dike on the far shore. The barrier is the line between the two.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The windows in the piers light up and the gates come down, the farthest first and the nearest last. Behind each of them the broken water of the tide dies away outward and turns smooth. A crest strikes the nearest gate, then the next, then the one after, so that the burst runs away from us along the barrier. Its gust lifts a gull that has hung in the wind all the while. It has had enough, lets itself be blown over the barrier, puts its feet down on the calm and folds its wings. But calm is the gates' doing. They go up again, the tide sets off with the gull sitting on it, back toward the barrier; it looks round to see who is pushing, and decides that the wind was more fun.

How the loop closes. In view. The gates rise the way they came down, the nearest first, the race behind them builds up again, and the gull flies back over the barrier to the place in the wind where it hung. Two swells pass in one loop and the second ends where the first began. The second crest finds the gates open and breaks on the piers only. The two other gulls never leave. Frame 0 shows the great burst on the nearest gate.

The face. The same picture nine rows lower, with a flatter view of the barrier. The clock and the date stand on the dark lid of cloud with the light text pair: the light in this picture has to belong to the calm water alone, the white of gulls and spray needs the dark, and the silver sky is wadden-walk's. Nothing changes at columns 10-54 above row 28; the one gull up there hangs outside them, and the other hangs over the sea.

Facts, each from a page or report that was read. Rijkswaterstaat's page on the barrier: 9 km long, 65 piers of 30 to 40 m, 62 gates 42 m wide and 6 to 12 m high; it is shut when the sea is expected to reach 3 m above NAP, on average once a year, and shutting takes about 75 minutes. Rijkswaterstaat's booklet on the barrier: the largest gate weighs 480 tonnes and takes 82 minutes; every gate has two hydraulic cylinders; the gates are steel tubes with thin plating on the Eastern Scheldt side. A report of Deltares, 2012: the piers stand 45 m apart from middle to middle, the clear opening is about 39.5 m, the gates hang on the sea side, the road lies 12 m above NAP, a fixed beam fills 1 to 5.8 m above NAP. Rijkswaterstaat's storm report 99 on Malik and Corrie, January 2022: shut for an expected 3.10 m, 3.24 m reached; significant waves out at sea up to 6 or 7 m. Its storm report 101 on Pia, December 2023: the gates may open only when the sea stands lower than the water inside, so the tide then runs out, and it does so here. Wikipedia on the European herring gull: wings 1.25 to 1.55 m across, light grey back, black wing tips.

Sizes on the art version, at 1.54 px to the metre at the nearest pier and 0.96 at the second one. The nearest pier stands 20.4 m, 31 px, out of the water; the second 19 m, 18 px; the rest of their 30 to 40 m is under it. The piers are 45 m apart, which the slant shortens to 32 px in the nearest bay. A gate is 9.6 m high, 9 to 14 px in that bay, and about 40 m wide. It travels 7.6 m, and the deck above it is at 12 m.

Where it departs from them. Time is squeezed: what takes well over an hour takes about three seconds, and a tide turns in the same loop. The real gates all start down together; here one follows the other so that the eye can follow. The real opening is mostly under water and a fixed beam closes the part above 1 m; here a gap of 6.4 m shows, or an open gate would look shut. The gulls are 12 px long, fifteen to forty times too large for the water below them, or they would be less than one pixel. The swells follow each other at 21 m, where storm waves are several times longer, so that three or four bands show at once. No measured wave height at the barrier itself was found. The gulls' feet are orange so that they read at two pixels; in life a herring gull's are pink. The gulls would stand off farther from a burst like this one.

New for the series here: `level`, `upright` and `spot` (one lens for the whole picture: every pixel's place on the water, on the road and on the barrier), `nl_leadsea` (the blue-grey of the swell, with the tones of `nl_greyswell`, which the spray keeps), `sea` (bands of swell with torn crests), `hits` (when a crest reaches the barrier), `lee` (calm water, and a race that dies away outward), `barrier` with gates that hang by a table of ways, `burst` (jets that rise, hang and fall back), `gulls` in hand-drawn poses.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'storm-barrier'
FRAMES, SPEED = 48, 200
META = {"title": "The Storm Gates", "category": "nature",
        "description": "The gates of the Eastern Scheldt barrier come down one after another as a grey swell bursts against them. A gull tired of the wind settles on the calm water behind. Then the gates go up, the tide sets off with the gull on it, and it decides the wind was more fun. "
                       "#stormsurge #gulls #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'nl_hardstone': pk.make_ramp(['#222A3E', '#465068', '#727E8E', '#A4AEB0', '#D6D8CC', '#FAF6E6']),
    'nl_amber': pk.make_ramp(['#5A240E', '#AA5606', '#EE940A', '#FFC024', '#FFDE7E', '#FFF7D8']),
    'nl_hullwhite': pk.make_ramp(['#3E4468', '#707898', '#A6ACB8', '#D8D6CC', '#F6F0DE', '#FFFDF2']),
    'nl_wadsilver': pk.make_ramp(['#44546C', '#728498', '#A0B0BA', '#CCD4D2', '#ECECE0', '#FFFEF4']),
    'nl_wetsand': pk.make_ramp(['#2C2C40', '#54525E', '#827C7C', '#B0A89C', '#D8D2C0', '#F8F4E4']),
    'nl_greyswell': pk.make_ramp(['#18222E', '#344650', '#5A7078', '#8CA0A0', '#C4CEC8', '#F6F8F0']),
    'nl_leadsea': pk.make_ramp(['#162231', '#334556', '#5B6F7E', '#8E9EA8', '#C4CDD0', '#F7F7F1']),
    'nl_gatesteel': pk.make_ramp(['#1C2638', '#3C4C62', '#66788A', '#98A6AE', '#CCD2CE', '#F6F4E8']),
    'nl_diketurf': pk.make_ramp(['#1A2E30', '#385242', '#667C50', '#9CA66E', '#D2CE9E', '#F6F0D6']),
    # ---- carried over through Mississippi's opener from earlier series, colours unchanged
    'nl_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
})
# drawn in quarter steps
FINE = ()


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


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(k for k in table if k <= p)]


# ---- the lie of the land. The barrier is one upright plane that runs away from us to a point outside the frame at the left.
# t: how far along it, in bays from the nearest pier; u: metres across it, below 0 the sea, above 0 the calm side; h: metres above the water
EYE = 28.0                                                                    # the eye stands so many metres above the water
BAY = .60                                                                     # one bay, 45 m, as a share of the way to the nearest pier
PLAN = {True: dict(hy=19, foot=62, xv=-20, reach=86, sky=[(0, 1.0), (8, 1.6), (14, 2.4), (19, 3.4)]),
        False: dict(hy=28, foot=63, xv=-20, reach=86, sky=[(0, 1.2), (12, 1.6), (22, 2.2), (28, 3.0)])}
DECK, SOFFIT = 12.0, 6.4                                                      # the road's top, the underside of the wall that carries it
PLATE = 9.6                                                                   # height of a gate
NOSE = -5.6                                                                   # how far the piers stand out into the sea
TOPS = [20.4, 19.0, 21.0, 19.4, 20.6, 19]                                     # every pier has its own height


def lens(art):
    P = PLAN[art]
    R = P['foot'] - P['hy']
    return P['xv'], P['hy'], R, R / EYE, P['reach']


def level(art, h):
    """The level plane at height h: nearness s, along t and across u at every pixel."""
    xv, hy, R, c, A = lens(art)
    s = np.clip((YY + .5 - hy) / (R * (1 - h / EYE)), 1e-3, None)
    return s, (1 / s - 1) / BAY, ((XX + .5 - xv) / s - A) / c


def upright(art, u):
    """The upright plane at u metres across: along t and height h at every pixel."""
    xv, hy, R, c, A = lens(art)
    s = (XX + .5 - xv) / (A + c * u)
    return (1 / s - 1) / BAY, EYE * (1 - (YY + .5 - hy) / (R * s))


def spot(art, t, u, h):
    """The pixel of a point."""
    xv, hy, R, c, A = lens(art)
    s = 1 / (1 + BAY * t)
    return xv + (A + c * u) * s, hy + R * s * (1 - h / EYE)


# ---- the sky: a dark lid of cloud, and under it a bright slot over the horizon
def sky(T, art):
    P = PLAN[art]
    hy = P['hy']
    S = np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']])
    n = vn(XX / 15, YY / 3.2, 1.0, 4.8) + .5 * vn(XX / 6, YY / 1.6, 1.0, 6) - .75
    low = np.clip((hy - YY) / 9, 0, 1)
    S = S + n * (1.1 if art else np.where(YY > 24, .8, .5)) * low
    T.put(YY < hy, 'nl_gatesteel', whole(S, 4))
    ray = np.exp(-((XX - 31) / 13) ** 2)                                      # the gap in the clouds that lights the water
    slot = box(9, hy - 2, 47, hy - 2) & ~box(41, hy - 2, 43, hy - 2) | box(23, hy - 3, 35, hy - 3) | box(38, hy - 4, 52, hy - 4) | box(14, hy - 4, 20, hy - 4)
    T.put(slot, 'nl_wadsilver', whole(np.clip(2.6 + 3.4 * ray - .8 * (hy - 2 - YY), 1, 8), 2))


CREST = 21.0                                                                  # metres from one swell to the next
LATE = .19                                                                    # by how much of a wave it is later at each pier farther off


def hits(p, t):
    """The swell as seen at the barrier, t bays along: the share of a wave gone by since a crest struck."""
    return np.mod(2 * (p + 3) / BEATS - LATE * t, 1)


def sea(T, art, p):
    """The swell: broad lead-grey bands that run at the barrier, aslant, with long torn foam on their crests and the grey sky lying level in their troughs."""
    s, t, u = level(art, 0)
    on = (YY >= PLAN[art]['hy']) & (u < 0)
    ph = u / CREST - 2 * (p + 3) / BEATS + LATE * t
    ph = ph + .22 * (vn(t * 2.6 + 3.7 * np.mod(np.round(ph), 2), 0 * t, 1.0, 20) - .5)
    k = np.mod(np.ceil(ph), 2)
    back = np.ceil(ph) - ph                                                   # 0 on the crest, growing behind it, toward the open sea
    tone = 1.5 + 2.2 * np.clip(1 - back / .62, 0, 1) ** 1.2
    tone = tone + .8 * (vn(back * 6, t * 8 + 5 * k, 1.0, 21) - .5)
    T.put(on, 'nl_leadsea', whole(tone, 2))
    glint = on & (back > .5) & (back < .95) & (vn(XX / 7, YY * 1.0, 1.0, 45) > .74)
    T.put(runs(glint, on), 'nl_leadsea', 2.5)                                 # the sky in the trough: level strokes, which a hillside has not
    torn = vn(t * 4 + 17 * k, back * 3, 1.0, 23)
    foam = on & (back < .15) & (torn > .34 + back)
    foam = foam & (shifted(foam, 1, 0) | shifted(foam, -1, 0))
    T.put(foam, 'nl_leadsea', 5.0)
    T.put(foam & (back < .08) & (torn > .52), 'nl_leadsea', 7.0)
    lace = on & (back > .2) & (back < .6) & (vn(t * 9 + 4 * back + 9 * k, back * 16, 1.0, 25) > .74)
    T.put(runs(lace, on), 'nl_leadsea', 4)


def runs(mask, on):
    """Only level runs of three pixels and more: no lone dots."""
    mask = mask & shifted(mask, 1, 0) & shifted(mask, -1, 0)
    return on & (mask | shifted(mask, 1, 0) | shifted(mask, -1, 0))


def openness(k, p):
    """1 for a gate that is up, 0 for one that is shut."""
    return np.interp(p % BEATS, *np.array(GATES[min(k, 2)]).T) / 7.6 + 1.2 / 7.6


def lee(T, art, p):
    """The calm side: silver, smooth, with long level sheens; behind every open gate the race of the tide, which dies away outward from the gate when it shuts."""
    hy = PLAN[art]['hy']
    s, t, u = level(art, 0)
    d = YY - hy
    on = (d >= 0) & (u >= 0)
    n = vn(XX / 9, YY * .9, 1.0, 31)
    glow = np.exp(-((XX - 30 + .2 * d) / 8) ** 2)                             # under the gap in the clouds the water shines
    tone = np.interp(d, [0, 1, 4, 10, 18, 26], [3.4, 4.2, 4.0, 3.6, 3.0, 2.6]) + 1.1 * (n > .60) - .5 * (n < .28)
    tone = tone + glow * np.where(vn(XX / 5, YY * 1.0, 1.0, 37) > .34, 2.8, 1.0)
    T.put(on, 'nl_wadsilver', whole(tone, 2))
    race = np.zeros((N, N))
    for k in range(4):
        for lag in range(9):
            here = (np.floor(t) == k) | (k == 0) & (t < 0)
            ring = here & (np.floor(np.clip(u, 0, 159) / 18) == lag)
            race[ring] = openness(k, p - .75 * lag)
    race *= np.clip((150 - u) / 50, 0, 1)
    slide = 2.4 * at_pose(TIDE, p)
    chop = vn((XX + slide) / 3.4, YY * .9, 1.0, 33)
    rough = on & (race > .15)
    T.put(rough, 'nl_wadsilver', whole(tone - race * np.clip(tone - 2.0, 0, 1.7) + np.where(chop > .62, 2.2, 0) * race, 2))
    T.put((YY == hy - 1) | (YY == hy - 2) & (((XX > 7) & (XX < 27)) | (XX > 50)), 'nl_diketurf', 1.4)          # a low dike on the far shore


def gates_at(p):
    """The height of each gate's foot over the water: 6.4 m up when it is open, 1.2 m under when it is shut."""
    return [np.interp(p, *np.array(way).T) for way in GATES]


def barrier(T, art, p):
    xv, hy, R, c, A = lens(art)
    t0, h0 = upright(art, 0)
    s, td, ud = level(art, DECK)
    road = (ud >= 0) & (ud < 13) & (s < 1.6) & (YY > hy)
    T.put(road, 'nl_wetsand', 5.6)
    T.put(road & (ud > 2.5) & (ud < 10.5), 'nl_hardstone', 3.0)
    tn, hn = upright(art, NOSE)
    foot = gates_at(p)
    for k in range(5, -1, -1):
        in_bay = (t0 > k) & (t0 <= k + 1)
        T.put(in_bay & (h0 >= SOFFIT) & (h0 < DECK), 'nl_wetsand', 4.8 - .2 * k)
        T.put(in_bay & (h0 >= DECK - 1.2) & (h0 < DECK), 'nl_wetsand', 6.2 - .2 * k)
        g = foot[min(k, len(foot) - 1)]
        if g > SOFFIT - .8:
            T.put(in_bay & (h0 >= SOFFIT - 1.4) & (h0 < SOFFIT), 'nl_gatesteel', .8)
        plate = in_bay & (h0 >= max(g, 0)) & (h0 < g + PLATE)
        rods = in_bay & (h0 >= g + PLATE) & (h0 < DECK - 1.2) & ((np.abs(t0 - k - .36) < .022) | (np.abs(t0 - k - .70) < .03))
        if k < 2:                                                             # each gate hangs from two cylinders
            T.put(rods, 'nl_wetsand', 3.2)
        r = (h0 - g) / PLATE
        T.put(plate, 'nl_gatesteel', 3.6)
        if k < 2:
            T.put(plate & (((r > .24) & (r < .36)) | ((r > .58) & (r < .7))), 'nl_gatesteel', 2.4)
        T.put(plate & (r > .88), 'nl_gatesteel', 5.6)
        wet = in_bay & (h0 < np.maximum(.5 + 2.4 * np.clip(1 - 3 * hits(p, t0), 0, 1), g + .4 if g < 1.8 else 0)) & (h0 > -1)
        if g < 1.8:                                                           # the sea stands against a gate that is shut
            T.put(wet, 'nl_leadsea', whole(3.0 + 3.6 * np.clip(1 - 4 * hits(p, t0), 0, 1), 2))
        # pier k: a slab that faces us, its narrow side toward the sea
        top = TOPS[k]
        side = (tn > k) & (tn < k + .11) & (hn >= 0) & (hn < top)
        T.put(side, 'nl_hardstone', 2.2 + .2 * k)
        sk = 1 / (1 + BAY * k)
        x0, x1 = xv + (A + c * NOSE) * sk, xv + A * sk
        x2 = xv + (A + c * 1.5) * sk
        h = EYE * (1 - (YY + .5 - hy) / (R * sk))
        face = (XX + .5 >= x0) & (XX + .5 < np.where(h > DECK, x2, x1)) & (h >= 0) & (h < top)
        T.put(face, 'nl_wetsand', 6.0 - .25 * k)
        row = EYE / (R * sk)                                                  # metres in one row of pixels
        T.put(face & (h < row * (1.95 if k == 0 else .95)), 'nl_wetsand', .4)                # the concrete is wet and dark where the sea touches it
        T.put(side & (hn < 1.3 * row), 'nl_hardstone', .2)
        T.put(face & (np.abs(h - 11.6) < .5 / (c * sk)) & (k < 2), 'nl_wetsand', 5.0)                         # where the upper block stands on the pier
        T.put(face & (h > top - 5.5) & (h < top - 3) & (XX + .5 > x0 + .45 * (x2 - x0)) & (XX + .5 < x0 + .75 * (x2 - x0)) & (k < 2), 'nl_amber', 6.6 if 1 <= p <= 30 else 3.2)   # a window, lit while the gates move and stay shut
        T.put(face & (h > top - 1.1), 'nl_wetsand', 7.6 - .3 * k)


def burst(T, art, p, t, start, size, seed):
    """A wave that strikes at t bays along: jets of unlike length go up in a ragged fan, hang, and fall back; the wind leans them over the barrier."""
    q = p - start + (BEATS if p < start else 0)
    if q >= (7 if size > 10 else 5):
        return
    x0, y0 = spot(art, t, -1.0, 0)
    s = size / (1 + BAY * t)
    w = [.3, .62, 1.0, 1.4, 1.75, 2.15, 2.5][q]                              # time since it struck: the first moment is quick
    B = np.full((N, N), -1.0)
    for i, (lean, high, thick) in enumerate(JETS if size > 10 else SPLASH):
        lean, high = lean + .12 * np.sin(5 * i + seed), high * (1 + .16 * np.sin(3 * i + 2 * seed))
        for j in range(15, -1, -1):
            f = j / 15
            x = x0 + s * (lean * .55 * f * min(w, 1.5) * 1.3 + .16 * (i - 3.5) * min(1.1, .5 + w * .4))
            y = y0 + (x - x0) * .42 - s * 1.95 * high * max(-.05, f * min(w, 1.25) * (1 - .27 * min(w, 1.25)) * (1 - .42 * max(0, w - 1.25)) - .1 * max(0, w - 1.4))
            if j > 9 and np.sin(12.9 * i + 7.7 * j + seed) > .6 - .22 * q:
                continue
            if q == 0 and j > 12:
                continue
            r = s * thick * (.19 * (1 - f) ** .8 + .04) * [.75, .85, 1, 1, .95, .8, .6][q]
            on = np.hypot(XX + .5 - x, YY + .5 - y) <= max(r, .7)
            tone = 9.0 - 2.4 * f - .9 * max(0, q - 2) - (.9 if i % 2 else 0)
            B = np.where(on & (YY + .5 < y0 + (XX + .5 - x0) * .42 + 1.2), np.maximum(B, tone), B)
    wet = B > 0
    stub = wet & (B < 5) & shifted(wet, 0, 1) & ~shifted(wet, 0, -1) & ~shifted(wet, 1, 0) & ~shifted(wet, -1, 0)      # a lone pixel under fading spray makes a plus of it
    T.put(wet & ~stub, 'nl_greyswell', whole(np.clip(B, 4, 9), 2))


JETS = [(-1.05, .42, 1.1), (-.62, .78, .9), (-.34, .6, 1.2), (-.02, 1.0, 1.0), (.3, .72, 1.25), (.62, .94, .8), (.98, .55, 1.1), (1.45, .5, .8)]      # lean, height, thickness
SPLASH = [(-.9, .34, 1.7), (-.2, .62, 1.9), (.5, .74, 1.8), (1.2, .5, 1.6), (1.9, .3, 1.4)]

# ---- gulls. W white, g the grey back, G lit grey, k black wing tip, y bill, e eye, w shade below, t tail
GULL = {
    'hang': ['..........kk',
             '.......GGk..',
             '.WWW.GGgg...',
             'yWeWWGgWWWt.',
             '..wWWGGwww..',
             '...GGGGg....',
             '....GGGGg...',
             '......GGGkk.',
             '.........kkk'],
    'high': ['......kk....',
             '......Gkk...',
             '......GGg...',
             '.WWW.GGg....',
             'yWeWWGggWWWt',
             '...wWWWww...'],
    'land': ['.......kk...',
             '......GGk...',
             '.WWW.GGg....',
             'yWeWGGg.....',
             '.wWWGgWWWt..',
             '..wWWWWww...',
             '....o..o....'],
    'sit': ['.WWW.......',
            'yWeWW......',
            '.WWWWGGg...',
            '.WWWGGGGgkk',
            '..WWWGGggk.',
            '...wwwww...',
            '..rrrrrrr..'],
    'look': ['..WWW......',
             '..WeWy.....',
             '.WWWW.Gg...',
             '.WWWGGGGgkk',
             '..WWWGGggk.',
             '...wwwww...',
             '..rrrrrrr..'],
}
PLUME = dict(W=('nl_hullwhite', 9.0), w=('nl_hullwhite', 4.6), t=('nl_hullwhite', 7.6), G=('nl_gatesteel', 6.6), g=('nl_gatesteel', 5.0), k=('nl_hair', .8), y=('nl_amber', 5.4), e=('nl_hair', .6), o=('nl_amber', 4.6), r=('nl_wadsilver', 1.4))


def gulls(T, art, p):
    for n, way in enumerate(FLOCK[art]):
        x, y, how = at_pose(way, p)
        rows = GULL[how]
        T.sprite(rows, x, y, dict(PLUME, G=('nl_gatesteel', 4.4), g=('nl_gatesteel', 3.0)) if n == 0 and 19 <= p <= 30 else PLUME)      # darker grey against the silver


FLOCK = {True: [{0: (20, 13, 'hang'), 3: (20, 12, 'hang'), 6: (19, 13, 'hang'), 10: (20, 13, 'hang'), 16: (22, 10, 'high'), 18: (25, 11, 'hang'), 19: (28, 14, 'hang'), 20: (35, 20, 'high'), 21: (38, 26, 'land'), 22: (40, 28, 'land'),
                 23: (41, 31, 'sit'), 25: (41, 31, 'sit'), 26: (40, 31, 'look'), 27: (39, 31, 'look'), 28: (37, 31, 'sit'), 29: (34, 26, 'land'), 30: (29, 21, 'hang'), 31: (24, 16, 'high')},
                {0: (46, 8, 'high'), 4: (46, 9, 'high'), 9: (47, 9, 'high'), 12: (46, 9, 'high'), 17: (46, 8, 'high'), 22: (47, 8, 'high'), 27: (46, 8, 'high')},
                {0: (3, 52, 'hang'), 1: (3, 53, 'hang'), 8: (4, 53, 'hang'), 11: (4, 52, 'hang'), 24: (3, 52, 'hang')}],
         False: [{0: (4, 57, 'hang'), 3: (4, 56, 'hang'), 6: (3, 57, 'hang'), 10: (4, 57, 'hang'), 15: (5, 53, 'high'), 16: (6, 49, 'high'), 17: (8, 46, 'hang'), 18: (12, 41, 'hang'), 19: (19, 37, 'hang'), 20: (27, 35, 'high'), 21: (35, 36, 'land'), 22: (39, 37, 'land'),
                  23: (41, 39, 'sit'), 25: (41, 39, 'sit'), 26: (40, 39, 'look'), 27: (39, 39, 'look'), 28: (37, 39, 'sit'), 29: (31, 36, 'land'), 30: (19, 37, 'hang'), 31: (12, 47, 'high')},
                 {0: (55, 21, 'high'), 4: (55, 22, 'high'), 17: (55, 21, 'high')}]}
GATES = [[(0, 6.4), (6, 6.4), (13, -1.2), (22, -1.2), (29, 6.4), (32, 6.4)], [(0, 6.4), (4, 6.4), (11, -1.2), (23, -1.2), (30, 6.4), (32, 6.4)], [(0, 6.4), (2, 6.4), (9, -1.2), (24, -1.2), (31, 6.4), (32, 6.4)]]
TIDE = {0: 0, 4: 1, 8: 2, 12: 3, 23: 2, 26: 1, 29: 0}


START = 16                                                                    # frame 0 shows the great burst against the shut gate


def scene(p, art):
    p = (p + START) % BEATS
    T = Tones()
    sky(T, art)
    lee(T, art, p)
    sea(T, art, p)
    barrier(T, art, p)
    for t, start, size, seed in BURSTS:
        burst(T, art, p, t, start, size * (1 if art else .8), seed)
    gulls(T, art, p)
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


BURSTS = [(2.45, 22, 15, 3), (1.5, 18, 13, 2), (.42, 14, 17, 1), (2.0, 4, 8, 6), (1.0, 1, 8, 5), (.02, 29, 8, 4)]

_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'storm barrier')


if __name__ == '__main__':
    skies = {'lid': [(y, pk.shade('nl_gatesteel', s)) for y, s in PLAN[False]['sky'] if y < 28]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
