"""redfish-lake: red sockeye salmon hold in a clear inlet of Redfish Lake, a wooden dock and canoe above, the Sawtooths mirrored; the fifth of the Idaho series on a 64x64 LED panel.

The picture. A clear September morning at the inlet of Redfish Lake. We stand on the shore where the inlet stream runs into the lake, and look down into its shallow, glass-clear water over round granite pebbles.
A handful of sockeye salmon hold there against the current, seen from above through the water: crimson bodies, olive-green heads, forked tails, two males with hooked jaws and humped backs. Each lays its own soft
shadow on the stones. Beyond, the long blue lake runs to the Sawtooths: a jagged row of granite spires with snow in their gullies and dark lodgepole forest at their feet, and the whole range mirrored in the
calm water, darker and slightly rippled, fading as the water nears us and the bottom shows through. A short weathered dock runs out from the right shore on evenly spaced posts, and a varnished cedar canoe, with
no name or letters, lies tied to its end.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The salmon hold and drift: each slides back with the current a pixel or two and works forward again. Midway the nearer male turns
out of the line, faces downstream for a while and turns back into his place. Light dapples slide slowly over the stones and the fish, the mirror's rows waver by a pixel, and a few glints come and go on the
open lake.

The face. The highest spires stand in the side columns and the range dips under the date between them; nothing at x 10-54 above row 28 changes.

Scale (a person is 1.7 m). The eye is 1.6 m above the water, standing at the water's edge; a point on the water lies 1.6 x (its px a metre) rows below the horizon. Art, horizon row 24: the salmon, 0.6 to 0.7 m
long, hold 1.6 to 2.5 m out, at 15 to 21 px a metre (11 px for the farther hens, 13 px for the near males); the dock's front posts stand 5.6 m out at 10.6 px a metre (a deck 0.4 m above the water is 4 rows,
posts 1.2 m apart are 12 px); the canoe, 4.6 m long, lies 12 m out at 5 px a metre (23 px). A person on the dock would be 18 px. The face keeps the same sizes with the horizon at row 35 and the eye at 1.1 m,
crouched at the water.

For the rest of the series: `reflect` (a mirror of the land above a waterline, darkened along the lake's own ramp, its rows wavering in pairs, fading into the bed as the water nears us), `bed` (a gravel bed
seen through clear water), `dapples` (moving light on a stream bed), `salmon` (sockeye from above: hen, buck, a turn), `dock` (a level dock on evenly spaced posts), `canoe` (side on, ends raised)."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'redfish-lake'
FRAMES, SPEED = 48, 200
META = {"title": "Redfish Lake", "category": "nature",
        "description": "Red sockeye salmon hold in the clear inlet of Redfish Lake in Idaho, below a wooden dock and a tied canoe, with the jagged Sawtooths mirrored in the still morning water. "
                       "#idaho #salmon #pixelart"}
# the series' dark pair, for pale skies: a clock in deep lake blue and a date in huckleberry
TEXT = ('#0A1E4C', '#4E1248')
# the lowest step of each ramp safe behind TEXT (4.55:1 or more), from the opener; None: no step is
SAFE = {'id_day': 4.9, 'id_granite': 5.4, 'id_snow': 3.8, 'id_lodgepole': 8.2, 'id_river': 6.4, 'id_red': 7.0, 'id_aspen': 3.9,
        'id_redfish_bed': None, 'id_redfish_boards': None, 'id_redfish_cedar': None}

# The series' ramps this picture uses (copied from the opener), and its own: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # high clear day: deep blue (0-1), blue (2-3), azure (4-5), pale blue (6-7), pearl (8-9), warm haze (10)
    'id_day': pk.make_ramp(['#123C96', '#1E5CBC', '#3E84D6', '#7CB0E8', '#BEDAF0', '#F4F0E0']),
    # granite by day: ink (0-1), slate (2-3), grey (4-5), pale grey (6-7), warm pale (8-9), sunlit (10)
    'id_granite': pk.make_ramp(['#22243A', '#45485E', '#727488', '#A2A2B0', '#D0CCCA', '#F6F2EA']),
    # snow: blue shade (0-3), lilac (4-6), rose white (7-8), white (9-10)
    'id_snow': pk.make_ramp(['#28326C', '#5664A4', '#8C98CA', '#C6C6E4', '#F6D6DC', '#FFF6EE']),
    # lodgepole and fir: ink (0-1), blue green (2-3), pine (4-5), green (6-7), pale needles (8-9), sunlit (10)
    'id_lodgepole': pk.make_ramp(['#081626', '#102C3A', '#1C4646', '#366656', '#76987A', '#C4D8A6']),
    # river and lake blue: deep (0-1), blue (2-3), lake blue (4-5), sky blue (6-7), silver (8-9), shine (10)
    'id_river': pk.make_ramp(['#0A1C48', '#183A76', '#2A60A0', '#5A8EC6', '#A2C4E2', '#EAF2F8']),
    # red paint, here a sockeye's body: plum (0-1), deep red (2-3), red (4-5), bright red (6-7), coral (8-9), pale (10)
    'id_red': pk.make_ramp(['#3E0C38', '#7E1036', '#C01C30', '#F04030', '#FF8A66', '#FFDCC4']),
    # aspen gold and green, here a sockeye's olive head: shade (0-1), green (2-3), lime (4-5), gold (6-7), lemon (8-9), pale (10)
    'id_aspen': pk.make_ramp(['#2E3A28', '#4E6A30', '#8CA034', '#D8B830', '#FFDC5A', '#FFF4BC']),
    # the inlet's gravel bed seen through clear water: deep lake blue (0-1), blue teal (2-3), grey teal (4-5), granite grey-tan (6-7), pale tan (8-9), sunlit (10)
    'id_redfish_bed': pk.make_ramp(['#0C2448', '#1A4462', '#3A6670', '#6E8278', '#A49C84', '#D8CCAE']),
    # weathered dock boards, silver-brown: ink (0-1), dark grey-brown (2-3), grey-brown (4-5), silver (6-7), pale silver (8-9), sunlit (10)
    'id_redfish_boards': pk.make_ramp(['#1A1A2C', '#3A3440', '#625858', '#8E8478', '#BCB2A0', '#ECE4D0']),
    # a varnished cedar canoe: plum brown (0-1), brown (2-3), cedar (4-5), honey (6-7), gold (8-9), pale (10)
    'id_redfish_cedar': pk.make_ramp(['#2A1A2A', '#5A3428', '#8E5430', '#C47E3C', '#EAB062', '#FFE6B0']),
})
FINE = ('id_day', 'id_snow')      # ramps laid in quarter steps; the others in half steps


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
    """Round tones to whole steps, so that shapes stay crisp."""
    return np.round(step * per) / per


YY, XX = np.mgrid[0:N, 0:N].astype(float)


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

    def sprite(self, rows, x0, foot, legend, flip=False, light=0.0):
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}."""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in legend:
                    self.dot(x0 + i, foot - len(rows) + 1 + j, legend[ch][0], legend[ch][1] + light)

    def over(self, other):
        """Lay another painting over this one where it has paint."""
        on = other.step >= 0
        for i, name in enumerate(other.names):
            here = on & (other.name == i)
            self.step[here] = other.step[here]
            self.name[here] = self.index(name)

    def lay(self, im):
        """Colour it over im."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]


def uncross(T, lum=12, rounds=4):
    """Break every small plus of five pixels that stands out from its four corners: its left arm takes the tone of the corner above it. Run it on the still picture only."""
    for _ in range(rounds):
        im = np.zeros((N, N, 3))
        T.lay(im)
        g = im @ np.array([0.299, 0.587, 0.114])
        c = np.stack([g[1:-1, 1:-1], g[:-2, 1:-1], g[2:, 1:-1], g[1:-1, :-2], g[1:-1, 2:]])
        d = np.stack([g[:-2, :-2], g[:-2, 2:], g[2:, :-2], g[2:, 2:]])
        whole_ = (T.step[1:-1, 1:-1] >= 0) & (T.step[:-2, :-2] >= 0) & (T.step[1:-1, :-2] >= 0)
        hits = list(zip(*np.where(whole_ & ((c.min(0) > d.max(0) + lum) | (c.max(0) < d.min(0) - lum)))))
        if not hits:
            return
        for y, x in hits:
            T.step[y + 1, x], T.name[y + 1, x] = T.step[y, x], T.name[y, x]


def sky(T, stops, ramp='id_day'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


# ---- the Sawtooths (the opener's Range, lit by a clear morning: the sun's steps laid on in full)

class Range:
    """A row of saw-toothed granite spires, kept as a painting in their shade (T) and the steps the sun adds at each pixel (sun).

    spires(): each spire is (column of its summit, its row, rows it falls a column to the left, to the right). The skyline is the lowest of their cones, roughened a pixel; each pixel belongs to the spire whose cone
    is lowest a little up the slope from it, so the gullies between spires run down and fan out; each spire has a lit face left of its ridge and a shaded one right of it, broken into leaning slabs. Snow lies in the
    gullies below each notch, in broken pieces: one dark line leaning down to the right, snow beside it on the lit side for a few rows with gaps."""

    def __init__(self):
        self.T, self.sun = Tones(), np.zeros((N, N))
        self.top = np.full(N, float(N))

    def spires(self, peaks, foot, lit=(3.4, 4.2), shade=(1.6, 2.0), slant=0.35, snow=(3, 9), seed=1, ramp='id_granite', white='id_snow'):
        P = sorted(peaks)
        cols = np.arange(N, dtype=float)

        def cone(i, x):
            cx, ty, sl, sr = P[i]
            return ty + np.where(x < cx, (cx - x) * sl, (x - cx) * sr)
        line = np.min([cone(i, cols) for i in range(len(P))], axis=0)
        line = line + np.round(1.2 * (_hash(cols, 3.0, seed) - 0.5) * (_hash(cols, 4.0, seed) > 0.5))
        self.top = np.minimum(self.top, line)
        on = (YY >= line[None, :]) & (YY <= foot)
        notches = []
        for i in range(len(P) - 1):
            (c0, t0, _, r0), (c1, t1, l1, _) = P[i], P[i + 1]
            xn = (t1 - t0 + c1 * l1 + c0 * r0) / (r0 + l1)
            notches.append((xn, t0 + (xn - c0) * r0))
        own = np.zeros((N, N), int)
        for k, (xn, yn) in enumerate(notches):
            wob = 0.8 * (vn(0 * XX + k * 7, YY, 3.0, seed + 5) - 0.5)
            own += XX > xn + slant * np.clip(YY - yn, 0, None) + wob
        cx = np.array([q[0] for q in P])[own]
        ty = np.array([q[1] for q in P])[own]
        ridge = cx + 0.16 * (YY - ty) + 0.6 * (vn(0 * XX + own, YY, 3.0, seed) - 0.5)
        left = XX <= ridge
        lean = np.where(_hash(own, 1, seed) > 0.4, 0.8, -0.6)
        slab = np.floor((YY + lean * XX + 20 * _hash(own, 2, seed) + 64) / (3 + np.floor(3 * _hash(own, 0, seed))))
        grain = _hash(own * 7 + left, slab, seed + 3) - 0.5
        tone = np.where(left, lit[0], shade[0]) + 0.9 * grain + 0.5 * np.clip((YY - foot + 8) / 8, 0, 1)
        sun = np.where(left, lit[1], shade[1]) * (1 + 0.25 * grain)
        self.T.put(on, ramp, whole(tone, 2))
        self.sun[on] = sun[on]
        for k, (xn, yn) in enumerate(notches):
            deep = 6 + int(8 * _hash(float(k), 9.0, seed))
            long = snow[0] + int((snow[1] - snow[0]) * _hash(float(k), 10.0, seed))
            for j in range(1, deep + 1):
                y = int(round(yn)) + j
                x = int(round(xn + slant * j + 0.8 * (vn(float(k * 7), float(y), 3.0, seed + 5) - 0.5)))
                if not (0 <= y <= foot - 3):
                    continue
                if 0 <= x < N and on[y, x]:
                    self.T.dot(x, y, ramp, 0.8)
                    self.sun[y, x] = 0.6
                gap_row = _hash(float(k), float(j), seed + 11) < 0.22
                if 2 <= j <= long + 1 and not gap_row:
                    for dx in range(1, 2 + (j < long - 1 and _hash(float(k), float(j), seed + 12) > 0.5)):
                        if 0 <= x + dx < N and on[y, x + dx]:
                            self.T.dot(x + dx, y, white, 5.0 - 0.12 * j)
                            self.sun[y, x + dx] = 3.2

    def lit(self):
        """The painting in full morning sun."""
        out = Tones()
        out.over(self.T)
        out.step = np.where(out.step >= 0, np.clip(out.step + self.sun, 0, 9.6), -1)
        return out


def woods(T, foot, top, tips=(), dark=1.6, light=3.8, ramp='id_lodgepole', seed=2):
    """A lodgepole forest at the mountains' feet: a closed band from row `foot` up to a ragged rounded top along `top` (column, row) points, with a few narrow pointed tops (column, height above the band)."""
    line = curve(top, XX) - 1.6 * vn(XX * 1.3, 0 * XX, 2.0, seed) + 0.8 * (_hash(XX, 1.0, seed) > 0.75)
    for x, h in tips:
        line = np.minimum(line, np.where(np.abs(XX - x) <= 0.5, curve(top, XX) - h, 99))
        line = np.minimum(line, np.where(np.abs(XX - x) <= 1.5, curve(top, XX) - h + 2, 99))
    on = (YY >= np.round(line)) & (YY <= foot)
    q = np.clip((YY - line) / 4.0, 0, 1)
    T.put(on, ramp, whole(light - (light - dark) * q + 0.6 * (vn(XX, YY, 1.4, seed + 3) - 0.5), 2))


