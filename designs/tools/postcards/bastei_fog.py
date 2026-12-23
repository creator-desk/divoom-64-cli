"""bastei-fog: the Bastei bridge in Saxon Switzerland just after sunrise, a stone bridge between sandstone towers above a sea of fog on the Elbe, a few walkers on it and a peregrine near us; Germany, on a
64x64 LED panel.

The picture. High over the river on a clear, cold morning. The bridge crosses a cleft between two rough masses of sandstone on round arches of one size, its piers going down into the fog. The rock lies in
level courses, is cracked from top to foot, and carries small bent pines and heather; it is gold on the flanks that face the sun, plum and slate everywhere else. Behind stand three table hills like islands, each
paler than the last. The fog is blue and lilac, rose far off toward the sun. Over the parapet: one walker pointing, one with a child on the shoulders, one leaning on the coping beside a flask, one looking on.
Close to us a peregrine sits on a dead pine's bough: slate back, pale barred breast, dark moustache mark. Spruces in shade stand out of the fog at the lower left.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). A bank of fog wells up behind the far hill and covers the sun; the gold goes out of the stone, the fog in the cleft rises into the
arches, and the peregrine shakes out its feathers. The bank sinks, the sun's edge stands clear of the hill again and warm light runs along the bridge arch by arch while the fog falls back. The fog opens
once over the river, a strip of gold among dark woods. The peregrine drops off, glides across the front of the bridge, turns, and comes back low over the fog to its bough; the walkers follow it.

How the loop closes. The sun never moves and the sunrise is not run backwards: it is just up, and the bank covers it and sinks away again, once a loop. All fog rocks to and fro by whole periods. The
peregrine lands on the bough it left, facing the way it flew, and turns round.

The face. Plain sky holds the clock and nothing moves at columns 10-54 above row 28; the sun and its bank keep to the left of column 10. The bridge, the walkers and the falcon are the same size as in the art
version, eleven rows lower.

The place, from written sources and photographs looked at for facts of shape only: a sandstone bridge of 1851, 76.5 m long on seven arches over a cleft 40 m deep, some 190 m above the Elbe. Three of the arches
are shown; the parapet's posts are left out, because in a row they read as battlements. The view, the hills' places and the light are invented.

Scale. An arch every 12 columns for about 11 m, so 1.1 px a metre; at that size a walker would be two pixels, so they are drawn about four times larger. The peregrine, 0.45 m, is 18 rows: some 40 px a metre, true
for a bird a few metres off.

Rock is drawn by `mass`, fog by `fog_step`, `billows` and `near_fog`, and the light along the bridge by `light`."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'bastei-fog'
FRAMES, SPEED = 48, 200
META = {"title": "The Bastei", "category": "nature",
        "description": "Sunrise in Saxon Switzerland: the stone bridge of the Bastei joins sandstone towers above a sea of fog on the Elbe, a few walkers watch the light come along it, and a peregrine glides past. "
                       "#germany #sunrise #pixelart"}
# the series' text pair for dawn, day, honey and fog skies
TEXT = ('#081640', '#4C0C2A')

pk.register_ramps({
    # this picture's own: a sky from mid blue (1-4) through lilac (5-6) to apricot (7-9), and fog that is blue in shade (0-3), lilac (4-6), rose (7-8) and gold only in the sun (9-10)
    'de_bastei_sky': pk.make_ramp(['#44689C', '#6A94C0', '#94AFD0', '#C0B4CA', '#F0C0A2', '#FFE2AE']),
    'de_bastei_fog': pk.make_ramp(['#38467A', '#56689C', '#7E88B8', '#ACA6CA', '#E2BEC0', '#FFE4B6']),
    # the opener's
    'de_sandstone': pk.make_ramp(['#2A2840', '#524E62', '#807472', '#AE9678', '#DABD90', '#FBE6BE']),
    'de_slate': pk.make_ramp(['#141A2E', '#2A3248', '#485268', '#727E90', '#A6AEB2', '#DEDCCC']),
    'de_spruce': pk.make_ramp(['#0A1A2A', '#142E3E', '#24484C', '#426654', '#789068', '#C0C498']),
    'de_bark': pk.make_ramp(['#1A1626', '#362E3A', '#5A4A48', '#84705C', '#B4997A', '#E8D2AC']),
    'de_twig': pk.make_ramp(['#2A2440', '#4A3A54', '#6E5464', '#967470', '#C29E86', '#EACCAA']),
    'de_peregrine': pk.make_ramp(['#141A2A', '#2C3850', '#50607A', '#8292A2', '#C2C6C0', '#F8EEDC']),
    'de_skin': pk.make_ramp(['#30162A', '#66342E', '#A05C3C', '#D69262', '#F6C29A', '#FFE8D2']),
    'de_hair': pk.make_ramp(['#120E16', '#2C1E22', '#563628', '#885A38', '#C0905C', '#ECD8B0']),
    'de_denim': pk.make_ramp(['#141C34', '#263654', '#42587C', '#6C84A0', '#A2B4C0', '#DEE4DE']),
    'de_cloth_red': pk.make_ramp(['#34122E', '#701A32', '#AC2A32', '#DA4E3E', '#F6906E', '#FFD8BE']),
    'de_cloth_yellow': pk.make_ramp(['#4C303A', '#926232', '#D49A30', '#F8C84C', '#FFE692', '#FFF8D6']),
    'de_cloth_teal': pk.make_ramp(['#0E2A48', '#125870', '#1C8C92', '#4EC0B4', '#A2E2CE', '#EAF8EA']),
    'de_cloth_plum': pk.make_ramp(['#22143E', '#482A66', '#76468C', '#A67CB6', '#D6B6D8', '#F6ECF0']),
    'de_cloth_green': pk.make_ramp(['#10262A', '#1C4A3A', '#306E44', '#5C9A54', '#A0C680', '#E4F0C8']),
    'de_paint_yellow': pk.make_ramp(['#4E3038', '#966430', '#DA9C2C', '#FCCB46', '#FFE78C', '#FFF9D4']),
    'de_steel': pk.make_ramp(['#182234', '#364458', '#5E6E80', '#8E9CA6', '#C0C6C4', '#F0ECDC']),
    'de_steam': pk.make_ramp(['#46527A', '#7484A4', '#A6B0C2', '#D4D0CE', '#F4E2CA', '#FFF7E8']),
    'de_lamp': pk.make_ramp(['#3A2234', '#7E4434', '#C87C34', '#F8B44A', '#FFDC8C', '#FFF7DC']),
})
FINE = ('de_bastei_sky', 'de_bastei_fog', 'de_steam')      # quarter steps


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


def tidy(mask):
    """A shadow's mask without lone pixels and pinholes: a pixel with fewer than two of its four neighbours set goes, one with three or four set comes in."""
    m = mask.copy()
    for _ in range(2):
        n = shifted(m, 1, 0).astype(int) + shifted(m, -1, 0) + shifted(m, 0, 1) + shifted(m, 0, -1)
        m = (m & (n >= 2)) | (~m & (n >= 3))
    return m


