"""Twilight Zone Lights: a long chain of glowing siphonophore in deep indigo water far below the sun, with comb jellies, lanternfish like sparks and a small submersible watching. Below the Surface series.

The picture: open water between 200 and 1,000 m, the ocean's twilight zone, with the last faint blue of day at the very top. The siphonophore is one colony: two files of clear swimming bells under a small amber float, then a stem hung with unlike parts in cyan, violet and a few amber points, and fine threads falling from it like a curtain.

Scale. The stem and the bells come to about 135 px in the art for a colony of about 15 m, so 9 pixels to the metre there. The submersible, 3 m and 21 px long, stands about a third further off, at 7 to the metre; its two people are drawn about a third too large for it, so that each has a head and a face. The comb jellies (about 10 cm) and the lanternfish (about 10 cm) are 10 to 12 px and so some ten times nearer to us than the chain; the small ones are further off.

What is bent. The rainbow of a comb jelly is light split by its beating combs, not light of its own, and needs a lamp or daylight: here the faint day and the submersible's lamp have to do. Real siphonophores mostly glow blue to blue-green when touched; the steady violet and amber are ours, and so is the swell of light that runs evenly from bells to tail. Lanternfish dim and brighten their lights to match the light from above; that they answer the chain is the story's.

The story, one a loop: the swell of light leaves the bells, runs the whole chain and fades at its tail; as it passes, the nearest lanternfish brighten in answer; a comb jelly rows 5 px across and back; the submersible turns its lamp low and hangs still, and one of its two people points.

The motion: the chain keeps its place and its threads sway by a pixel. The swell is a soft bell-shaped light, 13 px to each side of its heart, that moves 6 px a pose, so every pixel brightens and dims over several frames and nothing flashes. Colours run along the combs by one pixel every four poses. Each comb jelly moves on its own frame of every three.

The face: the bells stand upright in the left column, the stem falls to row 30, runs across below the date and curls up on the right; nothing changes at columns 10 to 54 above row 28.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'twilight-zone'
FRAMES, SPEED = 48, 200
META = {"title": "Twilight Zone Lights", "category": "nature",
        "description": "Far below the sun a long chain of glowing siphonophore drifts past rainbow comb jellies and lanternfish like sparks, while two people watch from a small submersible. #ocean #deepsea #pixelart"}
# the series' light pair, for deep and dark water: a clock in ice white and a date in living-light cyan
TEXT_LIGHT = ('#F2FCFF', '#86F2E6')

# The series' ramps, as its opener set them: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # teal middle water, blue rather than green: ink teal (0-1), deep teal (2-4), teal (5-6), pale teal (7-10)
    'uw_teal': pk.make_ramp(['#06203E', '#0A4468', '#107494', '#34A6BC', '#86D4DA', '#E0F8F4']),
    # deep indigo: ink (0-1), indigo (2-5), violet blue (6-7), lilac blue (8-10)
    'uw_indigo': pk.make_ramp(['#070824', '#10144C', '#1E2A7C', '#3C50AE', '#7C92D8', '#CCDAF8']),
    # near-black water of the deep, never empty: blue black (0-2), midnight (3-5), dim blue (6-8), haze round a lamp (9-10)
    'uw_abyss': pk.make_ramp(['#03040F', '#080C26', '#0E1A40', '#18305E', '#2C5282', '#5C8CB0']),
    # basalt and black mineral: black (0-1), ink blue (2-4), slate (5-7), lamplit edge (8-10)
    'uw_basalt': pk.make_ramp(['#05060F', '#121630', '#28304E', '#4C566E', '#868C94', '#D0C8B4']),
    # seagrass: deep blue green (0-2), green (3-5), leaf green (6-7), sunlit (8-10)
    'uw_seagrass': pk.make_ramp(['#0A3858', '#12645E', '#2C9458', '#74C05C', '#C0E284', '#F4FCCC']),
    # milky bell of a moon jelly: blue (0-2), pale blue (3-6), milk (7-8), white (9-10)
    'uw_jelly': pk.make_ramp(['#4C86D0', '#80B2EA', '#B4D6F8', '#DCEEFF', '#F4FCFF', '#FFFFFF']),
    # rusted iron under water: ink (0-1), rust plum (2-3), rust (4-6), orange (7-8), pale (9-10)
    'uw_rust': pk.make_ramp(['#101838', '#3C2C4C', '#7A4448', '#B46C4C', '#E0A46C', '#FAE0B0']),
    # its four rings: violet (0-3), orchid (4-6), pink (7-8), lit pink (9-10)
    'uw_ring': pk.make_ramp(['#5C48B0', '#9464CC', '#CC84DC', '#F8A4DC', '#FFCCE8', '#FFF2FA']),
    # silver fish: deep blue back (0-2), steel (3-5), silver (6-8), glint (9-10)
    'uw_silver': pk.make_ramp(['#0E2A66', '#2C5C96', '#6C9CC4', '#B0CEDC', '#E8F2F0', '#FFFFFA']),
    # white and cream feathers, bellies and shells, in blue light: blue (0-2), pale blue (3-5), cream (6-8), white (9-10)
    'uw_white': pk.make_ramp(['#3C6CB4', '#7CA8D8', '#B8D4EC', '#E8ECE8', '#FFF8E6', '#FFFFFC']),
    'uw_glow_cyan': pk.make_ramp(['#061434', '#083C64', '#0C82A0', '#22CCD0', '#86F6E6', '#F0FFF8']),
    'uw_glow_violet': pk.make_ramp(['#0E0C38', '#34207C', '#6C3CC4', '#A86CF0', '#DCB0FF', '#FCF0FF']),
    'uw_glow_amber': pk.make_ramp(['#1A0E34', '#5C2444', '#B44C38', '#F48C34', '#FFCC68', '#FFF8D8']),
    # a lamp or torch in deep water: blue black (0-1), teal (2-4), pale teal (5-6), cream (7-8), white (9-10)
    'uw_lamp': pk.make_ramp(['#081230', '#12406A', '#3C8498', '#A0C8B0', '#FCEEB8', '#FFFFF0']),
    # a diver's or snorkeller's skin, every tone: deep brown (1-2), brown (3-4), warm mid tones (5-6), tan (7), fair (8-9)
    'uw_skin': pk.make_ramp(['#241C3C', '#60383C', '#A0664C', '#D4986C', '#F2C49C', '#FFECD8']),
    # suit: black (0-1), navy (2-4), slate (5-7), pale edge (8-10)
    'uw_suit': pk.make_ramp(['#070A22', '#14204E', '#28407C', '#4C6CA4', '#8CACCC', '#DCE8F0']),
    'uw_fin_coral': pk.make_ramp(['#4C1444', '#A42850', '#F04C5C', '#FF8478', '#FFBCA4', '#FFECDC']),
})
FINE = ('uw_indigo', 'uw_abyss', 'uw_teal')          # ramps laid in quarter steps; the others in half steps


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)

BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop
TURN = 2 * math.pi / BEATS            # one turn a loop, a pose at a time
TICKS = FRAMES // 3                   # 16 moves a loop for what must share the 5% flash limit: each group moves on its own frame of every three


def tick(k, slot):
    """The moves made by the frame k by a group that moves on the frame `slot` (0, 1 or 2) of every three: -1 to 15, where -1 is the last move of the loop before."""
    return (k - slot) // 3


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
    """Round tones to whole steps (per=2: half steps, 4: quarter steps), so that shapes stay crisp."""
    return np.round(step * per) / per

YY, XX = np.mgrid[0:N, 0:N].astype(float)


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour, so that light (a shaft of sun, a lamp, bent light) can be laid on afterwards along each material's own ramp and never turns grey. A step of -1: nothing."""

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

    def sprite(self, rows, x0, y0, legend, flip=False, light=0.0):
        """A hand-drawn sprite of letters, its first row on row y0; legend: {letter: (ramp, step)}."""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in legend:
                    self.dot(x0 + i, y0 + j, legend[ch][0], legend[ch][1] + light)

    def lay(self, im, lift=None, only=None):
        """Colour it over im. lift: steps added per pixel; only: the ramps that take the lift."""
        for i, name in enumerate(self.names):
            on = self.name == i
            s = self.step
            if lift is not None and (only is None or name in only):
                s = s + lift
            im[on] = colours(name, whole(s, 4 if name in FINE else 2))[on]