# ---- the water

def bed(T, top, far=4.4, near=7.4, seed=7):
    """The inlet's bed of round granite pebbles seen through clear water, from row `top` to the panel's foot: deep blue-teal far off, grey-tan near. The pebbles grow toward us (about 1 px far, 3 px
    near), each an oval wider than tall with its own tone, a lit upper-left rim and a shaded lower-right foot, darker gravel between; nearer pebbles lie over farther ones. No even lumps: sizes, tones
    and gaps all vary."""
    q = np.clip((YY - top) / (N - top), 0, 1)
    base = far + (near - far) * q ** 0.9
    s = base - 0.9 + 0.6 * (vn(XX, YY * 1.4, 1.2, seed) - 0.5) * q
    y, j = top + 1.0, 0
    while y < N + 3:
        qq = np.clip((y - top) / (N - top), 0, 1)
        if qq > 0.12:
            dx = 2.2 + 3.6 * qq
            x = -2 + 1.7 * _hash(float(j), 0.0, seed)
            i = 0
            while x < N + 3:
                h = [_hash(float(i), float(j), seed + k) for k in range(5)]
                if h[0] < 0.82:
                    r = (0.6 + 1.8 * qq) * (0.75 + 0.5 * h[1])
                    cx, cy = x + 0.8 * (h[2] - 0.5) * dx, y + 0.6 * (h[3] - 0.5)
                    u, v = (XX - cx) / (1.35 * r), (YY - cy) / r
                    stone = u * u + v * v < 1
                    tone = base + 0.3 + 1.6 * (h[4] - 0.5)
                    turn = 0.7 * u + 0.7 * v
                    s = np.where(stone, tone + np.where(turn < -0.35, 0.9 * qq + 0.4, 0) - np.where(turn > 0.45, 0.8, 0), s)
                x += dx * (0.8 + 0.4 * h[1])
                i += 1
        y += 1.0 + 2.2 * qq
        j += 1
    T.put(YY >= top, 'id_redfish_bed', whole(s, 2))