def pvn(x, y, period, seed=0):
    """Smooth value noise that repeats every `period` cells in x, so that what drifts by whole periods closes its loop."""
    x0, y0 = np.floor(x), np.floor(y)
    tx, ty = x - x0, y - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    a, b = _hash(x0 % period, y0, seed), _hash((x0 + 1) % period, y0, seed)
    c, d = _hash(x0 % period, y0 + 1, seed), _hash((x0 + 1) % period, y0 + 1, seed)
    return (a + (b - a) * tx) * (1 - ty) + (c + (d - c) * tx) * ty


def sky_steps(stops, rows):
    """The sky's step at each row, from (row, step) stops."""
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])


def swell(p, up, full, down, end):
    """0 to 1 and back over poses, eased: rises from `up` to `full`, falls from `down` to `end`."""
    return float(ease((p - up) / (full - up)) * (1 - ease((p - down) / (end - down))))


# ---- the plan of each version: rows and columns on the panel

# hz: the horizon of the fog; sun: its middle and radius; deck: the row of the parapet's coping; piers: the first column of each three-pixel pier; blocks of rock: (left, right, top, foot, seed, cracks);
# back: the same, standing behind the bridge; hills: (left, right, top, foot slope, air); perch: the falcon's left column and the row its feet stand on; river: the row its strip lies on
ROCKS = {
    True: [dict(left=[(12, 9), (16, 7), (28, 6), (50, 5)], right=[(12, 13), (50, 16)], clefts=[]),
           dict(left=[(8, 13), (11, 11), (24, 11), (50, 10)], right=[(8, 17), (14, 20), (30, 20), (50, 22)], clefts=[[(13, 17), (24, 16), (50, 17)]]),
           dict(left=[(8, 51), (12, 49), (19, 47), (40, 45), (63, 42)], right=[(8, 59), (11, 61), (14, 66), (63, 66)], clefts=[[(11, 55), (22, 54), (63, 51)], [(18, 61), (36, 60), (63, 60)]])],
    False: [dict(left=[(31, 9), (36, 7), (50, 6), (62, 5)], right=[(31, 13), (62, 16)], clefts=[]),
            dict(left=[(28, 14), (31, 12), (44, 11), (62, 10)], right=[(28, 19), (34, 20), (50, 21), (62, 22)], clefts=[[(31, 16), (44, 17), (62, 16)]]),
            dict(left=[(13, 57), (18, 56), (27, 55), (31, 50), (40, 47), (63, 43)], right=[(13, 64), (63, 66)], clefts=[[(16, 60), (40, 58), (63, 57)], [(33, 53), (50, 52), (63, 51)]])]}