# ---- water and light

def water(stops, ramp_wander=0.0, seed=4):
    """The water column as steps of one ramp: stops of (row, step), straight between them. ramp_wander: how many steps the bands wander along their length, so that no depth is a ruled line."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    return s + ramp_wander * (vn(XX, YY * 2.2, 13.0, seed) - 0.5)


def glow(x, y, reach=10.0, steps=3.0, flat=1.0):
    """The steps a light at (x, y) adds around it, strongest at its heart and gone at about twice `reach`: for an animal's own light, a lamp's haze, a torch on rock. flat under 1 squashes it."""
    return steps * np.exp(-(np.hypot(XX - x, (YY - y) / flat) / reach) ** 2)


def cone(x, y, angle, half=0.20, reach=34.0, steps=4.0):
    """The steps a lamp's beam adds: a wedge from (x, y) toward `angle` (radians, 0 right, positive down), `half` radians to either side, soft at its edges and fading along its length."""
    d, a = np.hypot(XX - x, YY - y), np.arctan2(YY - y, XX - x)
    off = np.abs((a - angle + math.pi) % (2 * math.pi) - math.pi)
    return steps * ease((half - off) / (half * 0.55)) * np.clip(1 - d / reach, 0, 1) ** 0.7


CYAN, VIOLET, AMBER = 'uw_glow_cyan', 'uw_glow_violet', 'uw_glow_amber'