def reflect(land, water, top, fade, p, squash=0.75, deep=('id_river', 4.4), mix=0.25, dim=1.0, amp=1.0, calm=3):
    """A mirror of the land above the waterline `top` in the water below it: each lake row shows a row above the waterline (squashed toward the shore by `squash`), darkened toward one deep step of the
    lake's ramp; rows waver by a pixel in pairs, slowly, more of them farther from the shore's calm edge; `fade` (per row, 0..1) is how much of the mirror shows before the bed shows through."""
    out = water.copy()
    dc = colours(deep[0], np.array(deep[1]))
    for y in range(top, N):
        w = fade[y]
        if w <= 0:
            continue
        src = int(np.clip(np.round(top - 1 - (y - top) / squash), 0, top - 1))
        pair = (y - top) // 2
        shift = 0
        if y - top >= calm:
            shift = int(np.round(amp * np.sin(2.1 * pair + 2 * np.pi * 2 * p / BEATS)))
        row = np.roll(land[src], shift, axis=0)
        ref = (row * (1 - mix) + dc * mix) * dim
        out[y] = water[y] * (1 - w) + ref * w
    return out


def dapples(p, top, region, seed=11):
    """Light on the bed under a rippled surface: a soft network of bright lines where two slow noise fields meet, drifting with the current; 0, 1 or 2 levels a pixel."""
    a = vn(XX * 0.9 - 0.45 * p, YY * 1.5 + 0.2 * p, 4.0, seed)
    b = vn(XX * 0.9 + 0.30 * p + 17, YY * 1.5 - 0.15 * p + 5, 4.0, seed + 1)
    line = 1 - np.abs(a - b) * 9
    lev = (line > 0.15).astype(float) + (line > 0.6)
    return np.where(region, lev, 0)