FEET = {
    True: [dict(left=[(44, 26), (46, 25), (58, 24)], right=[(44, 32), (58, 34)], clefts=[[(44, 29), (58, 29)]])],
    False: [dict(left=[(54, 26), (56, 25), (63, 24)], right=[(54, 32), (63, 34)], clefts=[[(54, 29), (63, 29)]])]}
PLAN = {
    True: dict(hz=17, sun=(4.0, 11.5, 3.3), deck=26, piers=(17, 29, 41, 53),
               sky=[(0, 1.2), (5, 2.2), (10, 4.2), (14, 6.4), (17, 8.0)],
               hills=[(33, 43, 10, 2.6, 0.55), (23, 28, 13, 3.0, 0.76), (-8, 7, 12, 1.2, 0.45)],
               pines=[('bent', 10, 7, False), ('small', 4, 25, True), ('bent', 51, 7, True), ('small', 58, 13, False)],
               heather=[(14, 7, 3), (50, 11, 3), (56, 7, 3)],
               perch=(42, 57), river=35, near=47, woods=46),
    False: dict(hz=29, sun=(3.5, 23.5, 2.8), deck=37, piers=(17, 29, 41, 53),
                sky=[(0, 2.1), (6, 2.1), (16, 2.4), (25, 3.2), (29, 6.6)],
                hills=[(32, 42, 24, 2.0, 0.55), (23, 27, 26, 3.0, 0.76), (-8, 6, 24, 1.2, 0.45)],
                pines=[('small', 4, 38, True), ('small', 57, 12, True)],
                heather=[(9, 30, 3), (15, 28, 4), (52, 29, 3)],
                perch=(43, 60), river=46, near=56, woods=52),
}


# ---- the story, in poses

def sun_out(p):
    """How much of the sun stands clear of the bank of fog behind the far hill, 0..1. The bank wells up over it (poses 3-8) and sinks again (11-15): the sun itself never moves."""
    return 1 - swell(p, 3, 8, 11, 15)


def light(p):
    """The sun's light at each pixel, 0..1. It dies everywhere at once behind the bank and comes back along the bridge from the left, an arch every pose and a half or so."""
    if p < 10:
        return np.full((N, N), float(1 - ease((p - 3) / 5.5)))
    return ease((p - 11.0 - (XX - 8) / 8.0) / 3.0)


def breath(p):
    """How far the fog has risen in the cleft, 0..1: up through the arches in the shade, down again in the sun."""
    return swell(p, 2, 9, 12, 20)


def rift(p):
    """How far the fog has opened over the river, 0..1."""
    return swell(p, 14, 19, 24, 30)


# ---- far away: sky, sun, hills, the sea of fog

def sway(p, seed, reach):
    return reach * np.sin(2 * np.pi * (p / BEATS + seed * 0.29))


def fog_step(art, p, tone, seed, lit):
    """The fog's step at each pixel: long unequal banks, closer together far off, each pale along its back and sinking to blue before the next; they rock a little to and fro and never travel."""
    P = PLAN[art]
    d = YY - P['hz']
    out = np.zeros((N, N))
    edges = []
    for j, b in enumerate((0, 2.2, 5.2, 9.4, 15.0, 22.0, 30.5, 41.0, 60.0)):
        x = XX + sway(p, seed + j, 0.5 + 0.20 * j) + 37 * j
        edges.append(b + (0.6 + 0.09 * b) * 1.7 * (vn(x, 0 * XX, 11.0 + 1.6 * j, 200 + j) - 0.5))
    for j in range(len(edges) - 1):
        x = XX + sway(p, seed + j, 0.5 + 0.20 * j) + 37 * j
        t = (d - edges[j]) / np.maximum(edges[j + 1] - edges[j], 1)
        body = 0.25 + 0.95 * vn(x, 0 * XX, 9.0 + j, 230 + j)
        out = np.where(d >= edges[j], body * (1.0 - 2.0 * np.clip(t, 0, 1) ** 0.75), out)
    grain = vn(XX + sway(p, seed, 1.5), YY * 2.4, 7.0, 61) - 0.5
    warm = np.exp(-(((XX - P['sun'][0]) / 26.0) ** 2 + ((YY - P['hz'] - 2) / 10.0) ** 2))
    return tone + 1.15 * out + 0.9 * grain - 0.040 * d.clip(0) + lit * (0.5 + 2.6 * warm + 0.5 * out)