# ---- the siphonophore

def spline(points, per=24):
    """A smooth curve through hand-laid points, one sample every quarter pixel or so: (columns, rows, distance along it)."""
    q = np.array([points[0], *points, points[-1]], float)
    out = []
    for a, b, c, d in zip(q, q[1:], q[2:], q[3:]):
        for f in np.linspace(0, 1, per, endpoint=False):
            out.append(0.5 * (2 * b + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f ** 2 + (3 * b - a - 3 * c + d) * f ** 3))
    out = np.array(out + [q[-1]])
    return out[:, 0], out[:, 1], np.concatenate([[0], np.cumsum(np.hypot(*np.diff(out, axis=0).T))])


# What hangs along the stem, each a few pixels drawn by hand round the place where it joins (the * column and row): (rows, columns and rows from the joint to the drawing's corner).
# a A: an amber stomach, dim and bright; c C w: a clear cyan leaf, its body, its lit side, its spark; v V W: a violet bell, the same; s: a small cyan bud
PARTS = {
    'leaf': (['.CC', 'cCw', 'cc.'], (-1, -1)),
    'leaf2': (['Cc.', 'wCc', '.cc'], (-1, 0)),
    'bell': (['.VV.', 'vVWV', 'vvV.'], (-1, -1)),
    'bell2': (['VV', 'WV', 'v.'], (-1, 0)),
    'belly': (['cC.', 'cAA', '.aA'], (-1, -1)),
    'spark': (['Cc', 'Aa', 'a.'], (0, 0)),
    'bud': (['sC'], (0, 0)),
    'buds': (['C.', 'sC'], (0, -1)),
    'grape': (['vV', 'Vv', '.v'], (0, 0)),
}
LIVING = {'a': (AMBER, 5.0), 'A': (AMBER, 7.0), 'c': (CYAN, 4.5), 'C': (CYAN, 6.0), 'w': (CYAN, 8.0), 's': (CYAN, 5.0), 'v': (VIOLET, 4.5), 'V': (VIOLET, 6.0), 'W': (VIOLET, 8.0)}