# ---- the salmon: sockeye from a little above, through the water. k back ridge, r flank, R lit flank, d belly shade, g head, G lit head, h head shade, j pale jaw, e eye, t tail, T tail's rays
SALMON = {
    # a hen, 14 px: forked tail, a narrow wrist, the body deepest a third back from the head, a blunt olive head
    'hen': ['t......kk.....',
            'tt..kkrrrrkgg.',
            '.tTkRRRRRRgGGG',
            'tt.drrrrrrhgeG',
            't....ddddd.hh.'],
    # a hen lying deeper, farther below us: 11 px
    'hen small': ['t...kkk....',
                  'ttkrRRRrgGG',
                  'tt.rrrrrhge',
                  't...ddd.h..'],
    # a buck, 16 px: a humped back, a long olive head and a pale hooked jaw that bends down over the lower one
    'buck': ['.......kkkk.....',
             't....kkrrrrrkg..',
             'tt..krRRRRRRgGg.',
             '.tTkRRRRRRRRgGGj',
             'tt.drrrrrrrrhgej',
             't.....ddddd..hj.'],
}
# hens a duller, warmer red; bucks a deeper, brighter crimson
INKS = {
    'hen': dict(k=('id_red', 2.2), r=('id_red', 3.8), R=('id_red', 4.8), d=('id_red', 2.8), g=('id_aspen', 2.8), G=('id_aspen', 3.8), h=('id_aspen', 1.6), j=('id_aspen', 4.6),
                e=('id_aspen', 0.2), t=('id_red', 2.0), T=('id_red', 3.0)),
    'buck': dict(k=('id_red', 2.6), r=('id_red', 4.4), R=('id_red', 5.6), d=('id_red', 3.2), g=('id_aspen', 2.2), G=('id_aspen', 3.2), h=('id_aspen', 1.2), j=('id_aspen', 4.6),
                 e=('id_aspen', 0.2), t=('id_red', 2.2), T=('id_red', 3.4)),
}