def far_view(art, p):
    """Everything behind the rocks."""
    P = PLAN[art]
    out_ = sun_out(p)
    lit = float(ease(out_))
    s = sky_steps(P['sky'], YY)
    sx, sy, sr = P['sun']
    s = s + 1.5 * np.clip(1 - np.hypot((XX - sx) * 0.75, YY - sy) / 13.0, 0, 1) ** 1.3
    out = colours('de_bastei_sky', whole(s, 4))
    # the sun, and the bank of fog that wells up over it behind the hill
    d = np.hypot(XX - sx, YY - sy)
    a = np.clip(sr + 0.5 - d, 0, 1)[..., None]
    out = out * (1 - a) + np.array(rgb('#FFF3C4'), float) * a
    rise = 1 - out_
    if rise > 0:
        half = 7.0 if not art else 12.0
        top = sy + sr + 2 - rise * (2 * sr + 3.6) + 2.0 * np.clip(np.abs(XX - sx) - half * 0.4, 0, 99) ** 1.2 * 0.35 + 1.4 * (vn(XX, 0 * XX, 3.2, 71) - 0.5)
        a = np.clip((YY - top) / 1.6, 0, 1) * np.clip((half + 0.0 - np.abs(XX - sx)) / 4.0, 0, 1)
        if not art:
            a = a * ((XX < 10) | (YY > 28))
        bank = colours('de_bastei_sky', whole(6.7 - 1.3 * np.clip((YY - top) / 8, 0, 1) + 0.9 * (vn(XX, YY * 2, 4.0, 73) - 0.5), 4))
        a = np.round(a * 10)[..., None] / 10
        out = out * (1 - a) + bank * a
    fog = colours('de_bastei_fog', whole(np.clip(fog_step(art, p, 4.6 if art else 4.0, 1, lit), 0, 9.8), 4))
    on = YY >= P['hz']
    out[on] = fog[on]
    # flat-topped hills like islands, each paler than the last
    for i, (a0, a1, top, slope, air) in sorted(enumerate(P['hills']), key=lambda h: -h[1][4]):   # the palest is the farthest: drawn first
        edge = np.maximum(np.maximum(a0 - XX, XX - a1), 0)
        crest = np.where(edge <= 0, top + (XX > a1 - 3) * 1.0, top + 3 + (edge - 1) / slope)
        foot = P['hz'] + (1.8 if art else 1.2)                                 # a straight foot: a wavy one leaves the hill floating
        m = (YY >= np.round(crest)) & (YY < foot + 1.5)
        cliff = (edge <= 0) & (YY < top + 4)                               # upright cliffs under a level top, a wooded skirt below
        rock = np.where(cliff, 3.0 - 1.1 * (_hash(XX, 0 * XX, 95 + i) > 0.62) + 0.9 * (XX < a0 + 3), 1.9 + 0.4 * (XX < a0))
        col = colours('de_slate', whole(rock, 2)) * (1 - air) + colours('de_bastei_sky', whole(4.6 + 0 * XX, 4)) * air
        k = np.clip((foot + 1.5 - YY) / 2.2, 0, 1)[..., None]
        out = np.where(m[..., None], out * (1 - k) + col * k, out)
    # the fog opens once over the river: dark woods below, and the Elbe a strip of gold light
    o = rift(p)
    if o > 0:
        r0 = P['river']
        mid = r0 + 1.6 * np.sin((XX - 3) / 6.5) + 0.06 * (XX - 14)
        up = (4.6 + 3.0 * (vn(XX, 0 * XX, 6.0, 101) - 0.5)) * np.clip(1.25 - np.abs(XX - 15) / 28.0, 0, 1)
        dn = (6.4 + 3.0 * (vn(XX, 0 * XX, 6.0, 102) - 0.5)) * np.clip(1.25 - np.abs(XX - 15) / 28.0, 0, 1)
        room = np.where(YY < mid, up, dn) * o - np.abs(YY - mid)
        a = np.round(np.clip(room / 2.6, 0, 1) * np.clip(1.6 * o, 0, 1) * 10)[..., None] / 10
        hill = vn(XX, YY * 2.0, 3.0, 103)
        wood = colours('de_spruce', whole(3.4 + 2.4 * (hill - 0.4) + 0.05 * (YY - r0), 2)) * 0.68 + colours('de_bastei_fog', np.full((N, N), 2.2)) * 0.32
        out = out * (1 - a) + wood * a
        g = np.clip(1.35 - np.abs(YY - mid) / 0.8, 0, 1) * np.clip((o - 0.45) / 0.5, 0, 1) * np.clip(room / 1.6, 0, 1) * np.clip((43 - XX) / 6.0, 0, 1)
        g = np.round(np.clip(g, 0, 1) * 6)[..., None] / 6
        out = out * (1 - g) + colours('de_lamp', whole(8.3 - 0.035 * np.abs(XX - 6), 2)) * g
    return out


# ---- sandstone

def beds(y, seed):
    """Level courses of unlike thickness: for each row the number of its bed, whether it is the bed's top row, and whether its lowest."""
    rows, k, r = [], 0, int(4 * float(_hash(1, 1, seed))) - 8
    while r < N + 8:
        h = 2 + int(3.99 * float(_hash(k, 5, seed)))
        rows += [(r + i, k, i == 0, i == h - 1) for i in range(h)]
        r, k = r + h, k + 1
    t = {r: (k, a, b) for r, k, a, b in rows}
    return t[int(y)]