# The swimming bells: clear cups side by side in two files, each with its closed end at the axis and its mouth turned outward and down. R its lit edge, r the edge turning away, o glass, d the hollow, x the axis; the float at the tip: A, a
BELLS = {
    'under': ['.RRRr.', 'RGooor', 'Rooooc', 'roodoc', 'rodocc', '.rrc..'],          # in the file below the axis: closed in front, open behind and below
    'over': ['.RRR..', 'RGoocc', 'Rooodc', 'roodoc', 'roooor', '.rrrr.'],          # in the file above it: open behind and above
    'left': ['.RRRr.', 'RGooor', 'Rooodr', 'coodor', 'ccooor', '.ccrr.'],          # an upright colony's left file; 'under' serves for its right one
    'young': ['.RR.', 'RGoc', 'rooc', '.rr.'],
    'float': ['AA', 'Aa'],
}
GLOW = {'R': ('uw_jelly', 4.4), 'G': ('uw_glow_cyan', 7.4), 'r': ('uw_indigo', 7.2), 'o': ('uw_indigo', 5.0), 'd': ('uw_indigo', 3.6), 'c': (CYAN, 5.4), 'X': (VIOLET, 5.6), 'A': (AMBER, 7.0), 'a': (AMBER, 5.0)}


class Chain:
    """The colony, laid out once for a version: the pixels of its bells, stem, parts and threads, each with its ramp, its resting step, how far along the colony it lies (the swell of light passes it then) and how strongly it answers."""

    def __init__(self, P):
        self.x, self.y, self.s = spline(P['stem'])
        self.long = self.s[-1]
        self.px = {}          # (column, row): (ramp, step, along, answer)
        d = np.full((N, N), 99.0)
        along = np.zeros((N, N))
        for x, y, s in zip(self.x[::3], self.y[::3], self.s[::3]):
            e = np.hypot(XX - x, YY - y)
            along, d = np.where(e < d, s, along), np.minimum(e, d)
        self.near, self.along = d, along
        self.threads = [(np.interp(s, self.s, self.x), np.interp(s, self.s, self.y), long, lean, s) for s, long, lean in P['threads']]
        for x, y, s in zip(self.x, self.y, self.s):
            thin = s / self.long
            self.set(x, y, CYAN if int(s / 9) % 3 else VIOLET, 5.4 - 1.4 * thin, s, 1.0)
        for s, part, drop in P['parts']:
            x, y = np.interp(s, self.s, self.x), np.interp(s, self.s, self.y)
            rows, (dx, dy) = PARTS[part]
            for j, row in enumerate(rows):
                for i, ch in enumerate(row):
                    if ch in LIVING:
                        self.set(math.floor(x + 0.5) + dx + i, math.floor(y + 0.5) + dy + drop + j, *LIVING[ch], s, 1.3)
        self.bells(P['head'], P['neck'])

    def set(self, x, y, ramp, step, along, answer):
        x, y = math.floor(x + 0.5), math.floor(y + 0.5)
        if 0 <= x < N and 0 <= y < N:
            self.px[(x, y)] = (ramp, step, along, answer)

    def bells(self, head, neck):
        """The swimming bells, the oldest (nearest the stem) painted first so that each younger one overlaps it."""
        for size, flip, x, y in head:
            rows = BELLS[size]
            for j, row in enumerate(rows):
                for i, ch in enumerate(row[::-1] if flip else row):
                    if ch in GLOW:
                        ramp, step = GLOW[ch]
                        self.set(x + i, y + j, ramp, step, -math.hypot(x + i - neck[0], y + j - neck[1]), 0.6)


def swell(along, p, P):
    """How bright the travelling swell of light stands at a distance along the chain at the pose p, 0 to 1. It leaves the bells, runs the whole chain and is gone past the tail before it begins again."""
    a, b, start, wide = P['swell']
    at = a + (b - a) * ((p / BEATS + start) % 1.0)
    return np.exp(-((along - at) / wide) ** 2)


def lay_chain(T, C, P, p):
    """The chain at the pose p. Its threads sway by a pixel; everything else keeps its place, and only the light moves."""
    # threads first: the stem and its parts hang in front of them
    for n, (x, y, long, lean, s) in enumerate(C.threads):
        e = float(swell(np.array(s), p, P))
        for j in range(1, long + 1):
            f = j / long
            bend = lean * f ** 1.5 * long * 0.22 + 0.8 * f * math.sin(TURN * p + n * 1.3 - 1.6 * f)
            knot = (j + n) % 4 == 2
            T.dot(math.floor(x + bend + 0.5), math.floor(y + 0.5) + j, VIOLET if n % 3 == 1 else CYAN, (4.3 if knot else 3.2) - 1.2 * f + (1.5 + (0.9 if knot else 0)) * e)
    for (x, y), (ramp, step, along, answer) in C.px.items():
        T.dot(x, y, ramp, step + 2.3 * answer * float(swell(np.array(along), p, P)))