def tilted(rows, slope=0.0, drop=0):
    """A fish turning: the side view foreshortened by leaving out `drop` columns of the body, and swung so its head rises `slope` rows a column; the tail's fork and the head keep their own shapes."""
    if drop:
        rows = [r[:5] + r[5 + drop:] for r in rows]
    w, h = len(rows[0]), len(rows)
    rise = int(round(slope * (w - 1)))
    out = [['.'] * w for _ in range(h + rise)]
    for j, r in enumerate(rows):
        for i, ch in enumerate(r):
            if ch != '.':
                out[j + rise - int(round(slope * i))][i] = ch
    return [''.join(r) for r in out]


def shadow(T, rows, x, foot, flip=False, dx=1, dy=3, depth=1.2):
    """A fish's soft shadow on the bed: its own outline moved down and to the right, the bed's steps lowered."""
    for j, row in enumerate(rows):
        for i, ch in enumerate(row[::-1] if flip else row):
            if ch not in '.tT':
                X, Y = x + i + dx, foot - len(rows) + 1 + j + dy
                if 0 <= X < N and 0 <= Y < N and T.name[Y, X] == T.index('id_redfish_bed'):
                    T.step[Y, X] = max(0, T.step[Y, X] - depth)


# ---- the dock and the canoe

def dock(T, x0, deck, water, posts, x1=N):
    """A level dock running in from the right shore, seen a little from above: two rows of deck boards laid across it, each board its own tone with a dark gap now and then, a lit front edge, a
    shaded stringer under it, posts 2 px wide (a lit left column, a shaded right one) standing down into the water. Each line stays on one row for its whole length; the posts stand evenly spaced."""
    for x in range(x0, x1):
        k = (x - x0) // 2
        tone = 5.4 + 0.8 * _hash(float(k), 3.0, 5)
        gap = (x - x0) % 2 == 1 and _hash(float(k), 4.0, 5) > 0.6
        T.dot(x, deck, 'id_redfish_boards', tone - 0.6 - 1.4 * gap)
        T.dot(x, deck + 1, 'id_redfish_boards', tone - 1.4 * gap)
        T.dot(x, deck + 2, 'id_redfish_boards', 8.0)
        T.dot(x, deck + 3, 'id_redfish_boards', 3.0)
    T.put((XX == x0) & (YY >= deck) & (YY <= deck + 3), 'id_redfish_boards', 4.4)
    for x in posts:
        T.put((XX == x) & (YY > deck + 3) & (YY < water), 'id_redfish_boards', 5.0)
        T.put((XX == x + 1) & (YY > deck + 3) & (YY < water), 'id_redfish_boards', 2.6)