def mass(T, R, sun, seed):
    """A tower of sandstone: R holds its left and right outlines and its clefts, each as (row, column) points from top to foot. It is bedded in level courses, each reaching out a little more or less than the next.
    The clefts part it into buttresses; the sun strikes only the left flank of each, the rest is plum and slate."""
    top, foot = R['left'][0][0], R['left'][-1][0]
    for y in range(max(0, top), min(N - 1, foot) + 1):
        k, first, last = beds(y, seed)
        line = lambda pts: float(np.interp(y, [r for r, _ in pts], [c for _, c in pts]))
        el, er = float(_hash(k, 1, seed)), float(_hash(k, 2, seed))
        a, b = int(round(line(R['left']) + 1.8 * (el - 0.5))), int(round(line(R['right']) - 1.8 * (er - 0.5)))
        cuts = [int(round(line(c) + 0.9 * (float(_hash(k, 3 + i, seed)) - 0.5))) for i, c in enumerate(R['clefts']) if c[0][0] <= y <= c[-1][0]]
        marks = sorted([a] + [c for c in cuts if a < c < b] + [b + 1])
        for x in range(max(0, a), min(N - 1, b) + 1):
            j = max(i for i, m in enumerate(marks) if m <= x)
            lo, hi = marks[j], marks[j + 1]
            w, d = hi - lo, x - lo - (j > 0)
            reach = w * (0.10 + 0.27 * float(_hash(k // 2, 21 + j, seed)))              # how far round each course the light gets
            face = 1.0 if d < reach else 0.36 if d < reach + 0.22 * w else 0.0
            grain = float(vn(np.array(x / 3.2), np.array(y / 1.3), 1.0, seed)) - 0.5
            q = float(sun[y, x])
            s = 2.2 + 0.9 * face + 0.9 * (float(_hash(k, 7 + j, seed)) - 0.5) + 1.1 * grain + q * (0.25 + 3.6 * face)
            if y == top or (first and d < 0.6 * w and _hash(k, 11 + j, seed) > 0.45):      # a ledge catches the light
                s += 0.5 + 0.4 * q
            if last and float(vn(np.array(x / 3.0), np.array(k * 3.1), 1.0, seed + 3)) > 0.42:
                s -= 0.8 + 0.3 * q
            if j > 0 and x == lo:
                s = 0.9 + 0.3 * q
            T.dot(x, y, 'de_sandstone', max(s, 0.8))


PINE = {'bent': ['..NnN.....',
                 '.NnnnnN...',
                 '...dnndNn.',
                 '....t.NnnN',
                 '.Nnnt..dd.',
                 '..dnt.....',
                 '....tt....',
                 '.....t....'],
        'small': ['...NnN.',
                  '.NnnnnN',
                  '..ddt..',
                  '.NN.t..',
                  '.dntt..',
                  '...t...']}


def pine(T, kind, x, foot, flip, sun):
    """A small bent pine on a rock's top: a crooked trunk and flat ragged pads of needles at unlike heights. x: its left column; foot: the row its trunk stands on."""
    q = float(sun[max(foot, 0), min(max(x + 3, 0), N - 1)])
    T.sprite(PINE[kind], x, foot, dict(N=('de_spruce', 4.0 + 2.6 * q), n=('de_spruce', 3.0 + 1.2 * q), d=('de_spruce', 1.6), t=('de_bark', 2.6 + 1.6 * q)), flip=flip)


OPEN = 9                               # an arch's opening, columns; a pier is three, so one arch every twelve


def bridge(T, art, sun):
    """The bridge: a parapet under a pale coping, a string course, round arches of one size on slender piers that go down into the cleft. Its left-hand reveals look to the sun."""
    P = PLAN[art]
    y0, piers = P['deck'], P['piers']
    crown = y0 + 5
    for y in range(y0, P['near'] + 6):
        for x in range(piers[0], piers[-1] + 3):
            i = (x - piers[0]) // 12
            u = (x - piers[0]) % 12 - 3                       # -3..-1 a pier, 0..8 an opening
            q = float(sun[y, x])
            if u >= 0:
                r = y - crown
                h = 4.9 - np.sqrt(max(0.0, 4.9 ** 2 - (u - 4) ** 2))
                if r >= h - 0.35:
                    if u == 8 and r > 1:                      # the reveal on the far side of each opening, which the sun looks into
                        T.dot(x, y, 'de_sandstone', 2.9 + 4.9 * q)
                    continue
                ring = r >= h - 1.4
            else:
                ring = False
            g = float(vn(np.array(x / 1.8), np.array(y / 1.0), 1.0, 41)) - 0.5
            s = 2.9 + 1.1 * g + 2.9 * q
            if ring:
                s += 0.7
            if y == y0:
                s = 3.9 + 4.0 * q
            elif y == y0 + 1:
                s = 3.0 + 3.6 * q - 0.6 * (x % 4 == 1)
            elif y == y0 + 2:
                s = 1.7 + 2.4 * q
            elif u < 0 and y >= crown + 2:
                s += (0.9, 0.0, -1.3)[u + 3] - 0.5 * ((y - crown + i) % 3 == 0)
            T.dot(x, y, 'de_sandstone', s)


# ---- the walkers: seen from the waist up over the parapet

WALK = {
    # one pointing out over the fog; one with a child on the shoulders; one leaning on the coping with a flask; one just looking
    'point': [['...hh.',
               '...sh.',
               'ayyYY.',
               '...YYy',
               '...YYy'],
              ['...hh.',
               '...sh.',
               '...YY.',
               '.yyYYy',
               'a..YYy']],
    'carry': [['.rr.',
               '.fr.',
               '.RR.',
               '.ggj',
               '.tgj',
               'cTTT',
               '.TTn'],
              ['.rr.',
               '.fr.',
               'RRR.',
               '.ggj',
               '.tgj',
               'cTTT',
               '.TTn']],
    'lean': [['..ww.',
              'q.fw.',
              'm.PPp',
              'mPPPp'],
             ['..ww.',
              'q.wf.',
              'm.PPp',
              'mPPPp']],
    'look': [['.kk.',
              '.bk.',
              '.GGe',
              '.GGe',
              '.GGe']],
}
WINK = dict(h=('de_hair', 0.6), s=('de_skin', 3.0), a=('de_skin', 3.4), Y=('de_cloth_yellow', 6.0), y=('de_cloth_yellow', 4.2), r=('de_cloth_red', 5.0), f=('de_skin', 8.0), R=('de_cloth_yellow', 6.6), c=('de_cloth_teal', 4.4),
            g=('de_hair', 3.4), t=('de_skin', 6.4), T=('de_cloth_teal', 5.4), n=('de_cloth_teal', 3.6), w=('de_hair', 9.0), P=('de_cloth_plum', 5.4), p=('de_cloth_plum', 3.8), m=('de_steel', 8.4), q=('de_steel', 4.0), j=('de_denim', 3.4),
            k=('de_hair', 1.8), b=('de_skin', 4.6), G=('de_cloth_green', 5.4), e=('de_cloth_green', 3.6))
PLACES = (('point', 22), ('carry', 31), ('lean', 37), ('look', 43))


def walkers(T, art, p):
    """They look to the sun until the falcon goes. Two look down at it as it drops off at the right; all four turn to the right, one after another, as it comes back."""
    y = PLAN[art]['deck'] - 1
    for i, (who, x) in enumerate(PLACES):
        right = 25 + i // 2 <= p <= 29 or (p in (16, 17) and i > 1)
        pose = int((who == 'point' and p >= 19 and p <= 28) or (who == 'carry' and 19 <= p <= 28) or (who == 'lean' and right))
        flip = bool(right and who != 'lean')
        T.sprite(WALK[who][pose], x + (2 if flip and who == 'point' else 0), y, WINK, flip=flip)


# ---- the peregrine

PERCH = ['...kkkk........',
         '..kKKKKK.......',
         '.kKoeKKKK......',
         'bcKKMKKwK......',
         'b.wKMKwwKs.....',
         '..wwMKwwsSs....',
         '..BwwwwsSSSs...',
         '.BBBBBsSSSSSs..',
         '.BnnBBsSSsSSs..',
         '.BBBBsSSSSSSSs.',
         '.BBnnsSSsSSsSs.',
         '..BBBsSSSSSSSd.',
         '..nnBBsSSsSSsd.',
         '...BBBnsSSSSdd.',
         '...BnnBnsSSsddd',
         '....BBBBnsSSddd',
         '....BB.BBnsdddd',
         '....yy.yy.ttddd']
TAIL = ['..........tttd.',
        '...........ttt.',
        '...........tt..']
# feathers shaken out: every edge ragged, the wings a little loose
RUFF = ['..k.kkk........',
        '.kKKKKKK.......',
        '.KKoeKKKKk.....',
        'bcKKMKKwKK.....',
        'b.wKMKwwKss....',
        '.BwwMKwwsSSss..',
        'BBBwwwwsSSSSSs.',
        '.BBBBBBsSSSSSSs',
        'BBnnBBsSSSsSSSS',
        '.BBBBBsSSSSSSSs',
        'BBBnnBsSSsSSsSS',
        '.BBBBBsSSSSSSSd',
        'BBnnBBsSSSsSSsd',
        '.BBBBBnsSSSSSdd',
        '..BBnnBnsSSsddd',
        '...BBBBBnsSSddd',
        '....BB.BBnsdddd',
        '....yy.yy.ttddd']
# leaning out, wings coming away from the back
LEAN = ['...........dd..',
        '.........dSSd..',
        '........sSSSd..',
        '..KKKK.sSSSd...',
        '.oeKkKKSSSSd...',
        'bcwMKKKsSSSs...',
        'b.wMwwKSSSs....',
        '..BwBBBsSSsd...',
        '..BBnBBBsSSsd..',
        '...BBBnBBsSSsd.',
        '....BnBBBBssSd.',
        '.....BBnBBnssdd',
        '......yBynnttd.',
        '.....yyyy..tttd']
# wings raised high over the back: letting go, and braking to land
HIGH = ['...........dd...',
        '..........dSd...',
        '.........dSSd.dd',
        '........sSSd.dSd',
        '.......sSSSd.Sd.',
        '......sSSSssSSd.',
        '.KKK..sSSSsSSd..',
        'KekKKsSSSSsSd...',
        'cwMKKSSSSSss....',
        'b.wwBBBsSSSsstt.',
        '...BBnBBBnssttdt',
        '....BBBnBBnnt.d.',
        '......yy........']
# gliding to the left, long pointed wings swept back, the far one short
GLIDE = ['............dd..',
         '..........dSd...',
         '........sSSd....',
         '......sSSSd.....',
         '.KKKKSSSSs......',
         'cekKKSSSSSssst..',
         'b.wMwBsSSSSsttt.',
         '...BBBsSSSd.....',
         '......sSSSSd....',
         '........sSSSd...',
         '..........sSSd..',
         '............sdd.',
         '..............dd']
# banked: turning round far out, pale underneath
BANK = ['.........dd.',
        '.......nSd..',
        '.KKK.BnSSd..',
        'cekKBBBSs...',
        'b.wBBnBSsst.',
        '...BBBnS.tt.',
        '....nBnSd...',
        '......nSSd..',
        '........sdd.']
FINK = dict(o=('de_paint_yellow', 3.0), K=('de_peregrine', 0.6), k=('de_peregrine', 1.8), e=('de_hair', 0.0), Y=('de_paint_yellow', 6.0), c=('de_paint_yellow', 5.4), b=('de_peregrine', 2.4), w=('de_peregrine', 9.0), M=('de_peregrine', 0.8),
            B=('de_peregrine', 8.2), n=('de_peregrine', 5.0), s=('de_peregrine', 3.2), S=('de_peregrine', 4.4), d=('de_peregrine', 1.4), t=('de_peregrine', 2.6), y=('de_paint_yellow', 5.4))
SHY = {8: RUFF, 9: PERCH, 10: RUFF, 11: PERCH}


def falcon(T, art, p):
    """The peregrine at pose p. On the panel its left column and lowest row come from its perch, so both versions fly the same line."""
    x, y = PLAN[art]['perch']
    q = float(ease(sun_out(p)))
    INK = dict(FINK, B=('de_peregrine', 7.5 + 0.9 * q), w=('de_peregrine', 8.4 + 0.8 * q))      # the breast is toward the sun
    if p < 16 or p > 28:
        T.sprite(SHY.get(p, PERCH), x, y, INK)
        T.sprite(TAIL, x, y + 2, INK)
        return
    rows, dx, dy, flip = {
        16: (LEAN, -1, 0, False), 17: (HIGH, -8, 0, False), 18: (GLIDE, -16, -4, False), 19: (GLIDE, -24, -9, False), 20: (GLIDE, -32, -12, False), 21: (GLIDE, -38, -13, False),
        22: (BANK, -41, -11, False), 23: (BANK, -40, -6, True), 24: (GLIDE, -34, -1, True), 25: (GLIDE, -25, 1, True), 26: (GLIDE, -15, 1, True), 27: (HIGH, -6, 0, True), 28: (LEAN, 0, 0, True)}[p]
    T.sprite(rows, x + dx, y + dy, INK, flip=flip)


# ---- near us

def billows(p, seed, wide, high):
    """How far a sheet of fog's top stands up at each column: round heads of unlike size leaning on one another, rocking a little."""
    top = np.zeros((N, N))
    x = -4.0
    for i in range(24):
        w = wide * (0.6 + 0.9 * float(_hash(i, 1, seed)))
        c = x + 0.7 * w + sway(p, i * 0.7, 1.3)
        h = high * (0.45 + 0.55 * float(_hash(i, 2, seed))) * w / (1.5 * wide) * 1.4
        top = np.maximum(top, h * np.sqrt(np.clip(1 - ((XX - c) / w) ** 2, 0, 1)))
        x += 1.15 * w
        if x > N + 8:
            break
    return top


def near_fog(out, art, p, lit, level, seed, tone, cap=1.0, rim=1.5, thin=2.2):
    """A nearer sheet of the same fog from the row `level` (an array by column) down, thin at its edge and pale along its back."""
    d = YY - level
    a = np.round(np.clip(d / thin, 0, cap) * 10)[..., None] / 10
    s = fog_step(art, p, tone, seed, lit) + rim * np.exp(-(((d - 1.6) / 1.9) ** 2)) - 0.03 * d.clip(0, 20)
    return out * (1 - a) + colours('de_bastei_fog', whole(np.clip(s, 0, 9.6), 4)) * a


def woods(T, art):
    """A wooded spur standing out of the fog at the lower left, all in shade: spruces of unlike height one before another."""
    y0 = PLAN[art]['woods']
    slope = curve([(-2, y0 + 7), (8, y0 + 8), (16, y0 + 10), (26, y0 + 13), (36, y0 + 17)], XX) + 1.4 * (vn(XX, 0 * XX, 2.2, 141) - 0.5)
    T.put(YY >= np.round(slope), 'de_spruce', whole(2.2 + 1.2 * (vn(XX, YY, 2.0, 143) - 0.5), 2))
    for x, top, w, h in ((11, 2, 3, 12), (4, 0, 4, 14), (17, 5, 3, 10), (24, 8, 3, 9), (0, 5, 4, 12), (8, 7, 4, 12), (30, 11, 2, 7), (20, 10, 3, 9), (14, 9, 4, 9)):
        for j in range(h):
            half = min(w, 0.40 * j + 0.2) * (1.0 if j % 3 != 2 else 0.6)
            for dx in range(-int(round(half + 0.2)), int(round(half - 0.2)) + 1):
                T.dot(x + dx, y0 + top + j, 'de_spruce', (4.0 if dx < 0 else 3.0 if dx == 0 else 1.8) - 0.10 * j)


def ledge(T, art):
    """The rock we stand by, in shade, heather on it, and the dead pine's bough the falcon sits on."""
    x, y = PLAN[art]['perch']
    top = curve([(40, N + 3), (46, N - 1.5), (52, N - 2.5), (57, N - 5), (60, N - 9), (63, N - 13)], XX)
    on = YY >= np.round(top + 1.2 * (vn(XX, 0 * XX, 2.0, 121) - 0.5))
    T.put(on, 'de_sandstone', whole(2.2 + 1.4 * (vn(XX / 2.4, YY / 1.1, 1.0, 123) - 0.5) + 0.9 * (YY < top + 1.4), 2))
    for i in range(24):                                      # the bough: thick at the right, thin and broken at the left
        cx = 64 - i
        cy = y + 1 + (0 if i > 6 else 1) + (-1 if i > 20 else 0)
        for j in range(2 if i < 17 else 1):
            T.dot(cx, cy + j, 'de_bark', 5.6 if j == 0 else 2.8)
    for dx, dy in ((41, 1), (40, 2)):
        T.dot(dx, y + dy, 'de_bark', 3.6)


_ROCK = {}


def scene(art, p=0):
    P = PLAN[art]
    lit = float(ease(sun_out(p)))
    L = light(p)
    if not art:
        L = np.where((XX >= 10) & (XX <= 54) & (YY < 28), 0.6, L)      # nothing changes beside the clock: these few pixels of rock keep one light
    out = far_view(art, p)
    b = breath(p)
    inside = ease((XX - P['piers'][0] + 2) / 9.0) * ease((P['piers'][-1] + 4 - XX) / 9.0)
    # fog standing in the cleft behind the bridge: it rises till it fills the arches, and sinks again
    out = near_fog(out, art, p, lit, P['near'] - 3 - 11.0 * b * inside - 2 * b - billows(p, 3, 6.0, 4.5), 2, 4.5 if art else 4.0, 0.95)
    T = Tones()
    for i, R in enumerate(ROCKS[art]):
        mass(T, R, np.where((YY > P['deck']) & (XX > P['piers'][2]) & (XX < P['piers'][3]), 0.12 * L, L), 11 + i)      # the bridge shades the rock behind it
    for x, y, w in P['heather']:
        for i in range(w):
            T.dot(x + i, y - (i % 3 == 1), 'de_twig', 4.2 + 1.6 * L[y - 1, x] - (i % 2))
    for kind, x, foot, flip in P['pines']:
        pine(T, kind, x, foot, flip, L)
    walkers(T, art, p)
    bridge(T, art, L)
    for i, R in enumerate(FEET[art]):
        mass(T, R, L * 0.7, 21 + i)
    T.lay(out)
    out = near_fog(out, art, p, lit, P['near'] + 1.5 - 5.0 * b * inside - billows(p, 5, 5.0, 4.5) + 0.05 * XX, 5, 4.4 if art else 4.0)
    T = Tones()
    woods(T, art)
    T.lay(out)
    out = near_fog(out, art, p, lit, P['woods'] + 13.5 - billows(p, 8, 7.0, 4.0) + 0.06 * XX, 7, 3.9 if art else 3.5, 0.85)
    T = Tones()
    ledge(T, art)
    falcon(T, art, p)
    T.lay(out)
    return out


def frame_at(p, art):
    return scene(art, p)


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'fog')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('de_bastei_sky', i / 10))) for t in TEXT for i in range(26, 101)) >= 4.55
    skies = {'sunrise': [(y, pk.shade('de_bastei_sky', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