# ---- the comb jellies. Clear bodies: r the rim, R its lit side, o the glass, t a thin feeding thread; 1 to 4 the rows of combs

JELLY = {
    'egg': ['...RRR...',
            '.rRo2oRr.',
            '.r1o2o3R.',
            'r1oo2oo3R',
            'r1oo2oo3R',
            'r1oo2oo3R',
            'r1oo2oo3r',
            '.r1o2o3r.',
            '.rro2orr.',
            '...rrr...'],
    'slim': ['..RRR..',
             '.r121R.',
             'r1o2o3R',
             'r1o2o3R',
             'r1o2o3R',
             'r1o2o3r',
             'r1o2o3r',
             '.r123r.',
             '..rrr..'],
    'far': ['..RRR..',
            '.r1o2R.',
            'r1o2o3R',
            'r1o2o3R',
            'r1o2o3r',
            '.ro2o3.',
            '..rrr..'],
}
COMB = (('uw_ring', 5.6), ('uw_ring', 6.8), (AMBER, 7.0), ('uw_seagrass', 6.6), (CYAN, 6.0), (CYAN, 6.0), (VIOLET, 6.4), (VIOLET, 5.6))
GLASS = {'r': 2.6, 'R': 4.2, 'o': 1.7, 't': 2.4}


def comb_jelly(T, water_steps, shape, x0, y0, p, late=0, lean=0, trail=0.0, threads=(6, 8), clear=1.0):
    """A comb jelly: its glass lifts the water's own ramp, and the colours of the combs travel down every row, one whole rainbow a loop. lean: -1, 0 or 1, the body tipped a pixel to a side; trail: how far its two fine feeding threads stream sideways; threads: how long they are."""
    rows = JELLY[shape]
    tall, wide = len(rows), len(rows[0])
    for j, row in enumerate(rows):
        tip = lean if j < tall * 0.35 else 0 if j < tall * 0.75 else -lean
        for i, ch in enumerate(row):
            x, y = x0 + i + tip, y0 + j
            if not (0 <= x < N and 0 <= y < N):
                continue
            if ch in GLASS:
                T.dot(x, y, 'uw_indigo', water_steps[y, x] + GLASS[ch] * clear)
            elif ch in '123':
                u = int(j + int(ch) + late - p / BEATS * len(COMB)) % len(COMB)
                T.dot(x, y, COMB[u][0], COMB[u][1] - 2.2 * (1 - clear))
    for n, long in enumerate(threads):
        last = None
        for j in range(long):
            f = (j + 1) / long
            x = int(x0 - lean + wide * (0.32 if n == 0 else 0.62) + (trail - 0.8) * 2.6 * f ** 1.4 + 0.7 * math.sin(2.6 * f + n))
            y = y0 + tall + j - (n == 0)
            for c in range(min(x, last + 1 if last is not None and last < x else x), max(x, last - 1 if last is not None and last > x else x) + 1):
                if 0 <= c < N and 0 <= y < N:
                    T.dot(c, y, 'uw_indigo', water_steps[y, c] + 2.9 - 1.2 * f)
            last = x


def row_across(P, k):
    """Where each comb jelly is at the frame k: (shape, column, row, rainbow's start, lean, trail, threads, how solid). The first rows across a few pixels, leaning into its way with its threads streaming behind, and comes back; the others only rise and sink."""
    out = []
    for n, (shape, x, y, late, go, rise, threads, clear) in enumerate(P['combs']):
        t = 2 * math.pi * (tick(k, n % 3) % TICKS) / TICKS
        way = math.sin(t)
        out.append((shape, x + int(math.floor(go * (1 - math.cos(t)) / 2 + 0.5)), y - int(math.floor(rise * (1 - math.cos(t + n)) / 2 + 0.5)), late, (way > 0.5) - (way < -0.5) if go else 0, -way if go else 0.3 * way, threads, clear))
    return out