def under(im, x0, deck, water, posts, p, x1=N):
    """The water under the deck in its shade, darker but still showing what lies there; each post's dark reflection below the waterline, broken by the ripples into pieces that slide a pixel."""
    on = (XX >= x0) & (XX < x1) & (YY > deck + 3) & (YY <= water)
    im[on] = im[on] * 0.68
    for i, x in enumerate(posts):
        for dy, k in ((1, 0.62), (2, 0.7), (4, 0.82), (5, 0.9)):
            sh = int(np.round(0.9 * np.sin(2.1 * (dy // 2) + 1.3 * i + 2 * np.pi * 2 * p / BEATS))) if dy > 1 else 0
            c0, c1 = max(0, x + sh), min(N, x + 2 + sh)
            im[water + dy, c0:c1] *= k
    return im


# the canoe side on, a little from above, bow to the left: b the bow's stem, c the stern's, n the inside seen over the near gunwale g, u a thwart, i the hull's lit side, s its shade at the waterline
CANOE = ['bb..........................c',
         '.bnnnnnnnnnnnnnnnnnnnnnnnnncc',
         '..nnnnnnnnnnunnnnnnnnnnnnnnc.',
         '..ggggggggggggggggggggggggg..',
         '...iiiiiiiiiiiiiiiiiiiiiiii..',
         '.....ssssssssssssssssssss....']
CANOE_INK = dict(b=('id_redfish_cedar', 6.4), c=('id_redfish_cedar', 5.4), n=('id_redfish_cedar', 2.4), u=('id_redfish_cedar', 6.0), g=('id_redfish_cedar', 8.2), i=('id_redfish_cedar', 6.2),
                 s=('id_redfish_cedar', 4.0))


def canoe(T, x, foot):
    T.sprite(CANOE, x, foot, CANOE_INK)


def canoe_mirror(im, x, foot, p):
    """The canoe's reflection under it: two broken honey rows, darker, wavering with the water."""
    c = colours('id_redfish_cedar', np.array(3.6))
    for dy, k in ((1, 0.45), (2, 0.3), (3, 0.18)):
        sh = int(np.round(0.9 * np.sin(2.1 * dy + 2 * np.pi * 2 * p / BEATS))) if dy > 1 else 0
        for i in range(8 - dy, 25 - dy):
            if (i + dy) % 5 != 0:
                X = x + i + sh
                if 0 <= X < N:
                    im[foot + dy, X] = im[foot + dy, X] * (1 - k) + c * k
    return im


def line(im, pts, step=7.0):
    """A short mooring line through hand-laid pixels."""
    c = colours('id_redfish_boards', np.array(step))
    for x, y in pts:
        im[y, x] = c
    return im


# ---- the picture

PLAN = {
    True: dict(
        sky=[(0, 5.4), (10, 6.2), (22, 7.0)],
        # Mount Heyburn's cluster of spires left of the middle, the low saddle at the lake's far end, Grand Mogul's broad mass on the right
        peaks=[(-4, 13, 1.2, 1.6), (5, 10, 1.6, 1.4), (12, 8, 1.8, 2.2), (16, 4, 2.6, 2.0), (20, 6, 2.2, 2.6), (24, 3, 2.4, 1.8), (29, 8, 1.8, 1.4), (34, 13, 1.2, 1.0),
               (40, 12, 1.0, 1.2), (48, 5, 1.0, 1.1), (53, 7, 1.4, 1.6), (60, 11, 1.6, 1.2), (67, 10, 1.4, 1.4)],
        foot=22, water=25,
        woods=dict(foot=24, top=[(0, 21), (14, 20.5), (28, 21.5), (40, 20.5), (54, 21), (63, 20)], tips=((6, 3), (27, 3), (44, 3), (58, 3))),
        fade=(38, 50), dock=dict(x0=34, deck=29, water=36, posts=(35, 44, 53, 62)), canoe=(3, 35), rope=((32, 30), (33, 31), (34, 31)),
        # (drawing, column, foot, facing left, depth 0 shallow .. 1 deep): four in the current's seam, close and overlapping a little, two apart
        fish=[('hen small', 27, 51, False, 0.8), ('hen', 11, 55, False, 0.5), ('hen', 35, 54, False, 0.35), ('buck', 21, 58, False, 0.1),
              ('hen small', 50, 49, False, 0.9), ('buck', 45, 63, False, 0.0)], turner=5,
    ),
}
PLAN[False] = dict(
    sky=[(0, 4.6), (4, 5.2), (26, 5.6), (34, 6.2)],
    peaks=[(-3, 9, 1.4, 2.0), (1, 12, 2.0, 2.4), (4, 5, 2.4, 2.2), (8, 11, 2.0, 2.8), (12, 19, 2.2, 2.0), (17, 27, 2.0, 1.6), (23, 26, 1.6, 2.2), (30, 28, 2.2, 1.4),
           (37, 26, 1.8, 2.4), (45, 27, 1.6, 2.0), (51, 21, 2.6, 2.0), (55, 13, 2.4, 2.6), (59, 6, 2.6, 2.2), (62, 12, 2.2, 1.8), (66, 9, 1.8, 1.6)],
    foot=33, water=36,
    woods=dict(foot=35, top=[(0, 32), (14, 31.5), (28, 32.5), (42, 31.5), (54, 32), (63, 31)], tips=((12, 2), (35, 2), (50, 2))),
    fade=(48, 56), dock=dict(x0=34, deck=39, water=46, posts=(35, 44, 53, 62)), canoe=(3, 45), rope=((32, 40), (33, 41), (34, 41)),
    fish=[('hen small', 21, 55, False, 0.8), ('hen', 5, 59, False, 0.5), ('hen', 27, 59, False, 0.35), ('buck', 13, 63, False, 0.1), ('hen small', 51, 52, False, 0.9),
          ('buck', 45, 63, False, 0.0)], turner=5,
)
CALM = (YY < 28) & (XX >= 10) & (XX <= 54)
_LAND = {}


def land(art):
    """The still land above the waterline, as colour."""
    if art not in _LAND:
        P = PLAN[art]
        T = Tones()
        sky(T, P['sky'])
        R = Range()
        R.spires(P['peaks'], P['foot'], lit=(3.8, 3.8), shade=(2.0, 1.6), snow=(3, 7))
        T.over(R.lit())
        woods(T, **P['woods'])
        uncross(T)
        im = np.zeros((N, N, 3))
        T.lay(im)
        _LAND[art] = im
    return _LAND[art]


# the buck that turns, the near one apart from the seam: (first pose, slope, columns left out, facing left, columns moved, rows moved). He holds, swings in a wide slow arc toward the far side, faces downstream,
# drifts back with the current, and swings round into his place again.
TURN = [(0, 0.0, 0, False, 0, 0), (7, 0.15, 0, False, 1, 0), (9, 0.3, 1, False, 2, -1), (11, 0.45, 2, False, 3, -1), (13, 0.45, 3, True, 3, -1), (15, 0.3, 2, True, 2, -1),
        (17, 0.15, 1, True, 0, 0), (19, 0.0, 0, True, -1, 0), (21, 0.0, 0, True, -2, 0), (23, 0.15, 1, True, -2, 0), (24, 0.3, 2, True, -1, -1), (25, 0.45, 3, True, 0, -1),
        (26, 0.45, 2, False, 1, -1), (27, 0.3, 1, False, 1, -1), (28, 0.15, 0, False, 1, 0), (30, 0.0, 0, False, 0, 0)]


def fishes(art, p):
    """Every salmon at pose p, deepest first: (rows, inks, column, foot, facing left, depth). Each holds and drifts: it slides back with the current a pixel or two and works forward again, on its own phase."""
    out = []
    for n, (kind, x, foot, flip, dep) in enumerate(PLAN[art]['fish']):
        ink = INKS['buck' if kind == 'buck' else 'hen']
        if n == PLAN[art]['turner']:
            _, sl, drop, f, dx, dy = [t for t in TURN if p >= t[0]][-1]
            out.append((tilted(SALMON[kind], sl, drop), ink, x + dx, foot + dy, f, dep))
            continue
        back = int(np.round(1.0 - np.cos(2 * np.pi * (p / BEATS + 0.27 * n))))
        out.append((SALMON[kind], ink, x - back, foot, flip, dep))
    return sorted(out, key=lambda f: -f[5])


GLINTS = [(4, 26, 2, 0), (15, 27, 1, 7), (47, 26, 2, 13), (58, 28, 1, 19), (30, 26, 1, 24), (40, 28, 2, 4)]


def frame_at(p, art):
    P = PLAN[art]
    up = land(art)
    W = P['water']
    T = Tones()
    bed(T, W, far=5.0, near=7.9)
    fish = fishes(art, p)
    for rows, ink, x, foot, flip, dep in fish:
        shadow(T, rows, x, foot, flip, dy=3 - round(dep), depth=1.2 + 0.3 * dep)
    a, b = P['fade']
    lift = dapples(p, W, YY >= a + 2)
    on = T.name == T.index('id_redfish_bed')
    T.step = np.where(on, T.step + 0.8 * lift, T.step)
    wat = np.zeros((N, N, 3))
    T.lay(wat)
    tint = colours('id_redfish_bed', np.array(4.0))
    for rows, ink, x, foot, flip, dep in fish:                       # deepest first: deeper fish are more tinted by the water and softer at their edges
        F = Tones()
        F.sprite(rows, x, foot, ink, flip=flip)
        has = F.step >= 0
        F.step = np.where(has, F.step + 0.5 * lift, -1)
        col = np.zeros((N, N, 3))
        F.lay(col)
        col = col * (0.9 - 0.2 * dep) + tint * (0.1 + 0.2 * dep)
        edge = has & ~(np.roll(has, 1, 0) & np.roll(has, -1, 0) & np.roll(has, 1, 1) & np.roll(has, -1, 1))
        soft = (0.3 * dep * edge)[..., None]
        col = col * (1 - soft) + wat * soft
        wat = np.where(has[..., None], col, wat)
    fade = np.clip((b - np.arange(N)) / (b - a), 0, 1)
    im = np.where((YY < W)[..., None], up, reflect(up, wat, W, fade, p))
    for gx, gy, long, at in GLINTS:
        k = (p - at) % BEATS
        if k < 3:
            im[gy + (W - 25), gx:gx + long] = colours('id_river', np.array(8.6 if k == 1 else 7.6))
    d = P['dock']
    im = under(im, d['x0'], d['deck'], d['water'], d['posts'], p)
    cx, cf = P['canoe']
    im = canoe_mirror(im, cx, cf, p)
    D = Tones()
    dock(D, **d)
    canoe(D, cx, cf)
    D.lay(im)
    return line(im, P['rope'])


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'inlet')


if __name__ == '__main__':
    steps = {n: range(round(v * 10), 101) for n, v in SAFE.items() if v is not None}
    assert min(pk.contrast(rgb(t), rgb(pk.shade(n, i / 10))) for t in TEXT for n, r in steps.items() for i in r) >= 4.55
    assert set(SAFE) == {n for n in pk.paint_kit.RAMPS if n.startswith('id_')}
    skies = {'redfish morning': [(y, pk.shade('id_day', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