# ---- the lanternfish

FISH = {
    'near': ['..BBBBBb...B',
             '.BebbbbbbBB.',
             '.bb*D*D*b..B'],
    'mid': ['.BBBBb..B',
            'BebbbbBB.',
            '.b*D*bb.B'],
    'far': ['Bbb.B', '.*Db.'],
    'spark': ['bb', '*b'],
}
SCALES = {'b': ('uw_silver', 1.4), 'B': ('uw_silver', 3.0), 'D': ('uw_abyss', 2.5), 'e': ('uw_silver', 7.0)}


def lantern(T, kind, x0, y0, light, flick=0):
    """A lanternfish heading left, its belly lights at `light`, 0 to 1. flick: the tail's two pixels closed."""
    for j, row in enumerate(FISH[kind]):
        for i, ch in enumerate(row):
            if ch == '*':
                T.dot(x0 + i, y0 + j, CYAN, 3.6 + 6.4 * light)
            elif ch in SCALES and not (flick and kind in ('near', 'mid') and j == 2 and i == len(row) - 1):
                T.dot(x0 + i, y0 + j, SCALES[ch][0], SCALES[ch][1] + 0.8 * light)


# ---- the submersible

SUB = ['..........pppp.......',
       '........JJJjjjj......',
       '.......JggggggGj.....',
       '......JghhhggggGj....',
       '.KMM.JgghssgggggGj...',
       '.KNNPJgghssgaaaggj...',
       '..PPPjggtsggassggj...',
       '..PPPjgttttgassggj...',
       '.KMMPjgtttttgsgggjnn.',
       '.KNNPjjttttbbbbgjjNNn',
       '...PPPjjtddbbbdjjNNNN',
       '.nnnnnnnjjjjjjjnnnDD.',
       'nNNNNNNNNNNNNNNNNNn..',
       'NNNNNNNNNNNNNNNNNND..',
       '.DDDDDDDDDDDDDDDDD...']
SUB_POINTS = list(SUB)
SUB_POINTS[6:9] = ['..PPPjggtsggassgsj...', '..PPPjgttttgassbbj...', '.KMMPjgtttttgbbbgjnn.']
HULL = {'J': ('uw_glow_cyan', 7.6), 'j': ('uw_glow_cyan', 4.6), 'L': ('uw_lamp', 7.0), 'a': ('uw_rust', 4.0), 'g': (AMBER, 6.4), 'G': (AMBER, 7.4), 'h': ('uw_basalt', 1.0), 's': ('uw_skin', 4.4), 't': ('uw_teal', 4.0), 'b': ('uw_fin_coral', 3.6), 'd': ('uw_basalt', 2.6), 'p': ('uw_silver', 5.5), 'P': ('uw_silver', 3.6),
        'M': ('uw_silver', 5.5), 'm': ('uw_silver', 3.4), 'K': ('uw_basalt', 1.5), 'n': ('uw_silver', 5.4), 'N': ('uw_silver', 3.4), 'D': ('uw_silver', 1.6)}


# ---- the picture

PLAN = {
    True: dict(
        water=[(0, 5.75), (5, 4.75), (16, 3.6), (34, 2.75), (63, 1.75)],
        stem=((20, 15), (24, 18), (31, 18), (41, 14), (50, 14), (57, 19), (59, 29), (54, 38), (43, 43), (31, 44), (20, 49), (10, 56), (4, 59)),
        head=(('over', False, 17, 8), ('under', False, 14, 13), ('over', False, 12, 5), ('under', False, 9, 10), ('over', False, 7, 2), ('under', False, 4, 7), ('young', False, 3, 4), ('float', False, 2, 3)), neck=(21, 14),
        parts=((2, 'bell', 0), (6, 'leaf2', 0), (11, 'buds', 1), (15, 'leaf', 1), (19, 'spark', 1), (22, 'bell', 1), (27, 'leaf2', 0), (32, 'belly', 1), (36, 'leaf', 0), (40, 'bell2', 0), (45, 'leaf2', 1), (49, 'grape', 0), (54, 'bud', 0), (57, 'belly', 0), (61, 'leaf2', 0), (66, 'bell', 0), (72, 'leaf', 1),
               (77, 'spark', 1), (81, 'bell2', 1), (85, 'leaf2', 0), (90, 'bell', 1), (95, 'buds', 1), (99, 'belly', 1), (103, 'leaf', 1), (108, 'grape', 1), (114, 'bud', 0), (119, 'bud', 0)),
        threads=((7, 5, -1), (12, 8, -.8), (16, 7, -.5), (21, 9, -.6), (24, 14, -.5), (27, 7, -.8), (31, 15, -.4), (34, 10, -.6), (37, 11, -.4), (40, 9, -.5), (44, 8, -.7), (47, 15, -.5), (50, 10, -.6), (54, 13, -.5), (58, 7, -.8), (61, 11, -.6), (65, 6, -.8),
                 (71, 6, -.8), (75, 5, -.6), (80, 8, -.9), (83, 16, -.5), (86, 11, -.7), (90, 17, -.5), (93, 9, -.9), (96, 13, -.6), (100, 8, -.8), (103, 12, -.6), (107, 7, -.9), (111, 6, -.8), (116, 4, -.9)),
        swell=(-44, 158, 0.17, 13.0),
        combs=(('egg', 27, 1, 0, 5, 0, (4, 5), 1.0), ('egg', 52, 48, 3, 0, 1, (6, 7), 1.0), ('far', 49, 3, 5, 0, 1, (), 0.7)),
        fish=(('near', 33, 28, 0.0), ('mid', 25, 34, 0.6), ('mid', 43, 32, 0.3), ('far', 42, 5, 0.1), ('far', 17, 24, 0.45), ('mid', 35, 59, 0.2), ('far', 42, 51, 0.7), ('far', 2, 49, 0.9), ('spark', 28, 27, 0.35), ('spark', 36, 38, 0.65), ('spark', 51, 28, 0.15), ('spark', 47, 58, 0.4)),
        sub=(2, 29), lamp=(0.42, 0.34, 26, 1.5), snow=30),
    False: dict(
        water=[(0, 5.75), (5, 4.9), (16, 3.8), (34, 2.8), (63, 1.75)],
        stem=((5, 19), (5, 25), (8, 30), (16, 32), (26, 30), (35, 33), (41, 41), (48, 47), (56, 44), (60, 36), (57, 30)),
        head=(('under', False, 4, 14), ('left', False, 0, 11), ('under', False, 4, 8), ('left', False, 0, 5), ('under', False, 4, 2), ('young', False, 1, 2), ('float', False, 2, 0)), neck=(5, 19),
        parts=((2, 'bell2', 0), (6, 'buds', 0), (10, 'belly', 0), (14, 'leaf', 0), (19, 'bell', 1), (23, 'bud', 1), (27, 'leaf', 1), (31, 'spark', 1), (35, 'bell', 1), (40, 'leaf2', 1), (45, 'belly', 1), (49, 'leaf', 1), (53, 'bell2', 1), (57, 'buds', 1), (61, 'leaf2', 1), (66, 'bell', 1), (71, 'spark', 1),
               (75, 'leaf', 1), (80, 'bell2', 0), (85, 'belly', 0), (90, 'bud', 0), (95, 'bud', 0)),
        threads=((12, 7, -.6), (16, 9, -.5), (19, 6, -.6), (22, 11, -.5), (25, 8, -.6), (28, 13, -.4), (31, 8, -.6), (34, 12, -.5), (37, 16, -.4), (40, 10, -.6), (43, 14, -.5), (46, 8, -.7), (49, 15, -.4), (52, 10, -.6), (55, 13, -.5), (58, 8, -.7), (61, 11, -.5),
                 (64, 14, -.5), (67, 9, -.7), (70, 12, -.5), (73, 8, -.8), (76, 13, -.5), (80, 9, -.7), (84, 7, -.8), (89, 5, -.8)),
        swell=(-44, 138, 0.17, 13.0),
        combs=(('slim', 56, 4, 0, 0, 3, (5, 7), 1.0), ('far', 48, 33, 5, 0, 1, (), 1.0)),
        fish=(('near', 26, 50, 0.0), ('mid', 42, 29, 0.6), ('far', 58, 23, 0.1), ('mid', 30, 58, 0.2), ('far', 3, 40, 0.5), ('far', 25, 44, 0.8), ('spark', 46, 36, 0.35), ('spark', 60, 52, 0.9)),
        sub=(2, 47), lamp=(0.2, 0.34, 24, 1.5), snow=24),
}


def free(art):
    """Where light may change: everywhere in the art; on the face nothing at columns 10 to 54 above row 28, with a soft edge."""
    return np.ones((N, N)) if art else np.clip(np.maximum(np.maximum(9 - XX, XX - 55), YY - 28) / 3.0, 0, 1)


def snow(art, p, P):
    """Marine snow: single dim specks that sink 6 px a loop, each fading in and out once on its way. (column, row, steps)"""
    out = []
    for n in range(P['snow']):
        x, y = int(64 * _hash(float(n), 1.0, 3)), int(64 * _hash(float(n), 2.0, 3))
        u = (p / BEATS + _hash(float(n), 4.0, 3)) % 1.0
        y += int(6 * u)
        if y < N and (art or not (10 <= x <= 54 and y < 29)):
            out.append((x, y, 1.1 * math.sin(math.pi * u)))
    return out


def scene(art, k=0):
    """One frame as a picture."""
    P, p = PLAN[art], beat(k)
    C, loose = chain(art), free(art)
    T = Tones()
    w = water(P['water'], 0.5) + 0.8 * np.exp(-((XX - 34) / 22) ** 2 - (YY / 7) ** 2)
    e = swell(C.along, p, P)
    w = w + (0.4 + 1.4 * e) * np.exp(-(C.near / 4.2) ** 2) * loose
    low = 1 - 0.75 * float(np.interp(p, [3, 10, 23, 30], [0, 1, 1, 0]))          # the lamp is turned low while the light goes by
    sx, sy = P['sub']
    angle, half, reach, strong = P['lamp']
    w = w + cone(sx + 20, sy + 9, angle, half, reach, strong) * low * loose
    for x, y, more in snow(art, p, P):
        w[y, x] += more
    lights = []          # each lanternfish answers the swell as it passes the nearest part of the chain, and dimly keeps its own slow time
    for kind, x, y, own in P['fish']:
        at = min(y + 2, 63), min(x + 3, 63)
        answer = float(swell(C.along[at] + 14, p, P)) * math.exp(-(C.near[at] / 20) ** 2)
        lights.append(max(answer, 0.55 * math.sin(math.pi * ((p / BEATS + own) % 1.0)) ** 4, 0.2))
        w = w + glow(x + len(FISH[kind][0]) / 2 - 1, y + 2, 3.2 if kind in ('near', 'mid') else 2.0, 1.3 * lights[-1], 0.7) * loose
    T.put(YY < N, 'uw_indigo', whole(w, 4))
    for shape, x, y, late, lean, trail, threads, clear in row_across(P, k):
        comb_jelly(T, w, shape, x, y, p, late, lean, trail, threads, clear)
    for n, ((kind, x, y, own), light) in enumerate(zip(P['fish'], lights)):
        lantern(T, kind, x, y, light, (p + 5 * n) // 4 % 2)
    T.sprite(SUB if not 12 <= p < 24 else SUB_POINTS, sx, sy, HULL)
    T.dot(sx + 20, sy + 9, 'uw_lamp', 4.5 + 4.5 * low)
    lay_chain(T, C, P, p)
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


_CHAIN, _FILM = {}, {}


def chain(art):
    if art not in _CHAIN:
        _CHAIN[art] = Chain(PLAN[art])
    return _CHAIN[art]


def film(art):
    if art not in _FILM:
        _FILM[art] = np.stack([np.clip(scene(art, k), 0, 255).round() for k in range(FRAMES)])
    return _FILM[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'lights')


if __name__ == '__main__':
    skies = {'deep water': [(y, pk.shade('uw_indigo', s + 0.8)) for y, s in PLAN[False]['water'] if y <= 26]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
